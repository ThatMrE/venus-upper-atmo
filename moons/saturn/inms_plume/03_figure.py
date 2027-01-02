"""Figure: Enceladus plume ratios against Waite et al. 2017, and the wall-made H2 test.
Usage: python3 -I 03_figure.py   (reads results/*.json, writes inms_plume.png)"""
import json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
J = lambda f: json.load(open('results/' + f))
o, c21 = J('E21_osnb.json'), J('E21_csn.json')
INK, MUTED, OURS, GRID = '#1f1f1f', '#6b6b6b', '#2a5db0', '#e6e6e6'
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw=dict(width_ratios=[1.1, 1]))
# left: three ratios vs Waite ranges
rows = [('H2 / H2O\n(open source, E21)', o['H2_over_H2O'], o['H2_over_H2O_p16_p84'], (0.004, 0.014)),
        ('CO2 / H2O\n(open source, E21)', o['CO2_over_H2O'], o['CO2_over_H2O_p16_p84'], (0.003, 0.008)),
        ('CH4 / H2O\n(closed source, E21)', c21['base']['CH4']['mixing_ratio'], c21['base']['CH4']['p16_p84'], (0.001, 0.003))]
a = ax[0]
for i, (lab, v, (lo, hi), (wl, wh)) in enumerate(rows):
    y = len(rows) - 1 - i
    a.barh(y, (wh - wl) * 100, left=wl * 100, height=0.5, color=GRID, edgecolor='#b5b5b5', lw=1)
    a.plot([lo * 100, hi * 100], [y, y], color=OURS, lw=2, solid_capstyle='round')
    a.plot(v * 100, y, 'o', color=OURS, ms=8, mec='white', mew=2)
    a.text(max(hi, wh) * 100 + 0.05, y, f'{v*100:.2f}%', va='center', color=INK, fontsize=9)
a.set_yticks(range(len(rows))); a.set_yticklabels([r[0] for r in rows][::-1], fontsize=9)
a.set_xlabel('mixing ratio relative to H2O (%)', fontsize=9); a.set_xlim(0, 2.1)
a.set_title('This reanalysis (dot, 68% range) vs Waite 2017 (grey band)', fontsize=9.5, loc='left', color=INK)
for s in ('top', 'right'): a.spines[s].set_visible(False)
a.grid(axis='x', color=GRID, lw=0.6); a.set_axisbelow(True)
# right: H2/H2O by source and flyby
b = ax[1]
items = [('E21 open', o['H2_over_H2O'], o['H2_over_H2O_p16_p84'])] + \
        [(f'{f} closed', J(f'{f}_csn.json')['base']['H2']['mixing_ratio'], J(f'{f}_csn.json')['base']['H2']['p16_p84'])
         for f in ('E21', 'E14', 'E17', 'E18')]
for i, (lab, v, (lo, hi)) in enumerate(items):
    col = OURS if i == 0 else MUTED
    b.plot([i, i], [lo * 100, hi * 100], color=col, lw=2); b.plot(i, v * 100, 'o', color=col, ms=8, mec='white', mew=2)
    b.text(i, hi * 100 + 0.4, f'{v*100:.1f}%', ha='center', fontsize=8.5, color=INK)
b.set_xticks(range(len(items))); b.set_xticklabels([x[0] for x in items], fontsize=8.5)
b.set_ylabel('H2 / H2O (%)', fontsize=9); b.set_ylim(0, 15)
b.set_title('Closed source reads more H2: made on the walls', fontsize=9.5, loc='left', color=INK)
for s in ('top', 'right'): b.spines[s].set_visible(False)
b.grid(axis='y', color=GRID, lw=0.6); b.set_axisbelow(True)
fig.tight_layout(); fig.savefig('inms_plume.png', dpi=200); print('saved')
