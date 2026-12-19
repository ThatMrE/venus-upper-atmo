"""Amendment 17, step 5: wavelength identification of the K3 orders by cross-correlation with a template
(telluric H2O, CH4, N2O, CO2 above Mauna Kea times a hot Venus layer with CO2, CO, H2O).
Model of each order: nu(px) = nu_c + d1 (px - 1024) + d2 (px - 1024)^2. Usage:
python3 -I 05_wavecal.py <hitran dir> <spec.npz> <out.json> [telluric|venus]"""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lbl import read_par, lorentz_tau
hd, spf, out = sys.argv[1:4]; MODE = sys.argv[4] if len(sys.argv) > 4 else 'telluric'
grid = np.arange(3880, 4460, 0.01)
lines = {k: read_par(f'{hd}/{k}_k.data') for k in ('CO2', 'CO', 'H2O', 'CH4', 'N2O')}
# telluric: one layer 0.65 atm, 265 K; columns: H2O 1.5 mm pwv, CH4 1.8 ppm, N2O 0.33 ppm, CO2 410 ppm of 1.4e25 cm-2 x airmass 1.24
NA = 1.25 * 1.4e25 * 0.6
tel = lorentz_tau(grid, lines['H2O'], 265, 0.4, 1.5e-1 * 3.34e22 * 1.24) + lorentz_tau(grid, lines['CH4'], 265, 0.4, 1.8e-6 * NA) + \
      lorentz_tau(grid, lines['N2O'], 265, 0.4, 3.3e-7 * NA) + lorentz_tau(grid, lines['CO2'], 265, 0.4, 4.1e-4 * NA)
# Venus: hot layer 450 K, 10 atm, CO2 column 2e26, CO 30 ppm, H2O 30 ppm
ven = 0 if MODE != 'venus' else lorentz_tau(grid, lines['CO2'], 450, 10, 2e26, gfac=1.3) + lorentz_tau(grid, lines['CO'], 450, 10, 30e-6 * 2e26, gfac=1.3) + \
      lorentz_tau(grid, lines['H2O'], 450, 10, 30e-6 * 2e26, gfac=1.3)
T = np.exp(-tel) * (np.exp(-ven) if MODE == 'venus' else 1)
k = np.exp(-0.5 * (np.arange(-60, 61) * 0.01 / (0.2 / 2.355)) ** 2); k /= k.sum()
T = np.convolve(T, k, mode='same')
d = np.load(spf); spec = d['spec']
px = np.arange(2048) - 1024.
def norm(y):
    y = np.where(np.isfinite(y), y, np.nanmedian(y))
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    c = uniform_filter1d(maximum_filter1d(y, 151), 151); r = y / c; return (r - r.mean()) / r.std()
from scipy.signal import fftconvolve
Tn = (T - T.mean()) / T.std()
res = []
for o in range(spec.shape[0]):
    y = norm(spec[o]); y = y[100:-100]; p = px[100:-100]
    best = dict(cc=-9)
    for d1 in np.linspace(0.0080, 0.0110, 61):
        for sgn in (1, -1):
            rel = sgn * d1 * p                       # relative wavenumber of each pixel
            g = np.arange(rel.min(), rel.max(), 0.01)
            yi = np.interp(g, np.sort(rel), y[np.argsort(rel)]); yi = (yi - yi.mean()) / yi.std()
            n = len(yi)
            num = fftconvolve(T, yi[::-1], mode='valid')
            cs = np.cumsum(np.r_[0, T]); cs2 = np.cumsum(np.r_[0, T * T])
            mu = (cs[n:] - cs[:-n]) / n; var = (cs2[n:] - cs2[:-n]) / n - mu ** 2
            cc = num / (n * np.sqrt(np.maximum(var, 1e-4)))
            j = int(np.argmax(cc))
            if cc[j] > best['cc']:
                nu_start = grid[j]; nu_c = nu_start - g[0]
                best = dict(order=o, cc=float(cc[j]), d1=float(d1), sign=sgn, nu_c=float(nu_c))
    # second best centre with the same d1/sign, to judge uniqueness
    res.append(best); print(best, flush=True)
json.dump(res, open(out, 'w'), indent=1)
