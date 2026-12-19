"""Figure for the OSSO search. Usage: python3 -I 05_osso_figure.py results_osso_template.json out.png"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
O = json.load(open(sys.argv[1]))
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.4)); cO, cS, cG = '#e0702a', '#2a6fdb', '#3a3a3a'
for m, c in (('cis-OSSO', cO), ('SO', cS)):
    ax[0].step(O[m]['stack_v'], np.array(O[m]['stack_Neff']) / 1e14, where='mid', color=c, lw=1, label='%s, %d lines stacked' % (m, O[m]['fw1.0']['lines_used']))
    ax[1].plot(O[m]['scan_u'], O[m]['scan_snr'], color=c, lw=1.2, label=m)
ax[0].axvline(0, color='#9a9a9a', lw=0.6); ax[0].axhline(0, color='#9a9a9a', lw=0.6)
ax[0].set_xlabel('velocity from each catalogued line (km/s)'); ax[0].set_ylabel('absorption, N x contrast (1e14 per cm²)')
ax[0].set_title('(a) stacked spectra, continuum-weighted', fontsize=9, loc='left'); ax[0].legend(frameon=False, fontsize=7.5, loc='upper left')
for y in (3, -3): ax[1].axhline(y, color=cG, ls=':', lw=0.8)
ax[1].axvline(0, color='#9a9a9a', lw=0.6); ax[1].set_ylim(-5, 5)
ax[1].set_xlabel('trial shift of the whole line set (km/s)'); ax[1].set_ylabel('matched-filter SNR (absorption positive)')
ax[1].set_title('(b) the true position (0) is not special', fontsize=9, loc='left'); ax[1].legend(frameon=False, fontsize=7.5, loc='lower left')
L = O['cis-OSSO']['N_limit_by_contrast']; Ls = O['SO']['N_limit_by_contrast']
y = [3, 2, 1, 0]
ax[2].barh(3, max(L.values()) - min(L.values()), left=min(L.values()), height=0.45, color=cO, alpha=0.85)
ax[2].text(max(L.values()) * 1.3, 3, 'OSSO 3σ limit (this work)', va='center', fontsize=7.5)
ax[2].scatter([4e16], [2.3], marker='D', color=cG); ax[2].text(4e16 / 1.5, 2.3, 'needed to be the UV absorber', fontsize=7.5, ha='right', va='center')
ax[2].scatter([4e16 / 190], [2.0], marker='o', color=cG); ax[2].text(4e16 / 190 * 1.4, 2.0, 'photochemical model', fontsize=7.5, va='center')
ax[2].barh(1, max(Ls.values()) - min(Ls.values()), left=min(Ls.values()), height=0.45, color=cS, alpha=0.85)
ax[2].text(max(Ls.values()) * 1.3, 1, 'SO 3σ limit (this work)', va='center', fontsize=7.5)
ax[2].plot([2.0e13, 8.9e14], [0.2, 0.2], color=cS, lw=3, alpha=0.5); ax[2].text(2.0e13, -0.1, 'SO seen by JCMT above 84 km (0.7 to 31 ppb)', fontsize=7.5)
ax[2].set_xscale('log'); ax[2].set_xlim(1e13, 3e17); ax[2].set_ylim(-0.6, 3.6); ax[2].set_yticks([])
ax[2].set_xlabel('column (per cm²)'); ax[2].set_title('(c) limits against what was expected', fontsize=9, loc='left'); ax[2].spines['left'].set_visible(False)
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=150)
