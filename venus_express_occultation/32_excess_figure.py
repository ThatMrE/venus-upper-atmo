# usage: python3 -I 32_excess_figure.py MODEL_RETT_NPZ OUTPNG
# X absorption left after removing CO2 + SO2 (150 ppm) computed on each segment's retrieved temperature,
# compared with the H2SO4 vapor term; implied vapor peak mixing ratio per segment and pressure.
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
m = np.load(sys.argv[1]); PL = m['PL']; labs = [k for k in m.files if k != 'PL']
pol = ('0112', '0114', '0117'); cin, ceg = '#2a6fdb', '#e0702a'
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
print('implied vapor peak (ppm) = 5 x excess / vapor(5 ppm) term   [excess dB]')
Q = {}
for lab in labs:
    r = m[lab]; meas, co2V, so2V, co2R, so2R, v5 = r[:, 1], r[:, 2], r[:, 3], r[:, 4], r[:, 5], r[:, 6]
    bad = ~np.isfinite(meas) | (meas < -3)
    exR = np.where(bad, np.nan, meas - co2R - so2R); exV = np.where(bad, np.nan, meas - co2V - so2V)
    q = np.where(PL >= 1.9, 5 * exR / v5, np.nan); Q[lab] = q
    c = cin if lab.endswith('in') else ceg; ls = '-' if lab.startswith(pol) else ':'
    axs[0].plot(exV, PL, color=c, ls=ls, lw=0.8, alpha=0.35)
    axs[0].plot(exR, PL, color=c, ls=ls, lw=1.6, marker='o', ms=3)
    print('  %s  ' % lab + '  '.join('%.1f bar: %4.1f ppm [%4.1f dB]' % (pl, qq, ee) for pl, qq, ee in zip(PL, q, exR) if np.isfinite(qq)))
    axs[1].plot(q, PL, color=c, ls=ls, lw=1.6, marker='o', ms=3)
r = m['0112in']
for qv, a_ in ((2, 0.5), (5, 0.8), (10, 1.0)):
    axs[0].plot(r[:, 6] * qv / 5, PL, color='k', lw=1, alpha=a_, ls='--')
    axs[0].annotate('vapor %d ppm' % qv, (r[-1, 6] * qv / 5, PL[-1]), xytext=(2, -2), textcoords='offset points', fontsize=7)
a = axs[0]; a.set_yscale('log'); a.set_ylim(3.2, 0.2); a.set_xlim(-3, 14); a.axvline(0, color='k', lw=0.5)
a.plot([], [], color='k', lw=1.6, label='Excess, CO2 on retrieved T (bold)'); a.plot([], [], color='k', lw=0.8, alpha=0.35, label='Excess, CO2 on VIRA T (faint)')
a.plot([], [], color=cin, label='Ingress (south)'); a.plot([], [], color=ceg, label='Egress (north)')
a.plot([], [], color='#6b6b6b', ls=':', label='Mid-latitude 0102, 0123')
a.fill_betweenx([0.2, 3.2], -1.5, 1.5, color='#d9d9d9', alpha=0.4, lw=0, label='±1.5 dB defocus systematic')
a.set_xlabel('Measured X absorption minus CO2 + SO2 model (dB)'); a.set_ylabel('Pressure (bar)')
import os; a.set_title('A. X absorption left after CO2 + SO2' + os.environ.get('TSUF', ''), loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='upper right'); a.grid(color='#d9d9d9', lw=0.5)
a = axs[1]; a.set_yscale('log'); a.set_ylim(3.15, 1.85); a.set_xlim(-2, 10); a.axvline(0, color='k', lw=0.5)
a.set_xlabel('Implied H2SO4 vapor peak mixing ratio (ppm)'); a.set_ylabel('Pressure (bar)')
a.set_title('B. Vapor needed to close the gap', loc='left', fontweight='bold'); a.grid(color='#d9d9d9', lw=0.5)
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=170)
