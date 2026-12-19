"""Figure for the small-molecule search: z (FWHM 2 km/s) per species and set, controls at the bottom.
Usage: python3 -I 04_figure.py results.json out.png"""
import sys, json
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

R = json.load(open(sys.argv[1]))
SETS = ['J22', 'J23', 'J25', 'A12', 'ACA', 'TP21', 'ACA21', 'TP16']
LAB = {'J22': 'JCMT\n2022', 'J23': 'JCMT\n2023', 'J25': 'JCMT\n2025', 'A12': 'ALMA 12 m\n2019', 'ACA': 'ACA\n2019',
       'TP21': 'ALMA TP\n2022', 'ACA21': 'ACA\n2022', 'TP16': 'ALMA TP\n2016'}
CTRL = ['SO2', 'HDO', 'SO', 'OCS', 'C18O']
SENS = {'J23', 'A12'}                                   # sets whose positive controls reach z >= 4
sp = []
for s in SETS:
    for m in R.get(s, {}):
        if m not in sp and m not in CTRL and m not in ('13CO', 'CO'):
            sp.append(m)
order = ['H2CO', 'CH3OH', 'HCOOH', 'CH3CHO', 'CH2CO']
sp = [m for m in order if m in sp] + sorted([m for m in sp if m not in order]) + [m for m in CTRL if any(m in R.get(s, {}) for s in SETS)]
Z = np.full((len(sp), len(SETS)), np.nan)
for j, s in enumerate(SETS):
    for i, m in enumerate(sp):
        x = R.get(s, {}).get(m, {}).get('fw2', {})
        if 'z' in x:
            Z[i, j] = x['z']
keep = np.isfinite(Z).any(1); Z = Z[keep]; sp = [m for m, k in zip(sp, keep) if k]
cmap = LinearSegmentedColormap.from_list('d', ['#f47230', '#eeeeee', '#257de0'])
fig, ax = plt.subplots(figsize=(8.2, 11))
im = ax.imshow(np.clip(Z, -6, 6), cmap=cmap, vmin=-6, vmax=6, aspect='auto')
for i in range(len(sp)):
    for j in range(len(SETS)):
        if np.isfinite(Z[i, j]):
            ax.text(j, i, f'{Z[i, j]:+.1f}', ha='center', va='center', fontsize=7, color='#14110f')
ax.set_xticks(range(len(SETS))); ax.set_xticklabels([LAB[s] + ('\ncontrols pass' if s in SENS else '') for s in SETS], fontsize=7)
ax.set_yticks(range(len(sp))); ax.set_yticklabels(sp, fontsize=8)
nctrl = sum(m in CTRL for m in sp)
ax.axhline(len(sp) - nctrl - 0.5, color='#14110f', lw=1)
ax.axhline(4.5, color='#14110f', lw=0.6, ls=':')
cb = fig.colorbar(im, ax=ax, shrink=0.5, pad=0.02); cb.set_label('z (absorption positive), FWHM 2 km/s', fontsize=8)
ax.set_title('Millimetre search for small molecules in public Venus spectra\n'
             'Top 5 rows: formaldehyde family. Bottom rows: positive controls (known Venus gases).\n'
             'Blank: no catalogued line in that set. A detection needs z >= 4 in a set whose controls pass.', fontsize=9)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=130)
