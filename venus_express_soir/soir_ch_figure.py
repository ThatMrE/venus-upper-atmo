"""Figure for the SOIR C-H residual test.
Usage: python3 -I soir_ch_figure.py outdir summary_window.json points_window.json summary_wide.json pw_nk_file out.png
"""
import sys, os, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soir_mie as M
import soir_model as SM

OUT, SW, PW_, SWIDE, PW, PNG = sys.argv[1:7]
sw = json.load(open(SW))['summary']; pts = json.load(open(PW_)); swide = json.load(open(SWIDE))['summary']
BLUE, ORANGE, AQUA, GREY, INK = '#257de0', '#f47230', '#00b894', '#9c9c9c', '#333333'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GREY, 'axes.labelcolor': INK,
                     'xtick.color': INK, 'ytick.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(2, 2, figsize=(11, 8))

# A: band excess test (held-out residual per order, occultation medians)
a = ax[0, 0]
BE = json.load(open(os.environ.get('SOIR_BEJSON', os.path.join(OUT, 'soir_band_excess.json'))))
be = BE[os.environ.get('SOIR_BEKEY', 'wt75_sg1.3_win124-137_r0.3')]
from collections import defaultdict
occ = defaultdict(lambda: defaultdict(list))
for p in pts:
    if 65 <= p['alt'] <= 110:
        for k, v in p['loo'].items():
            occ[p['obs']][int(k)].append(v)
per = defaultdict(list)
for o, d_ in occ.items():
    for n, v in d_.items():
        per[n].append(np.median(v))
o = np.array(be['orders']); med = np.array(be['median']); base = np.array(be['baseline'])
err = np.array([1.2533 * 1.4826 * np.median(np.abs(np.array(per[n]) - np.median(per[n]))) / np.sqrt(len(per[n])) for n in o])
sx = np.array(be['expected_f01'])
nu_o = o * 22.44
onm = np.isin(o, [128, 129, 130, 131, 132])
a.axvspan(2860, 2975, color='#f2a600', alpha=0.12, lw=0)
a.text(2917, -0.105, 'C-H orders 128 to 132', ha='center', color=INK, fontsize=8)
a.plot(nu_o, base, color=GREY, lw=1.5, label='smooth baseline through off-band orders')
a.plot(nu_o, base + 0.5 * sx, '--', color=ORANGE, lw=1.8, label='expected with organic f = 0.05')
a.plot(nu_o, base + sx, '-', color=ORANGE, lw=1.8, label='expected with organic f = 0.10')
a.errorbar(nu_o[~onm], med[~onm], yerr=err[~onm], fmt='o', color=GREY, mfc='white', ms=6, lw=1.5, capsize=0, label='off-band order')
a.errorbar(nu_o[onm], med[onm], yerr=err[onm], fmt='o', color=BLUE, ms=6, lw=2, capsize=0, label='on-band order')
a.set_ylim(-0.12, 0.26)
a.set_xlabel('Order centre wavenumber (cm$^{-1}$)'); a.set_ylabel('ln(observed / acid prediction), held-out order')
a.set_title(os.environ.get('SOIR_TITLE_A', 'A. 72 occultations, orders 124 to 137: no C-H excess'), loc='left', fontsize=10)
a.legend(frameon=False, fontsize=7, loc='upper right', bbox_to_anchor=(1.0, 1.02))

# B: wide order sets, acid only
b = ax[0, 1]
loo = swide['loo']
o = np.array(sorted(int(k) for k in loo if loo[k]['N'] >= 10))
med = np.array([loo[str(k)]['median'] for k in o]); lo = np.array([loo[str(k)]['p16'] for k in o]); hi = np.array([loo[str(k)]['p84'] for k in o])
b.axvspan(2840, 2975, color='#f2a600', alpha=0.12, lw=0)
b.axhline(0, color=GREY, lw=1)
b.errorbar(o * 22.44, med, yerr=[med - lo, hi - med], fmt='o', color=GREY, ms=5, lw=1.5, capsize=0)
b.set_yscale('symlog', linthresh=0.3)
b.set_xlabel('Order centre wavenumber (cm$^{-1}$)'); b.set_ylabel('ln(observed / acid prediction)')
b.set_title(os.environ.get('SOIR_TITLE_B', 'B. All orders, 2400 to 4400 cm$^{-1}$: one-mode acid model fails'), loc='left', fontsize=10)

# C: f vs altitude
c = ax[1, 0]
fz = np.array([(p['alt'], p['f']) for p in pts if p['f'] is not None])
if len(fz):
    c.scatter(fz[:, 1], fz[:, 0], s=6, color=BLUE, alpha=0.25, lw=0)
for r in sw['f_profile']:
    c.plot([r['p16'], r['p84']], [r['z'], r['z']], color=INK, lw=2)
    c.plot(r['median'], r['z'], 'o', color=INK, ms=5)
c.axvline(0, color=GREY, lw=1)
c.set_xlim(-0.3, 0.6); c.set_ylim(60, 112)
c.set_xlabel('Fitted organic volume fraction f'); c.set_ylabel('Tangent altitude (km)')
c.set_title('C. Fitted f by altitude (dots: points; bars: 5 km median, 16 to 84%)', loc='left', fontsize=10)

# D: injection and recovery
d = ax[1, 1]
inj = sw['injection']
fi = np.array([r['f_inj'] for r in inj]); fr = np.array([r['occ_median'] for r in inj])
flo = np.array([r['occ_p16'] for r in inj]); fhi = np.array([r['occ_p84'] for r in inj])
d.plot([0, 0.22], [0, 0.22], color=GREY, lw=1)
d.fill_between(fi, flo, fhi, color=AQUA, alpha=0.25, lw=0)
d.plot(fi, fr, 'o-', color=AQUA, lw=2, ms=5)
up = max(v['f_upper95'] for k, v in BE.items() if 'win124-137' in k and v['n_occ_total'] >= 50)
d.axvline(up, color=ORANGE, lw=1.5, ls='--')
d.text(up + 0.004, 0.19, f'95% upper limit, band excess\n(most permissive model): f = {up:.3f}', color=INK, fontsize=8)
d.set_xlabel('Injected f'); d.set_ylabel('Recovered shift in f (occultation median)')
d.set_title('D. Injection and recovery', loc='left', fontsize=10)
fig.suptitle('Venus Express SOIR: search for organic C-H absorption in upper-haze extinction', fontsize=11, x=0.01, ha='left')
fig.tight_layout()
fig.savefig(PNG, dpi=150)
print('saved', PNG)
