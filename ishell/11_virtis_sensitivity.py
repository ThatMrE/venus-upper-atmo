"""Amendment 18 conversion factor s = d ln R / d ln q for the VIRTIS-H SO2 and H2O band-ratio indices.
Model 'm09': the 08/09 forward model (30 layers to 60 km, grey cloud transmission 1, line of sight at mu).
Model 'm19': the Amendment 19 scattering model (35 layers to 70 km, rt_scatter.py) with the given cloud factor.
Atmosphere as 09: CO2 0.965 (near + fc * far wings), CIA * fc, OCS profile, CO 30 ppm above 40 km and CO below,
SO2 below 40 km only, H2O constant (HDO x 120 inside the cross sections). Nominal SO2 130 ppm, H2O 30 ppm, CO 30 ppm.
Spectra are convolved to VIRTIS-H resolution (Gaussian FWHM 0.0015 um) and averaged over the index windows (um).
s is the centred finite difference over q x 1.1 and q / 1.1. mu = cos(emission); default 0.92.
Usage: python3 -I 11_virtis_sensitivity.py <m09|m19> <xsec.npz> <linelist H|U> <b> <fc> <out.json> [cloud_optics.npz fcl] [mu]"""
import sys, os, json, numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_scatter import emergent
model, xf, LL, B, fc, outj = sys.argv[1:7]; B = int(B); fc = float(fc)
cf = sys.argv[7] if model == 'm19' else None; fcl = float(sys.argv[8]) if model == 'm19' else 0.0
mu = float(sys.argv[9]) if len(sys.argv) > 9 else (float(sys.argv[7]) if model == 'm09' and len(sys.argv) > 7 else 0.92)
X = np.load(xf); g = X['grid']; zb = X['zb']; LT = X['T']; NL = len(LT); zm = zb[:NL] + 1.0
pieces = ['H1lo', 'Hmin'] + (['H1hi'] if LL == 'H' else ['U1'])
near = sum(X[p + '_near'].astype(float) for p in pieces)
far = sum(X[p + '_' + ('far%d' % B if p != 'U1' else 'far20')].astype(float) for p in pieces)
cia = X['cia'][:, None] * np.ones_like(g)[None]
below40 = (zm < 40).astype(float); qocs = np.where(zm <= 33, 0.5e-6, np.clip(0.5e-6 * (40 - zm) / 7, 0, None))
c2 = 1.4387769; Bp = g[None] ** 3 / (np.exp(c2 * g[None] / LT[:, None]) - 1)
if cf:
    C = np.load(cf)
    tce = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 0])[None] for m in C['modes'])
    tcs = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 1])[None] for m in C['modes'])
    gcl = sum(C['col_' + m][:NL, None] * np.interp(g, C['nuc'], C['xs_' + m][:, 1] * C['xs_' + m][:, 2])[None] for m in C['modes']) / np.maximum(tcs, 1e-30)
def radiance(so2, h2o, co=30.0):
    dt = (0.965 * (near + fc * far) + fc * 0.965 ** 2 * cia + qocs[:, None] * X['OCS'] + h2o * 1e-6 * X['H2O']
          + (1 - below40)[:, None] * 30e-6 * X['CO'] + below40[:, None] * (so2 * 1e-6 * X['SO2'] + co * 1e-6 * X['CO']))
    if model == 'm09':
        tr = np.exp(-dt / mu); I = Bp[0] * 1.0
        for l in range(NL): I = I * tr[l] + Bp[l] * (1 - tr[l])
        return I
    out = np.empty(len(g))
    for sl in np.array_split(np.arange(len(g)), 4):
        te = fcl * tce[:, sl]; tau = dt[:, sl] + te; w = fcl * tcs[:, sl] / np.maximum(tau, 1e-30)
        out[sl] = emergent(tau, w, gcl[:, sl], Bp[:, sl], mu, 4)
    return out
WIN = {'so2': ((2.455, 2.465), (2.440, 2.446)), 'h2o': ((2.385, 2.395), (2.360, 2.370))}
def lnR(I, idx):
    f, r = WIN[idx]; lc = 1e4 / np.mean(f + r); fw = 0.0015 * 1e4 / lc ** 2      # cm-1 FWHM at the index centre
    s = fw / 2.355 / 0.01; x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); k = np.exp(-0.5 * (x / s) ** 2); k /= k.sum()
    Ic = fftconvolve(I, k, 'same'); lam = 1e4 / g
    def m(a, b): sel = (lam >= a) & (lam <= b); return Ic[sel].mean()
    return np.log(m(*f) / m(*r))
I0 = radiance(130.0, 30.0)
res = dict(model=model, linelist=LL, b=B, fc=fc, fcl=fcl, mu=mu)
for idx, (q0, args) in {'so2': (130.0, lambda q: (q, 30.0)), 'h2o': (30.0, lambda q: (130.0, q))}.items():
    up = lnR(radiance(*args(q0 * 1.1)), idx); dn = lnR(radiance(*args(q0 / 1.1)), idx)
    res['s_' + idx] = float((up - dn) / (2 * np.log(1.1))); res['lnR0_' + idx] = float(lnR(I0, idx))
print(json.dumps(res, indent=1)); json.dump(res, open(outj, 'w'), indent=1)
