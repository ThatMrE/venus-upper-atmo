"""POST HOC check of 13_akatsuki_discriminator.py: absolute I/F(276 to 290)/I/F(358 to 372) of each fitted model,
against the Akatsuki equatorial ratio 0.47 to 0.66 (akatsuki_uvi/NOTES.md). A model whose 283 nm I/F is near zero has
283 nm contrast pinned at zero by saturated SO2, which makes its 11A slope meaningless.
Usage: same arguments as 13_akatsuki_discriminator.py"""
import sys, runpy, json
import numpy as np
a = list(sys.argv); src = open(a[1]).read(); src = src[:src.index("FE = 'FeCl3")]
sys.argv = [a[0]] + a[2:]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
t = open(a[0].replace('14_posthoc_283_ratio.py', '13_akatsuki_discriminator.py')).read()
t = t[t.index('wl, model, norm'):t.index('P = json.load')]
g['g'] = g; exec(t, g)
wl, model, norm, fit, y = g['wl'], g['model'], g['norm'], g['fit'], g['y']
from scipy.optimize import least_squares
b283, b365 = (wl >= 276) & (wl <= 290), (wl >= 358) & (wl <= 372)
obs = np.exp(y); print('MESSENGER data ratio 283/365: %.3f' % (np.nanmean(obs[b283]) / np.nanmean(obs[b365])))
out = {}
for k, (sh, na) in g['models'].items():
    S = [norm(s) for s in sh]; n = len(S); best = None
    for where in ('haze', 'upper', 'lower'):
        for l0 in (-6, -3, -1, 0.5):
            for th in (0.05, 0.5):
                p0 = [0.0, th, np.log(1e-3)] + [l0] * n + [0.0]
                lo = [-5, 0, np.log(1e-7)] + [-15] * n + [-2]; hi = [5, 2, np.log(0.2)] + [6] * n + [2]
                f = lambda p: (model(p[0], p[1], p[2], sum(np.exp(p[3 + i]) * S[i] for i in range(n)), p[-1], where) - y)[fit]
                r = least_squares(f, p0, bounds=(lo, hi))
                if best is None or r.cost < best[0].cost: best = (r, where)
    r, where = best; p = r.x; IF = np.exp(model(p[0], p[1], p[2], sum(np.exp(p[3 + i]) * S[i] for i in range(n)), p[-1], where))
    ratio = float(IF[b283].mean() / IF[b365].mean()); out[k] = ratio
    print('%-36s model I/F ratio 283/365 = %.3g' % (k, ratio))
json.dump(out, open(a[-1], 'w'), indent=1)
