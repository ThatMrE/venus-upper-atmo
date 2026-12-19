# usage: python3 -I 20_stack_figure.py STACK_NPZ OUTPNG
# Stacked two-band differential (anchored) vs ray altitude, with the expected curves from 18_expected.py.
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
argv = sys.argv; sys.argv = ['x']
exec(open('/home/user/venus_express_occultation/18_expected.py').read().split("if __name__")[0])
d = np.load(argv[1]); sm = d['anchored']; labs = list(d['labs']); anc = dict(zip(labs, d['anchor']))
BLUE, ORANGE, INK, INK2, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.labelcolor': INK})
fig, ax = plt.subplots(1, 2, figsize=(12.5, 5))
hh = np.linspace(46, 64, 73)
def E(h, s, q): return limb(h, 'co2') + s * limb(h, 'so2') + limb(h, 'vap', q)
top = lambda s, q: np.mean([E(h, s, q) for h in np.linspace(57, 64, 8)])
for a, ylim, xl in ((ax[0], (-3, 26), (44.5, 64.5)), (ax[1], (-2.5, 4.5), (50.5, 64.5))):
    a.fill_between(hh, [E(h, 1, 5) - top(1, 5) for h in hh], [E(h, 1, 15) - top(1, 15) for h in hh], color=BLUE, alpha=.15, lw=0)
    a.plot(hh, [E(h, 1, 10) - top(1, 10) for h in hh], c=BLUE, lw=2)
    a.plot(hh, [E(h, 0, 10) - top(0, 10) for h in hh], c=BLUE, lw=1.2, ls='--')
    for lo, hi, dm, sd, n, chi in sm:
        x = (lo + hi) / 2 if lo >= 45 else 44.8
        sdt = np.sqrt(sd ** 2 + 0.5 ** 2)
        a.errorbar([x], [dm], yerr=[sdt], fmt='o', c=INK, ms=7, capsize=4, lw=1.5, zorder=5)
    a.set_xlim(*xl); a.set_ylim(*ylim); a.grid(c=GRID, lw=.8); a.set_axisbelow(True)
    [a.spines[k].set_visible(False) for k in ('top', 'right')]
    a.set_xlabel('ray closest-approach altitude, model (km)'); a.set_ylabel('S loss minus X loss = A_X - A_S (dB)')
ax[0].set_title('A. Below the clouds: H2SO4 vapor absorption recovered', loc='left', fontsize=11, color=INK)
ax[0].text(52, 14, 'band: 5-15 ppm vapor peak, SO2 150 ppm\nline: 10 ppm vapor\npoints: 3 segments from 2 passes stacked\n(error bars include 0.5 dB systematic)', fontsize=9, color=INK)
ax[0].annotate('below model range\n(super-refraction)', (44.8, 23), (46.3, 20), fontsize=8.5, color=INK2, arrowprops=dict(arrowstyle='-', color=INK2))
ax[1].set_title('B. In the clouds: less absorption than 150 ppm SO2 predicts', loc='left', fontsize=11, color=INK)
ax[1].text(57.3, 2.0, 'solid: SO2 150 ppm sub-cloud profile\ndashed: no SO2', fontsize=9, color=INK)
fig.suptitle('Venus Express VeRa open-loop S/X differential, passes 0112 (ingress + egress) and 0123 (egress), anchored at 57-64 km',
             x=0.01, ha='left', fontsize=12, color=INK)
plt.tight_layout(); plt.savefig(argv[2], dpi=200)
