"""Figure for the SOIR gas-phase search: x(D)/sd(null) against template shift D, one panel per species.
Usage: python3 -I 06_soir_figure.py soir_gas.json out.png"""
import sys, json
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
R = json.load(open(sys.argv[1]))['results']
order = ['HCl', 'H2CO', 'CH4', 'C2H6', 'C2H4', 'CH3Cl', 'C2H2', 'HCN', 'H2S', 'OCS', 'NH3', 'PH3']
fig, axs = plt.subplots(3, 4, figsize=(12, 7.5), sharex=True, sharey=True)
for ax, sp in zip(axs.ravel(), order):
    r = R[sp]; c = np.array(r['null_curve']); sd = r['sd_null']
    o = np.argsort(c[:, 0]); D, z = c[o, 0], c[o, 1] / sd
    nul = np.abs(D) >= 0.8 - 1e-9
    ax.axhspan(-3, 3, color='#e9e9e9', lw=0)
    ax.plot(D[nul & (D < 0)], z[nul & (D < 0)], color='#8a8a8a', lw=1.2)
    ax.plot(D[nul & (D > 0)], z[nul & (D > 0)], color='#8a8a8a', lw=1.2)
    col = '#1f6fb2' if sp != 'HCl' else '#b5541c'
    ax.plot([0], [r['z']], 'o', ms=8, color=col, mec='white', mew=2)
    ax.axhline(0, color='#bbbbbb', lw=0.8)
    ax.set_title(f"{sp}{'  (control)' if sp == 'HCl' else ''}   z = {r['z']:+.1f}", fontsize=10, loc='left')
    ax.spines[['top', 'right']].set_visible(False)
for ax in axs[-1]: ax.set_xlabel('template shift D (cm$^{-1}$)')
for ax in axs[:, 0]: ax.set_ylabel('fit / null sd')
fig.suptitle('SOIR 70 to 100 km, 3.0 to 3.9 um: matched line fit at the true position (dot) vs shifted templates (grey).\n'
             'Grey band: |z| < 3. Only the HCl control stands out.', fontsize=10.5, x=0.01, ha='left')
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=150)
