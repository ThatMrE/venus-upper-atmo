"""Amendment 5, step 2: FeCl4- two-band ratio test. Lab FeCl3 (12.2 M HCl) spectrum split into Gaussians in
wavenumber (~240, 315, 362 nm); Venus MESSENGER fit (layered model, upper cloud, 300 to 690 nm) with the 315 and 362
bands free plus SO2, then with the lab ratio forced.
Usage: python3 -I 02_band_ratio.py refl.npz results.json results_iron.json so2.txt out.json"""
import sys, json
import numpy as np
from scipy.optimize import least_squares, curve_fit
d = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); I = json.load(open(sys.argv[3])); SO2 = sys.argv[4]; OUT = sys.argv[5]
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan))
fit = (wl > 300) & (wl < 690) & np.isfinite(y)
sig = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(SO2); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
nu = 1e7 / wl
def g(nu, c, w): return np.exp(-0.5 * ((nu - c) / w) ** 2)
def three(nu, a1, c1, w1, a2, c2, w2, a3, c3, w3): return a1 * g(nu, c1, w1) + a2 * g(nu, c2, w2) + a3 * g(nu, c3, w3)
m = (wl > 232) & (wl < 600) & np.isfinite(sig)
s0 = sig / sig[m].max()
p0 = [1.0, 1e7 / 240, 2500, 0.8, 1e7 / 315, 1800, 0.8, 1e7 / 362, 1800]
P, _ = curve_fit(three, nu[m], s0[m], p0=p0, maxfev=40000)
order = np.argsort([P[1], P[4], P[7]])[::-1]   # descending wavenumber: 240, 315, 362
bands = [(P[3 * i], P[3 * i + 1], abs(P[3 * i + 2])) for i in order]
G240, G315, G362 = [b[0] * g(nu, b[1], b[2]) for b in bands]
labfit_rms = float(np.sqrt(np.mean((three(nu[m], *P) - s0[m]) ** 2)))
lab_ratio = bands[1][0] / bands[2][0]
print('lab bands (nm, rel amp):', [(round(1e7 / b[1], 1), round(b[0], 3)) for b in bands], 'lab fit rms %.4f' % labfit_rms)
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

B315 = G315 + G240            # 315 band carries the 240 band at its lab ratio
U315, U362 = B315 / bands[1][0], G362 / bands[2][0]   # unit-amplitude bands: amplitudes are directly comparable
def fit_bands(free=True):
    best = None
    S = [U315, U362, so2 / so2[fit].max()]
    for l0 in (-6, -3, -1, 0.5):
        for th in (0.05, 0.5):
            if free:
                p0 = [0.0, th, np.log(1e-3), l0, l0, l0, 0.0]; lo = [-5, 0, np.log(1e-7), -15, -15, -15, -2]; hi = [5, 2, np.log(0.2), 6, 6, 6, 2]
                f = lambda p: (model(p[0], p[1], p[2], np.exp(p[3]) * S[0] + np.exp(p[4]) * S[1] + np.exp(p[5]) * S[2], p[-1], 'upper') - y)[fit]
            else:
                p0 = [0.0, th, np.log(1e-3), l0, l0, 0.0]; lo = [-5, 0, np.log(1e-7), -15, -15, -2]; hi = [5, 2, np.log(0.2), 6, 6, 2]
                f = lambda p: (model(p[0], p[1], p[2], np.exp(p[3]) * (lab_ratio * S[0] + S[1]) + np.exp(p[4]) * S[2], p[-1], 'upper') - y)[fit]
            r = least_squares(f, p0, bounds=(lo, hi))
            if best is None or r.cost < best.cost: best = r
    rms = float(np.sqrt(np.mean(best.fun ** 2)))
    return rms, best.x
rf, xf = fit_bands(True); rx, xx = fit_bands(False)
A315, A362 = np.exp(xf[3]), np.exp(xf[4]); rho = (A315 / A362) / lab_ratio
cost = rx - rf
present = (0.5 <= rho <= 2) and cost <= 0.005
print('free fit rms %.4f: A315 %.3g A362 %.3g SO2 %.3g -> fitted ratio %.3f, lab ratio %.3f, rho %.3f' % (rf, A315, A362, np.exp(xf[5]), A315 / A362, lab_ratio, rho))
print('lab ratio forced: rms %.4f (cost %+.4f)' % (rx, cost))
print('FeCl4- fingerprint', 'PRESENT' if present else 'ABSENT')
json.dump(dict(lab_bands_nm=[1e7 / b[1] for b in bands], lab_amps=[b[0] for b in bands], lab_ratio=lab_ratio, lab_fit_rms=labfit_rms,
               free_rms=rf, A315=A315, A362=A362, rho=rho, forced_rms=rx, cost=cost, fingerprint_present=bool(present),
               wl=wl.tolist(), U315=U315.tolist(), U362=U362.tolist()), open(OUT, 'w'), indent=1)
