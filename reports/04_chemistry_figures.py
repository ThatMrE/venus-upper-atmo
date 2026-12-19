"""Figures 5 to 10 of the preprint: deep SO2 validation and the five chemistry leads.
Every number is read from the result files named below, except where a comment names the notes table it comes from.
Usage: python3 -I 04_chemistry_figures.py <repo root> <out dir>"""
import sys, os, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R, OUT = sys.argv[1], sys.argv[2]
J = lambda *p: json.load(open(os.path.join(R, *p)))
# Validated default palette (dataviz skill, light mode), slots 1 to 3 plus neutral inks.
C1, C2, C3 = '#257de0', '#f47230', '#00b894'
INK, INK2, GRID, BAND = '#191919', '#666666', '#e6e6e6', '#eeeeee'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2,
                     'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.6, 'axes.axisbelow': True,
                     'legend.frameon': False, 'lines.linewidth': 2})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig)

# ---------- Figure 5: iSHELL validation night, three models ----------
a17s = J('ishell/out/venus_fit/fit_scatter_H20.json')
a19s = J('ishell/out/rt_scatter/rt_fit_scatter_H20.json'); a19 = J('ishell/out/rt_scatter/rt_fit_so2_H20.json')
a20s = J('ishell/out/a20/a20_scatter_H_nom.json'); a20 = J('ishell/out/a20/a20_so2_H_nom.json')
a20lo = J('ishell/out/a20/a20_so2_H_lo.json'); a20hi = J('ishell/out/a20/a20_so2_H_hi.json')
labels = ['A17\nno\nscatter', 'A19\nscatter\ncode', 'A20\n+ PH\nwings']
fig, ax = plt.subplots(1, 3, figsize=(10, 3.2)); fig.subplots_adjust(wspace=0.45)
s = [a17s['params']['s'], a19s['params']['s'], a20s['params']['s']]
ax[0].bar(range(3), s, width=0.5, color=C1); ax[0].axhline(0.5, color=INK, lw=1, ls='--')
ax[0].text(2.3, 0.51, 'limit 0.5', ha='right', va='bottom', color=INK, fontsize=8)
ax[0].set_ylabel('scattered-light term s'); ax[0].set_title('Scattered light (registered limit)', fontsize=9)
for i, v in enumerate(s): ax[0].text(i, v + 0.01, '%.2f' % v, ha='center', va='bottom', fontsize=8, color=INK)
ax[1].axhspan(120, 200, color=BAND); ax[1].axhline(160, color=INK2, lw=1)
ax[1].text(-0.45, 203, 'published 160 ppm\npass band 120 to 200', fontsize=7.5, color=INK2, va='bottom')
ax[1].plot([1, 2], [a19['params']['so2_ppm'], a20['params']['so2_ppm']], 'o', ms=7, color=C1)
ax[1].text(0, 8, 'excluded\nbefore fit', ha='center', fontsize=8, color=INK2)
ax[1].set_ylim(-10, 230); ax[1].set_ylabel('SO2 below the clouds (ppm)'); ax[1].set_title('SO2', fontsize=9)
ax[2].axhspan(27.7 * 0.85, 27.7 * 1.15, color=BAND); ax[2].axhline(27.7, color=INK2, lw=1)
ax[2].errorbar([1, 2], [a19['params']['co_ppm'], a20['params']['co_ppm']],
               yerr=[a19['errors']['co_ppm'], a20['errors']['co_ppm']], fmt='o', ms=7, color=C1, capsize=0,
               label='nominal')
ax[2].errorbar([2.2, 2.2], [a20lo['params']['co_ppm'], a20hi['params']['co_ppm']], fmt='v', ms=6, color=C2,
               label='wing strength x0.7 / x1.3')
ax[2].text(0, 3, 'excluded\nbefore fit', ha='center', fontsize=8, color=INK2)
ax[2].set_ylim(0, 48); ax[2].set_ylabel('CO (ppm)'); ax[2].set_title('CO (pass band +/-15%)', fontsize=9)
ax[2].legend(fontsize=7, loc='upper center', ncol=1)
for a in ax: a.set_xticks(range(3)); a.set_xticklabels(labels, fontsize=7.5); a.set_xlim(-0.6, 2.6)
save(fig, 'fig05_ishell_validation.png')

# ---------- Figure 6: the P+ ion ----------
pe = J('lnms_deconvolution/p_energy_dependence.json')
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.2))
ft = pe['flow_test']; co2 = np.array(ft['co2']); cnt = np.array(ft['counts'])
ax[0].plot(co2, cnt, 'o', ms=7, color=C1, label='in-cloud scans, 70 eV')
xx = np.linspace(0, co2.max() * 1.05, 50)
ax[0].plot(xx, ft['ratio_P_per_CO2'] * xx, color=C1, lw=1.5, label='P+ proportional to incoming CO2')
ax[0].axhline(cnt.mean(), color=C2, lw=1.5, ls='--', label='constant background')
ax[0].set_xlabel('13CO2+ counts (incoming gas)'); ax[0].set_ylabel('P+ counts')
ax[0].set_title('Follows the gas flow (delta logL %.1f)' % ft['delta_loglik'], fontsize=9); ax[0].legend(fontsize=7)
# Predicted yield ratios: lnms_deconvolution/NOTES.md, "P+ energy dependence" (research_notes/p_filament_tests.md).
pred = [('free P atoms', 1.3, 2.0), ('P4', 1.0, 1.4), ('P2', 0.9, 1.1), ('PH3', 0.56, 0.73)]
for i, (n, lo, hi) in enumerate(pred):
    ax[1].fill_between([-0.5, 1.5], lo, hi, color=BAND if n != 'PH3' else '#fde3d6', lw=0)
    ax[1].text(1.55, (lo + hi) / 2, n, va='center', fontsize=7.5, color=INK2 if n != 'PH3' else C2)
sc = pe['scans']
for k in sc:
    if k['region'] == 'below cloud' and k['alt'] > 20: continue   # 28 to 30 km scans: under 1 expected count, uninformative
    reg = 'cloud' if k['region'] == 'cloud' else 'below'; col = C1 if reg == 'cloud' else C3
    x = (0 if k['eV'] == 30 else 1) + (-0.08 if reg == 'cloud' else 0.08); e, lo, hi = k['eff'], k['eff_lo'], k['eff_hi']
    ax[1].errorbar([x], [e], yerr=[[e - lo], [hi - e]], fmt='o' if k['P'] > 0 else 'v', ms=6, color=col, capsize=0,
                   label={'cloud': 'in cloud (52.7 to 54.0 km)', 'below': 'below cloud (8.2 to 9.1 km)'}[reg])
h, l = ax[1].get_legend_handles_labels(); u = dict(zip(l, h)); ax[1].legend(u.values(), u.keys(), fontsize=7, loc='upper left')
ax[1].set_xticks([0, 1]); ax[1].set_xticklabels(['30 eV', '22 eV']); ax[1].set_xlim(-0.5, 2.1); ax[1].set_ylim(0, 3.3)
ax[1].set_ylabel('P+ yield relative to 70 eV, per CO2'); ax[1].set_title('Parent-like in the cloud, fragment below', fontsize=9)
save(fig, 'fig06_pplus_ion.png')

# ---------- Figure 7: the mass-47 excess below the clouds ----------
sm = J('lnms_deconvolution/sulfur_organic_mix.json')
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.0))
names = ['methanethiol', 'ethanethiol', 'dimethyl sulfide', 'dimethyl disulfide']
pr = sm['forced']['profile95']; best = sm['forced']['best']
for i, n in enumerate(names):
    lo, hi = pr[n]; ax[0].plot([lo, hi], [i, i], color=C1, lw=6, solid_capstyle='butt', alpha=0.45)
    ax[0].plot([best[n]], [i], 'o', ms=7, color=C1)
ax[0].set_yticks(range(4)); ax[0].set_yticklabels(names); ax[0].invert_yaxis(); ax[0].set_xlim(-0.05, 1.05)
ax[0].set_xlabel('share of the mass-47 excess (best, 95% range)')
ax[0].set_title('If it is sulfur organics, mostly methanethiol', fontsize=9)
rf = sm['rho_fixed']; rr = sorted(float(k) for k in rf); f48 = [rf[('%g' % r) if ('%g' % r) in rf else str(r)]['f48'] for r in rr]
ax[1].plot(rr, f48, 'o-', color=C1, ms=6)
ax[1].axvspan(0.50, 0.69, color=BAND); ax[1].text(0.595, max(f48) * 0.95, 'range seen in\nclog scans', ha='center', fontsize=7.5, color=INK2)
ax[1].set_xlabel('SO+/SO2+ for pure SO2 at 70 eV (assumed)'); ax[1].set_ylabel('m/z 48 companion per m/z 47')
ax[1].set_title('The methanethiol signal needs SO+/SO2+ < 0.62', fontsize=9)
save(fig, 'fig07_mass47.png')

# ---------- Figure 8: the mass-78 material ----------
bz = J('lnms_deconvolution/benzene_lnms.json')
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.0))
ph = list(bz['8B'].keys()); ph = [p for p in ph if p != 'verdict']; v = [bz['8B'][p]['ratio78_co2'] for p in ph]
ax[0].bar(range(len(ph)), v, width=0.5, color=C1); ax[0].set_yscale('log')
ax[0].set_xticks(range(len(ph))); ax[0].set_xticklabels([p.replace(' ', '\n', 1) for p in ph], fontsize=7.5)
ax[0].set_ylabel('m/z 78 counts per CO2 count')
ax[0].set_title('Appears only from the heated inlet (onset %.0f C)' % bz['8C']['onset_T_C'], fontsize=9)
fr = [k for k in bz['8A'] if k not in ('verdict', 'n_scans')]
o = [bz['8A'][k]['obs_over_nist'] for k in fr]
ax[1].bar(range(len(fr)), o, width=0.5, color=[C1 if bz['8A'][k]['pass_'] else C2 for k in fr])
ax[1].axhline(1, color=INK, lw=1, ls='--'); ax[1].text(len(fr) - 0.6, 1.02, 'benzene (NIST)', ha='right', va='bottom', fontsize=7.5)
ax[1].set_xticks(range(len(fr))); ax[1].set_xticklabels(['m/z ' + k.split('.')[0] for k in fr])
ax[1].set_ylabel('fragment / m/z 78, observed over benzene'); ax[1].set_ylim(0, 1.15)
ax[1].set_title('Fragment pattern only partly benzene', fontsize=9)
from matplotlib.patches import Patch
ax[1].legend([Patch(color=C1), Patch(color=C2)], ['passes registered check', 'fails'], fontsize=7, loc='upper right', bbox_to_anchor=(1, 0.93))
save(fig, 'fig08_mass78.png')

# ---------- Figure 9: aldol bands against MESSENGER ----------
lb = J('venus_uv_osso/iron_tests/lab_bands.json')
keys = list(lb['sets'].keys())
rows = [('FeCl3', lb['fecl3'], None), ('FeCl3 + SO2', lb['fecl3_so2'], None)] + \
       [(k.replace(' ', ': ', 1), lb['sets'][k]['rms'], lb['sets'][k]['verdict']) for k in keys]
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.0), gridspec_kw={'width_ratios': [1.6, 1]})
cols = [INK2, INK2] + [C1 if r[2] == 'fits' else C2 for r in rows[2:]]
ax[0].barh(range(len(rows)), [r[1] for r in rows], height=0.5, color=cols)
ax[0].axvline(0.0353, color=INK, lw=1, ls='--'); ax[0].text(0.0365, -0.45, 'registered fit limit 0.0353', fontsize=7.5, va='center')
ax[0].set_yticks(range(len(rows))); ax[0].set_yticklabels([r[0] for r in rows], fontsize=7.5); ax[0].invert_yaxis()
ax[0].set_xlabel('rms residual, MESSENGER 310 to 690 nm'); ax[0].set_title('Lab aldol bands fit as well as iron chloride + SO2', fontsize=9)
rat = [(k.split(' ')[0], lb['sets'][k]['long_to_mid_ratio']) for k in keys if lb['sets'][k]['verdict'] == 'fits']
ax[1].bar(range(len(rat)), [r[1] for r in rat], width=0.5, color=C1)
ax[1].axhline(0.042, color=INK, lw=1, ls='--'); ax[1].text(len(rat) - 0.6, 0.043, 'droplet limit 0.042', ha='right', va='bottom', fontsize=7.5)
ax[1].set_xticks(range(len(rat))); ax[1].set_xticklabels([r[0] for r in rat]); ax[1].set_ylim(0, 0.05)
ax[1].set_ylabel('458 nm / 365 nm band amount'); ax[1].set_title('Young, 365 nm-rich mixture', fontsize=9)
save(fig, 'fig09_aldol_uv.png')

# ---------- Figure 10: water-free SO2 storage candidates ----------
# Registered criteria and verdicts: lnms_deconvolution/NOTES.md, Amendment 16D table
# (research_notes/amendment16_storage_solids.md). 1 = meets, 0.5 = partly or unknown, 0 = fails.
cand = [('Polysulfones', [1, 0, 0, 1], 'excluded'), ('Ca/Mg sulfite', [1, 0, 0, 1], 'excluded'),
        ('Ammonium sulfite', [0, 0.5, 0, 1], 'excluded'), ('Nitrosyl sulfate', [0, 0, 0, 1], 'excluded'),
        ('Polythionic acids,\nclathrate, Fe sulfite', [0.5, 0, 0.5, 0.5], 'excluded'),
        ('Sulfur from SO2 + 2CO', [1, 0.5, 0.5, 1], 'open'), ('Claus sulfur (SO2 + 2H2S)', [1, 1, 0, 1], 'open')]
crit = ['(i) uses no water', '(ii) stable in acid', '(iii) supply exists', '(iv) returns SO2\nbelow 45 km']
fig, ax = plt.subplots(figsize=(7.5, 3.4))
cmap = {1: C1, 0.5: '#bfbfbf', 0: C2}; txt = {1: 'yes', 0.5: '?', 0: 'no'}
for i, (n, v, vd) in enumerate(cand):
    for j, x in enumerate(v):
        ax.add_patch(plt.Rectangle((j, i), 0.94, 0.9, color=cmap[x], lw=0))
        ax.text(j + 0.47, i + 0.45, txt[x], ha='center', va='center', color='white' if x != 0.5 else INK, fontsize=8)
    ax.text(4.1, i + 0.45, vd, va='center', fontsize=8, color=INK, weight='bold' if vd == 'open' else 'normal')
ax.set_xlim(0, 4.8); ax.set_ylim(len(cand), 0); ax.grid(False)
ax.set_xticks(np.arange(4) + 0.47); ax.set_xticklabels(crit, fontsize=7.5); ax.xaxis.tick_top()
ax.set_yticks(np.arange(len(cand)) + 0.45); ax.set_yticklabels([c[0] for c in cand], fontsize=8)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(length=0)
save(fig, 'fig10_so2_storage.png')
print('ok')
