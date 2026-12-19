"""Amendment 17, step 5f (diagnostic): where in the K band does a given star order sit? Build a Mauna Kea
telluric transmission (H2O, CO2, CH4; strong lines only) over 3800-5400 cm-1 and compute the normalised
cross-correlation of chosen star orders against it for dispersions 0.004-0.030 cm-1/px, both directions.
Usage: python3 -I 05f_wide_xcorr.py <hitran_wide dir> <star spec.npz> <out.json> <order> [<order> ...]"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, lorentz_tau
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter1d, uniform_filter1d
hd, spf, out = sys.argv[1:4]; ords = [int(v) for v in sys.argv[4:] if not v.startswith('--')]
NARROW = '--narrow' in sys.argv   # d1 in 0.0145-0.0180 and centre within +/-4 cm-1 of 18.97*(207+k)
grid = np.arange(3800, 5400, 0.005); NA = 1.25 * 1.4e25 * 0.6
tf = out.replace('.json', '_T.npy')
if os.path.exists(tf): T = np.load(tf)
else:
    tau = np.zeros_like(grid)
    for k, col in (('H2O', 0.15 * 3.34e22 * 1.37), ('CO2', 4.1e-4 * NA * 1.1), ('CH4', 1.8e-6 * NA * 1.1)):
        a = read_par(f'{hd}/{k}_w.data'); keep = a['S'] > 1e-25
        a = {q: v[keep] for q, v in a.items()}; print(k, keep.sum(), flush=True)
        tau += lorentz_tau(grid, a, 265, 0.4, col, cut=5.0, chunk=200)
    T = np.exp(-tau); kk = np.exp(-0.5 * (np.arange(-40, 41) * 0.005 / (0.09 / 2.355)) ** 2); T = np.convolve(T, kk / kk.sum(), 'same')
    np.save(tf, T)
Tn = T - 1
cs = np.cumsum(np.r_[0, Tn]); cs2 = np.cumsum(np.r_[0, Tn * Tn])
spec = np.load(spf)['spec']; res = {}
for o in ords:
    y = np.nan_to_num(spec[o]); c = uniform_filter1d(maximum_filter1d(y, 101), 101); r = y / c - 1
    p = np.arange(2048) - 1024.0; m = (np.arange(2048) > 200) & (np.arange(2048) < 1850); r, p = r[m], p[m]
    best = []
    for d1 in (np.arange(0.0145, 0.0180, 0.00005) if NARROW else np.arange(0.004, 0.030, 0.0001)):
        for sg in (1, -1):
            rel = sg * d1 * p; g = np.arange(rel.min(), rel.max(), 0.005)
            yi = np.interp(g, np.sort(rel), r[np.argsort(rel)]); yi = (yi - yi.mean()) / yi.std(); n = len(yi)
            num = fftconvolve(Tn, yi[::-1], mode='valid'); mu = (cs[n:] - cs[:-n]) / n; var = (cs2[n:] - cs2[:-n]) / n - mu ** 2
            cc = np.nan_to_num(num / (n * np.sqrt(np.maximum(var, 1e-6))), nan=-1)
            if NARROW:
                ctr = grid[:len(cc)] - g[0]; cc = np.where(np.abs(ctr - 18.97 * (207 + o)) < 4, cc, -1)
            j = int(np.argmax(cc)); best.append((float(cc[j]), round(float(d1), 4), sg, round(float(grid[j] - g[0]), 2)))
    best.sort(reverse=True); res[o] = best[:10]
    print('order', o, best[:6], flush=True)
json.dump(res, open(out, 'w'), indent=1)
