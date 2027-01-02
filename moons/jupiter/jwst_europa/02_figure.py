"""Figure: off-disk 2.60-2.80 micron spectra with the fitted PSG H2O model (J2a Enceladus, J2b Europa).
Usage: python3 -I 02_figure.py <cube_dir>   (writes jwst_plume.png)"""
import sys, os, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '01_tests.py')).read()
g = {'__file__': os.path.join(HERE, '01_tests.py')}; sys.argv = ['x', sys.argv[1], os.path.join(HERE, 'horizons.json'), '/dev/null']
exec(compile(src[:src.index('# ---------- J0 controls')], '01_tests', 'exec'), g)
exec(compile(src[src.index('def offdisk'):src.index('def plume_stat')], '01_tests', 'exec'), g)
INK, MODEL, DATA, GRID = '#1f1f1f', '#c2410c', '#6b6b6b', '#e6e6e6'
fig, ax = plt.subplots(2, 1, figsize=(9, 5.6), sharex=True)
res = json.load(open(os.path.join(HERE, 'results', 'jwst_tests.json')))
for a, t, rule, key in [(ax[0], 'Enceladus', lambda r, rad: r > 3, 'J2a_Enceladus_H2O'),
                        (ax[1], 'Europa', lambda r, rad: r > 1.2 * rad, 'J2b_Europa_H2O')]:
    wav, sp, n, pix, rad = g['offdisk'](t, rule)
    pw, pf = g['psg'](t); tm = np.interp(wav, pw, pf, left=0, right=0)
    m = (wav >= 2.60) & (wav <= 2.80) & np.isfinite(sp)
    x = wav[m] - 2.70
    A = np.vstack([tm[m], x ** 0, x, x ** 2, x ** 3]).T
    c, *_ = np.linalg.lstsq(A, sp[m], rcond=None)
    cont = A[:, 1:] @ c[1:]
    a.plot(wav[m], (sp[m] - cont) / 1e3, color=DATA, lw=0.7, label='off-disk spectrum minus cubic continuum')
    a.plot(wav[m], c[0] * tm[m] / 1e3, color=MODEL, lw=1.4, label='fitted PSG H2O fluorescence model')
    r = res[key]
    a.set_title(f"{t}: template SNR {r['snr']:.1f}, p = {r['p']:.3f} ({r['n_surrogates']} shifted-template positions)",
                fontsize=9.5, loc='left', color=INK)
    a.set_ylabel('summed MJy/sr (x1000)', fontsize=9)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.grid(color=GRID, lw=0.6); a.set_axisbelow(True)
ax[0].legend(fontsize=8.5, frameon=False, loc='upper right')
ax[1].set_xlabel('wavelength (micron)', fontsize=9)
L = res['J2b_limit']['Q_limit_kg_s']
ax[1].text(0.01, 0.06, f'3-sigma limit on a Europa plume (23 Nov 2022): Q < {L:.0f} kg/s', transform=ax[1].transAxes,
           fontsize=9, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'jwst_plume.png'), dpi=200); print('saved')
