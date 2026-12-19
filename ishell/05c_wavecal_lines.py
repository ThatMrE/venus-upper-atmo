"""Amendment 17, step 5c: per-order wavelength solution by line-position matching.
Star absorption minima are matched to minima of a telluric template (05b output). Coarse prior from the order
layout seen in the star spectrum: nu_c(k) ~ 3925 + 19.0 k cm-1. For each order a grid over centre, dispersion
and pixel direction is scored by the number of star lines within 0.04 cm-1 of a template line, then refined by
least squares (quadratic in pixel). Usage: python3 -I 05c_wavecal_lines.py <template.npy> <star spec.npz> <out.json>"""
import sys, json, numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import maximum_filter1d, uniform_filter1d
tf, spf, out = sys.argv[1:4]
FW = float(sys.argv[4]) if len(sys.argv) > 4 else 0.09
g, T0 = np.load(tf); spec = np.load(spf)['spec']; nord = spec.shape[0]
def norm(y):
    y = np.where(np.isfinite(y), y, np.nanmedian(y)); c = uniform_filter1d(maximum_filter1d(y, 101), 101); return y / c
def centroid(y, i, w=4):
    s = slice(max(i - w, 0), i + w + 1); d = 1 - y[s]; x = np.arange(s.start, s.stop); return float((x * d).sum() / d.sum())
# template file holds the 0.2 cm-1 smoothed transmission; the raw one is rebuilt by 05b with --raw (see below)
T = T0
if FW > 0 and tf.endswith('_raw.npy'):
    k = np.exp(-0.5 * (np.arange(-60, 61) * 0.01 / (FW / 2.355)) ** 2); T = np.convolve(T0, k / k.sum(), mode='same')
tmin, _ = find_peaks(-T, prominence=0.08); tnu = g[tmin]
res = {}
for o in range(nord):
    y = norm(spec[o]); y[:60] = 1; y[-60:] = 1
    pk, pr = find_peaks(-y, prominence=0.06, distance=6, width=(4, 40))
    pk = pk[(pk > 80) & (pk < 1968)]
    xs = np.array([centroid(y, i) for i in pk]) - 1024.0
    if len(xs) < 4: res[o] = None; continue
    best = (0, None)
    for sg in (1, -1):
        for d1 in np.arange(0.0086, 0.0100, 0.00002):
            for nc in np.arange(3925 + 19.0 * o - 25, 3925 + 19.0 * o + 25, 0.01):
                nu = nc + sg * d1 * xs
                j = np.searchsorted(tnu, nu).clip(1, len(tnu) - 1)
                dd = np.minimum(abs(tnu[j] - nu), abs(tnu[j - 1] - nu))
                n = int((dd < 0.03).sum())
                if n > best[0]: best = (n, (sg, d1, nc))
    sg, d1, nc = best[1]
    nu = nc + sg * d1 * xs; j = np.searchsorted(tnu, nu).clip(1, len(tnu) - 1)
    jj = np.where(abs(tnu[j] - nu) < abs(tnu[j - 1] - nu), j, j - 1); ok = abs(tnu[jj] - nu) < 0.03
    if ok.sum() >= 4:
        c = np.polyfit(xs[ok], tnu[jj][ok], 2); rms = float(np.std(np.polyval(c, xs[ok]) - tnu[jj][ok]))
    else: c, rms = None, None
    res[o] = dict(nlines=len(xs), nmatch=int(ok.sum()), sign=sg, d1=float(d1), nu_c=float(nc),
                  poly=None if c is None else [float(v) for v in c], rms=rms)
    print(o, res[o]['nlines'], res[o]['nmatch'], sg, round(d1, 5), round(nc, 2), rms, flush=True)
json.dump(res, open(out, 'w'), indent=1)
