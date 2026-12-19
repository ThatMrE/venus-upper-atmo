import sys, json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
df = pd.read_csv(sys.argv[1]); r = json.load(open(sys.argv[2])); out = sys.argv[3]
cB, cO, cG, cK = '#2a6fdb', '#e0702a', '#9a9a9a', '#3a3a3a'
d = df[(df.eV == 70) & df['43.991'].notna() & (df.alt > 19)]
alt = d.alt.to_numpy(); co2 = d['43.991'].to_numpy(float)
fig, ax = plt.subplots(1, 3, figsize=(13, 4.6), dpi=150)
for a in ax:
    a.axhspan(26.5, 50.8, color=cG, alpha=0.12, lw=0)
    a.axhline(51.3, color=cK, lw=0.8, ls=':') if a is not ax[2] else None
    for s in ['top', 'right']: a.spines[s].set_visible(False)
    a.tick_params(labelsize=8)
a = ax[0]
for ch, c, lab in [('18.010', cB, 'water (18)'), ('63.962', cO, 'SO2 (64)')]:
    y = d[ch].to_numpy(float) / co2; y = np.where(y > 0, y, np.nan)
    a.semilogx(y, alt, '-o', color=c, ms=4, lw=2, label=lab)
a.legend(fontsize=8, frameon=False, loc='upper right')
a.set_ylabel('altitude (km)', fontsize=8); a.set_xlabel('counts per CO2 count (log)', fontsize=8)
a.set_title('a. Gas released from trapped aerosol\nappears from 50.3 km, not at 51.3 km', fontsize=9, loc='left')
a.text(a.get_xlim()[0] * 1.5, 38, 'inlet blocked', color=cK, fontsize=8)
a.text(a.get_xlim()[0] * 1.5, 52.0, '51.3 km scan', color=cK, fontsize=8)
a = ax[1]
cl = df[(df.eV == 70) & (df.alt > 51.5) & (df.alt < 65)]
for ch, c, lab, off in [('30.973', cO, 'P+ (30.973)', 0), ('33.992', cB, 'mass 34 (33.992)', 0)]:
    y = d[ch].to_numpy(float); rat = cl[ch].sum() / cl['43.991'].sum()
    a.plot(y, alt, 'o', color=c, ms=5, label=lab + ' counts'); a.plot(rat * co2, alt, '-', color=c, lw=1.5, alpha=0.6, label=lab + ', outside gas only')
a.set_xscale('symlog', linthresh=1); a.set_xlabel('counts (lines: outside-gas share scaled by CO2)', fontsize=8)
a.legend(fontsize=7, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.13), ncol=2)
a.annotate('19 counts, 10 expected', xy=(19, 51.3), xytext=(25, 48), fontsize=8, color=cK, arrowprops=dict(arrowstyle='-', color=cK, lw=0.7))
a.annotate('P+ = 0 while\nreleased gas peaks', xy=(0, 37), xytext=(1.2, 27.5), fontsize=8, color=cK)
a.set_title('b. P+ follows the outside gas and is absent\nfrom released gas; mass 34 is high at 51.3 km', fontsize=9, loc='left')
a = ax[2]
R = r['ratio']; pa = np.array(R['per_scan_alt']); pm = np.array(R['per_scan_molar'])
a.semilogx(pm, pa, '-o', color=cB, ms=4, lw=2)
for lo, hi, lab, c in [(1.1, 2.8, '75 to 98% acid', cG), (10.6, 16.3, '2025 wet aerosol', cO)]:
    a.axvspan(lo, hi, color=c, alpha=0.25, lw=0); a.text(np.sqrt(lo * hi), 52.5, lab, ha='center', fontsize=8, color=cK)
a.axvline(R['R_molar'], color=cB, lw=1, ls='--'); a.text(R['R_molar'] * 1.1, 28, 'whole clog: %.0f' % R['R_molar'], fontsize=8, color=cK)
a.set_xlabel('released water / SO2 (molar, per scan; log)', fontsize=8)
a.set_title('c. Released water to SO2: wet aerosol, unless\nmost sulfur stayed in the inlet', fontsize=9, loc='left')
a.set_ylim(26, 54)
fig.tight_layout(); fig.savefig(out)
