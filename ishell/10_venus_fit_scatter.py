"""Amendment 19 (post hoc), step 10: Venus night-side fit with a scattering H2SO4 cloud (frames 96 to 103, 2019-01-03).
Same as 09 except the radiance: thermal emission with multiple scattering (rt_scatter.py, two-stream + source
function at mu = 0.92), 35 layers 0-70 km (08 run with top 70 km), cloud optics from cloud_optics.py (75% H2SO4,
Pollack 1993 modes, Knollenberg and Hunten 1980 number densities) times one free factor fcl. No grey cloud term.
Modes: checks (code checks a-c, no Venus data), scatter (s free), so2, eval.
Amendment 20 options (environment): A20_WINGS=<ph_wings npz from 08b> uses the Perrin-Hartmann CO2 wings (variant
A20_VAR = nom|lo|hi) in place of the 17A far wings and sets the separate CIA to 0 (the free continuum factor then
scales the wings only). A20_ORDERS=a-b restricts the SO2 fit to orders a..b (split-order safeguard).
Usage: python3 -I 10_venus_fit_scatter.py <xsec70.npz> <cloud_optics.npz> <telluric.npz> <wavegrid.npz> <star.npz>
         <venus.npz> <venus airmass> <grid offset> <mode> <linelist: H|U> <b: 20|14|26> <out json> [eval params]"""
import sys, json, numpy as np
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
from scipy.ndimage import median_filter
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_scatter import emergent
xf, cf, tf, wf, sf, vf, am, off, mode, LL, B, outj = sys.argv[1:13]; am = float(am); off = float(off); B = int(B)
NSUB = int(os.environ.get("VRT_NSUB", "4"))   # sublayers per 2 km layer (numerics only)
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
A20 = os.environ.get('A20_WINGS'); A20V = os.environ.get('A20_VAR', 'nom')
if A20:
    W = np.load(A20); assert np.allclose(W['grid'], g)
    far = W['%s_ph_%s' % (LL, A20V)].astype(float); cia = np.zeros_like(cia)
below40 = (zm < 40).astype(float); qocs = np.where(zm <= 33, 0.5e-6, np.clip(0.5e-6 * (40 - zm) / 7, 0, None))
fixed = (qocs[:, None] * X['OCS'] + 30e-6 * X['H2O'] + (1 - below40)[:, None] * 30e-6 * X['CO']).astype(float)
c2 = 1.4387769; mu = 0.92
Bp = g[None] ** 3 / (np.exp(c2 * g[None] / LT[:, None]) - 1)
C = np.load(cf); assert np.allclose(C['zb'][:NL + 1], zb[:NL + 1])
tce = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 0])[None] for m in C['modes'])
tcs = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 1])[None] for m in C['modes'])
gcl = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 1] * C['xs_' + m][:, 2])[None] for m in C['modes']) / np.maximum(tcs, 1e-30)
def gas_tau(so2, co, fc):
    return 0.965 * (near + fc * far) + fc * 0.965 ** 2 * cia + fixed + below40[:, None] * (so2 * 1e-6 * X['SO2'] + co * 1e-6 * X['CO'])
def rt(tau_gas, fcl, Bl, wscale=1.0, nch=4, top=False):
    out = np.empty(tau_gas.shape[1])
    for sl in np.array_split(np.arange(tau_gas.shape[1]), nch):
        te = fcl * tce[:, sl]; tau = tau_gas[:, sl] + te
        w = wscale * fcl * tcs[:, sl] / np.maximum(tau, 1e-30)
        out[sl] = emergent(tau, w, gcl[:, sl], Bl[:, sl], mu, NSUB, Ftop=(np.pi * Bl[-1, sl] if top else 0.0))
    return out
def radiance(so2, co, fc, fcl):
    return rt(gas_tau(so2, co, fc), fcl, Bp)
def radiance09(tau_gas, Bl):   # the 09 line-of-sight loop (grey cloud transmission 1), for check (c)
    tr = np.exp(-tau_gas / mu); I = Bl[0] * 1.0
    for l in range(NL): I = I * tr[l] + Bl[l] * (1 - tr[l])
    return I
if mode == 'checks':
    tg0 = gas_tau(160.0, 30.0, 1.0); res = {}
    # (a) no scattering: w = 0, cloud absorbing only, against the independent line-of-sight loop with the same tau
    Ia = rt(tg0, 1.0, Bp, wscale=0.0); Ia_ref = radiance09(tg0 + tce, Bp)
    res['a_no_scatter_max_rel'] = float(np.max(np.abs(Ia / Ia_ref - 1)))
    # (b) isothermal atmosphere (300 K, and 600 K) with the nominal cloud and 3x cloud: I = B(T). Corrected check
    # (logged in NOTES): a scattering slab emits B (1 - R) unless B is also incident from above, so the check is
    # done in the closed cavity (pi B incident at the top). The open case is reported as information.
    for TT in (300.0, 600.0):
        Bi = np.ones_like(Bp) * (g[None] ** 3 / (np.exp(c2 * g[None] / TT) - 1))
        for f in (1.0, 3.0):
            Ib = rt(tg0, f, Bi, top=True); res['b_iso_%dK_fcl%g_max_rel' % (TT, f)] = float(np.max(np.abs(Ib / Bi[0] - 1)))
            Io = rt(tg0, f, Bi); res['info_open_iso_%dK_fcl%g_min_I_over_B' % (TT, f)] = float(np.min(Io / Bi[0]))
    # (c) zero cloud against 09 radiance (same 35 layers)
    Ic = rt(tg0, 0.0, Bp); Ic_ref = radiance09(tg0, Bp)
    res['c_zero_cloud_max_rel'] = float(np.max(np.abs(Ic / Ic_ref - 1)))
    win = (g > 4200) & (g < 4300); res['c_zero_cloud_window_max_rel'] = float(np.max(np.abs(Ic[win] / Ic_ref[win] - 1)))
    # information only: nominal cloud radiance relative to cloud-free at window points
    In = radiance(160.0, 30.0, 1.0, 1.0)
    for v in (4003, 4042, 4250, 4307, 4400):
        j = np.argmin(abs(g - v)); res['info_I_nominal_over_clear_%d' % v] = float(In[j] / Ic[j])
        res['info_I_nominal_W_m2_sr_um_%d' % v] = float(1.191042e-8 * In[j] * g[j] ** 2 / 1e4)
        res['info_I_clear_W_m2_sr_um_%d' % v] = float(1.191042e-8 * Ic[j] * g[j] ** 2 / 1e4)
    res['pass_a'] = res['a_no_scatter_max_rel'] < 1e-3
    res['pass_b'] = max(v for k, v in res.items() if k.startswith('b_iso')) < 1e-3
    res['pass_c'] = res['c_zero_cloud_max_rel'] < 0.01
    print(json.dumps(res, indent=1)); json.dump(res, open(outj, 'w'), indent=1); sys.exit()
K = list(range(4, 27)) if mode in ('so2', 'eval') else list(range(13, 27))
if os.environ.get('A20_ORDERS') and mode == 'so2':
    a_, b_ = map(int, os.environ['A20_ORDERS'].split('-')); K = list(range(a_, b_ + 1))
PX = np.arange(150, 1890)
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
    so2, co, fc, dl, fw, fcl = p[:6]; I = radiance(so2, co, fc, fcl)
    Ig = np.interp(tg, g + dl, I); G = gk(fw, 0.005)
    Vc = fftconvolve(Tv * Ig, G, 'same'); Ic = fftconvolve(Ig, G, 'same'); Tc = fftconvolve(Tv, G, 'same')
    m = (tg > 4240) & (tg < 4260); Iref = Ic[m].max()
    return Vc / Iref, Tc
def resid(p, ret=False):
    Vc, Tc = model_parts(p); s = p[6] if mode == 'scatter' else 0.0; R, OUT = [], {}
    for k in K:
        x = nuv[k, PX]; mm = MSK[k]; mod = np.interp(x, tg, Vc) + s * np.interp(x, tg, Tc)
        xx = (PX - 1024) / 1000.; A = np.vstack([mod, mod * xx]).T
        w = 1 / E[k]; c, *_ = np.linalg.lstsq(A[mm] * w[mm, None], D[k][mm] * w[mm], rcond=None)
        R.append(((D[k] - A @ c) * w)[mm]); OUT[k] = (x, D[k], A @ c, mm)
    return OUT if ret else np.concatenate(R)
if mode == 'scatter':
    p0 = [0.0, 30.0, 1.0, 0.0, 0.2, 0.5, 0.1]; lo = [0, 1, 0.05, -0.5, 0.08, 0.02, -0.5]; hi = [1e-3, 200, 20, 0.5, 0.6, 5.0, 3.0]
else:
    p0 = [150.0, 30.0, 1.0, 0.0, 0.2, 0.5]; lo = [0, 1, 0.05, -0.5, 0.08, 0.02]; hi = [1000, 200, 20, 0.5, 0.6, 5.0]
if mode == 'eval':   # diagnostic only: evaluate the model at given parameters (argv[13], comma list), no fit
    q = [float(v) for v in sys.argv[13].split(',')]; res = resid(q); print('chi2 per pixel %.1f' % ((res ** 2).mean()))
    np.save(outj.replace('.json', '_model.npy'), np.array([resid(q, True)[k] for k in K], dtype=object), allow_pickle=True); sys.exit()
# coarse start for the Doppler shift (the only parameter with multiple minima)
best = None
for dl in np.arange(-0.4, 0.401, 0.04):
    q = list(p0); q[3] = dl; c = (resid(q) ** 2).sum()
    if best is None or c < best[0]: best = (c, dl)
p0[3] = best[1]
r = least_squares(resid, p0, bounds=(lo, hi), x_scale=[50, 5, 0.2, 0.01, 0.02, 0.1, 0.05][:len(p0)], diff_step=1e-3)
res = r.fun; dof = len(res) - len(r.x) - 2 * len(K); rc = (res ** 2).sum() / dof
cov = np.linalg.pinv(r.jac.T @ r.jac) * rc; err = np.sqrt(np.diag(cov))
names = ['so2_ppm', 'co_ppm', 'fc', 'shift_cm', 'fwhm_cm', 'fcl', 's'][:len(r.x)]
out = dict(status=int(r.status), nfev=int(r.nfev), cost_start=float(best[0]), cost_end=float((res ** 2).sum()), mode=mode, linelist=LL, b=B, nsub=NSUB, a20_wings=bool(A20), a20_var=A20V if A20 else None, offset=off, airmass=am, orders=K, chi2_red=rc, npix=len(res),
           params=dict(zip(names, r.x.tolist())), errors=dict(zip(names, err.tolist())))
print(json.dumps(out, indent=1)); json.dump(out, open(outj, 'w'), indent=1)
np.save(outj.replace('.json', '_model.npy'), np.array([resid(r.x, True)[k] for k in K], dtype=object), allow_pickle=True)
