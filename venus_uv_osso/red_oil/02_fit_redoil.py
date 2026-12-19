"""Amendment 3A (organics_lines/PREREGISTRATION.md): red-oil and ageing glucose-product spectra against the
MESSENGER VIRS Venus spectrum, 310 to 690 nm.
1. Layered two-stream model of 13_layered_rt.py (same code, copied), each candidate in haze / upper / lower cloud.
2. Beer-Lambert fit of PC1 (as 05_fit_iron.py): a + b x + c (500/lam)^4 - N sigma, N >= 0.
3. FeCl3 (12.2 M HCl) plus each red-oil shape, layered model, both in the upper cloud.
Usage: python3 -I 02_fit_redoil.py refl.npz results.json results_iron.json redoil_digitized.csv out.json"""
import sys, json, csv
import numpy as np
from scipy.optimize import least_squares, nnls

d = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); I = json.load(open(sys.argv[3])); CSV = sys.argv[4]; OUT = sys.argv[5]
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan))
fit = (wl > 310) & (wl < 690) & np.isfinite(y)
pc1 = np.array(R['pc1_spec'])

# ---------- candidate shapes on the VIRS grid (5 nm Gaussian smoothing, as for the other lab spectra) ----------
cur = {}
for row in csv.DictReader(open(CSV)):
    cur.setdefault(row['curve'], []).append((float(row['wavelength_nm']), float(row['normalized_absorbance'])))
def onto(xs, ys, fw=5.0):
    xs, ys = np.asarray(xs), np.asarray(ys); o = np.argsort(xs); xs, ys = xs[o], ys[o]; s = fw / 2.3548
    return np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s) ** 2)) / np.sum(np.exp(-0.5 * ((xs - w) / s) ** 2))
                     if xs.min() <= w <= xs.max() else 0.0 for w in wl])
NAMES = {'HCHO_120C_60min_85pct': 'red oil: HCHO, 60 min at 120 C, 85% H2SO4',
         'glucose_initial': 'glucose products, initial (pink)', 'glucose_1h': 'glucose products, 1 h at 60 C',
         'glucose_5h': 'glucose products, 5 h at 60 C'}
cand = {NAMES[k]: np.clip(onto(*zip(*v)), 0, None) for k, v in cur.items()}
ref = {'FeCl3, 12.2 M HCl': np.array(I['single']['FeCl3, 12.2 M HCl']['sigma']),
       'Perez-Hoyos 2018 absorber (MESSENGER-derived)': np.array(I['single']['Perez-Hoyos 2018 absorber (MESSENGER-derived)']['sigma'])}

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

# ---------- Beer-Lambert fit on PC1 ----------
x = (wl - 500) / 100.0; ray = (500 / wl) ** 4
def pcfit(s):
    cols = [np.ones_like(wl), x, ray] + ([-norm(s)] if s is not None else [])
    M = np.vstack(cols).T[fit]; nb = 3
    M2 = np.hstack([M[:, :nb], -M[:, :nb], M[:, nb:]]); q, _ = nnls(M2, pc1[fit])
    p = np.concatenate([q[:nb] - q[nb:2 * nb], q[2 * nb:]])
    return float(np.sqrt(np.mean((pc1 - np.vstack(cols).T @ p)[fit] ** 2)))

res = {'range_nm': [310, 690], 'layered': {}, 'pc1': {}, 'two_component': {}}
none = fitlayer([np.full_like(wl, 1e-30)], 'upper')
res['layered']['no absorber'] = {'upper': none}; res['pc1']['no absorber'] = pcfit(None)
for k, s in {**ref, **cand}.items():
    res['layered'][k] = {w: fitlayer([s], w) for w in ('haze', 'upper', 'lower')}
    res['pc1'][k] = pcfit(s)
fe = res['layered']['FeCl3, 12.2 M HCl']['upper']['rms']
for k, s in cand.items():
    res['two_component']['FeCl3 + ' + k] = fitlayer([ref['FeCl3, 12.2 M HCl'], s], 'upper')

def best(k): v = res['layered'][k]; w = min(v, key=lambda w: v[w]['rms']); return w, v[w]['rms']
fe_best = best('FeCl3, 12.2 M HCl')[1]
print(f"fit range 310-690 nm; no absorber rms {none['rms']:.4f}; PC1 no absorber {res['pc1']['no absorber']:.4f}")
print(f"{'candidate':48s} {'haze':>7s} {'upper':>7s} {'lower':>7s}  best   vs FeCl3   verdict    PC1 rms")
verd = {}
for k in list(ref) + list(cand):
    v = res['layered'][k]; w, r = best(k); dlt = r - fe_best
    vd = 'reference' if k == 'FeCl3, 12.2 M HCl' else ('favoured' if dlt < -0.005 else 'disfavoured' if dlt > 0.005 else 'comparable')
    verd[k] = vd
    print(f"{k:48s} {v['haze']['rms']:.4f} {v['upper']['rms']:.4f} {v['lower']['rms']:.4f}  {w:5s}  {dlt:+.4f}   {vd:11s} {res['pc1'][k]:.4f}")
print('two components (upper cloud), FeCl3 alone %.4f:' % fe)
for k, v in res['two_component'].items():
    gain = fe - v['rms']
    v['contributes'] = bool(gain > 0.005 and v['amounts'][1] > 1e-6)
    print(f"  {k:60s} rms {v['rms']:.4f} gain {gain:+.4f} amounts {v['amounts'][0]:.3g} / {v['amounts'][1]:.3g} -> {'contributes' if v['contributes'] else 'no'}")
res['verdict'] = verd; res['fecl3_best_rms'] = fe_best
res['shapes'] = {k: v.tolist() for k, v in {**ref, **cand}.items()}; res['wl'] = wl.tolist()
json.dump(res, open(OUT, 'w'), indent=1)
