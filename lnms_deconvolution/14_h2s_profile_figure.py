"""Figure: H2S-equivalent mixing ratio from mass 34 against altitude (70 eV scans with CO2 > 50k counts).
Usage: python3 -I 14_h2s_profile_figure.py h2s_mixing_ratio.json out.png"""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open(sys.argv[1])); t = [p for p in r['profile'] if p['co2'] > 5e4]
C = {'above clog': '#2a6fdb', 'clog': '#b0b0b0', 'after clog': '#d9822b'}
fig, ax = plt.subplots(figsize=(6.4, 6.0), dpi=200)
for reg, lab in [('above clog', 'Inlet open, in and above the clouds'), ('clog', 'Inlet clogging (48 to 50 km)'), ('after clog', 'Inlet reopened, below 26 km')]:
    q = [p for p in t if p['regime'] == reg and p['ppm'] > 0]
    if not q: continue
    a = np.array([p['alt'] for p in q]); v = np.array([p['ppm'] for p in q])
    lo = v - np.array([max(p['ppm_lo'], 0.3) for p in q]); hi = np.array([p['ppm_hi'] for p in q]) - v
    ax.errorbar(v, a, xerr=[lo, hi], fmt='o', ms=6, color=C[reg], ecolor=C[reg], elinewidth=1.5, capsize=0, label=lab, zorder=3)
x0 = r['above_mean_ppm']; e = r['excess_51_ppm']; e95 = r['excess_51_ppm_95']
ax.plot([x0 + e95[0], x0 + e95[1]], [52.4, 52.4], color='#7a3fb0', lw=4, solid_capstyle='round', zorder=2)
ax.plot([x0 + e], [52.4], 'D', color='#7a3fb0', ms=6, zorder=3, label='Release refit at 51.3 km: scans above + excess (95%), drawn at 52.4 km')
ax.axvspan(0.001, 0.035, color='#e8e8e8', zorder=0)
ax.text(0.0012, 60.5, 'Models and\ncloud-top limit\n(tens of ppb)', fontsize=8, color='#555555', va='top')
ax.axhspan(47.5, 50.5, color='#f3f3f3', zorder=0)
ax.set_xscale('log'); ax.set_xlim(0.001, 3000); ax.set_ylim(0, 63)
ax.set_xlabel('H2S-equivalent mixing ratio from mass 34 (ppm)'); ax.set_ylabel('Altitude (km)')
ax.grid(axis='x', which='major', color='#dddddd', lw=0.6); ax.spines[['top', 'right']].set_visible(False)
ax.legend(loc='lower left', fontsize=7.5, frameon=False)
ax.set_title('Pioneer Venus mass 34 read as hydrogen sulfide', fontsize=10, loc='left')
fig.tight_layout(); fig.savefig(sys.argv[2])
