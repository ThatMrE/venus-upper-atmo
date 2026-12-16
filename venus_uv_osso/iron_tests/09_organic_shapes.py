"""Amendment 10B part 1: generic organic (brown-carbon-like) absorption shapes against MESSENGER, 310 to 690 nm.
Power law lambda^-AAE (AAE 1 to 12) and exponential exp(-S (lambda - 365)) (S 0.005 to 0.05 per nm).
Layered model copied unchanged from iron_sulfate/01_fit_jiang.py. Rule of 3A/4B.
Usage: python3 -I 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json"""
import sys, json
import numpy as np
from scipy.optimize import least_squares
d = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); I = json.load(open(sys.argv[3]))
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan))
fit = (wl > 310) & (wl < 690) & np.isfinite(y)
# ---------- layered model (copied from 13_layered_rt.py) ----------
def layer(tau, w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; tau = tau * (1 - w * f); w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    k = 2 * np.sqrt((1 - w) * (1 - w * g)); rinf = (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
    e = np.exp(-k * tau); Rl = rinf * (1 - e * e) / (1 - rinf ** 2 * e * e); Tl = (1 - rinf ** 2) * e / (1 - rinf ** 2 * e * e)
    return Rl, Tl
def semi(w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    return (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
def add(R1, T1, R2): return R1 + T1 * T1 * R2 / (1 - R1 * R2)
def model(lc, th, le, ta, a, where):
    c, eps = np.exp(lc), np.exp(le)
    tR = 0.015 * (365 / wl) ** 4
    def lay(ts, g, absorb): tt = ts + (ta if absorb else 0); return layer(tt, ts / tt, g)
    Rb = semi(1 - eps - (ta / 10.0 if where == 'lower' else 0), 0.75)
    R3, T3 = lay(10.0, 0.75, where == 'upper'); Rt = add(R3, T3, Rb)
    th = max(th, 1e-6); R2, T2 = lay(th, 0.7, where == 'haze'); Rt = add(R2, T2, Rt)
    R1, T1 = layer(tR, np.ones_like(wl), 0.0); Rt = add(R1, T1, Rt)
    return np.log(c * Rt) + a * (wl - 500) / 100
def norm(s): s = np.clip(np.nan_to_num(s), 0, None); return s / max(s[fit].max(), 1e-30)
def fitlayer(shapes, where):
    S = [norm(s) for s in shapes]; n = len(S); best = None
    for l0 in (-6, -3, -1, 0.5):
        for th in (0.05, 0.5):
            p0 = [0.0, th, np.log(1e-3)] + [l0] * n + [0.0]
            lo = [-5, 0, np.log(1e-7)] + [-15] * n + [-2]; hi = [5, 2, np.log(0.2)] + [6] * n + [2]
            f = lambda p: (model(p[0], p[1], p[2], sum(np.exp(p[3 + i]) * S[i] for i in range(n)), p[-1], where) - y)[fit]
            r = least_squares(f, p0, bounds=(lo, hi))
            if best is None or r.cost < best.cost: best = r
    return dict(rms=float(np.sqrt(np.mean(best.fun ** 2))), amounts=[float(np.exp(v)) for v in best.x[3:3 + n]],
                tau_haze=float(best.x[1]), eps=float(np.exp(best.x[2])))

FE = 'FeCl3, 12.2 M HCl'; fe = np.array(I['single'][FE]['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def bestfit(shapes): v = {w: fitlayer(shapes, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w]
_, feb = bestfit([fe]); fes = fitlayer([fe, so2], 'upper')
vd = lambda x: 'favoured' if x < -0.005 else 'disfavoured' if x > 0.005 else 'comparable'
res = {'power': {}, 'exp': {}}
for A in np.arange(1, 12.01, 0.5):
    s = (wl / 365.0) ** (-A); w, b = bestfit([s]); res['power'][float(A)] = dict(layer=w, rms=b['rms'])
for S in np.arange(0.005, 0.0501, 0.0025):
    s = np.exp(-S * (wl - 365.0)); w, b = bestfit([s]); res['exp'][float(S)] = dict(layer=w, rms=b['rms'])
out = dict(fecl3=feb['rms'], fecl3_so2=fes['rms'])
for fam, k in (('power', 'AAE'), ('exp', 'S')):
    kb = min(res[fam], key=lambda q: res[fam][q]['rms']); b = res[fam][kb]
    s = (wl / 365.0) ** (-kb) if fam == 'power' else np.exp(-kb * (wl - 365.0))
    s2 = fitlayer([s, so2], 'upper')['rms']
    out[fam] = dict(best=kb, layer=b['layer'], rms=b['rms'], verdict=vd(b['rms'] - feb['rms']), rms_so2=s2,
                    verdict_so2=vd(s2 - fes['rms']), grid=res[fam])
    print('%-6s best %s=%.4g layer %s rms %.4f (%+.4f %s); +SO2 %.4f (%+.4f %s)' % (fam, k, kb, b['layer'], b['rms'],
          b['rms'] - feb['rms'], out[fam]['verdict'], s2, s2 - fes['rms'], out[fam]['verdict_so2']))
print('FeCl3 %.4f, FeCl3+SO2 %.4f' % (feb['rms'], fes['rms']))
json.dump(out, open(sys.argv[5], 'w'), indent=1)
