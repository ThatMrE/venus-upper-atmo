"""Amendment 17/17A, step 6b: layered telluric model for Mauna Kea (4.2 km) replacing the one-slab model of 06.
Atmosphere: 8 layers 4.2 to 40 km, US-standard temperature, hydrostatic pressure (1013.25 hPa at 0 km).
H2O: exponential with 2.0 km scale height (scaled to PWV); CH4 1.85 ppm, CO2 410 ppm, N2O 0.33 ppm uniform
(each with a free scale). Voigt profiles (Faddeeva function), cut 5 cm-1, HITRAN 2020 lines.
Step A (cache): unit optical depths per gas on a 0.005 cm-1 grid, 3960 to 4460 cm-1.
Step B: iterate (i) fit PWV, CH4x, CO2x, FWHM and a linear continuum per order to the star on the current grid,
(ii) re-derive the per-order wavelength correction (05j method) against this model at the fitted resolution.
Usage: python3 -I 06b_telluric_layers.py <hitran dir> <star.npz> <wavegrid.npz> <star airmass> <out prefix> [n_iter=3]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, strength
from scipy.special import wofz
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
hd, sf, wf, am, pre = sys.argv[1:6]; am = float(am); NIT = int(sys.argv[6]) if len(sys.argv) > 6 else 3
grid = np.arange(3960, 4460, 0.005)
zb = np.array([4.2, 5, 6, 8, 10, 13, 17, 25, 40]); zm = 0.5 * (zb[1:] + zb[:-1])
def Tz(z): return np.where(z < 11, 288.15 - 6.5 * z, np.where(z < 20, 216.65, 216.65 + (z - 20)))
zf = np.arange(0, 40.01, 0.05); Tf = Tz(zf); Pf = np.empty_like(zf); Pf[0] = 1.0
for i in range(1, len(zf)): Pf[i] = Pf[i - 1] * np.exp(-0.05 / (8.314 * 0.5 * (Tf[i] + Tf[i - 1]) / (0.02896 * 9.80665) / 1000))
nf = Pf * 101325 / (1.380649e-23 * Tf) * 1e-6                       # molecules cm-3
def lay(f):                                                            # layer column of a profile f(z) (per cm3) and mean T, P
    out = []
    for a, b in zip(zb[:-1], zb[1:]):
        m = (zf >= a) & (zf <= b); col = np.trapezoid(f[m], zf[m]) * 1e5; w = f[m]
        out.append((col, float((Tf[m] * w).sum() / w.sum()), float((Pf[m] * w).sum() / w.sum())))
    return out
air = nf; h2o = np.exp(-(zf - 4.2) / 2.0) * (zf >= 4.2)
L_air = lay(air); L_h2o = lay(h2o)
h2o_unit = 1.0 / sum(c for c, _, _ in L_h2o) * 3.34e21               # columns per 1 mm PWV (3.34e21 cm-2 per mm)
def voigt_tau(a, T, P, col, mass, cut=5.0, chunk=150):
    S = strength(a, T); g = a['gair'] * P * (296.0 / T) ** a['nair']; nu0 = a['nu'] + a['dair'] * P
    sel = (nu0 > grid[0] - cut) & (nu0 < grid[-1] + cut) & (S * col > 1e-4 * 0.05)
    nu0, S, g = nu0[sel], S[sel], g[sel]; sig = nu0 / 2.99792458e10 * np.sqrt(1.380649e-16 * T / (mass * 1.6605e-24))
    tau = np.zeros_like(grid); n = int(cut / 0.005)
    for s in range(0, len(nu0), chunk):
        i0 = np.searchsorted(grid, nu0[s:s + chunk]); idx = i0[:, None] + np.arange(-n, n + 1)[None, :]
        ok = (idx >= 0) & (idx < len(grid)); idc = idx.clip(0, len(grid) - 1)
        dn = grid[idc] - nu0[s:s + chunk, None]; sg = sig[s:s + chunk, None]
        z = (dn + 1j * g[s:s + chunk, None]) / (sg * np.sqrt(2))
        prof = wofz(z).real / (sg * np.sqrt(2 * np.pi)) * S[s:s + chunk, None] * ok
        np.add.at(tau, idc.ravel(), prof.ravel())
    return tau * col
cache = pre + '_tau.npz'
if os.path.exists(cache): TAU = dict(np.load(cache))
else:
    TAU = {}
    spec = {'H2O': (18.0, [(c * h2o_unit, T, P) for c, T, P in L_h2o]),
            'CH4': (16.0, [(c * 1.85e-6, T, P) for c, T, P in L_air]),
            'CO2': (44.0, [(c * 4.1e-4, T, P) for c, T, P in L_air]),
            'N2O': (44.0, [(c * 3.3e-7, T, P) for c, T, P in L_air])}
    for k, (mass, layers) in spec.items():
        a = read_par(f'{hd}/{k}_k.data'); TAU[k] = sum(voigt_tau(a, T, P, c, mass) for c, T, P in layers)
        print(k, 'max tau (zenith) %.2f' % TAU[k].max(), flush=True)
    np.savez(cache, **TAU)
star = np.load(sf)['spec']; nu = np.load(wf)['nu'].copy(); K = list(range(4, 27)); PX = slice(150, 1890)
def conv(T, fw):
    s = fw / 2.355 / 0.005; x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); g = np.exp(-0.5 * (x / s) ** 2); return fftconvolve(T, g / g.sum(), 'same')
def trans(p, airm): return np.exp(-(p[0] * TAU['H2O'] + p[1] * TAU['CH4'] + p[2] * TAU['CO2'] + TAU['N2O']) * airm)
def resid(p, ret=False):
    Tc = conv(trans(p, am), p[3]); R = []
    for k in K:
        x = nu[k, PX]; t = np.interp(x, grid, Tc); y = star[k, PX]; xx = (x - x.mean()) / 10
        A = np.vstack([t, t * xx]).T; c, *_ = np.linalg.lstsq(A, y, rcond=None); R.append((y - A @ c) / np.median(y))
    return np.concatenate(R)
p = np.array([1.5, 1.0, 1.0, 0.16]); shifts = np.arange(-0.3, 0.3001, 0.002)
for it in range(NIT):
    r = least_squares(resid, p, bounds=([0.05, 0.3, 0.3, 0.05], [10, 3, 3, 0.4]), x_scale=[0.3, 0.1, 0.1, 0.02]); p = r.x
    res = r.fun; cov = np.linalg.inv(r.jac.T @ r.jac) * (res ** 2).sum() / (len(res) - 4); err = np.sqrt(np.diag(cov))
    print('iter %d: PWV %.3f+/-%.3f mm  CH4x %.3f  CO2x %.3f  FWHM %.4f  rms %.4f' % (it, p[0], err[0], p[1], p[2], p[3], res.std()), flush=True)
    Tc = conv(trans(p, am), p[3]); sc = []
    for k in range(nu.shape[0]):
        y = star[k] / np.median(star[k, PX]); pts = []
        for s0 in range(150, 1500, 225):
            xs = np.arange(s0, min(s0 + 400, 1890)); tt = np.interp(nu[k, xs], grid, Tc)
            if 1 - tt.min() < 0.08: continue
            yy = y[xs] / np.polyval(np.polyfit(xs, y[xs] / np.maximum(tt, 0.05), 1), xs)
            cc = [np.corrcoef(yy, np.interp(nu[k, xs] + s, grid, Tc))[0, 1] for s in shifts]; j = int(np.argmax(cc))
            if cc[j] >= 0.7 and 0 < j < len(shifts) - 1:
                a, b, c = cc[j - 1], cc[j], cc[j + 1]; pts.append((xs.mean() - 1024, shifts[j] + 0.5 * (a - c) / (a - 2 * b + c) * 0.002, cc[j]))
        pts = np.array(pts)
        if len(pts) >= 3: c1, c0 = np.polyfit(pts[:, 0], pts[:, 1], 1, w=pts[:, 2])
        elif len(pts) >= 1: c1, c0 = 0.0, float(np.average(pts[:, 1], weights=pts[:, 2]))
        else: c1, c0 = 0.0, 0.0
        nu[k] += c0 + c1 * (np.arange(2048) - 1024)
        if len(pts) >= 3: sc.append((pts[:, 1] - (c0 + c1 * pts[:, 0])).std())
    print('   wavelength update: median segment scatter %.4f cm-1 over %d orders' % (np.median(sc), len(sc)), flush=True)
r = least_squares(resid, p, bounds=([0.05, 0.3, 0.3, 0.05], [10, 3, 3, 0.4]), x_scale=[0.3, 0.1, 0.1, 0.02]); p = r.x; res = r.fun
cov = np.linalg.inv(r.jac.T @ r.jac) * (res ** 2).sum() / (len(res) - 4); err = np.sqrt(np.diag(cov))
print('final: PWV %.3f+/-%.3f mm  CH4x %.3f+/-%.3f  CO2x %.3f  FWHM %.4f  rms %.4f' % (p[0], err[0], p[1], err[1], p[2], p[3], res.std()))
np.savez(pre + '.npz', grid=grid, params=p, err=err, airmass=am, rms=res.std(), names=['pwv_mm', 'ch4x', 'co2x', 'fwhm_star'], **{'tau_' + k: v for k, v in TAU.items()})
np.savez(pre + '_wavegrid.npz', nu=nu)
