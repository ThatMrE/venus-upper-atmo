"""Amendment 4B (organics_lines/PREREGISTRATION.md): Jiang et al. 2024 iron sulfate spectra (rhomboclase, AFS,
dissolved Fe(III) in 74 and 84 wt% H2SO4) against the MESSENGER VIRS Venus spectrum, 310 to 690 nm.
Layered and PC1 fits copied from red_oil/02_fit_redoil.py, unchanged.
Usage: python3 -I 01_fit_jiang.py refl.npz results.json results_iron.json jiang_dir so2.txt out.json"""
import sys, json, glob
import numpy as np
from scipy.optimize import least_squares, nnls

d = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); I = json.load(open(sys.argv[3])); JD = sys.argv[4]
SO2 = sys.argv[5]; OUT = sys.argv[6]
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan))
fit = (wl > 310) & (wl < 690) & np.isfinite(y)
pc1 = np.array(R['pc1_spec'])

def rd(pat):
    p = glob.glob(f'{JD}/{pat}_Absorbance_*.dat')[0]
    L = open(p).read().split('>>>>>Begin Spectral Data<<<<<')[1].split('\n')
    a = np.array([[float(x) for x in l.split()] for l in L if l.strip()])
    return a[:, 0], np.convolve(a[:, 1], np.ones(9) / 9, 'same')
def onto(xs, ys, fw=5.0):
    s = fw / 2.3548
    return np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s) ** 2)) / np.sum(np.exp(-0.5 * ((xs - w) / s) ** 2))
                     if xs.min() + 5 <= w <= xs.max() - 5 else 0.0 for w in wl])
def prep(xs, ys):
    ys = ys - np.mean(ys[(xs >= 750) & (xs <= 850)])
    return np.clip(onto(xs, ys), 0, None)
w1, c2l = rd('C2-1'); _, c2s = rd('C2-2'); _, c4l = rd('C4-1'); _, c4s = rd('C4-2')
cand = {'rhomboclase solid (74 wt%, C2-2 minus C2-1)': prep(w1, c2s - c2l),
        'AFS solid (84 wt%, C4-2 minus C4-1)': prep(w1, c4s - c4l),
        'dissolved Fe(III), 74 wt% H2SO4 (C2-1)': prep(w1, c2l),
        'dissolved Fe(III), 84 wt% H2SO4 (C4-1)': prep(w1, c4l)}
FE = 'FeCl3, 12.2 M HCl'
ref = {FE: np.array(I['single'][FE]['sigma'])}
a = np.loadtxt(SO2); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)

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

res = {'range_nm': [310, 690], 'layered': {}, 'pc1': {}, 'combo': {}}
none = fitlayer([np.full_like(wl, 1e-30)], 'upper')
res['layered']['no absorber'] = {'upper': none}; res['pc1']['no absorber'] = pcfit(None)
for k, s in {**ref, **cand}.items():
    res['layered'][k] = {w: fitlayer([s], w) for w in ('haze', 'upper', 'lower')}
    res['pc1'][k] = pcfit(s)
def best(k): v = res['layered'][k]; w = min(v, key=lambda w: v[w]['rms']); return w, v[w]['rms']
fe_best = best(FE)[1]
fe_so2 = fitlayer([ref[FE], so2], 'upper'); res['combo']['FeCl3 + SO2'] = fe_so2
R_, A_ = list(cand)[0], list(cand)[1]
res['combo']['rhomboclase + AFS'] = fitlayer([cand[R_], cand[A_]], 'upper')
for k, s in cand.items():
    res['combo'][k + ' + SO2'] = fitlayer([s, so2], 'upper')
res['combo']['rhomboclase + AFS + SO2'] = fitlayer([cand[R_], cand[A_], so2], 'upper')

def vd(dlt): return 'favoured' if dlt < -0.005 else 'disfavoured' if dlt > 0.005 else 'comparable'
print(f"fit range 310-690 nm; no absorber rms {none['rms']:.4f}; FeCl3 best {fe_best:.4f}; FeCl3+SO2 {fe_so2['rms']:.4f}")
print(f"{'candidate':48s} {'haze':>7s} {'upper':>7s} {'lower':>7s}  best   vs FeCl3  verdict      +SO2   vs FeCl3+SO2 verdict  PC1")
verd = {}
for k in cand:
    v = res['layered'][k]; w, r = best(k); dlt = r - fe_best
    r2 = res['combo'][k + ' + SO2']['rms']; d2 = r2 - fe_so2['rms']
    replaces = vd(dlt) != 'disfavoured' and vd(d2) != 'disfavoured'
    verd[k] = dict(alone=vd(dlt), with_so2=vd(d2), replaces_fecl3=replaces, best_layer=w, rms=r, rms_so2=r2)
    print(f"{k:48s} {v['haze']['rms']:.4f} {v['upper']['rms']:.4f} {v['lower']['rms']:.4f}  {w:5s}  {dlt:+.4f}  {vd(dlt):11s}  {r2:.4f}  {d2:+.4f}     {vd(d2):11s} {res['pc1'][k]:.4f}")
for k in ('rhomboclase + AFS', 'rhomboclase + AFS + SO2'):
    print(f"  {k:30s} rms {res['combo'][k]['rms']:.4f} amounts {res['combo'][k]['amounts']}")
res['verdict'] = verd; res['fecl3_best_rms'] = fe_best; res['fecl3_so2_rms'] = fe_so2['rms']
res['shapes'] = {k: v.tolist() for k, v in {**ref, **cand}.items()}; res['so2'] = so2.tolist(); res['wl'] = wl.tolist()
json.dump(res, open(OUT, 'w'), indent=1)
