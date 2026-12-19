"""Figure for 05_so2_shift_model.py (Kc = 1e4 cases). Usage: python3 -I 07_so2_shift_figure.py profiles.npz fig.png"""
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = np.load(sys.argv[1]); z = d['z']
ink, ink2 = '#191919', '#666666'
C = [('PHOTO_only_Kc_1ep04', 'cloud-top photochemistry only', '#8a8a8a'),
     ('LIGHT_Kc_1ep04', 'light-driven S disproportionation', '#f47230'),
     ('STORE_R0_300_ppm_Kc_1ep04', 'ammonium-salt storage (SO₂ same as green)', '#257de0'),
     ('STORE-dry_R0_300_ppm_Kc_1ep04', 'water-free storage (dust, polymer)', '#00b894')]
fig = plt.figure(figsize=(12.5, 5.4)); gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.35])
a0 = fig.add_subplot(gs[0]); a1 = fig.add_subplot(gs[1], sharey=a0); a2 = fig.add_subplot(gs[2])
for key, lab, col in C:
    X, W, R = d[key]
    a0.plot(np.clip(X * 1e6, 1e-3, None), z, color=col, lw=2, label=lab)
    a1.plot(np.clip(W * 1e6, 1e-3, None), z, color=col, lw=2, ls='--' if 'STORE-dry' in key else '-')
for zz, v, t in [(52, 65, 'Vega 2'), (57, 10, 'Venera 14'), (62, 0.4, 'Venera 15'), (70, 0.15, 'cloud top')]:
    a0.plot(v, zz, 'o', ms=8, mfc='white', mec=ink, mew=1.5, zorder=5)
    a0.annotate(t, (v, zz), (8, -3), textcoords='offset points', fontsize=8.5, color=ink, bbox=dict(fc='white', ec='none', pad=1))
a1.fill_betweenx([69, 71], 1, 3, color='#191919', alpha=0.25, lw=0); a1.text(3.4, 70, 'observed 1 to 3 ppm', fontsize=8.5, color=ink, va='center')
for a in (a0, a1): a.axhspan(48, 70, color='#f1f1f1', zorder=0)
a0.text(1.2e-3, 69.3, 'cloud layer', fontsize=8.5, color=ink2, va='top')
for a, t in ((a0, 'SO₂ (ppm)'), (a1, 'H₂O vapour (ppm)')):
    a.set_xscale('log'); a.set_xlabel(t, color=ink); a.grid(color='#e5e5e5', lw=0.6); a.set_ylim(40, 80)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.tick_params(colors=ink2)
a0.set_xlim(1e-3, 400); a1.set_xlim(1e-2, 60); a0.set_ylabel('Altitude (km)', color=ink); plt.setp(a1.get_yticklabels(), visible=False)
a0.legend(loc='lower left', fontsize=8, frameon=False)
a0.set_title('A. SO₂ profile per sink', loc='left', fontsize=11, color=ink)
a1.set_title('B. Water each sink leaves', loc='left', fontsize=11, color=ink)
T = [('T_LIGHT_deep_H2O_-20pct_for_20_yr', 'light route: deep water −20%', '#f47230', '-'),
     ('T_LIGHT_sunlight_-20pct_for_20_yr', 'light route: sunlight −20%', '#f47230', ':'),
     ('T_DRY_reagent_-20pct_for_20_yr', 'storage: reagent −20%', '#00b894', '-'),
     ('T_DRY_deep_H2O_-20pct_for_20_yr', 'storage: deep water −20%', '#00b894', ':'),
     ('T_PHOTO_deep_SO2_p20pct_for_20_yr', 'photochemistry only: deep SO₂ +20%', '#8a8a8a', '-')]
for key, lab, col, ls in T:
    a = d[key]; base = a[a[:, 0] < 10][-1, 3]
    a2.plot(a[:, 0], a[:, 3] / base, color=col, lw=2, ls=ls, label=lab)
a2.axvspan(10, 30, color='#f1f1f1', zorder=0); a2.text(20, 0.84, 'forcing on', ha='center', fontsize=8.5, color=ink2)
a2.set_xlabel('Years', color=ink); a2.set_ylabel('Cloud-top SO₂ (70 km) / starting value', color=ink)
a2.set_ylim(0.8, 2.1); a2.set_xlim(5, 60); a2.grid(color='#e5e5e5', lw=0.6)
for s in ('top', 'right'): a2.spines[s].set_visible(False)
a2.tick_params(colors=ink2); a2.legend(loc='center left', bbox_to_anchor=(0.5, 0.52), fontsize=8, frameon=False)
a2.set_title('C. How cloud-top SO₂ shifts when one input changes', loc='left', fontsize=11, color=ink)
fig.text(0.01, 0.005, 'Post hoc 1D model (so2_budget/05_so2_shift_model.py), cloud mixing 1e4 cm²/s. Each sink tuned to the four SO₂ points. Acid rain returns its water at 46 km.',
         fontsize=7.5, color=ink2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(sys.argv[2], dpi=200)
