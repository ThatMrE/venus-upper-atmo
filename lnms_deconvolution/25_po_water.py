"""Same-scan PO+ test with water as the tracer for the rest of the 47.000 channel.
Model per scan: P+ ~ Poisson(bP + A rP); 47.000 ~ Poisson(CO2 isotopologues + k A rPO + c x CO2 + d x H2O+ [+ other tracers]),
all coefficients >= 0, A free per scan. Profile likelihood for k (PO+/P+), upper limits calibrated with toy experiments,
and the fit quality of each tracer choice (47.000 deviance against a perfect fit). Below the clouds: the 20 scans at 70 eV
from 23.0 km to the surface (script 24). In the clouds: the four 70 eV scans, 59.9 to 51.3 km.
Water is not a source of mass 47: it stands in for whatever the heated inlet releases along with it.
Reuses the scan set-up of 24_po_below.py (given as the fourth argument).
Usage: python3 -I 25_po_water.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py"""
import sys, json
src = open(sys.argv[4]).read().split('rng = np.random.default_rng(3)')[0].replace("print('Below", "_ = ('Below").replace("print('  scan", "_ = ('  scan").replace("for s in S: print(", "for s in S: _ = (")
sys.argv = sys.argv[:4]; g = {}; exec(src, g)
from scipy.special import gammaln; g['gammaln'] = gammaln
np, poisson, chi2, minimize = g['np'], g['poisson'], g['chi2'], g['minimize']
df, bk, resp, bP, pred47 = g['df'], g['bk'], g['resp'], g['bP'], g['pred47']; CO2 = '44.991'
def scan(i):
    s = {'i': i, 'alt': df.loc[i, 'alt'], 'nP': df.loc[i, '30.973'], 'bP': bP(i), 'rP': resp('30.973', 30.97376, i), 'n47': df.loc[i, '47.000'],
         'b47': pred47(i), 'rPO': resp('47.000', 46.96885, i), 'E': (df.loc[i, CO2] - bk[CO2]) / 0.0120}
    for t, ch in [('H2O', '18.010'), ('62.994', '62.994'), ('SO+', '47.966')]: s[t] = max(df.loc[i, ch] - bk[ch], 0)
    return s
REGS = {'below clouds': [scan(i) for i in g['ROWS']], 'in cloud': [scan(i) for i in [7, 8, 10, 13]]}
def arrays(S, tr):
    sc = {t: max(np.mean([s[t] for s in S]), 1e-9) for t in tr}
    a = {k: np.array([s[k] for s in S], float) for k in ['nP', 'bP', 'rP', 'n47', 'b47', 'rPO', 'E']}
    a['E'] = a['E'] * 1e-6; a['T'] = np.array([[s[t] / sc[t] for t in tr] for s in S], float).reshape(len(S), len(tr)); a['sc'] = sc
    return a
def fit(S, tr, kfix=None, sim=None):
    a = arrays(S, tr); nP = a['nP'] if sim is None else np.asarray(sim[0], float); n47 = a['n47'] if sim is None else np.asarray(sim[1], float)
    nt = len(tr); N = len(S); free_k = kfix is None
    def unpack(u):
        o = 0
        if free_k: k = np.exp(u[0]); o = 1
        else: k = kfix
        c = np.exp(u[o]); d = np.exp(u[o + 1:o + 1 + nt]); A = np.exp(u[o + 1 + nt:]); return k, c, d, A
    def f(u):
        k, c, d, A = unpack(u)
        muP = a['bP'] + A * a['rP']; mu = a['b47'] + k * A * a['rPO'] + c * a['E'] + a['T'] @ d
        L = np.sum(muP - nP * np.log(muP)) + np.sum(mu - n47 * np.log(mu))
        gP = 1 - nP / muP; g4 = 1 - n47 / mu; grad = []
        if free_k: grad.append(np.sum(g4 * A * a['rPO']) * k)
        grad.append(np.sum(g4 * a['E']) * c); grad += list((g4 @ a['T']) * d); grad += list((gP * a['rP'] + g4 * k * a['rPO']) * A)
        return L, np.array(grad)
    best = None
    A0 = np.log(np.maximum(nP - a['bP'], 1) / a['rP'])
    for k0 in ([np.log(3), np.log(0.05)] if free_k else [None]):
        for c0 in [np.log(1), np.log(30)]:
            u0 = np.r_[([k0] if free_k else []), c0, [np.log(10)] * nt, A0]
            r = minimize(f, u0, jac=True, method='L-BFGS-B', bounds=[(-20, 10)] * len(u0))
            if best is None or r.fun < best.fun: best = r
    k, c, d, A = unpack(best.x)
    const = np.sum(g['gammaln'](nP + 1)) + np.sum(g['gammaln'](n47 + 1))
    return best.fun + const, {'k': k, 'c': c, 'd': {t: dj / a['sc'][t] for t, dj in zip(tr, d)}, 'A': A}
def deviance47(S, tr, par):
    sc = {t: max(np.mean([s[t] for s in S]), 1e-9) for t in tr}; D = 0
    for s, a in zip(S, par['A']):
        mu = s['b47'] + par['k'] * a * s['rPO'] + par['c'] * s['E'] * 1e-6 + sum(par['d'][t] * s[t] for t in tr)
        n = s['n47']; D += 2 * (n * np.log(n / mu) - (n - mu)) if n > 0 else 2 * mu
    return D
rng = np.random.default_rng(7)
def toy_p(S, tr, k, q0, Lfree_fn, n=200):
    L0, par = fit(S, tr, kfix=k); sc = {t: max(np.mean([s[t] for s in S]), 1e-9) for t in tr}; c = 0
    for _ in range(n):
        nP = [rng.poisson(s['bP'] + a * s['rP']) for s, a in zip(S, par['A'])]
        n47 = [rng.poisson(s['b47'] + k * a * s['rPO'] + par['c'] * s['E'] * 1e-6 + sum(par['d'][t] * s[t] for t in tr)) for s, a in zip(S, par['A'])]
        Lk, _ = fit(S, tr, kfix=k, sim=(nP, n47)); Lf, pf = fit(S, tr, sim=(nP, n47))
        qq = 2 * max(Lk - Lf, 0) if pf['k'] < k else 0
        c += qq >= q0
    return (c + 1) / (n + 1)
res = {}
GRID = [0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12]
for reg, S in REGS.items():
    print('\n%s (%d scans at 70 eV)' % (reg, len(S)))
    for tr in [['H2O'], ['H2O', '62.994'], ['H2O', 'SO+'], [], ['62.994'], ['SO+']]:
        name = 'CO2' + ''.join(' + ' + t for t in tr)
        L, par = fit(S, tr); D = deviance47(S, tr, par)
        prof = {k: 2 * max(fit(S, tr, kfix=max(k, 1e-9))[0] - L, 0) for k in GRID}
        k95 = max([k for k in GRID if prof[k] <= 2.71] + [0])
        res['%s | %s' % (reg, name)] = {'k_hat': par['k'], 'dev47': D, 'ndf': len(S) - 1 - len(tr), 'profile': prof, 'k95_asym': k95}
        print('  rest = %-20s best PO+/P+ %5.2f; 47.000 deviance %6.1f for %d scans; one-sided 95%% upper (asymptotic) %s; k = 0 costs 2dlnL %.1f'
              % (name, par['k'], D, len(S), k95, prof[0]))
        if tr and tr[0] == 'H2O':
            pts = {}
            for k in [x for x in GRID if x > par['k'] and prof[x] > 1.0][:4]:
                pts[k] = toy_p(S, tr, k, prof[k], None); print('      toys: PO+/P+ %.2f, 2dlnL %.1f, p %.3f' % (k, prof[k], pts[k]))
            res['%s | %s' % (reg, name)]['toys'] = pts
json.dump(res, open(sys.argv[3] + '/po_water.json', 'w'), indent=1, default=float)
