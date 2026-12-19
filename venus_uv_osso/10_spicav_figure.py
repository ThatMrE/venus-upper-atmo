"""Figure for the SPICAV below-320 nm test. Usage: python -I 10_spicav_figure.py REAL_JSON NULL_DIR OUT_PNG"""
import sys, json, glob, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
real, nd, out = sys.argv[1:4]
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
cO, cB, cG, cT = '#e0702a', '#2a6fdb', '#3a3a3a', '#9a9a9a'
def within(js):
    r = json.load(open(js))['rows']; orb = np.array([x['orbit'] for x in r]); N = np.array([x['N'] for x in r]); T = np.array([x['tilt'] for x in r])
    for o in np.unique(orb):
        k = orb == o; N[k] -= N[k].mean(); T[k] -= T[k].mean()
    return N * 1e19, T
R = json.load(open(real))
pts = {0.0: R['dN_std']}
for f in glob.glob(nd + '/null_shift*.json'):
    pts[float(f.split('null_shift')[1][:-5])] = json.load(open(f))['dN_std']
mir = json.load(open(nd + '/null_mirror.json'))['dN_std']
fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.6))
a = ax[0]; ks = sorted(pts)
a.plot(ks, [pts[k] * 1e19 / 1e16 for k in ks], color=cG, marker='o', lw=1.2, label='SO2 template shifted in wavelength')
a.scatter([0], [pts[0] * 1e19 / 1e16], color=cO, s=60, zorder=3, label='SO2 template at the calibrated wavelength')
a.axhline(mir * 1e19 / 1e16, color=cB, ls='--', lw=1, label='SO2 template mirrored (cannot be real)')
a.axhline(R['N_formal_err_med'] * 1e19 / 1e16, color=cT, ls=':', lw=1, label='formal error per spectrum')
a.set_xlabel('template shift (nm)'); a.set_ylabel('within-orbit scatter of fitted SO2 slant column (1e16 per cm²)')
a.set_ylim(0, 5.8); a.legend(frameon=False, fontsize=7.5, loc='lower center')
a.set_title('(a) SO2 band "detection" barely beats wrong templates', fontsize=9, loc='left')
b = ax[1]
Nr, Tr = within(real); Nm, Tm = within(nd + '/null_mirror.json')
b.scatter(Nr / 1e16, Tr, s=3, color=cO, alpha=0.35, lw=0, label=f"real template, r = {np.corrcoef(Nr, Tr)[0,1]:+.2f}")
b.scatter(Nm / 1e16, Tm, s=3, color=cB, alpha=0.35, lw=0, label=f"mirrored template, r = {np.corrcoef(Nm, Tm)[0,1]:+.2f}")
xx = np.linspace(-3, 3, 10); b.plot(xx, R['so2_predicted_slope'] * xx * 1e16 / 1e19, color=cG, lw=1.4, label='tilt SO2 itself would cause')
b.set_xlim(-3, 3); b.set_ylim(-0.08, 0.08)
b.set_xlabel('fitted SO2 slant column, minus orbit mean (1e16 per cm²)'); b.set_ylabel('smooth tilt, ln(300 to 313 nm) minus ln(285 to 292 nm)')
b.legend(frameon=False, fontsize=7.5, loc='upper right', markerscale=4)
b.set_title('(b) the smooth tilt tracks any template: an instrument effect', fontsize=9, loc='left')
plt.tight_layout(); plt.savefig(out, dpi=200)
