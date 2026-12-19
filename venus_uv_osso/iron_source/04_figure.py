"""Figure for Amendment 4: (a) steady Fe column each source can hold, vs required; (b) Jiang 2024 spectra vs FeCl3.
Usage: python3 -I 04_figure.py budget.json results_jiang.json refl.npz out.png"""
import sys, json
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B = json.load(open(sys.argv[1])); J = json.load(open(sys.argv[2])); OUT = sys.argv[4]
YR = 3.156e7
fig, ax = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw=dict(width_ratios=[1.05, 1]))
a = ax[0]
rows = [('Meteoric dust, all Fe\n(31 t/day, Carrillo-Sanchez 2020)', B['meteoric']['column_at_tau_1yr'], None),
        ('Volcanic ash, Lefevre plume odds\n(median, 95th pct)', B['volcanic']['lefevre']['mean_flux_median_per_cm2_yr'], B['volcanic']['lefevre']['mean_flux_p95_per_cm2_yr']),
        ('Volcanic ash, every explosive\neruption reaches cloud (bound)', B['volcanic']['bound']['mean_flux_median_per_cm2_yr'], B['volcanic']['bound']['mean_flux_p95_per_cm2_yr']),
        ('Same, 10 km3/yr volcanism', B['volcanic']['bound_10km3']['mean_flux_median_per_cm2_yr'], B['volcanic']['bound_10km3']['mean_flux_p95_per_cm2_yr']),
        ('FeCl3 vapour off hematite\n(JANAF, 740 K)', B['gas']['FeCl3']['column_tau_1yr'], None),
        ('FeCl2 vapour, magnetite-hematite\nbuffer (JANAF, 740 K)', B['gas']['FeCl2 (Fe3O4 + 2HCl = FeCl2 + Fe2O3 + H2O)']['column_tau_1yr'], None)]
y = np.arange(len(rows))[::-1]
for yi, (lab, v, hi) in zip(y, rows):
    a.barh(yi, v, color='#3a6ea5', height=0.55, left=1e9)
    if hi: a.plot([v, hi], [yi, yi], color='#1f3b5c', lw=1.5); a.plot(hi, yi, '|', color='#1f3b5c', ms=10)
a.axvspan(1e16, 1e17, color='#c8553d', alpha=0.18); a.text(3e16, y[-1] - 0.75, 'needed by the\nUV iron fits', ha='center', va='top', fontsize=9, color='#7a2e20')
a.set_xscale('log'); a.set_xlim(1e9, 1e18); a.set_yticks(y); a.set_yticklabels([r[0] for r in rows], fontsize=8.5)
a.set_ylim(-1.6, len(rows) - 0.4)
a.set_xlabel('Steady iron column in the cloud deck with a 1-year residence (Fe atoms / cm$^2$)')
a.set_title('(a) Every source falls short of what the absorber fits need', fontsize=10.5, loc='left')
a.grid(axis='x', alpha=0.3)
b = ax[1]; wl = np.array(J['wl']); d = np.load(sys.argv[3]); m = (wl > 300) & (wl < 700)
sh = J['shapes']
def nz(v): v = np.array(v); return v / v[m].max() if v[m].max() > 0 else v
b.plot(wl[m], nz(sh['FeCl3, 12.2 M HCl'])[m], color='#222', lw=2, label='FeCl3 in 12.2 M HCl (rms %.3f)' % J['fecl3_best_rms'])
cols = ['#3a6ea5', '#7fb0dd', '#c8553d', '#e8a87c']
for c, k in zip(cols, ['dissolved Fe(III), 74 wt% H2SO4 (C2-1)', 'dissolved Fe(III), 84 wt% H2SO4 (C4-1)',
                       'rhomboclase solid (74 wt%, C2-2 minus C2-1)', 'AFS solid (84 wt%, C4-2 minus C4-1)']):
    v = np.array(sh[k]); scale = np.array(sh['dissolved Fe(III), 84 wt% H2SO4 (C4-1)'])[m].max()
    b.plot(wl[m], (v / scale)[m], color=c, lw=1.6, ls='-' if 'dissolved' in k else '--', label='%s (rms %.3f)' % (k, J['verdict'][k]['rms']))
b.set_xlabel('Wavelength (nm)'); b.set_ylabel('Absorbance (FeCl3 peak-normalized;\nJiang spectra on one common scale)')
b.set_title('(b) Jiang 2024: UV band is dissolved Fe(III), too blue', fontsize=10.5, loc='left')
b.legend(fontsize=7.5, frameon=False); b.grid(alpha=0.3); b.set_ylim(-0.05, 1.1)
plt.tight_layout(); plt.savefig(OUT, dpi=200)
