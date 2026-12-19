"""Amendment 17/17A, step 6: telluric model. Unit-amount optical depths (H2O at 0.55 atm/270 K; CH4, CO2, N2O at
0.40 atm/250 K; HITRAN) on a 0.005 cm-1 grid, fitted to the HR4567 spectrum (orders 4 to 26, pixels 150 to 1890):
free PWV, CH4 scale, CO2 scale, Gaussian FWHM, a shift, and a linear continuum per order (solved linearly).
The fitted amounts are per star airmass; the Venus fit scales them by airmass ratio.
Usage: python3 -I 06_telluric_fit.py <hitran dir> <star.npz> <wavegrid.npz> <star airmass> <out.npz>"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, lorentz_tau
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
hd, sf, wf, am, out = sys.argv[1:6]; am = float(am)
grid = np.arange(3960, 4460, 0.005); NA = 1.25 * 1.4e25 * 0.6
cache = out.replace('.npz', '_tau.npz')
if os.path.exists(cache): TAU = dict(np.load(cache))
else:
    TAU = {}
    TAU['H2O'] = lorentz_tau(grid, read_par(f'{hd}/H2O_k.data'), 270, 0.55, 0.1 * 3.34e22, cut=10.0)      # per 1 mm PWV
    for k, vmr in (('CH4', 1.85e-6), ('CO2', 4.1e-4), ('N2O', 3.3e-7)):
        TAU[k] = lorentz_tau(grid, read_par(f'{hd}/{k}_k.data'), 250, 0.40, vmr * NA, cut=10.0)
    np.savez(cache, **TAU)
star = np.load(sf)['spec']; nu = np.load(wf)['nu']; K = range(4, 27); PX = slice(150, 1890)
def conv(T, fw):
    s = fw / 2.355 / 0.005; x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); g = np.exp(-0.5 * (x / s) ** 2); return fftconvolve(T, g / g.sum(), 'same')
def model(p):
    pwv, ch4, co2, fw, sh = p
    T = np.exp(-(pwv * TAU['H2O'] + ch4 * TAU['CH4'] + co2 * TAU['CO2'] + TAU['N2O']) * am)
    return conv(T, fw), sh
def resid(p, ret=False):
    Tc, sh = model(p); R = []; fits = []
    for k in K:
        x = nu[k, PX]; t = np.interp(x + sh, grid, Tc); y = star[k, PX]; xx = (x - x.mean()) / 10
        A = np.vstack([t, t * xx]).T; c, *_ = np.linalg.lstsq(A, y, rcond=None); m = A @ c
        R.append((y - m) / np.median(y)); fits.append(m)
    return (np.concatenate(R), fits) if ret else np.concatenate(R)
p0 = [1.5, 1.0, 1.0, 0.16, 0.0]
r = least_squares(resid, p0, bounds=([0.1, 0.3, 0.3, 0.05, -0.1], [10, 3, 3, 0.4, 0.1]), x_scale=[0.5, 0.1, 0.1, 0.02, 0.01])
res, fits = resid(r.x, True)
J = r.jac; cov = np.linalg.inv(J.T @ J) * (res ** 2).sum() / (len(res) - len(r.x)); err = np.sqrt(np.diag(cov))
print('PWV_mm %.3f +/- %.3f  CH4x %.3f +/- %.3f  CO2x %.3f  FWHM %.4f cm-1  shift %.4f cm-1  rms %.4f' % (r.x[0], err[0], r.x[1], err[1], r.x[2], r.x[3], r.x[4], res.std()))
np.savez(out, grid=grid, params=r.x, err=err, airmass=am, names=['pwv_mm', 'ch4x', 'co2x', 'fwhm', 'shift'], rms=res.std(), **{'tau_' + k: v for k, v in TAU.items()})
