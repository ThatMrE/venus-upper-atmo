"""Digitize lab spectra from Spacek, Lee, Rimmer and Petkowski, arXiv 2505.00880 (CC BY 4.0), figures extracted
from the PDF with pdfimages: Fig. 4 (HCHO after 60 min at 120 C in 85% w/w H2SO4, A/A375) and Fig. 5 (0.1 mM glucose
in 85% H2SO4 at 60 C: initial, 1 h, 5 h; A/Amax). Axis scales come from the tick-label centres (linear fit).
Each curve is traced column by column by colour, following the run nearest the previous point (max jump 8 px; 60 px for the only salmon curve),
which separates it from crossing curves, legend samples and text. Gaps are interpolated.
Usage: python3 -I 01_digitize.py fig4.png fig5.png out.csv check.png"""
import sys, csv
import numpy as np
from PIL import Image
f4, f5, out, chk = sys.argv[1:5]

def axis(px, val):
    p = np.polyfit(px, val, 1); return lambda v: np.polyval(p, v)

# label centres measured with the cluster scan (see NOTES.md)
CAL = {
    'fig4': (axis([125.5, 258.5, 384.0, 510.0, 636.5, 762.5, 888.5, 1014.5, 1140.5], np.arange(300, 701, 50)),
             axis([63.5, 133.5, 204.5, 274.5, 344.5, 414.5, 484.5], [1.2, 1.0, 0.8, 0.6, 0.4, 0.2, 0.0])),
    'fig5': (axis([164.0, 268.0, 371.5, 475.5, 579.0, 683.0, 787.0, 891.0, 995.0, 1098.5], np.arange(230, 681, 50)),
             axis([90.5, 147.5, 204.5, 261.5, 319.5, 376.5, 433.5, 490.5, 547.5, 604.5, 661.5], np.linspace(1, 0, 11))),
}

def runs(col):
    idx = np.where(col)[0]
    if not idx.size: return []
    g = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
    return [x.mean() for x in g]

def trace(mask, c_start, r_start, c_stop, step, tol=8):
    """Follow a curve column by column. In each column take the pixel run nearest the previous point, judged by its nearest pixel, and record the run
    centre. Tolerance grows over missing columns (dashes)."""
    pts = {}; prev = r_start; miss = 0
    for c in range(c_start, c_stop, step):
        idx = np.where(mask[:, c])[0]
        if idx.size:
            g = np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)
            d = [np.min(np.abs(x - prev)) for x in g]
            k = int(np.argmin(d))
            if d[k] <= tol + 6 * miss:
                x = g[k]
                r = x.mean()
                pts[c] = r; prev = r; miss = 0
                continue
        miss += 1
    cs = np.array(sorted(pts)); rs = np.array([pts[c] for c in cs])
    from scipy.ndimage import median_filter
    ok = np.abs(rs - median_filter(rs, size=31, mode='nearest')) < 10     # drop isolated stray points
    cs, rs = cs[ok], rs[ok]
    full = np.arange(cs.min(), cs.max() + 1)
    return full, np.interp(full, cs, rs)

rows = []
a = np.asarray(Image.open(f4).convert('RGB')).astype(int)
black = a.max(2) < 80
black[:, :134] = False; black[480:, :] = False; black[60:300, 740:1150] = False   # legend
X, Y = CAL['fig4']
c, r = trace(black, 1140, 316.5, 133, -1)          # start on the solid curve at 700 nm (A/A375 0.22)
keep = X(c) >= 310                                  # the first columns touch the axis frame
c, r = c[keep], r[keep]
rows += [('HCHO_120C_60min_85pct', float(X(ci)), float(Y(ri))) for ci, ri in zip(c, r)]
tr4 = (c, r)

b = np.asarray(Image.open(f5).convert('RGB')).astype(int)
R, G, B = b[..., 0], b[..., 1], b[..., 2]
photo = np.zeros(R.shape, bool); photo[:330, 600:] = True; photo[400:540, 680:785] = True   # inset photo, legend samples
masks = {
    'glucose_initial': (R > 200) & (G > 55) & (G < 175) & (B > 60) & (B < 185) & (np.abs(G - B) < 30) & (R - G > 60),
    'glucose_1h': (R > 150) & (R < 235) & (G > 60) & (G < 140) & (B < 70) & (G - B > 40),
    'glucose_5h': b.max(2) < 80,
}
starts = {'glucose_initial': (1145, None), 'glucose_1h': (1145, None), 'glucose_5h': (1145, None)}
from scipy.ndimage import binary_dilation
venus = binary_dilation((R > 150) & (G < 45) & (B < 45), iterations=5)   # the Venus model curve and its anti-aliased edge
masks['glucose_initial'] &= ~venus
X, Y = CAL['fig5']
tr5 = {}
for k, m in masks.items():
    m = m & ~photo; m[:, :166] = False; m[658:, :] = False
    col = 1145
    while not runs(m[:, col]): col -= 1
    r0 = max(runs(m[:, col]))                       # lowest curve point at the right edge
    c, r = trace(m, col, r0, 166, -1, tol=60 if k == 'glucose_initial' else 8)   # only one salmon curve: long dash gaps allowed
    tr5[k] = (c, r)
    # below 275 nm the 1 h and 5 h curves peak steeply at 253 nm and the outlier filter clips them; the UV fit uses
    # 300 to 700 nm only, so glucose curves are written from 275 nm
    keep = X(c) >= 275
    rows += [(k, float(X(ci)), float(Y(ri))) for ci, ri in zip(c[keep], r[keep])]

with open(out, 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['curve', 'wavelength_nm', 'normalized_absorbance'])
    for row in rows: w.writerow([row[0], f'{row[1]:.2f}', f'{row[2]:.4f}'])

import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(14, 4.5))
ax[0].imshow(a.astype(np.uint8)); ax[0].plot(*tr4, 'c-', lw=1)
ax[1].imshow(b.astype(np.uint8))
for k, col in zip(tr5, ['c', 'm', 'lime']): ax[1].plot(*tr5[k], '-', color=col, lw=1)
for x_ in ax: x_.axis('off')
fig.tight_layout(); fig.savefig(chk, dpi=110)
for k in ['HCHO_120C_60min_85pct'] + list(masks):
    v = [(x, y) for n, x, y in rows if n == k]
    print(k, len(v), 'range %.0f-%.0f nm' % (min(x for x, _ in v), max(x for x, _ in v)))
