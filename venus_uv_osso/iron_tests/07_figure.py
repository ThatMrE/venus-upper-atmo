"""Figure for Amendment 5. Usage: python3 -I 07_figure.py min_iron.json recycling.json probe_prediction.json out.png"""
import sys, json
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
M = json.load(open(sys.argv[1])); Rc = json.load(open(sys.argv[2])); P = json.load(open(sys.argv[3]))
fig, ax = plt.subplots(1, 3, figsize=(17, 6), gridspec_kw=dict(width_ratios=[1.35, 0.8, 0.85]))
a = ax[0]; sp = sorted(M['species'], key=lambda o: o['N_min'])
y = np.arange(len(sp))[::-1]
for yi, o in zip(y, sp):
    ub = 'upper bound' in o['basis']
    a.barh(yi, o['N_min'], left=1e13, color='#e8a87c' if ub else '#3a6ea5', height=0.6)
a.set_yticks(y); a.set_yticklabels([o['species'] for o in sp], fontsize=7.5); a.set_xscale('log'); a.set_xlim(1e13, 1e19)
a.axvspan(1e13, 1e14, color='#5a9e6f', alpha=0.15); a.text(3.2e13, y[-1] - 1.1, 'best steady\nsupply', ha='center', fontsize=8, color='#2f5e3d')
a.axvline(1e15, color='#c8553d', ls='--', lw=1.2); a.text(1.1e15, y[-1] - 0.9, 'kill line 1e15', fontsize=8, color='#7a2e20')
a.set_xlabel('Minimum iron column to make the 365 nm absorption (Fe/cm$^2$)')
a.set_title('(1) H2: no iron species gets under 1e15\n(blue: measured at 365 nm; orange: band-maximum upper bound)', fontsize=9.5, loc='left')
a.set_ylim(-1.6, len(sp))
b = ax[1]; g = Rc['grid']
for j, bc in enumerate(['sink', 'settling', 0.01, 0.1]):
    v = [x['tau_eff_cloud_yr'] for x in g if x['surface'] == bc]
    b.scatter(np.full(len(v), j) + np.random.default_rng(j).uniform(-0.15, 0.15, len(v)), v, s=10, color='#3a6ea5', alpha=0.6)
b.axhline(Rc['needed_yr'], color='#c8553d', lw=1.5); b.text(-0.4, Rc['needed_yr'] * 1.3, 'needed: %.0f yr' % Rc['needed_yr'], fontsize=8, color='#7a2e20')
b.axhline(Rc['needed_yr'] / 10, color='#c8553d', ls='--', lw=1); b.text(-0.4, Rc['needed_yr'] / 10 * 1.3, 'kill line: 28 yr', fontsize=8, color='#7a2e20')
b.set_yscale('log'); b.set_xticks(range(4)); b.set_xticklabels(['perfect\nsink', 'settling\nonly', 'v_dep\n0.01 cm/s', 'v_dep\n0.1 cm/s'], fontsize=8)
b.set_ylabel('Effective in-cloud residence (yr)'); b.set_ylim(0.1, 1e3)
b.set_title('(3) H1: recycling holds iron in the\ncloud for 0.2 to 18 yr, not centuries', fontsize=9.5, loc='left')
c = ax[2]
groups = [('iron absorber', ['iron absorber low', 'iron absorber high'], '#3a6ea5'), ('supply-limited', ['supply-limited'], '#5a9e6f')]
for j, (lab, keys, col) in enumerate(groups):
    v = [P[f'{k}, {L} mg/m3']['Fe_per_S'] for k in keys for L in (0.3, 1.0, 3.0)]
    c.plot([j, j], [min(v), max(v)], color=col, lw=10, solid_capstyle='butt')
c.plot([2, 2], [2.0 - 1.1, 2.0 + 1.1], color='#8a5a9e', lw=10, solid_capstyle='butt')
c.set_xticks(range(3)); c.set_xticklabels(['iron absorber\n57-70 km (pred.)', 'supply-limited\n57-70 km (pred.)', 'Mogul et al. 2027\n48-51 km (reported)'], fontsize=8)
c.set_yscale('log'); c.set_ylim(1e-6, 10); c.set_xlim(-0.6, 2.6); c.set_ylabel('Fe / S atom ratio in cloud particles')
c.axhline(1e-4, color='#555', ls=':', lw=1); c.text(-0.5, 1.3e-4, 'probe must reach about 1e-4', fontsize=8)
c.set_title('(6) What a probe must measure', fontsize=9.5, loc='left')
for x in ax: x.grid(alpha=0.25)
plt.tight_layout(); plt.savefig(sys.argv[4], dpi=200)
