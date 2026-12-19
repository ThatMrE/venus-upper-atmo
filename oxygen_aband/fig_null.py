"""Figure for Amendment 22: combined Venus O2 fit at trial velocities (null scan). Usage: python3 -I fig_null.py out"""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = json.load(open(os.path.join(sys.argv[1], 'o2_aband_validate.json')))
v = np.array(d['null']['trial_v']); f = np.array(d['null']['f']); se = d['null']['sigma_emp']
fig, ax = plt.subplots(figsize=(8, 4))
ax.axhspan(-2 * se, 2 * se, color='#d9d9d9', lw=0, label='2 sigma from the scan (%.0f ppm)' % (2 * se))
ax.plot(v[v < 0], f[v < 0], color='#257de0', lw=2); ax.plot(v[v > 0], f[v > 0], color='#257de0', lw=2, label='fitted O2 at trial velocity')
ax.axhline(0.3, color='#f47230', lw=2, ls='--', label='1983 limit (0.3 ppm)')
ax.axvspan(-8, 8, color='white', zorder=3); ax.axvspan(d['v_ven_mean'] - 8, d['v_ven_mean'] + 8, color='white', zorder=3)
ax.text(3, ax.get_ylim()[1] * 0.95, 'Earth\nlines', ha='center', va='top', zorder=4, fontsize=9)
ax.text(d['v_ven_mean'] - 3, ax.get_ylim()[1] * 0.95, 'Venus\n(not read)', ha='center', va='top', zorder=4, fontsize=9)
ax.set_xlabel('trial velocity (km/s)'); ax.set_ylabel('fitted O2 above 70 km (ppm)')
ax.set_title('ESPRESSO 2018, 17 spectra: scatter at wrong velocities sets the noise')
ax.legend(fontsize=8, loc='lower right', frameon=False)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(sys.argv[1], 'o2_null_scan.png'), dpi=150)
