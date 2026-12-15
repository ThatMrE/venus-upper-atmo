"""Fit P+ jointly with mass 34 using this instrument's own fragment ratios.
Part 1: the LNMS's own 70 eV fragment/parent ratios for gases it measured in bulk (H2O, SO2, CO2) and for the
        hydrogen sulfide released during the clog, as peak amplitudes (channel response from the per-scan
        calibration fits), compared with NIST. A mass-discrimination law (inst/NIST = (m_frag/m_parent)^-p)
        plus a per-molecule scatter is fitted and used to predict the instrument's phosphine pattern.
Part 2: in-cloud pooled test. Can phosphine with the instrument's ratios supply the P+ excess, given the
        mass-34 parent counts?
Part 3: the 51.3 km refit of script 12, with instrument patterns for H2S and PH3 (central and PH3-favourable).
Part 4: low electron energy. The instrument's own fragment/parent ratios at 30 and 22 eV against 70 eV, and the
        P+ counts at 22 eV (52.7 km) against the most a phosphine fragment could give there.
Usage: python3 -I 17_instrument_fragments.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.stats import chi2, poisson, gamma
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
rng = np.random.default_rng(17)
bk = df.iloc[0:4].mean(numeric_only=True)
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    if m < 40: f = (m - 15) / 25; e = g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm')); R = g('R15') + f * (g('R40') - g('R15'))
    else: f = (m - 40) / 96; e = g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm')); R = g('R40') + f * (g('R136') - g('R40'))
    return e * 1e-6, R
def resp(ch, m, e, R): return np.exp(-4 * np.log(2) * ((ch - m * (1 + e)) / (m / R)) ** 2)
def amp(i, ch, m, de=0.0):
    e, R = eps_R(i, m); return resp(float(ch), m, e + de, R)
res = {}
# ---------------- Part 1
NIST = {'OH+/H2O+': 0.212, 'SO+/SO2+': 4934 / 9999, 'S+/SO2+': 1041 / 9999, 'O+/CO2+': 0.096, 'HS+/H2S+': 4204 / 9999}
PAIRS = {  # name: (frag channel, frag mass, parent channel, parent mass, scan selection)
    'OH+/H2O+': ('17.002', 17.00274, '18.010', 18.01056, 'clog'),
    'SO+/SO2+': ('47.966', 47.96699, '63.962', 63.96192, 'clog'),
    'S+/SO2+':  ('31.972', 31.97207, '63.962', 63.96192, 'clog'),
    'O+/CO2+':  ('15.995', 15.99491, '43.991', 43.98983, 'gas'),
}
sel = {'clog': (df.eV == 70) & (df.alt < 43) & (df.alt > 32),
       'gas': (df.eV == 70) & (((df.alt > 55) & (df.alt < 63)) | ((df.alt < 26) & (df.alt > 12)))}
print('Part 1: the instrument\'s own 70 eV fragment/parent ratios (peak amplitudes), against NIST')
pts = []
for name, (cf, mf, cp, mp, s) in PAIRS.items():
    idx = df.index[sel[s] & df[cf].notna() & df[cp].notna()]
    rs = []
    for i in idx:
        a_f = (df.loc[i, cf] - bk[cf]) / amp(i, cf, mf); a_p = (df.loc[i, cp] - bk[cp]) / amp(i, cp, mp); rs.append(a_f / a_p)
    rs = np.array(rs); r = np.median(rs); sd = rs.std(ddof=1) / np.sqrt(len(rs))
    pts.append((name, mf / mp, r / NIST[name], max(sd / r, 0.03)))
    res.setdefault('part1', {})[name] = {'scans': df.loc[idx, 'alt'].tolist(), 'ratios': rs.tolist(), 'median': r, 'NIST': NIST[name], 'inst_over_NIST': r / NIST[name]}
    print('  %-9s %d scans: %.3f (scan scatter %.3f)  NIST %.3f  instrument/NIST %.2f' % (name, len(idx), r, rs.std(ddof=1), NIST[name], r / NIST[name]))
# CO2+ suppression check: 13CO2+ (+ 12C17O16O+) over CO2+, expected 0.0120
idx = df.index[sel['gas'] & df['44.991'].notna()]
c13 = np.array([((df.loc[i, '44.991'] - bk['44.991']) / amp(i, '44.991', 44.9932)) / ((df.loc[i, '43.991'] - bk['43.991']) / amp(i, '43.991', 43.98983)) for i in idx])
supp = np.median(c13) / 0.0120
r_o13 = res['part1']['O+/CO2+']['median'] / supp
print('  13CO2+/CO2+ %.4f against 0.0120 expected: CO2+ reads %.2f x low or 13CO2+ high. O+ over 13CO2+-scaled parent: %.3f (instrument/NIST %.2f)' % (np.median(c13), supp, r_o13, r_o13 / 0.096))
res['CO2_check'] = {'c13_over_c12': np.median(c13).item(), 'factor': supp, 'O_over_CO2_corrected': r_o13}
pts = [p if p[0] != 'O+/CO2+' else (p[0], p[1], r_o13 / 0.096, 0.15) for p in pts]
# H2S from the clog release: pooled amplitudes. 32.985 = HS+ + 33S+; 33.966/33.992 = H2S+ + 34S+ (S+ from 31.972)
idx = df.index[(df.eV == 70) & (df.alt < 46) & (df.alt > 32)]
def h2s_counts(f33, H, i):
    S = (df.loc[i, '31.972'] - bk['31.972']) / amp(i, '31.972', 31.97207)
    return {c: H * (amp(i, c, 33.98772) + f33 * amp(i, c, 32.97990)) + S * (0.0079 * amp(i, c, 32.97146) + 0.0447 * amp(i, c, 33.96787)) + bk[c]
            for c in ['32.985', '33.966', '33.992']}
def nll_h(t):
    f33 = np.exp(t[0]); l = 0
    for k, i in enumerate(idx):
        mu = h2s_counts(f33, np.exp(t[1 + k]), i)
        for c, m in mu.items(): o = df.loc[i, c]; l += o * np.log(m) - m - gammaln(o + 1)
    return -l
best = minimize(nll_h, np.concatenate([[np.log(0.42)], np.zeros(len(idx))]), method='Nelder-Mead', options={'maxiter': 40000, 'maxfev': 40000, 'xatol': 1e-4, 'fatol': 1e-4})
grid = np.linspace(0.05, 2.0, 79); prof = []
for f in grid:
    r = minimize(lambda u: nll_h(np.concatenate([[np.log(f)], u])), best.x[1:], method='Nelder-Mead', options={'maxiter': 20000, 'xatol': 1e-4, 'fatol': 1e-4}); prof.append(-r.fun)
prof = np.array(prof); ok = grid[prof >= prof.max() - 0.5]; f33b = grid[prof.argmax()]
print('  HS+/H2S+ from the clog release: %.2f (68%% %.2f to %.2f), NIST 0.42' % (f33b, ok.min(), ok.max()))
res['part1']['HS+/H2S+'] = {'best': f33b, '68': [ok.min(), ok.max()], 'H2S_parent_counts': np.exp(best.x[1:]).tolist()}
lo, hi = np.log(ok.min() / 0.4204), np.log(ok.max() / 0.4204)
pts.append(('HS+/H2S+', 32.98 / 33.99, f33b / 0.4204, max((hi - lo) / 2, 0.05)))
# mass-discrimination law with per-molecule scatter, fitted by maximum likelihood
lx = np.log([p[1] for p in pts]); ly = np.log([p[2] for p in pts]); se = np.array([p[3] for p in pts])
def nll_law(t):
    p, a, ls = t; v = se ** 2 + np.exp(ls) ** 2; return 0.5 * np.sum((ly - a + p * lx) ** 2 / v + np.log(v))
law = minimize(nll_law, [0.5, 0.0, np.log(0.1)], method='Nelder-Mead').x
p_, a_, sc = law[0], law[1], np.exp(law[2])
# parameter uncertainty by a simple Laplace approximation on (p, a)
from scipy.optimize import approx_fprime
H = np.zeros((2, 2)); h = 1e-4
for j in range(2):
    for k in range(2):
        def f(x): t = law.copy(); t[:2] = x; return nll_law(t)
        e1 = np.eye(2)[j] * h; e2 = np.eye(2)[k] * h; x0 = law[:2]
        H[j, k] = (f(x0 + e1 + e2) - f(x0 + e1 - e2) - f(x0 - e1 + e2) + f(x0 - e1 - e2)) / (4 * h * h)
cov = np.linalg.inv(H)
print('  law: instrument/NIST = %.2f x (m_frag/m_parent)^-%.2f, molecule scatter %.0f%% (p sd %.2f)' % (np.exp(a_), p_, 100 * sc, np.sqrt(cov[0, 0])))
for nm, mr, y, s in pts: print('     %-9s mass ratio %.3f  instrument/NIST %.2f  law %.2f' % (nm, mr, y, np.exp(a_ - p_ * np.log(mr))))
res['law'] = {'p': p_, 'a': a_, 'scatter': sc, 'cov': cov.tolist(), 'points': [list(x) for x in pts]}
# instrument phosphine and H2S patterns, by Monte Carlo
PH3_N = {'P+': (30.97376, 0.3213), 'PH+': (31.98159, 0.1271), 'PH2+': (32.98941, 0.3313)}
draws = {}
for k, (m, r0) in PH3_N.items():
    pa = rng.multivariate_normal([p_, a_], cov, 20000)
    lf = pa[:, 1] - pa[:, 0] * np.log(m / 33.99724) + rng.normal(0, sc, 20000)
    draws[k] = r0 * np.exp(lf)
for k in draws: print('  instrument phosphine %-5s / PH3+: %.3f (90%% %.3f to %.3f), NIST %.3f' % (k, np.median(draws[k]), *np.percentile(draws[k], [5, 95]), PH3_N[k][1]))
res['PH3_instrument'] = {k: {'median': np.median(v), '5': np.percentile(v, 5), '95': np.percentile(v, 95), 'NIST': PH3_N[k][1]} for k, v in draws.items()}
# ---------------- Part 2: in-cloud pooled P+ against mass 34
po = json.load(open(out + '/pplus_overlap.json'))['model_free']
cl = df[(df.eV == 70) & df['43.991'].notna() & (df.alt >= 51) & (df.alt < 63)]
c1 = cl['30.973'].sum() - len(cl) * bk['30.973']; c2 = cl['31.006'].sum() - len(cl) * bk['31.006']
q = po['tail_ratio_max']; tail = q * c2
i0 = cl.index[-1]; rP = amp(i0, '30.973', 30.97376); sh34 = amp(i0, '33.992', 33.99724) + amp(i0, '34.005', 33.99724)
n34 = cl['33.992'].sum() + cl['34.005'].sum() - len(cl) * (bk['33.992'] + bk['34.005'])
M = gamma.rvs(n34 + 1, size=20000, random_state=rng) / sh34          # mass-34 parent, all given to phosphine
r = rng.choice(draws['P+'], 20000)
pv = np.mean(poisson.sf(c1 - 1, tail + rP * r * M))
need = (c1 - tail) / rP / (n34 / sh34)
print('\nPart 2: in cloud, 30.973 = %.0f counts, neighbour tail at most %.1f; mass-34 parent %.1f if all phosphine' % (c1, tail, n34 / sh34))
print('  P+/PH3+ needed %.2f; instrument phosphine gives %.2f (90%% %.2f to %.2f). Chance phosphine alone supplies the P+ counts: %.3f' % (
    need, np.median(draws['P+']), *np.percentile(draws['P+'], [5, 95]), pv))
res['part2'] = {'c1': c1, 'tail_max': tail, 'parent34': n34 / sh34, 'needed': need, 'p_PH3_alone': pv, 'P_inst_95': np.percentile(draws['P+'], 95)}
# ---------------- Part 3: 51.3 km refit with instrument patterns (script 12 model)
CH = ['30.973', '31.006', '31.972', '31.990', '32.985', '33.966', '33.992', '34.005', '34.972', '35.005', '35.966', '35.981', '36.966', '37.968']
WEAK = ['30.973', '31.006', '32.985', '33.966', '33.992', '34.005', '35.005']
x = np.array([float(c) for c in CH]); L = '43.991'
bkc = df.iloc[0:4][CH + [L]].mean(); d70 = df[(df.eV == 70) & df[L].notna()]
ref = d70[(d70.alt > 55) & (d70.alt < 65)]; s = d70[d70.alt == 51.3].iloc[0]; nref = len(ref)
kappa = (s[L] - bkc[L]) / (ref[L] - bkc[L]).sum()
N = ref[CH].sum().to_numpy(); y = s[CH].to_numpy(float); b = bkc[CH].to_numpy()
R0, EPS = 732.0, 195e-6
def pk(m): return np.exp(-4 * np.log(2) * ((x - m * (1 + EPS)) / (m / R0)) ** 2)
S32, S33, S34 = 31.97207, 32.97146, 33.96787; HS, H2S = 32.97990, 33.98772
H33S, H34S, H2S33, H2S34 = 33.97929, 34.97570, 34.98711, 35.98352; r33, r34 = 0.0079, 0.0447
def h_pattern(f33, f32): return pk(H2S) + f33 * pk(HS) + f32 * pk(S32) + r34 * (pk(H2S34) + f33 * pk(H34S) + f32 * pk(S34)) + r33 * (pk(H2S33) + f33 * pk(H33S) + f32 * pk(S33))
def p_pattern(fP, fPH, fPH2): return pk(33.99724) + fPH2 * pk(32.98941) + fPH * pk(31.98159) + fP * pk(30.97376)
iw = np.array([c in WEAK for c in CH]); istrong = np.where(~iw)[0]; iS = CH.index('31.972'); i66 = CH.index('33.966')
def ll_counts(obs, mu):
    mu = np.maximum(mu, 1e-6); lo = obs < 50; v = mu[~lo] + (0.03 * mu[~lo]) ** 2
    return np.sum(obs[lo] * np.log(mu[lo]) - mu[lo] - gammaln(obs[lo] + 1)) + np.sum(-0.5 * (obs[~lo] - mu[~lo]) ** 2 / v - 0.5 * np.log(2 * np.pi * v))
def model(hp, pp):
    def mu51(t):
        tau = np.exp(t[:14]); g = np.full(14, np.exp(t[14])); g[istrong] = np.exp(t[15:15 + len(istrong)])
        o = b + kappa * g * tau; o[i66] += kappa * r34 * tau[iS] * (g[iS] - g[i66]); return o + t[-2] ** 2 * hp + t[-1] ** 2 * pp
    def negll(t):
        tau = np.exp(t[:14]); l = np.sum(N * np.log(nref * b + tau) - (nref * b + tau) - gammaln(N + 1))
        return -(l + ll_counts(y, mu51(t)) - 0.5 * (t[14] / 0.2) ** 2)
    def fit(H=None, P=None, starts=4):
        best = None; rr = np.random.default_rng(1)
        for k in range(starts):
            t0 = np.concatenate([np.log(np.maximum(N - nref * b, 1) + 0.5), [0.0], np.zeros(len(istrong)), [rr.uniform(0, 5), rr.uniform(0, 3)]])
            free = np.ones(len(t0), bool)
            if H is not None: t0[-2] = np.sqrt(H); free[-2] = False
            if P is not None: t0[-1] = np.sqrt(P); free[-1] = False
            def obj(u): t = t0.copy(); t[free] = u; return negll(t)
            r_ = minimize(obj, t0[free], method='L-BFGS-B', options={'maxiter': 20000, 'maxfun': 200000}); t = t0.copy(); t[free] = r_.x
            if best is None or negll(t) < negll(best): best = t
        return best, -negll(best)
    return fit
f33i = res['part1']['HS+/H2S+']['best']
f32i = 0.4444 * np.exp(a_ - p_ * np.log(31.972 / 33.988))
cases = {'NIST (script 12)': (0.4204, 0.4444, 0.3213, 0.1271, 0.3313),
         'instrument, central': (f33i, f32i, np.median(draws['P+']), np.median(draws['PH+']), np.median(draws['PH2+'])),
         'instrument, phosphine-favourable': (f33i, f32i, np.percentile(draws['P+'], 5), np.percentile(draws['PH+'], 95), np.percentile(draws['PH2+'], 95))}
print('\nPart 3: 51.3 km refit (outside gas + release), H2S and PH3 patterns from NIST or from the instrument')
res['part3'] = {}
for nm, (f33, f32, fP, fPH, fPH2) in cases.items():
    fit = model(h_pattern(f33, f32), p_pattern(fP, fPH, fPH2))
    (tn, ln), (th, lh), (tp, lp), (tb, lb) = fit(0, 0), fit(P=0), fit(H=0), fit()
    gp = np.linspace(0, 40, 21); prof = np.array([fit(P=v, starts=2)[1] for v in gp])
    # finer interpolation of the 95% one-sided upper limit (delta lnL 1.35)
    fine = np.linspace(0, 40, 401); pf = np.interp(fine, gp, prof); up = fine[pf >= pf.max() - 1.35].max()
    d = {'f33': f33, 'f32': f32, 'fP': fP, 'fPH': fPH, 'fPH2': fPH2, 'lnL_none': ln, 'dlnL_H2S': lh - ln, 'dlnL_PH3': lp - ln, 'dlnL_both': lb - ln,
         'H2S': th[-2] ** 2, 'PH3_alone': tp[-1] ** 2, 'both_H2S': tb[-2] ** 2, 'both_PH3': tb[-1] ** 2, 'PH3_95_upper_H2S_free': up,
         'H2S_over_PH3_2dlnL': 2 * (lh - lp)}
    res['part3'][nm] = d
    print('  %-34s P+/PH3+ %.3f  dlnL vs none: H2S %+.2f, PH3 %+.2f, both %+.2f; H2S preferred by 2dlnL %.2f; PH3 95%% upper (H2S free) %.1f parent counts' % (
        nm, fP, lh - ln, lp - ln, lb - ln, 2 * (lh - lp), up))
# ---------------- Part 4: low electron energy
print('\nPart 4: the instrument\'s fragment/parent ratios at 30 and 22 eV, relative to 70 eV')
LOW = {'OH+/H2O+': ('17.002', '18.010', [(55.4, 54.0, 52.7)]), 'O+/CO2+': ('15.995', '44.991', [(55.4, 54.0, 52.7), (25.9, 30.1, 28.1)]),
       'SO+/SO2+': ('47.966', '63.962', [(32.3, 30.1, 28.1)]), 'S+/SO2+': ('31.972', '63.962', [(32.3, 30.1, 28.1)])}
res['part4'] = {}
for nm, (cf, cp, trip) in LOW.items():
    for a70, a30, a22 in trip:
        rr = [((df.loc[df.alt == a, cf].iloc[0] - bk[cf]) / (df.loc[df.alt == a, cp].iloc[0] - bk[cp])) for a in (a70, a30, a22)]
        res['part4']['%s %s' % (nm, a70)] = {'70': rr[0], '30': rr[1], '22': rr[2], '30/70': rr[1] / rr[0], '22/70': rr[2] / rr[0]}
        print('  %-9s (%.1f/%.1f/%.1f km): 30 eV %.2f x, 22 eV %.2f x the 70 eV ratio' % (nm, a70, a30, a22, rr[1] / rr[0], rr[2] / rr[0]))
s22 = df[df.alt == 52.7].iloc[0]; i22 = s22.name
nP = s22['30.973'] - bk['30.973']; t22 = q * (s22['31.006'] - bk['31.006'])
g34 = ['33.966', '33.992', '34.005']; n34g = sum(s22[c] - bk[c] for c in g34)
sh = sum(amp(i22, c, 33.99724) for c in g34)
Mup = gamma.ppf(0.95, n34g + 1) / sh; rP22 = amp(i22, '30.973', 30.97376)
r95 = np.percentile(draws['P+'], 95)
expP = t22 + rP22 * r95 * Mup
p22 = poisson.sf(nP - 1, expP)
# full marginal: parent ~ Gamma, ratio <= its 70 eV draw (no fall at 22 eV, the most generous case)
Md = gamma.rvs(n34g + 1, size=20000, random_state=rng) / sh; p22m = np.mean(poisson.sf(nP - 1, t22 + rP22 * rng.choice(draws['P+'], 20000) * Md))
print('  52.7 km (22 eV): P+ %d counts; mass-34 group %d counts -> phosphine parent at most %.1f (95%%). Even keeping the 70 eV P+ ratio (95th percentile %.2f), '
      'phosphine plus neighbour tail gives at most %.1f P+ counts: chance of %d or more %.3f (marginal over parent and ratio %.4f)' % (nP, n34g, Mup, r95, expP, nP, p22, p22m))
print('  P+ per million CO2+ counts: 22 eV %.1f, in-cloud 70 eV %.1f' % (1e6 * nP / s22['43.991'], 1e6 * c1 / (cl['43.991'].sum())))
res['part4']['scan_22eV'] = {'P_counts': nP, 'tail': t22, 'mass34_group': n34g, 'parent_95': Mup, 'P_expected_max': expP, 'p': p22, 'p_marginal': p22m,
                             'P_per_CO2_22eV': nP / s22['43.991'], 'P_per_CO2_70eV_cloud': c1 / cl['43.991'].sum()}
json.dump(res, open(out + '/instrument_fragments.json', 'w'), indent=1, default=float)
