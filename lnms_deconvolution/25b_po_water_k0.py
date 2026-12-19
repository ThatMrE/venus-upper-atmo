"""Toy calibration of the k = 0 test (is a P+-shaped PO+ term needed in 47.000?) for script 25's water-tracer models, below the clouds.
Usage: python3 -I 25b_po_water_k0.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py 25_po_water.py"""
import sys, json
src = open(sys.argv[5]).read().split('res = {}')[0]
argv5 = sys.argv[5]; sys.argv = sys.argv[:5]; g = {'__name__': 'x'}
exec(src.replace("sys.argv = sys.argv[:4]", "sys.argv = sys.argv[:5]"), g)
np, fit, S = g['np'], g['fit'], g['REGS']['below clouds']
rng = np.random.default_rng(11); res = {}
for tr in [['H2O'], ['H2O', '62.994'], ['H2O', 'SO+']]:
    Lf, pf = fit(S, tr); L0, p0 = fit(S, tr, kfix=1e-9); q0 = 2 * max(L0 - Lf, 0); c = 0; n = 300; qs = []
    for _ in range(n):
        nP = [rng.poisson(s['bP'] + a * s['rP']) for s, a in zip(S, p0['A'])]
        n47 = [rng.poisson(s['b47'] + p0['c'] * s['E'] * 1e-6 + sum(p0['d'][t] * s[t] for t in tr)) for s in S]
        a, pa = fit(S, tr, sim=(nP, n47)); b, _ = fit(S, tr, kfix=1e-9, sim=(nP, n47)); q = 2 * max(b - a, 0); qs.append(q); c += q >= q0
    p = (c + 1) / (n + 1); name = 'CO2 + ' + ' + '.join(tr)
    res[name] = {'k_hat': pf['k'], 'q0': q0, 'p_toys': p, 'q_toys_95': float(np.percentile(qs, 95))}
    print('rest = %-22s best PO+/P+ %.2f; k = 0 costs 2dlnL %.1f; toys p %.3f (95%% of toys below %.1f)' % (name, pf['k'], q0, p, np.percentile(qs, 95)), flush=True)
json.dump(res, open(sys.argv[3] + '/po_water_k0.json', 'w'), indent=1, default=float)
