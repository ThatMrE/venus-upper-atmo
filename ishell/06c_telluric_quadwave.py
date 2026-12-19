"""Amendment 17/17A, step 6c (diagnosis-driven fix of 06b, no Venus data used).
Diagnosis (out/tell_shiftmap_before.txt): after 06b, local NCC shifts of the star against the telluric model
in 140 px windows show the same bowl in every order: about +0.15 cm-1 at the order ends and -0.09 cm-1 at the
centre. The linear per-order correction cannot remove it, and the fit compensated with FWHM 0.29 cm-1.
Fix: wavelength correction = per-order c0 + c1*x + global c2*x^2 + c3*x^3 (x = pix - 1024), plus per-order
c2 deviations when an order has >= 7 good windows. Iterate with the 06b telluric parameter fit.
Usage: python3 -I 06c_telluric_quadwave.py <tau cache.npz> <star.npz> <wavegrid.npz> <airmass> <out prefix> [n_iter=4]"""
import sys, numpy as np
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
tf, sf, wf, am, pre = sys.argv[1:6]; am = float(am); NIT = int(sys.argv[6]) if len(sys.argv) > 6 else 4
TAU = dict(np.load(tf)); grid = np.arange(3960, 4460, 0.005)[:len(TAU['H2O'])]
star = np.load(sf)['spec']; nu = np.load(wf)['nu'].copy(); K = list(range(4, 27)); PX = slice(150, 1890)
def conv(T, fw):
    s = fw / 2.355 / 0.005; x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); g = np.exp(-0.5 * (x / s) ** 2); return fftconvolve(T, g / g.sum(), 'same')
def trans(p): return np.exp(-(p[0] * TAU['H2O'] + p[1] * TAU['CH4'] + p[2] * TAU['CO2'] + TAU['N2O']) * am)
def resid(p):
    Tc = conv(trans(p), p[3]); R = []
    for k in K:
        x = nu[k, PX]; t = np.interp(x, grid, Tc); y = star[k, PX]; xx = (x - x.mean()) / 10
        A = np.vstack([t, t * xx]).T; c, *_ = np.linalg.lstsq(A, y, rcond=None); R.append((y - A @ c) / np.median(y))
    return np.concatenate(R)
def fit(p):
    r = least_squares(resid, p, bounds=([0.05, 0.3, 0.3, 0.05], [10, 3, 3, 0.4]), x_scale=[0.3, 0.1, 0.1, 0.02])
    res = r.fun; cov = np.linalg.inv(r.jac.T @ r.jac) * (res ** 2).sum() / (len(res) - 4); return r.x, np.sqrt(np.diag(cov)), res
sh = np.arange(-0.25, 0.2501, 0.002)
def shiftmap(p):
    Tc = conv(trans(p), p[3]); out = {}
    for k in range(nu.shape[0]):
        pts = []
        for s0 in range(150, 1800, 70):
            xs = np.arange(s0, min(s0 + 140, 1890)); tt = np.interp(nu[k, xs], grid, Tc)
            if 1 - tt.min() < 0.1 or nu[k, xs].min() < grid[0] + 1 or nu[k, xs].max() > grid[-1] - 1: continue
            y = star[k, xs]; y = y / np.polyval(np.polyfit(xs, y / np.maximum(tt, .05), 1), xs)
            cc = np.array([np.corrcoef(y, np.interp(nu[k, xs] + d, grid, Tc))[0, 1] for d in sh]); j = int(np.argmax(cc))
            if cc[j] > 0.8 and 0 < j < len(sh) - 1:
                a, b, c = cc[j - 1], cc[j], cc[j + 1]; pts.append((xs.mean() - 1024, sh[j] + 0.5 * (a - c) / (a - 2 * b + c) * 0.002, cc[j]))
        out[k] = np.array(pts)
    return out
p = np.array([0.7, 0.9, 0.5, 0.16]); log = []
for it in range(NIT):
    p, err, res = fit(p)
    print('iter %d: PWV %.3f+/-%.3f  CH4x %.3f  CO2x %.3f  FWHM %.4f  rms %.4f' % (it, p[0], err[0], p[1], p[2], p[3], res.std()), flush=True)
    M = shiftmap(p); ks = [k for k in M if len(M[k]) >= 4]
    # joint fit: per-order c0,c1 + global c2,c3 (x in units of 1000 px)
    rows, rhs, wts = [], [], []; n = len(ks)
    for i, k in enumerate(ks):
        for x, d, c in M[k]:
            r = np.zeros(2 * n + 2); u = x / 1000; r[2 * i] = 1; r[2 * i + 1] = u; r[-2] = u ** 2; r[-1] = u ** 3
            rows.append(r); rhs.append(d); wts.append(c)
    A = np.array(rows) * np.array(wts)[:, None]; sol, *_ = np.linalg.lstsq(A, np.array(rhs) * np.array(wts), rcond=None)
    c2, c3 = sol[-2], sol[-1]; u = (np.arange(2048) - 1024) / 1000; sc = []
    for i, k in enumerate(ks):
        P = M[k]; corr = sol[2 * i] + sol[2 * i + 1] * u + c2 * u ** 2 + c3 * u ** 3
        if len(P) >= 7:   # per-order quadratic deviation on top of the global shape
            uu = P[:, 0] / 1000; rr = P[:, 1] - (sol[2 * i] + sol[2 * i + 1] * uu + c2 * uu ** 2 + c3 * uu ** 3)
            dq = np.polyfit(uu, rr, 2, w=P[:, 2]); corr = corr + np.polyval(dq, u)
            sc.append((rr - np.polyval(dq, uu)).std())
        nu[k] += corr
    for k in range(nu.shape[0]):   # orders without enough windows get the global shape about their own centre
        if k not in ks: nu[k] += c2 * u ** 2 + c3 * u ** 3 - c2 * np.mean(u[150:1890] ** 2)
    log.append(dict(it=it, c2=c2, c3=c3, scatter=float(np.median(sc)) if sc else None))
    print('   wave update: global c2 %+.4f c3 %+.4f cm-1 per (1000 px)^n; median residual scatter %.4f cm-1 (%d orders)' % (c2, c3, log[-1]['scatter'] or -1, len(sc)), flush=True)
p, err, res = fit(p)
print('final: PWV %.3f+/-%.3f mm  CH4x %.3f+/-%.3f  CO2x %.3f+/-%.3f  FWHM %.4f+/-%.4f  rms %.4f' % (p[0], err[0], p[1], err[1], p[2], err[2], p[3], err[3], res.std()))
M = shiftmap(p); allsh = np.concatenate([M[k][:, 1] for k in M if len(M[k])])
print('post-fix residual shifts: median %+.4f, robust sd %.4f cm-1, n=%d' % (np.median(allsh), 1.4826 * np.median(np.abs(allsh - np.median(allsh))), len(allsh)))
np.savez(pre + '.npz', grid=grid, params=p, err=err, airmass=am, rms=res.std(), names=['pwv_mm', 'ch4x', 'co2x', 'fwhm_star'], **{'tau_' + k: v for k, v in TAU.items()})
np.savez(pre + '_wavegrid.npz', nu=nu)
