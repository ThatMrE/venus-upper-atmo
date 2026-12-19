"""POST HOC variant of 13 (11A): fit range 276 to 690 nm so the data set the SO2 amount. Otherwise identical. Original:
Amendment 11A (pre-registered, commit b417c37): Akatsuki 283/365 contrast slope predicted by each absorber model.
Model code executed from 09_organic_shapes.py. For each model: fit MESSENGER (310 to 690 nm), then scale the absorber
amounts by 1.1 and 0.9 (SO2 fixed) and take dlnIF(276 to 290 nm) / dlnIF(358 to 372 nm), mean of the two signs.
Observed: orthogonal contrast slopes of UVI pairs with r >= 0.6.
Usage: python3 -I 13_akatsuki_discriminator.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt uvi_pairs.json out.json"""
import sys, json
import numpy as np
from scipy.optimize import least_squares
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
sys.argv = [sys.argv[0]] + sys.argv[2:]
g = {"__name__": "m09", "sys": sys}; exec(src, g); g["fit"] = (g["wl"] > 276) & (g["wl"] < 690) & np.isfinite(g["y"])
wl, model, norm, fit, y = g['wl'], g['model'], g['norm'], g['fit'], g['y']
fe = np.array(g['I']['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
G = lambda c, f: np.exp(-0.5 * ((wl - c) / (f / 2.3548)) ** 2)
def fitfull(shapes, nabs):
    """same parameterisation as 09 fitlayer; returns best params and layer. The first nabs shapes are 'absorber'."""
    S = [norm(s) for s in shapes]; n = len(S); best = None
    for where in ('haze', 'upper', 'lower'):
        for l0 in (-6, -3, -1, 0.5):
            for th in (0.05, 0.5):
                p0 = [0.0, th, np.log(1e-3)] + [l0] * n + [0.0]
                lo = [-5, 0, np.log(1e-7)] + [-15] * n + [-2]; hi = [5, 2, np.log(0.2)] + [6] * n + [2]
                f = lambda p: (model(p[0], p[1], p[2], sum(np.exp(p[3 + i]) * S[i] for i in range(n)), p[-1], where) - y)[fit]
                r = least_squares(f, p0, bounds=(lo, hi))
                if best is None or r.cost < best[0].cost: best = (r, where)
    r, where = best; p = r.x
    def lnIF(scale):
        ta = sum(np.exp(p[3 + i]) * S[i] * (scale if i < nabs else 1.0) for i in range(n))
        return model(p[0], p[1], p[2], ta, p[-1], where)
    b283, b365 = (wl >= 276) & (wl <= 290), (wl >= 358) & (wl <= 372)
    sl = []
    for s in (1.1, 0.9):
        d = lnIF(s) - lnIF(1.0); sl.append(d[b283].mean() / d[b365].mean())
    return dict(layer=where, rms=float(np.sqrt(np.mean(r.fun ** 2))), slope=float(np.mean(sl)), slopes=[float(v) for v in sl],
                dlnIF365_per10pct=float((lnIF(1.1) - lnIF(1.0))[b365].mean()))
models = {'(1) FeCl3': ([fe], 1), '(2) FeCl3 + SO2': ([fe, so2], 1),
          '(3) enal ladder + SO2': ([G(300, 45), G(372, 60), G(455, 70), so2], 3),
          '(4) single 372/60 + SO2': ([G(372, 60), so2], 1),
          '(5) FeCl3 + 300/45 + 455/70 + SO2': ([fe, G(300, 45), G(455, 70), so2], 3)}
P = json.load(open(sys.argv[5])); obs = np.array([p['contrast_slope_283_per_365'] for p in P if p['contrast_r'] >= 0.6])
p16, med, p84 = np.percentile(obs, [16, 50, 84])
out = dict(observed=dict(n=int(obs.size), slopes=obs.tolist(), p16=p16, median=med, p84=p84), models={})
print('observed n %d: p16 %.2f median %.2f p84 %.2f' % (obs.size, p16, med, p84))
for k, (sh, na) in models.items():
    r = fitfull(sh, na); s = r['slope']
    r['verdict'] = 'disfavoured' if s > p84 else 'consistent' if s >= p16 else 'needs SO2 co-variation'
    out['models'][k] = r
    print('%-36s layer %-5s rms %.4f  slope %.2f (+10%% %.2f, -10%% %.2f)  %s' % (k, r['layer'], r['rms'], s, r['slopes'][0], r['slopes'][1], r['verdict']))
fe_out = all(out['models'][k]['verdict'] == 'disfavoured' for k in ('(1) FeCl3', '(2) FeCl3 + SO2', '(5) FeCl3 + 300/45 + 455/70 + SO2'))
out['fecl3_ruled_out'] = fe_out; print('FeCl3 ruled out by 11A:', fe_out)
json.dump(out, open(sys.argv[6], 'w'), indent=1)
