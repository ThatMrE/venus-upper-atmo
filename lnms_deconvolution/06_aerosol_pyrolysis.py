"""Aerosol-pyrolysis test on Pioneer Venus LNMS counts.
Idea: while the inlet was blocked (about 50 to 26 km) almost no outside gas entered, so the
gases seen then were released from cloud material trapped in the inlet. That fixes, channel by
channel, an 'evolved' signature. Each channel is then modelled over all full-energy scans from
64.2 to 32.3 km as
    counts = background + a * CO2(throughput of outside gas) + b * evolved SO2 + c * evolved H2O
with a, b, c >= 0 and Poisson likelihood. Controls: O+ (outside CO2), SO+ (evolved SO2).
Also: water to SO2 ratio of the evolved gas, against candidate aerosol compositions.
Usage: python3 -I 06_aerosol_pyrolysis.py gas_samples.csv outdir
"""
import sys, json, numpy as np, pandas as pd, emcee
from scipy.optimize import minimize
from scipy.special import gammaln
df = pd.read_csv(sys.argv[1]); out = sys.argv[2]
bkg = df.iloc[0:4]
d = df[(df.eV == 70) & (df.alt >= 32) & df['43.991'].notna()].reset_index(drop=True)
alt = d.alt.to_numpy()
CO2 = d['43.991'].to_numpy(float); SO2 = d['63.962'].to_numpy(float); H2O = d['18.010'].to_numpy(float)
up = alt > 51  # in-cloud scans before the clog (64.2 to 51.3 km)
h_amb = np.median(H2O[up] / CO2[up]); s_amb = np.median(SO2[up] / CO2[up])
E_h = np.clip(H2O - h_amb * CO2, 0, None); E_s = np.clip(SO2 - s_amb * CO2, 0, None)
X = np.vstack([CO2 / 1e6, E_s / 1e3, E_h / 1e3]).T  # scaled regressors
terms = ['outside gas (CO2 throughput)', 'evolved SO2', 'evolved H2O']

def nll(th, y, b0, cols):
    mu = b0 + X[:, cols] @ th
    return -(y * np.log(mu) - mu - gammaln(y + 1)).sum()

def fit(y, b0, cols):
    best = None
    for s in range(6):
        x0 = np.random.default_rng(s).uniform(0, 1, len(cols)) * max(y.max(), 1)
        r = minimize(nll, x0, args=(y, b0, cols), bounds=[(0, None)] * len(cols), method='L-BFGS-B')
        if best is None or r.fun < best.fun: best = r
    return best

def chain(y, b0, cols):
    def lp(th):
        if np.any(th < 0): return -np.inf
        return -nll(th, y, b0, cols)
    r = fit(y, b0, cols); nw = 16
    p0 = np.abs(r.x + 1e-3 * (1 + r.x) * np.random.default_rng(1).normal(size=(nw, len(cols))))
    s = emcee.EnsembleSampler(nw, len(cols), lp); s.run_mcmc(p0, 4000, progress=False)
    return s.get_chain(discard=1000, flat=True)

CH = {'P+ (30.973)': ['30.973'], 'mass-34 group (33.966+33.992+34.005)': ['33.966', '33.992', '34.005'],
      '33.992 alone': ['33.992'], 'O2 (31.990)': ['31.990'], 'S+ (31.972)': ['31.972'],
      'CONTROL O+ (15.995)': ['15.995'], 'CONTROL SO+ (47.966)': ['47.966']}
i51 = int(np.argmin(abs(alt - 51.3))); res = {'scans_alt': alt.tolist(), 'h_amb': h_amb, 's_amb': s_amb,
      'E_h': E_h.tolist(), 'E_s': E_s.tolist(), 'channels': {}}
for name, cs in CH.items():
    y = d[cs].sum(axis=1).to_numpy(float); b0 = max(float(bkg[cs].sum(axis=1).mean()), 0.3)
    models = {'outside only': [0], 'evolved only': [1, 2], 'both': [0, 1, 2]}
    ll = {k: -fit(y, b0, v).fun for k, v in models.items()}
    ch = chain(y, b0, [0, 1, 2])
    contrib = ch * X[i51][None, :]                    # counts from each term at 51.3 km
    tot = contrib.sum(1); fev = (contrib[:, 1] + contrib[:, 2]) / np.maximum(tot, 1e-9)
    r = {'counts': y.tolist(), 'bkg': b0, 'logL': ll,
         'dlogL_outside_vs_evolved': ll['outside only'] - ll['evolved only'],
         'dlogL_both_vs_evolved': ll['both'] - ll['evolved only'], 'dlogL_both_vs_outside': ll['both'] - ll['outside only'],
         'at_51km_observed': float(y[i51]),
         'at_51km_outside_med': float(np.median(contrib[:, 0])),
         'at_51km_evolved_med': float(np.median(contrib[:, 1] + contrib[:, 2])),
         'at_51km_evolved_95': float(np.percentile(contrib[:, 1] + contrib[:, 2], 95)),
         'at_51km_evolved_share_med': float(np.median(fev)), 'at_51km_evolved_share_95': float(np.percentile(fev, 95)),
         'clog_counts_per_1000_evolvedSO2': float(np.median(ch[:, 1])), 'clog_counts_per_1000_evolvedH2O': float(np.median(ch[:, 2])),
         'per_1e6_CO2': float(np.median(ch[:, 0]))}
    res['channels'][name] = r
    print('%-38s dlogL(out-evo) %+7.1f  both-evo %+6.1f  both-out %+6.1f | 51.3 km: obs %4.0f, outside %5.1f, evolved %4.1f (95%% %4.1f), evolved share %.2f (95%% %.2f)' % (
        name, r['dlogL_outside_vs_evolved'], r['dlogL_both_vs_evolved'], r['dlogL_both_vs_outside'], r['at_51km_observed'],
        r['at_51km_outside_med'], r['at_51km_evolved_med'], r['at_51km_evolved_95'], r['at_51km_evolved_share_med'], r['at_51km_evolved_share_95']))

# energy check for P+: ratio to CO2 at 70, 30 and 22 eV in cloud (54.0 km 30 eV, 52.7 km 22 eV)
en = df[(df.alt > 51) & (df.alt < 65)][['alt', 'eV', '30.973', '43.991', '15.995', '33.992']]
en = en[en['43.991'].notna()]
res['energy'] = en.to_dict('records'); print(en.assign(P_per_CO2=en['30.973'] / en['43.991'] * 1e6, Op_per_CO2=en['15.995'] / en['43.991']).to_string())

# evolved water to SO2 ratio, molar, against aerosol compositions
sens = {'H2O': (2.28, 0.74), 'SO2': (5.9, 0.50)}  # 70 eV total ionization (1e-16 cm2), parent-ion fraction (approx., NIST)
k = (sens['SO2'][0] * sens['SO2'][1]) / (sens['H2O'][0] * sens['H2O'][1])
clog = alt < 51
R_counts = E_h[clog].sum() / E_s[clog].sum(); R_mol = R_counts * k
per = (E_h / np.maximum(E_s, 1) * k)[clog]
def R_pred(acid_wt, extra_water_wt=0, fe_sulfate_wt=0, fe_decomp=False):
    x = acid_wt / 98.08; w = extra_water_wt / 18.015; f = fe_sulfate_wt / 399.9
    so2 = x + (3 * f if fe_decomp else 0); h2o = x + w
    return h2o / so2
comps = {'75 wt% H2SO4 (standard droplet)': R_pred(75, 25), '85 wt% H2SO4': R_pred(85, 15), '98 wt% H2SO4': R_pred(98, 2),
         '2025 composition (22% acid, 16% ferric sulfate, 62% water), sulfate kept': R_pred(22, 62, 16, False),
         '2025 composition, ferric sulfate also decomposed': R_pred(22, 62, 16, True)}
res['ratio'] = {'R_counts': R_counts, 'R_molar': R_mol, 'R_molar_range_x2': [R_mol / 2, R_mol * 2],
                'per_scan_molar': per.tolist(), 'per_scan_alt': alt[clog].tolist(), 'predicted': comps,
                'implied_acid_wt_pct': 100 * 98.08 / (98.08 + 18.015 * (R_mol - 1)),
                'implied_acid_wt_pct_range_x2': [100 * 98.08 / (98.08 + 18.015 * max(R_mol * 2 - 1, 0)), 100 * 98.08 / (98.08 + 18.015 * max(R_mol / 2 - 1, 0))],
                'O2_to_SO2_molar': float(np.median(res['channels']['O2 (31.990)']['clog_counts_per_1000_evolvedSO2']) / 1000 * (5.9 * 0.5) / (2.44 * 0.85))}
print('evolved H2O/SO2 counts %.2f, molar %.2f (x/2 range %.2f to %.2f); per scan %s' % (R_counts, R_mol, R_mol / 2, R_mol * 2, np.round(per, 1)))
print('implied acid wt%% %.0f (range %.0f to %.0f)' % (res['ratio']['implied_acid_wt_pct'], *res['ratio']['implied_acid_wt_pct_range_x2']))
for kk, v in comps.items(): print('  predicted %-70s %.1f' % (kk, v))
json.dump(res, open(out + '/aerosol_pyrolysis.json', 'w'), indent=1, default=float)
