"""Amendment 17, step 5b: global echelle wavelength solution. Orders obey nu_c(k) = (m0 + s k) Delta, and the
per-pixel dispersion is d1 = kappa nu_c. Each order's normalised cross-correlation with a telluric template is
computed once per (kappa, pixel sign); the global score is the sum over orders at the predicted centres.
Then each order's centre and d1, d2 are refined locally. Usage:
python3 -I 05b_wavecal_global.py <hitran dir> <star spec.npz> <out.json>"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, lorentz_tau
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter1d, uniform_filter1d
hd, spf, out = sys.argv[1:4]; PWV_CM = float(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4][0] != '-' else 0.15
grid = np.arange(3860, 4480, 0.01)
L = {k: read_par(f'{hd}/{k}_k.data') for k in ('CO2', 'H2O', 'CH4', 'N2O')}
NA = 1.25 * 1.4e25 * 0.6
tel = lorentz_tau(grid, L['H2O'], 265, 0.4, PWV_CM * 3.34e22 * 1.37) + lorentz_tau(grid, L['CH4'], 265, 0.4, 1.8e-6 * NA * 1.1) + \
      lorentz_tau(grid, L['N2O'], 265, 0.4, 3.3e-7 * NA * 1.1) + lorentz_tau(grid, L['CO2'], 265, 0.4, 4.1e-4 * NA * 1.1)
T = np.exp(-tel); np.save(out.replace('.json', '_template_raw.npy'), np.vstack([grid, T]))
if '--template-only' in sys.argv: sys.exit()
k = np.exp(-0.5 * (np.arange(-60, 61) * 0.01 / (0.2 / 2.355)) ** 2); T = np.convolve(T, k / k.sum(), mode='same')
np.save(out.replace('.json', '_template.npy'), np.vstack([grid, T]))
spec = np.load(spf)['spec']; nord = spec.shape[0]
px = np.arange(2048) - 1024.0
def norm(y):
    y = np.where(np.isfinite(y), y, np.nanmedian(y)); c = uniform_filter1d(maximum_filter1d(y, 151), 151); r = y / c
    return r
kap = np.linspace(1 / 480000, 1 / 400000, 41); NU0 = 4150.0
CC = np.zeros((nord, len(kap), 2, len(grid)), np.float32)
cs = np.cumsum(np.r_[0, T]); cs2 = np.cumsum(np.r_[0, T * T])
for o in range(nord):
    y0 = norm(spec[o])[150:-150]; p = px[150:-150]
    for i, kk in enumerate(kap):
        d1 = kk * NU0
        for j, sg in enumerate((1, -1)):
            rel = sg * d1 * p; g = np.arange(rel.min(), rel.max(), 0.01)
            yi = np.interp(g, np.sort(rel), y0[np.argsort(rel)]); yi = (yi - yi.mean()) / yi.std(); n = len(yi)
            num = fftconvolve(T, yi[::-1], mode='valid')
            mu = (cs[n:] - cs[:-n]) / n; var = (cs2[n:] - cs2[:-n]) / n - mu ** 2
            cc = num / (n * np.sqrt(np.maximum(var, 1e-5)))
            # index j0 corresponds to window starting at grid[j0]; centre = grid[j0] - g[0]
            sh = int(round(-g[0] / 0.01)); full = np.full(len(grid), -1.0, np.float32)
            full[sh:sh + len(cc)] = cc[:len(grid) - sh]
            CC[o, i, j] = full
    print('order', o, 'done', flush=True)
CCm = maximum_filter1d(CC, 41, axis=-1)          # tolerance +/- 0.2 cm-1 on predicted centres
best = (-9, None)
for D in np.arange(18.6, 20.4, 0.01):
    for s in (1, -1):
        for m0 in range(int(3880 / D) - 2, int(4460 / D) + 3):
            nuc = (m0 + s * np.arange(nord)) * D
            if nuc.min() < 3870 or nuc.max() > 4470: continue
            idx = np.round((nuc - grid[0]) / 0.01).astype(int)
            sc = CCm[np.arange(nord), :, :, idx]   # (nord, kap, 2)
            tot = sc.sum(0); a = np.unravel_index(np.argmax(tot), tot.shape)
            if tot[a] > best[0]: best = (float(tot[a]), dict(D=float(D), s=s, m0=m0, kappa=float(kap[a[0]]), psign=(1, -1)[a[1]], per_order=sc[:, a[0], a[1]].round(3).tolist()))
print(best)
json.dump(dict(score=best[0], **best[1]), open(out, 'w'), indent=1)
