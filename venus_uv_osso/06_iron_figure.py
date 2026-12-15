"""Figure: ferric chloride vs OSSO vs a broad band, fitted to the MESSENGER contrast spectrum.
Usage: python -I 06_iron_figure.py RESULTS_JSON RESULTS_IRON_JSON OUT_PNG"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = json.load(open(sys.argv[1])); I = json.load(open(sys.argv[2])); out = sys.argv[3]
wl = np.array(R['wl']); f = (wl > 300) & (wl < 700); pc = np.array(R['pc1_spec'])
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
cO, cB, cR, cP, cG, cT = '#e0702a', '#2a6fdb', '#b8336a', '#7a5cc4', '#3a3a3a', '#9a9a9a'
fig, ax = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={'width_ratios': [1.25, 1]})
a = ax[0]; D = I['deep']
a.plot(wl[f], pc[f], color=cG, lw=2.4, label='MESSENGER contrast spectrum (PC1)')
for lab, key, col, ls in (('OSSO, cis + trans as calculated', 'cis+trans OSSO as calculated', cO, '-'),
                          ('ferric chloride, 4.15 M HCl (Egan 2025)', 'FeCl3, 4.15 M HCl', cR, '-'),
                          ('ferric chloride in H2SO4, day 1 (Egan 2025)', 'Egan fitted chloride part, day 1', cR, '--'),
                          ('absorber retrieved by Pérez-Hoyos 2018', 'Perez-Hoyos 2018 absorber (MESSENGER-derived)', cP, '-'),
                          ('ferric sulfate, 80 wt% H2SO4 (fits as zero)', 'ferric sulfate, 80.3 wt% H2SO4', cT, ':')):
    a.plot(wl[f], np.array(D[key]['model_pc1'])[f], color=col, ls=ls, lw=1.2, label=f"{lab}, rms {D[key]['rms_pc1']:.4f}")
a.set_xlim(300, 700); a.set_xlabel('wavelength (nm)'); a.set_ylabel('change in ln reflectance (arbitrary units)')
a.legend(frameon=False, fontsize=7.5, loc='lower right')
a.set_title('(a) best fits, deep-cloud approximation (ln R follows the square root of absorption)', fontsize=9, loc='left')
b = ax[1]
names = [('one broad band', I['gauss']['rms_pc1'], D['one Gaussian band']['rms_pc1']),
         ('OSSO as calculated', I['osso']['cis+trans OSSO as calculated']['rms_pc1'], D['cis+trans OSSO as calculated']['rms_pc1']),
         ('OSSO, bands 1.5x broader', I['osso']['cis+trans OSSO, bands 1.5x broader']['rms_pc1'], D['cis+trans OSSO, bands 1.5x broader']['rms_pc1']),
         ('Pérez-Hoyos absorber', I['single']['Perez-Hoyos 2018 absorber (MESSENGER-derived)']['rms_pc1'], D['Perez-Hoyos 2018 absorber (MESSENGER-derived)']['rms_pc1']),
         ('FeCl3 in H2SO4, day 1', I['single']['Egan fitted chloride part, day 1']['rms_pc1'], D['Egan fitted chloride part, day 1']['rms_pc1']),
         ('FeCl3, 4.15 M HCl', I['single']['FeCl3, 4.15 M HCl']['rms_pc1'], D['FeCl3, 4.15 M HCl']['rms_pc1']),
         ('FeCl3, 12.2 M HCl', I['single']['FeCl3, 12.2 M HCl']['rms_pc1'], D['FeCl3, 12.2 M HCl']['rms_pc1']),
         ('FeCl3, 1.54 M HCl', I['single']['FeCl3, 1.54 M HCl']['rms_pc1'], D['FeCl3, 1.54 M HCl']['rms_pc1']),
         ('ferric sulfate', I['single']['ferric sulfate, 80.3 wt% H2SO4']['rms_pc1'], D['ferric sulfate, 80.3 wt% H2SO4']['rms_pc1'])]
yy = np.arange(len(names))[::-1]
for yv, (n, lin, deep) in zip(yy, names):
    b.plot([lin, deep], [yv, yv], color=cT, lw=1)
    b.scatter([lin], [yv], color=cB, s=28, zorder=3); b.scatter([deep], [yv], color=cO, s=28, marker='s', zorder=3)
b.scatter([], [], color=cB, s=28, label='linear (thin absorbing layer)'); b.scatter([], [], color=cO, marker='s', s=28, label='deep cloud (square root)')
b.axvline(I['none']['rms_pc1'], color=cT, ls=':', lw=1); b.text(I['none']['rms_pc1'] * 0.97, yy[0] + 0.6, 'no absorber', ha='right', fontsize=7.5)
b.set_yticks(yy); b.set_yticklabels([n[0] for n in names]); b.set_xlabel('rms misfit to contrast spectrum (lower is better)')
b.set_xlim(0, 0.031); b.set_ylim(-0.7, len(names) - 0.2); b.legend(frameon=False, fontsize=7.5, loc='upper left', bbox_to_anchor=(0.42, 0.93))
b.set_title('(b) ranking depends on the cloud model', fontsize=9, loc='left')
plt.tight_layout(); plt.savefig(out, dpi=200)
