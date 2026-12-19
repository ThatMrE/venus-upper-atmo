"""Figure for 02_slow_mixing_model.py. Usage: python3 -I 03_slow_mixing_figure.py slow_mixing_model_profiles.npz fig.png"""
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = np.load(sys.argv[1]); z = d['z']
cases = [('K1e+03', 'slow, 1e3', '#257de0'), ('K1e+04', 'medium, 1e4', '#f47230'), ('K1e+05', 'fast, 1e5', '#00b894')]
ink, ink2 = '#191919', '#666666'
fig, ax = plt.subplots(1, 2, figsize=(9, 5.2), sharey=True)
for key, lab, col in cases:
    u = d[key]
    ax[0].plot(np.clip(u[0], 1e-4, None), z, color=col, lw=2, label='cloud mixing ' + lab + ' cm²/s')
    ax[1].plot(np.clip(u[2], 1e-4, None), z, color=col, lw=2)
obs = [(52, 65, 'Vega 2'), (57, 10, 'Venera 14'), (62, 0.4, 'Venera 15'), (70, 0.15, 'cloud top')]
for zz, v, t in obs:
    ax[0].plot(v, zz, 'o', ms=8, mfc='white', mec=ink, mew=1.5, zorder=5); ax[0].annotate(t, (v, zz), (-10, 6), textcoords='offset points', ha='right', fontsize=9, color=ink, bbox=dict(fc='white', ec='none', pad=1))
ax[0].errorbar([0.4], [62], xerr=[[0.1], [1.6]], fmt='none', ecolor=ink2, lw=1)
ax[0].errorbar([0.15], [70], xerr=[[0.13], [0.25]], fmt='none', ecolor=ink2, lw=1)
ax[1].axvline(3, color=ink2, ls='--', lw=1); ax[1].text(4, 43, 'O₂ upper limit above\nthe clouds (3 ppm)', fontsize=9, color=ink2)
ax[1].axhspan(48, 70, color='#eeeeee', zorder=0); ax[0].axhspan(48, 70, color='#eeeeee', zorder=0)
ax[0].text(2e-4, 69, 'cloud layer', fontsize=9, color=ink2, va='top')
for a, t in zip(ax, ('SO₂ (ppm)', 'O₂ (ppm)')):
    a.set_xscale('log'); a.set_xlabel(t, color=ink); a.set_ylim(40, 80); a.grid(color='#e5e5e5', lw=0.6)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.tick_params(colors=ink2)
ax[0].set_xlim(1e-4, 500); ax[1].set_xlim(1e-4, 1e5); ax[0].set_ylabel('Altitude (km)', color=ink)
ax[0].legend(loc='lower left', fontsize=8.5, frameon=False)
ax[0].set_title('SO₂ removed by O₂ in the droplets', fontsize=11, color=ink, loc='left')
ax[1].set_title('The O₂ this needs above the clouds', fontsize=11, color=ink, loc='left')
fig.text(0.01, 0.005, 'Post hoc 1D model (so2_budget/02_slow_mixing_model.py). Every O₂ molecule made above 47 km is allowed to oxidize SO₂; rate constant fitted per case.',
         fontsize=7.5, color=ink2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(sys.argv[2], dpi=200)
