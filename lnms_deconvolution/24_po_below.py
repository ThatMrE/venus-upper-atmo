"""Same-scan PO+ test below the clouds at 70 eV (all 70 eV scans from 23.0 km to the surface).
1. Bound: per scan, P+ ~ Poisson(bP + A rP) and 47.000 ~ Poisson(CO2 isotopologues + k A rPO + X), X >= 0 free. Gives the
   largest PO+/P+ (k) the 47.000 counts allow, toy-calibrated, and the scans that set it.
2. Estimate: X replaced by tracer terms (c x CO2 counts, d x tracer counts), k, c, d >= 0, A free per scan (held by the
   P+ counts). Profile likelihood for k, and the test of k = 0, under several tracer choices.
3. Chlorine check: CCl+ (46.9685) sits on PO+ (46.9690) and cannot be told apart by mass. 37Cl gives C37Cl+ (48.9655)
   at 0.32 of C35Cl+, in the 48.974 channel, while phosphorus has no heavy isotope. The 48.974 channel is first cleared of
   33S16O+ and 32S17O+ (from SO+, 47.966).
Needs pplus_energy.json (script 18) in outdir.
Usage: python3 -I 24_po_below.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import chi2, poisson, pearsonr
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17, C13 = 0.002005, 0.000381, 0.01124; S33 = 0.0079
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    if m <= 40: f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
    f = (m - 40) / 96; return (g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm'))) * 1e-6, g('R40') + f * (g('R136') - g('R40'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
ROWS = [i for i in [27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49]
        if all(np.isfinite(df.loc[i, c]) for c in [CO2, '47.000', '48.974', '30.973', '45.995'])]
def a13CO(i): return (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
def bP(i):
    c18 = O18 * max(a13CO(i), 0); n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ox1 = c18 * resp('30.973', 31.00255, i) + n17 * resp('30.973', 30.99838, i); ox2 = c18 * resp('31.006', 31.00255, i) + n17 * resp('31.006', 30.99838, i)
    rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
    return bk['30.973'] + ox1 + rest * resp('30.973', 31.01839, i)
def pred47(i):
    a46 = (df.loc[i, '45.995'] - bk['45.995']) / resp('45.995', 45.99243, i); r47 = (2 * C13 * O18 + 2 * O17 * O18) / (2 * O18 + 2 * C13 * O17)
    return bk['47.000'] + a46 * r47 * resp('47.000', 46.99742, i)
def pred49(i):  # SO+ isotopes in 48.974
    so = (df.loc[i, '47.966'] - bk['47.966']) / resp('47.966', 47.96699, i)
    return bk['48.974'] + so * (S33 * resp('48.974', 48.96638, i) + O17 * resp('48.974', 48.97121, i))
S = [{'i': i, 'alt': df.loc[i, 'alt'], 'nP': df.loc[i, '30.973'], 'bP': bP(i), 'rP': resp('30.973', 30.97376, i), 'n47': df.loc[i, '47.000'], 'b47': pred47(i),
      'rPO': resp('47.000', 46.96885, i), 'E': (df.loc[i, CO2] - bk[CO2]) / 0.0120, 'n49': df.loc[i, '48.974'], 'b49': pred49(i),
      'r37': resp('48.974', 48.96552, i), 'r35': resp('47.000', 46.96885, i)} for i in ROWS]
TR = {'62.994': lambda i: df.loc[i, '62.994'] - bk['62.994'], 'SO+ (47.966)': lambda i: df.loc[i, '47.966'] - bk['47.966'],
      'H2O+ (18.010)': lambda i: df.loc[i, '18.010'] - bk['18.010']}
for s in S:
    for t, f in TR.items(): s[t] = max(f(s['i']), 0)
res = {'rows': ROWS}
print('Below the clouds, 70 eV, %d scans (%.1f to %.1f km)' % (len(S), S[0]['alt'], S[-1]['alt']))
print('  scan   alt   P+  bP   net | 47.000  CO2-pred  excess | 48.974 SO-pred excess')
for s in S: print('  %4d %5.1f %4d %4.1f %5.1f | %5d %7.1f %7.1f | %5d %6.1f %6.1f' % (s['i'], s['alt'], s['nP'], s['bP'], s['nP'] - s['bP'], s['n47'], s['b47'], s['n47'] - s['b47'], s['n49'], s['b49'], s['n49'] - s['b49']))
# ---- 1. bound
def nll0(s, A, k): return -(poisson.logpmf(s['nP'], s['bP'] + A * s['rP']) + poisson.logpmf(s['n47'], max(s['b47'] + k * A * s['rPO'], s['n47'])))
def nll1(s): return -(poisson.logpmf(s['nP'], max(s['bP'], s['nP'])) + poisson.logpmf(s['n47'], max(s['b47'], s['n47'])))
def fitA(s, k): r = minimize_scalar(lambda lA: nll0(s, np.exp(lA), k), bounds=(-12, 9), method='bounded'); return r.fun, np.exp(r.x)
def q(sc, k): return 2 * max(sum(fitA(s, k)[0] - nll1(s) for s in sc), 0)
rng = np.random.default_rng(3)
def toys(sc, k, q0, n=500):
    A = [fitA(s, k)[1] for s in sc]; c = 0
    for _ in range(n):
        sim = [{**s, 'nP': rng.poisson(s['bP'] + a * s['rP']), 'n47': rng.poisson(s['b47'] + k * a * s['rPO'] + max(s['n47'] - s['b47'] - k * a * s['rPO'], 0))} for s, a in zip(S, A)]
        c += q(sim, k) >= q0
    return (c + 1) / (n + 1)
print('\n1. Bound with anything else at 47 allowed (X >= 0 per scan)')
res['bound'] = {}
for k in [4, 6, 8, 10, 12, 14, 16, 20]:
    qq = q(S, k); pa = chi2.sf(qq, 1) / 2 if qq > 0 else 0.5; pt = toys(S, k, qq) if qq > 2 else None
    worst = sorted(S, key=lambda s: -(fitA(s, k)[0] - nll1(s)))[:3]
    res['bound'][k] = {'p_asym': pa, 'p_toys': pt, 'limiting_scans_km': [float(w['alt']) for w in worst]}
    print('  PO+/P+ %4.1f: p %.2g%s; scans that limit it: %s km' % (k, pa, (' (toys %.2g)' % pt) if pt else '', ', '.join('%.1f' % w['alt'] for w in worst)))
# ---- 2. estimate with tracer models
def fit_model(tr, kfix=None):
    n = len(S)
    def unpack(u):
        k = np.exp(u[0]) if kfix is None else kfix; c = np.exp(u[1]); d = [np.exp(x) for x in u[2:2 + len(tr)]]; A = np.exp(u[2 + len(tr):]); return k, c, d, A
    def nll(u):
        k, c, d, A = unpack(u); L = 0
        for s, a in zip(S, A):
            mu47 = s['b47'] + k * a * s['rPO'] + c * s['E'] * 1e-6 + sum(dj * s[t] for dj, t in zip(d, tr))
            L -= poisson.logpmf(s['nP'], s['bP'] + a * s['rP']) + poisson.logpmf(s['n47'], mu47)
        return L
    best = None
    for k0 in ([np.log(5), np.log(0.5)] if kfix is None else [0]):
        u0 = np.r_[k0, np.log(50), [np.log(0.05)] * len(tr), [np.log(max(s['nP'] - s['bP'], 1) / s['rP']) for s in S]]
        r = minimize(nll, u0, method='L-BFGS-B', bounds=[(-12, 6)] * len(u0))
        if best is None or r.fun < best.fun: best = r
    return best.fun, unpack(best.x)
print('\n2. Estimate of PO+/P+ with the rest of 47.000 following tracers (all coefficients >= 0)')
res['estimate'] = {}
for tr in [[], ['62.994'], ['SO+ (47.966)'], ['H2O+ (18.010)'], ['62.994', 'SO+ (47.966)']]:
    L, (k, c, d, A) = fit_model(tr); L0, _ = fit_model(tr, kfix=1e-9)
    D0 = 2 * max(L0 - L, 0); grid = [0.5, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]
    prof = [fit_model(tr, kfix=g)[0] - L for g in grid]; ok = [g for g, pv in zip(grid, prof) if 2 * pv <= 3.84]
    name = 'CO2' + ''.join(' + ' + t for t in tr)
    res['estimate'][name] = {'k': k, 'c_per_million_CO2': c, 'd': d, '2dlnL_vs_k0': D0, 'p_k0': chi2.sf(D0, 1) / 2, 'k95': [min(ok), max(ok)] if ok else None, 'profile': dict(zip(grid, prof))}
    print('  rest = %-32s PO+/P+ %.1f (95%% about %s); k = 0 disfavoured by 2dlnL %.1f (p %.2g)' % (name, k, ('%g to %g' % (min(ok), max(ok))) if ok else 'outside grid', D0, chi2.sf(D0, 1) / 2))
# ---- 3. chlorine
print('\n3. Chlorine check: if the 47.000 excess were CCl+, 48.974 would gain 0.32 x as much (C37Cl+)')
ex47 = np.array([s['n47'] - s['b47'] for s in S]); ex49 = np.array([s['n49'] - s['b49'] for s in S])
r35 = np.array([s['r35'] for s in S]); r37 = np.array([s['r37'] for s in S])
predCl = 0.3196 * ex47 / r35 * r37
n49 = np.array([s['n49'] for s in S]); b49 = np.array([s['b49'] for s in S])
f_hat = max(ex49.sum() / predCl.sum(), 0)
fg = np.linspace(0, 1.5, 301); ll = [poisson.logpmf(n49, b49 + f * predCl).sum() for f in fg]; ll = np.array(ll) - max(ll)
f95 = fg[2 * ll >= -3.84]
print('  48.974 excess %.0f counts over SO+ isotopes; all-CCl+ would add %.0f. Fraction of the 47.000 excess that can be CCl+: best %.2f, 95%% %.2f to %.2f'
      % (ex49.sum(), predCl.sum(), fg[np.argmax(ll)], f95.min(), f95.max()))
print('  correlation of 48.974 excess with 47.000 excess %.2f' % pearsonr(ex47, ex49)[0])
res['chlorine'] = {'ex49': ex49.sum(), 'pred_all_CCl': predCl.sum(), 'f_best': float(fg[np.argmax(ll)]), 'f95': [float(f95.min()), float(f95.max())]}
json.dump(res, open(out + '/po_below.json', 'w'), indent=1, default=float)
