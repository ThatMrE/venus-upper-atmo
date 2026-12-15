# usage: python3 -I 16_rsr_figure.py DIFF_NPZ OUTPNG
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
exec(open('/home/user/venus_express_occultation/15_model_mapping.py').read().split("print('model")[0].replace("rows = np.load(sys.argv[1])['rows']; D = float(sys.argv[2]); ", "D = 3783.0; "))
rows = np.load(sys.argv[1])['rows']; out = sys.argv[2]
alt = np.interp(rows[:, 1], hsl[ok], hz[ok]); phim = np.interp(rows[:, 1], hsl[ok], Phi[ok])
LS = 10 * np.log10(np.clip(rows[:, 3], 1e-4, None)); det = rows[:, 3] > 0.12
BLUE, ORANGE, INK, INK2, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.labelcolor': INK})
fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
a = ax[0]; s = alt > 46
a.plot(alt[s], rows[s, 2], c=BLUE, lw=2)
a.plot(alt[s & det], LS[s & det], 'o', c=ORANGE, ms=6, mec='white', mew=1.5)
a.plot(alt[s & ~det], np.full((s & ~det).sum(), 10 * np.log10(0.12)), 'v', c=ORANGE, ms=6, mfc='white')
mm = (hz > 46) & (hz < 70); ph_s = np.convolve(np.pad(Phi[mm], 20, mode='edge'), np.ones(41) / 41, mode='valid')
a.plot(hz[mm], ph_s, c=INK2, lw=1, ls='--'); a.set_ylim(-40, 3)
a.text(50.5, -29, 'X band (8.4 GHz), line', color=INK); a.text(46.3, -3.5, 'S band (2.3 GHz), dots\ntriangles: below noise floor', color=INK, fontsize=9)
a.text(56, -20, 'model defocusing (dashed)', color=INK2, fontsize=9)
a.set_xlabel('ray closest-approach altitude, model (km)'); a.set_ylabel('power relative to free space (dB)')
a.set_title('A. Open loop, X-aided S band: detected down to ~51 km', loc='left', fontsize=11, color=INK)
a = ax[1]
groups = [(58, 64), (52, 58)]
topd = None
for lo, hi in groups:
    m = (alt >= lo) & (alt < hi)
    xr = np.mean(10 ** (rows[m, 2] / 10)); sr = rows[m, 3].mean(); sd = np.sqrt((0.36 * sr) ** 2 + 0.045 ** 2) / np.sqrt(m.sum())
    d = 10 * np.log10(sr / xr); topd = d if topd is None else topd; e1 = d - 10 * np.log10((sr - sd) / xr); e2 = 10 * np.log10((sr + sd) / xr) - d
    a.errorbar([(lo + hi) / 2], [d], yerr=[[e1], [e2]], fmt='o', c=INK, ms=7, capsize=4, lw=1.5)
hh = np.array([52, 55, 58, 61]); co2 = np.array([0.507, 0.338, 0.209, 0.119]); vap = np.array([0.514, 0.392, 0.285, 0.196])
off = topd - (np.interp(60.5, hh, co2) + 0.5 * np.interp(60.5, hh, vap))
a.fill_between(hh, off + co2, off + co2 + 2 * vap + 0.3, color=BLUE, alpha=.15, lw=0)
a.plot(hh, off + co2 + 0.5 * vap, c=BLUE, lw=2)
a.text(52.3, 1.15, 'expected: CO2 + 0.5-2 ppm H2SO4 vapor\n(+ SO2), offset fixed at the top bin', color=INK, fontsize=9, va='top')
a.set_xlim(51, 64); a.set_xlabel('ray closest-approach altitude, model (km)'); a.set_ylabel('S loss minus X loss (dB) = A_X - A_S')
a.set_title('B. X absorbs more than S; lower bin ~1.5 sigma above expectation', loc='left', fontsize=11, color=INK)
for a in ax:
    a.grid(c=GRID, lw=.8); a.set_axisbelow(True); [a.spines[k].set_visible(False) for k in ('top', 'right')]
fig.suptitle('Venus Express VeRa, DSS-43 open-loop egress, 9 June 2007 (orbit 414)', x=0.01, ha='left', fontsize=12, color=INK)
plt.tight_layout(); plt.savefig(out, dpi=200)
