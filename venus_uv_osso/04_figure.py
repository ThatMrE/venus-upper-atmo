"""Figure for the OSSO ultraviolet test. Usage: python -I 04_figure.py REFL_NPZ RESULTS_JSON OUT_PNG"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
refl, res, out = sys.argv[1:4]
d = np.load(refl); r = json.load(open(res)); wl = np.array(r['wl']); f = np.array(r['fit_mask'])
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
cO, cB, cG, cT = '#e0702a', '#2a6fdb', '#3a3a3a', '#9a9a9a'
fig, ax = plt.subplots(2, 2, figsize=(12, 8.2))
# (a) reflectance with OSSO cross-sections
a = ax[0, 0]; k = (wl > 285) & (wl < 900)
IFm = d['IF'] / np.cos(np.radians(d['inc']))[:, None]
lo, hi = np.percentile(IFm, [5, 95], axis=0)
a.fill_between(wl[k], lo[k], hi[k], color=cT, alpha=0.3, lw=0, label='5th to 95th percentile of 256 footprints')
a.plot(wl[k], d['mean_IF'][k], color=cG, lw=1.4, label='median')
a.set_ylim(0, 1.1); a.set_xlim(285, 900); a.set_ylabel('reflectance, I/F divided by cos(incidence)'); a.set_xlabel('wavelength (nm)')
a2 = a.twinx(); a2.spines['top'].set_visible(False)
a2.plot(wl[k], np.array(r['sigma']['cis'])[k] * 1e17, color=cO, lw=1, ls='--', label='cis-OSSO (calculated)')
a2.plot(wl[k], np.array(r['sigma']['trans'])[k] * 1e17, color=cB, lw=1, ls='--', label='trans-OSSO (calculated)')
a2.set_ylabel('cross-section (1e-17 cm²)'); a2.set_ylim(0, 4)
h1, l1 = a.get_legend_handles_labels(); h2, l2 = a2.get_legend_handles_labels()
a.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7.5, loc='lower right')
a.set_title('(a) MESSENGER VIRS, Venus flyby, 5 June 2007', fontsize=9, loc='left')
# (b) PC1 contrast spectrum and fits
b = ax[0, 1]; pc = np.array(r['pc1_spec'])
b.plot(wl[f], pc[f], color=cG, lw=2.2, label='contrast spectrum (PC1, 95% of colour variance)')
b.plot(wl[f], np.array(r['pc1']['cis+trans OSSO']['model'])[f], color=cO, lw=1.2, ls='--', label=f"cis + trans OSSO as calculated (rms {r['pc1']['cis+trans OSSO']['rms']:.4f})")
b.plot(wl[f], np.array(r['pc1_broad15']['model'])[f], color=cO, lw=1.2, label=f"same, bands 1.5x broader (rms {r['pc1_broad15']['rms']:.4f})")
g = r['pc1']['generic Gaussian']
b.plot(wl[f], np.array(g['model'])[f], color=cB, lw=1.2, label=f"one broad band, {g['center']:.0f} nm, FWHM {g['fwhm']:.0f} nm (rms {g['rms']:.4f})")
b.set_xlabel('wavelength (nm)'); b.set_ylabel('change in ln reflectance (arbitrary units)')
b.legend(frameon=False, fontsize=7.5, loc='lower right'); b.set_xlim(285, 700)
b.set_title('(b) what varies across the disc, and three shapes fitted to it', fontsize=9, loc='left')
# (c) residuals
c = ax[1, 0]
for lab, mdl, col, ls in (('OSSO as calculated', r['pc1']['cis+trans OSSO']['model'], cO, '--'), ('OSSO, 1.5x broader', r['pc1_broad15']['model'], cO, '-'),
                          ('one broad band', g['model'], cB, '-')):
    c.plot(wl[f], (pc - np.array(mdl))[f], color=col, ls=ls, lw=1.1, label=lab)
c.axhline(0, color=cT, lw=0.6); c.axvspan(400, 440, color=cT, alpha=0.15, lw=0)
c.text(420, 0.03, 'calculated\nOSSO misses\n400 to 440 nm', ha='center', fontsize=7.5, va='bottom')
c.set_ylim(-0.04, 0.06); c.set_xlim(285, 700); c.set_xlabel('wavelength (nm)'); c.set_ylabel('residual'); c.legend(frameon=False, fontsize=7.5, loc='upper right')
c.set_title('(c) residuals', fontsize=9, loc='left')
# (d) columns
e = ax[1, 1]; mb = r['mean_broad15']; am = mb['median_airmass']
rows = [('photochemical model (total OSSO)', 4e16 / 190, None, cG, 'o'),
        ('ALMA cis-OSSO 3σ limit (this report)', 1.1e15, 4.8e15, cO, None),
        ('UV fit, cis, above-cloud equivalent', mb['N_cis'] / am, mb['N_cis'], cO, 's'),
        ('UV fit, trans, above-cloud equivalent', mb['N_trans'] / am, mb['N_trans'], cB, 's'),
        ('needed to be the absorber (EPSC 2017)', 4e16, None, cG, 'D')]
for i, (lab, v1, v2, col, mk) in enumerate(rows[::-1]):
    if v2 is not None: e.plot([v1, v2], [i, i], color=col, lw=4, alpha=0.5, solid_capstyle='butt')
    if mk: e.scatter([v1], [i], color=col, marker=mk, zorder=3)
    e.text(1.2e13, i + 0.28, lab, fontsize=7.5)
e.text(mb['N_trans'] * 1.15, 1, 'slant', fontsize=7, va='center'); e.text(mb['N_cis'] * 1.15, 2, 'slant', fontsize=7, va='center')
e.set_xscale('log'); e.set_xlim(1e13, 2e17); e.set_ylim(-0.6, 4.8); e.set_yticks([]); e.spines['left'].set_visible(False)
e.set_xlabel('column (per cm²)'); e.set_title('(d) OSSO columns the spectrum asks for, against other numbers', fontsize=9, loc='left')
plt.tight_layout(); plt.savefig(out, dpi=200)
