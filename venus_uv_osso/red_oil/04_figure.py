"""Figure for the red-oil UV test. Usage: python3 -I 04_figure.py results_redoil.json results_exploratory_320nm.json out.png"""
import sys, json
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = json.load(open(sys.argv[1])); E = json.load(open(sys.argv[2]))
wl = np.array(R['wl']); m = (wl >= 310) & (wl <= 690)
fig, ax = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw=dict(width_ratios=[1.25, 1]))
sty = [('Perez-Hoyos 2018 absorber (MESSENGER-derived)', 'Venus absorber (Perez-Hoyos 2018)', '#222222', '-', 2.4),
       ('FeCl3, 12.2 M HCl', 'FeCl3 in 12.2 M HCl', '#1f6fb2', '-', 2.0),
       ('red oil: HCHO, 60 min at 120 C, 85% H2SO4', 'red oil from formaldehyde', '#b5541c', '-', 2.0),
       ('glucose products, initial (pink)', 'glucose products, fresh', '#d9a0c0', '--', 1.6),
       ('glucose products, 1 h at 60 C', 'glucose products, 1 h', '#a0607f', '--', 1.6),
       ('glucose products, 5 h at 60 C', 'glucose products, 5 h', '#5c2d48', '--', 1.6)]
for k, lab, c, ls, lw in sty:
    s = np.array(R['shapes'][k]); s = s / s[m].max()
    ax[0].plot(wl[m], s[m], ls, color=c, lw=lw, label=lab)
ax[0].set_xlabel('wavelength (nm)'); ax[0].set_ylabel('absorption, scaled to peak in 310 to 690 nm')
ax[0].legend(frameon=False, fontsize=8.5); ax[0].spines[['top', 'right']].set_visible(False)
ax[0].set_title('Shapes compared (lab curves digitized from Spacek et al. 2025)', fontsize=10, loc='left')
rows = [('no absorber', R['layered']['no absorber']['upper']['rms'], '#bbbbbb')]
for k, lab, c, _, _ in sty:
    rows.append((lab, min(v['rms'] for v in R['layered'][k].values()), c))
rows.append(('FeCl3 + SO2 (exploratory)', E['so2'], '#7aa6d1'))
rows = rows[::-1]
ax[1].barh(range(len(rows)), [r[1] for r in rows], color=[r[2] for r in rows], height=0.6)
for i, r in enumerate(rows): ax[1].text(r[1] + 0.003, i, f'{r[1]:.3f}', va='center', fontsize=8.5, color='#333333')
ax[1].set_yticks(range(len(rows))); ax[1].set_yticklabels([r[0] for r in rows], fontsize=8.5)
ax[1].axvline(R['fecl3_best_rms'], color='#1f6fb2', lw=0.8, ls=':')
ax[1].set_xlabel('misfit to MESSENGER Venus spectrum, rms in ln(I/F) (lower is better)')
ax[1].set_title('Layered cloud model, best placement', fontsize=10, loc='left')
ax[1].spines[['top', 'right']].set_visible(False); ax[1].set_xlim(0, 0.21)
fig.tight_layout(); fig.savefig(sys.argv[3], dpi=150)
