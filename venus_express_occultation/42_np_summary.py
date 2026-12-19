# usage: python3 -I 42_np_summary.py BEND_NP MODEL_NP META_TXT OUTPNG [OFFSET_DIAG_NPZ]
# With OFFSET_DIAG_NPZ (from 43), the SO2 term is rescaled from 150 ppm to each profile's own 51-54 km SO2 (polar HGA1 profiles only).
# North polar closed-loop passes 2008-2012: X absorption left after CO2 + SO2 (150 ppm) on each segment's retrieved
# temperature, HGA2 pointing loss removed for quadrature passes (Sun-Venus-Earth 75-95 deg; 12 (delta/8 deg)^2 dB),
# and the implied H2SO4 vapor peak q = 5 x excess / vapor(5 ppm) at 2.0, 2.6 and 3.0 bar.
# Quality: T(1.07 bar) within 280-380 K and the profile reaching at least 1.9 bar.
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
b = np.load(sys.argv[1]); m = np.load(sys.argv[2]); PL = m['PL']
meta = {s.split()[0]: s.split() for s in open(sys.argv[3]) if s.strip()}
rows = []
SO2 = np.load(sys.argv[5], allow_pickle=True) if len(sys.argv) > 5 else None
for lab in [k for k in m.files if k != 'PL']:
    r = m[lab]; mt = meta[lab]; lat, sev, date = float(mt[3]), float(mt[6]), mt[2]
    p = b['p_' + lab]; al = np.degrees(np.abs(b['al_' + lab]))
    L = np.zeros(len(PL))
    if 75 <= sev <= 95:
        for j, pl in enumerate(PL):
            k = (p > pl / 1.12) & (p < pl * 1.12); L[j] = 12 * (np.median(al[k]) / 8) ** 2 if k.sum() else np.nan
    f2 = float(SO2['so2_' + lab]) / 150 if SO2 is not None and ('so2_' + lab) in SO2.files and np.isfinite(float(SO2['so2_' + lab])) else 1.0
    ex = r[:, 1] - L - r[:, 4] - r[:, 5] * f2; q = 5 * ex / r[:, 6]
    T1 = r[list(PL).index(1.07), 7]
    ok = np.isfinite(T1) and 280 < T1 < 380 and np.isfinite(q[PL >= 1.9]).any()
    yr = int(date[:4]) + (int(date[5:7]) - 1) / 12 + (int(date[8:10]) - 1) / 365
    rows.append((lab, yr, lat, sev, T1, q[PL == 1.99][0], q[PL == 2.6][0], q[PL == 3.0][0], ok, np.nanmax(p)))
print('segments %d, pass quality %d' % (len(rows), sum(r[8] for r in rows)))
print('\nper year and band: median vapor peak (ppm) [n] at 2.0 / 2.6 / 3.0 bar, median T(1.07 bar)')
Y = {}
for y in range(2008, 2013):
    for band, lo, hi in (('collar 60-75N', 60, 75), ('polar 75N+', 75, 91)):
        sel = [r for r in rows if r[8] and int(r[1]) == y and lo <= r[2] < hi]
        cell = []
        for j in (5, 6, 7):
            v = np.array([r[j] for r in sel], float); v = v[np.isfinite(v)]
            cell.append('%5.1f [%2d]' % (np.median(v), len(v)) if len(v) else '    . [ 0]')
        Tm = np.median([r[4] for r in sel]) if sel else np.nan
        print('  %d %-14s %s   T %5.0f K' % (y, band, ' '.join(cell), Tm)); Y[(y, band)] = sel
allq = lambda lo, hi: np.array([np.nanmean([r[6], r[7]]) if np.isfinite([r[6], r[7]]).any() else r[5] for r in rows if r[8] and lo <= r[2] < hi], float)
for band, lo, hi in (('collar', 60, 75), ('polar', 75, 91)):
    v = allq(lo, hi); v = v[np.isfinite(v)]
    print('2008-2012 %s: deepest-level vapor median %.1f ppm, IQR %.1f to %.1f, n %d' % (band, np.median(v), *np.percentile(v, [25, 75]), len(v)))
# figure
cP, cC = '#2a6fdb', '#e0702a'
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
for band, lo, hi, c, mk in (('collar 60-75°N', 60, 75, cC, 's'), ('polar 75°N and up', 75, 91, cP, 'o')):
    sel = [r for r in rows if r[8] and lo <= r[2] < hi]
    x = np.array([r[1] for r in sel]); q = np.array([np.nanmean([r[6], r[7]]) if np.isfinite([r[6], r[7]]).any() else r[5] for r in sel], float)
    hg = np.array([75 <= r[3] <= 95 for r in sel])
    ax[0].scatter(x[~hg], q[~hg], s=16, color=c, marker=mk, label=band, alpha=0.8, edgecolor='white', linewidth=0.4)
    ax[0].scatter(x[hg], q[hg], s=16, facecolor='none', edgecolor=c, marker=mk, linewidth=0.9)
    ax[1].scatter([r[2] for r in sel], [r[4] for r in sel], s=14, color=c, marker=mk, alpha=0.8, edgecolor='white', linewidth=0.4)
ax[0].scatter([], [], s=16, facecolor='none', edgecolor='k', label='hollow: HGA2, pointing removed')
ax[0].scatter([2007.0], [1.2], s=60, marker='*', color='k', label='3 Jan 2007, 86°N (this work)')
ax[0].axhline(0, color='#9a9a9a', lw=0.6); ax[0].set_ylim(-4, 12)
ax[0].plot([2006.3, 2008.0], [4, 4], color='k', lw=2.2, alpha=0.35); ax[0].plot([2008.9, 2012.5], [10, 10], color='k', lw=2.2, alpha=0.35)
ax[0].text(2006.35, 4.3, 'thesis mean, 2006-07', fontsize=7.5); ax[0].text(2008.95, 10.3, 'thesis peak near 43 km, late 2008 to mid 2012', fontsize=7.5)
ax[0].set_xlim(2006.2, 2013); ax[0].set_xlabel('year'); ax[0].set_ylabel('implied H2SO4 vapor peak (ppm)')
ax[0].set_title('(a) vapor below the clouds (mean of 2.6 and 3.0 bar, else 2.0 bar)', fontsize=9, loc='left'); ax[0].legend(frameon=False, fontsize=7.5, loc='lower right')
ax[1].axhline(350.5, color='k', ls='--', lw=0.8); ax[1].text(84, 352, 'VIRA, 1.07 bar', fontsize=7.5)
ax[1].set_xlabel('tangent latitude (°N)'); ax[1].set_ylabel('T at 1.07 bar (K)'); ax[1].set_title('(b) cloud-base temperature, 2008-2012', fontsize=9, loc='left')
fig.tight_layout(); fig.savefig(sys.argv[4], dpi=150)
np.save(sys.argv[4].replace('.png', '_rows.npy'), np.array(rows, dtype=object), allow_pickle=True)
