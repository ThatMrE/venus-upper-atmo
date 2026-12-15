"""Checks for 06: (1) leave the 51.3 km scan out and predict it from the outside-gas ratio of the
other in-cloud scans; (2) same ratio below the clouds after the inlet reopened; (3) water to SO2
ratio if SO2 release continued through the reduced-energy scans at 30.1 and 28.1 km.
Usage: python3 -I 07_pyrolysis_checks.py gas_samples.csv aerosol_pyrolysis.json"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson
df = pd.read_csv(sys.argv[1]); r = json.load(open(sys.argv[2]))
bk = df.iloc[0:4]
cl = df[(df.eV == 70) & (df.alt > 51.5) & (df.alt < 65) & df['43.991'].notna()]
k51 = df[(df.alt == 51.3)].iloc[0]
sub = df[(df.eV == 70) & (df.alt < 26.5) & (df.alt > 19)]
out = {}
for name, cs in {'P+ 30.973': ['30.973'], '33.992': ['33.992'], 'mass-34 group': ['33.966', '33.992', '34.005'],
                 'O2 31.990': ['31.990'], 'S+ 31.972': ['31.972'], '31.006': ['31.006']}.items():
    b0 = bk[cs].sum(axis=1).mean()
    y = cl[cs].sum(axis=1).to_numpy(); c = cl['43.991'].to_numpy()
    ratio = max(y.sum() - b0 * len(y), 0) / c.sum()
    pred = b0 + ratio * k51['43.991']; obs = k51[cs].sum()
    p = poisson.sf(obs - 1, pred)
    ys = sub[cs].sum(axis=1).to_numpy(); cs_ = sub['43.991'].to_numpy()
    out[name] = {'ratio_ppm_cloud_excl51': ratio * 1e6, 'pred_51': pred, 'obs_51': float(obs), 'p_ge_obs': p,
                 'ratio_ppm_subcloud_25_20km': ((ys - b0) / cs_ * 1e6).round(1).tolist()}
    print('%-14s cloud ratio %6.2f ppm of CO2 counts; 51.3 km predicted %6.1f observed %4.0f (P >= obs %.3g); below clouds 25.9 to 20.3 km: %s' % (
        name, ratio * 1e6, pred, obs, p, out[name]['ratio_ppm_subcloud_25_20km']))
E_h = np.array(r['E_h']); E_s = np.array(r['E_s']); alt = np.array(r['scans_alt']); m = alt < 51
k = (5.9 * 0.5) / (2.28 * 0.74)
base = E_h[m].sum() / E_s[m].sum() * k
low = df[df.alt.isin([30.1, 28.1])]
extra_s = low['63.962'].sum(); extra_h = low['18.010'].sum()
for f in [1, 2, 4]:
    R = (E_h[m].sum() + f * extra_h) / (E_s[m].sum() + f * extra_s) * k
    print('extra SO2 from reduced-energy scans x%d: molar H2O/SO2 %.1f' % (f, R))
    out['R_with_low_energy_x%d' % f] = R
o2 = r['channels']['O2 (31.990)']['clog_counts_per_1000_evolvedSO2'] / 1000 * (5.9 * 0.5) / (2.44 * 0.85)
print('evolved O2/SO2 molar %.2f (H2SO4 -> H2O + SO2 + 1/2 O2 predicts 0.5)' % o2); out['O2_SO2_molar'] = o2
json.dump(out, open(sys.argv[2].replace('.json', '_checks.json'), 'w'), indent=1, default=float)
# (4) is the mass-34 gas released during the clog phosphine or hydrogen sulfide?
# Phosphine gives P+ at about 0.32 of its parent (NIST 70 eV); hydrogen sulfide gives none.
from scipy.stats import poisson as _p
c = df[(df.eV == 70) & (df.alt < 46) & (df.alt > 32)]
m34 = c['33.992'].sum() - bk['33.992'].mean() * len(c); pplus = c['30.973'].sum()
for frac in [0.32, 0.24, 0.16]:
    exp = frac * m34; print('clog 45.2 to 32.3 km: mass 33.992 sum %.0f, P+ sum %.0f; if all phosphine with P+/parent %.2f expect %.1f, P(<= observed) %.2g' % (
        m34, pplus, frac, exp, _p.cdf(pplus, exp)))
    out['clog_P_test_%.2f' % frac] = {'m34': m34, 'Pplus': pplus, 'expected': exp, 'p': _p.cdf(pplus, exp)}
json.dump(out, open(sys.argv[2].replace('.json', '_checks.json'), 'w'), indent=1, default=float)
