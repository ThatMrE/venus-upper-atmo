"""Amendment 17/17A/17B, step 9: Venus night-side forward model and fit (frames 96 to 103, 2019-01-03).
Model per order k: a_k(x) * conv_FWHM[ T_tell(nu) * I(nu - delta) ] / Iref (+ s * conv T_tell in the scattered-light test)
I: emission through 30 layers (0-60 km), mu = 0.92, grey non-emitting cloud of transmission 1 at 48 km (17B),
CO2 0.965 (near lines + fc * far wings), CIA * fc, SO2 and CO constant below 40 km, CO 30 ppm above, SO2 0 above,
OCS 0.5 ppm below 33 km -> 0 at 40 km, H2O 30 ppm (HDO x 120 inside the cross sections).
Venus wavelength grid = star grid (06c) + constant offset from telluric lines (argument, cm-1).
Usage: python3 -I 09_venus_fit.py <xsec.npz> <telluric.npz> <wavegrid.npz> <star.npz> <venus.npz> <venus airmass>
         <grid offset> <mode: scatter|so2> <linelist: H|U> <b: 20|14|26> <out json> [tc=1]"""
import sys, json, numpy as np
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
from scipy.ndimage import median_filter
xf, tf, wf, sf, vf, am, off, mode, LL, B, outj = sys.argv[1:12]; am = float(am); off = float(off); B = int(B)
TC = float(sys.argv[12]) if len(sys.argv) > 12 else 1.0
X = np.load(xf); g = X['grid']; zb = X['zb']; LT = X['T']; NL = len(LT); zm = zb[:NL] + 1.0
TT = np.load(tf); tg = TT['grid']; tp = TT['params']
tau_t = tp[0] * TT['tau_H2O'] + tp[1] * TT['tau_CH4'] + tp[2] * TT['tau_CO2'] + TT['tau_N2O']
Tv = np.exp(-tau_t * am); Ts = np.exp(-tau_t * float(TT['airmass']))
nu = np.load(wf)['nu']; star = np.load(sf)['spec']; V = np.load(vf); ven, verr = V['spec'], V['err']
def gk(fw, step):
    s = fw / 2.355 / step; x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); k = np.exp(-0.5 * (x / s) ** 2); return k / k.sum()
CO2 = {}
pieces = ['H1lo', 'Hmin'] + (['H1hi'] if LL == 'H' else ['U1'])
fark = 'far%d' % B
near = sum(X[p + '_near'].astype(float) for p in pieces)
far = sum(X[p + '_' + (fark if p != 'U1' else 'far20')].astype(float) for p in pieces)
cia = X['cia'][:, None] * np.ones_like(g)[None]
below40 = (zm < 40).astype(float); qocs = np.where(zm <= 33, 0.5e-6, np.clip(0.5e-6 * (40 - zm) / 7, 0, None))
fixed = (qocs[:, None] * X['OCS'] + 30e-6 * X['H2O'] + (1 - below40)[:, None] * 30e-6 * X['CO']).astype(float)
c2 = 1.4387769; mu = 0.92
Bp = g[None] ** 3 / (np.exp(c2 * g[None] / LT[:, None]) - 1)
icl = int(np.searchsorted(zb, 48.0))        # layers below index icl are below the cloud
def radiance(so2, co, fc):
    dt = 0.965 * (near + fc * far) + fc * 0.965 ** 2 * cia + fixed + below40[:, None] * (so2 * 1e-6 * X['SO2'] + co * 1e-6 * X['CO'])
    tr = np.exp(-dt / mu); I = Bp[0] * 1.0     # opaque below: start with layer-0 Planck
    for l in range(NL):
        if l == icl: I = I * TC
        I = I * tr[l] + Bp[l] * (1 - tr[l])
    return I
K = list(range(4, 27)) if mode in ('so2', 'eval') else list(range(13, 27)); PX = np.arange(150, 1890)
# blaze from the star
Tsc = fftconvolve(Ts, gk(tp[3], 0.005), 'same'); blaze = {}
for k in range(4, 27):
    t = np.interp(nu[k], tg, Tsc); r = star[k] / np.maximum(t, 0.05); m = (t > 0.5) & np.isfinite(r)
    xs = np.arange(2048); rr = median_filter(np.where(m, r, np.interp(xs, xs[m], r[m])), 101)
    blaze[k] = np.polyval(np.polyfit(xs[50:2000], rr[50:2000], 4), xs)
nuv = nu + off
Tvc_star = fftconvolve(Tv, gk(tp[3], 0.005), 'same')
D, E, MSK = {}, {}, {}
for k in K:
    D[k] = ven[k, PX] / blaze[k][PX]; E[k] = verr[k, PX] / blaze[k][PX]
    MSK[k] = (np.interp(nuv[k, PX], tg, Tvc_star) >= 0.3) & np.isfinite(D[k]) & (E[k] > 0)
def model_parts(p):
    so2, co, fc, dl, fw = p[:5]; I = radiance(so2, co, fc)
    Ig = np.interp(tg, g + dl, I); G = gk(fw, 0.005)
    Vc = fftconvolve(Tv * Ig, G, 'same'); Ic = fftconvolve(Ig, G, 'same'); Tc = fftconvolve(Tv, G, 'same')
    m = (tg > 4240) & (tg < 4260); Iref = Ic[m].max()
    return Vc / Iref, Tc
def resid(p, ret=False):
    Vc, Tc = model_parts(p); s = p[5] if mode == 'scatter' else 0.0; R, OUT = [], {}
    for k in K:
        x = nuv[k, PX]; mm = MSK[k]; mod = np.interp(x, tg, Vc) + s * np.interp(x, tg, Tc)
        xx = (PX - 1024) / 1000.; A = np.vstack([mod, mod * xx]).T
        w = 1 / E[k]; c, *_ = np.linalg.lstsq(A[mm] * w[mm, None], D[k][mm] * w[mm], rcond=None)
        R.append(((D[k] - A @ c) * w)[mm]); OUT[k] = (x, D[k], A @ c, mm)
    return OUT if ret else np.concatenate(R)
if mode == 'scatter':
    p0 = [0.0, 30.0, 1.0, 0.0, 0.2, 0.1]; lo = [0, 1, 0.05, -0.5, 0.08, -0.5]; hi = [1e-3, 200, 20, 0.5, 0.6, 3.0]
else:
    p0 = [150.0, 30.0, 1.0, 0.0, 0.2]; lo = [0, 1, 0.05, -0.5, 0.08]; hi = [1000, 200, 20, 0.5, 0.6]
if mode == 'eval':   # diagnostic only: evaluate the model at given parameters (argv[13], comma list), no fit
    q = [float(v) for v in sys.argv[13].split(',')]; res = resid(q); print('chi2 per pixel %.1f' % ((res ** 2).mean()))
    np.save(outj.replace('.json', '_model.npy'), np.array([resid(q, True)[k] for k in K], dtype=object), allow_pickle=True); sys.exit()
# coarse start for the Doppler shift (the only parameter with multiple minima)
best = None
for dl in np.arange(-0.4, 0.401, 0.04):
    q = list(p0); q[3] = dl; c = (resid(q) ** 2).sum()
    if best is None or c < best[0]: best = (c, dl)
p0[3] = best[1]
r = least_squares(resid, p0, bounds=(lo, hi), x_scale=[50, 5, 0.2, 0.01, 0.02, 0.05][:len(p0)], diff_step=1e-3)
res = r.fun; dof = len(res) - len(r.x) - 2 * len(K); rc = (res ** 2).sum() / dof
cov = np.linalg.pinv(r.jac.T @ r.jac) * rc; err = np.sqrt(np.diag(cov))
names = ['so2_ppm', 'co_ppm', 'fc', 'shift_cm', 'fwhm_cm', 's'][:len(r.x)]
out = dict(status=int(r.status), nfev=int(r.nfev), cost_start=float(best[0]), cost_end=float((res ** 2).sum()), mode=mode, linelist=LL, b=B, tc=TC, offset=off, airmass=am, orders=K, chi2_red=rc, npix=len(res),
           params=dict(zip(names, r.x.tolist())), errors=dict(zip(names, err.tolist())))
print(json.dumps(out, indent=1)); json.dump(out, open(outj, 'w'), indent=1)
np.save(outj.replace('.json', '_model.npy'), np.array([resid(r.x, True)[k] for k in K], dtype=object), allow_pickle=True)
