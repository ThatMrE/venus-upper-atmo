"""Refit the 51.3 km scan with an outside-gas term plus a release term.
Outside gas: each channel's 51.3 km expectation is its gas-attributable count in the reference scans
(64.2 to 55.4 km, 70 eV, fitted jointly as Poisson nuisances), scaled by CO2 and a gas-load factor g
(common to the weak channels, lognormal prior sd 0.2; free for the strong channels, which carry real
composition changes). The 34S part of 33.966 follows the S+ channel's own factor.
Release: H2S and/or PH3 parents with NIST 70 eV fragments and isotopes, peak shape from script 04
(R 732, mass-scale offset 195 ppm). Water release is fitted the same way on 18.010 + 18.034.
Hypotheses: none, H2S, PH3, both, and H2S tied to the water release at the ratio seen during the clog.
Usage: python3 -I 12_h2s_release_fit.py gas_samples.csv aerosol_pyrolysis.json outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.stats import chi2
df = pd.read_csv(sys.argv[1]); pyr = json.load(open(sys.argv[2])); out = sys.argv[3]
CH = ['30.973', '31.006', '31.972', '31.990', '32.985', '33.966', '33.992', '34.005', '34.972', '35.005', '35.966', '35.981', '36.966', '37.968']
WEAK = ['30.973', '31.006', '32.985', '33.966', '33.992', '34.005', '35.005']
x = np.array([float(c) for c in CH]); L = '43.991'
bk = df.iloc[0:4][CH + [L, '18.010', '18.034']].mean()
d70 = df[(df.eV == 70) & df[L].notna()]
ref = d70[(d70.alt > 55) & (d70.alt < 65)]; s = d70[d70.alt == 51.3].iloc[0]; nref = len(ref)
kappa = (s[L] - bk[L]) / (ref[L] - bk[L]).sum()
N = ref[CH].sum().to_numpy(); y = s[CH].to_numpy(float); b = bk[CH].to_numpy()
R, EPS = 732.0, 195e-6
def pk(m): fw = m / R; return np.exp(-4 * np.log(2) * ((x - m * (1 + EPS)) / fw) ** 2)
P_, PH, PH2, PH3 = 30.97376, 31.98159, 32.98941, 33.99724
S32, S33, S34 = 31.97207, 32.97146, 33.96787
HS, H2S = 32.97990, 33.98772; H33S, H34S, H2S33, H2S34 = 33.97929, 34.97570, 34.98711, 35.98352
r33, r34 = 0.0079, 0.0447
f33, f32 = 0.4204, 0.4444
h_pat = pk(H2S) + f33 * pk(HS) + f32 * pk(S32) + r34 * (pk(H2S34) + f33 * pk(H34S) + f32 * pk(S34)) + r33 * (pk(H2S33) + f33 * pk(H33S) + f32 * pk(S33))
p_pat = pk(PH3) + 0.3313 * pk(PH2) + 0.1271 * pk(PH) + 0.3213 * pk(P_)
iw = np.array([c in WEAK for c in CH]); istrong = np.where(~iw)[0]
iS = CH.index('31.972'); i66 = CH.index('33.966')
def ll_counts(obs, mu):
    mu = np.maximum(mu, 1e-6); lo = obs < 50
    v = mu[~lo] + (0.03 * mu[~lo]) ** 2
    return np.sum(obs[lo] * np.log(mu[lo]) - mu[lo] - gammaln(obs[lo] + 1)) + np.sum(-0.5 * (obs[~lo] - mu[~lo]) ** 2 / v - 0.5 * np.log(2 * np.pi * v))
def unpack(t):
    tau = np.exp(t[:14]); lg = t[14]; lgs = t[15:15 + len(istrong)]; H, P = t[-2] ** 2, t[-1] ** 2
    return tau, lg, lgs, H, P
def mu51(t):
    tau, lg, lgs, H, P = unpack(t)
    g = np.full(14, np.exp(lg)); g[istrong] = np.exp(lgs)
    out = b + kappa * g * tau
    s34 = r34 * tau[iS]                                   # 34S+ part of 33.966 follows S+
    out[i66] += kappa * s34 * (g[iS] - g[i66])
    return out + H * h_pat + P * p_pat
def negll(t):
    tau, lg, lgs, H, P = unpack(t)
    l = np.sum(N * np.log(nref * b + tau) - (nref * b + tau) - gammaln(N + 1))
    l += ll_counts(y, mu51(t)) - 0.5 * (lg / 0.2) ** 2
    return -l
def fit(H=None, P=None, starts=6):
    best = None; rng = np.random.default_rng(1)
    for k in range(starts):
        t0 = np.concatenate([np.log(np.maximum(N - nref * b, 1) + 0.5), [0.0], np.zeros(len(istrong)), [rng.uniform(0, 5), rng.uniform(0, 3)]])
        free = np.ones(len(t0), bool)
        if H is not None: t0[-2] = np.sqrt(H); free[-2] = False
        if P is not None: t0[-1] = np.sqrt(P); free[-1] = False
        def obj(u):
            t = t0.copy(); t[free] = u; return negll(t)
        r = minimize(obj, t0[free], method='L-BFGS-B', options={'maxiter': 20000, 'maxfun': 200000})
        t = t0.copy(); t[free] = r.x
        if best is None or negll(t) < negll(best): best = t
    return best
res = {'kappa': kappa, 'channels': CH}
fits = {'none': fit(H=0, P=0), 'H2S': fit(P=0), 'PH3': fit(H=0), 'both': fit()}
lnL = {k: -negll(v) for k, v in fits.items()}
print('51.3 km refit with outside gas (reference 64.2 to 55.4 km) plus release terms')
for k, t in fits.items():
    tau, lg, lgs, H, P = unpack(t)
    print('  %-5s lnL %8.2f  (vs none %+6.2f)  g_weak %.2f  H2S %5.1f  PH3 %5.1f' % (k, lnL[k], lnL[k] - lnL['none'], np.exp(lg), H, P))
    res[k] = {'lnL': lnL[k], 'g_weak': float(np.exp(lg)), 'H2S': H, 'PH3': P, 'mu': mu51(t).tolist()}
for a, b0, dof in [('H2S', 'none', 1), ('PH3', 'none', 1), ('both', 'H2S', 1), ('both', 'PH3', 1)]:
    D = 2 * (lnL[a] - lnL[b0]); p = 0.5 * chi2.sf(D, dof) if D > 0 else 0.5   # boundary: half chi-square
    res['test %s vs %s' % (a, b0)] = {'2dlnL': D, 'p': p}; print('  %s vs %s: 2 dlnL %.2f, p %.3g' % (a, b0, D, p))
# profile interval for H2S (PH3 = 0)
grid = np.linspace(0, 60, 61); prof = np.array([-negll(fit(H=h, P=0, starts=2)) for h in grid])
ok = grid[prof >= prof.max() - 0.5]; ok95 = grid[prof >= prof.max() - 1.92]
res['H2S_profile'] = {'grid': grid.tolist(), 'lnL': prof.tolist(), '68': [float(ok.min()), float(ok.max())], '95': [float(ok95.min()), float(ok95.max())]}
print('  H2S parent counts (PH3 = 0): best %.1f, 68%% %g to %g, 95%% %g to %g' % (res['H2S']['H2S'], ok.min(), ok.max(), ok95.min(), ok95.max()))
# PH3 upper limit with H2S free
gridp = np.linspace(0, 40, 41); profp = np.array([-negll(fit(P=p, starts=2)) for p in gridp])
up = gridp[profp >= profp.max() - 1.35].max()
res['PH3_95_upper_with_H2S_free'] = float(up); print('  PH3 parent counts, 95%% upper limit with H2S free: %g' % up)
print('  channel   obs   none   H2S   PH3')
for j, c in enumerate(CH): print('  %-7s %5.0f %6.1f %5.1f %5.1f' % (c, y[j], res['none']['mu'][j], res['H2S']['mu'][j], res['PH3']['mu'][j]))
# ---------- water release at 51.3 km and the clog ratio
W = ['18.010', '18.034']
NW = ref[W].sum().sum(); bw = bk[W].sum(); yw = s[W].sum()
w_out = bw + kappa * (NW - nref * bw); w_rel = yw - w_out; w_sd = np.sqrt(yw + kappa ** 2 * NW + (0.2 * kappa * (NW - nref * bw)) ** 2)
alt = np.array(pyr['scans_alt']); Eh = np.array(pyr['E_h'])
clog = d70[(d70.alt < 46) & (d70.alt > 32)]
g34 = ['33.966', '33.992', '34.005']
m34_clog = (clog[g34].sum(axis=1) - bk[g34].sum()).clip(lower=0).sum()
Eh_clog = Eh[(alt < 46) & (alt > 32)].sum()
rho = m34_clog / Eh_clog                                  # mass-34 group counts per released water count, clog
hpar_per_group = 1 / h_pat[[CH.index(c) for c in g34]].sum()   # H2S parent per mass-34 group count
print('\nwater at 51.3 km (18.010 + 18.034): obs %d, outside gas %.0f, released %.0f +/- %.0f counts' % (yw, w_out, w_rel, w_sd))
print('clog (45.2 to 34.5 km): released mass-34 group %.0f counts per %.0f released water counts = %.2e' % (m34_clog, Eh_clog, rho))
tiedH = rho * max(w_rel, 0) * hpar_per_group
t_tied = fit(H=tiedH, P=0); lt = -negll(t_tied)
print('H2S tied to the water release at the clog ratio: %.2f parent counts; lnL %.2f (vs none %+.2f, vs free H2S %+.2f)' % (tiedH, lt, lt - lnL['none'], lt - lnL['H2S']))
Hbest = res['H2S']['H2S']
ratio51 = Hbest / hpar_per_group / max(w_rel, 1)
print('free H2S fit implies %.2e mass-34 group counts per released water count at 51.3 km, %.0f times the clog ratio' % (ratio51, ratio51 / rho))
# molar H2S/H2O of the release: sensitivities (total ionization x parent fraction), H2O 2.28 x 0.74, H2S 4.5 x 0.53 (approximate)
molar = Hbest / max(w_rel, 1) * (2.28 * 0.74) / (4.5 * 0.53)
print('released H2S/H2O molar ratio at 51.3 km about %.2f (factor-of-two sensitivity uncertainty)' % molar)
res['water'] = {'obs': float(yw), 'outside': float(w_out), 'released': float(w_rel), 'sd': float(w_sd)}
res['clog'] = {'m34_group': float(m34_clog), 'E_h': float(Eh_clog), 'rho': float(rho)}
res['tied'] = {'H2S': float(tiedH), 'lnL': float(lt), 'vs_none': float(lt - lnL['none']), 'vs_free': float(lt - lnL['H2S'])}
res['release_ratio_51_over_clog'] = float(ratio51 / rho); res['molar_H2S_H2O_51'] = float(molar)
json.dump(res, open(out + '/h2s_release_fit.json', 'w'), indent=1, default=float)
