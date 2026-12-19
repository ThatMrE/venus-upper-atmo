"""Figure for Amendment 3B: TP21 spectrum without baseline subtraction near HDO 225.897 and H2CO 225.698 GHz.
Usage: python3 -I 09_tp21_figure.py org_spectra_tp21raw.npz out.png"""
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z = np.load(sys.argv[1]); f, y = z['TP21RAW_f'], z['TP21RAW_y']
C = 299792.458
fig, ax = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
for a, (nu0, lab) in zip(ax, [(225896.72, 'HDO 225.897 GHz (positive control)'), (225697.775, 'H2CO 225.698 GHz (formaldehyde)')]):
    v = (nu0 - f) / nu0 * C; m = np.abs(v) < 40
    vv, yy = v[m], y[m]; out = np.abs(vv) > 5
    p = np.polyfit(vv[out], yy[out], 3); r = (yy - np.polyval(p, vv)) * 1e3
    a.plot(vv, r, color='#8a8a8a', lw=0.8)
    k = 9; sm = np.convolve(r, np.ones(k) / k, mode='same'); a.plot(vv[k:-k], sm[k:-k], color='#1f6fb2', lw=1.8)
    a.axvspan(-2.5, 2.5, color='#e9e9e9', lw=0); a.axhline(0, color='#bbbbbb', lw=0.8)
    a.set_title(lab, fontsize=10, loc='left'); a.set_xlabel('Venus-frame velocity (km/s)')
    a.spines[['top', 'right']].set_visible(False)
ax[0].set_ylabel('line to continuum (x 1e-3), cubic removed')
fig.suptitle('ALMA total power 2021, recalibrated without baseline subtraction. Grey band: line centre. '
             'HDO z = +3.6 (needs 4), formaldehyde z = -0.5', fontsize=10, x=0.01, ha='left')
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=150)
