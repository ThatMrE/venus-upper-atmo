# usage: python3 -I 37_ifms_figure.py BEND_0103 MODEL_0103 BEND_ALL OUTPNG
# January 3 2007 closed-loop pass (IFMS, New Norcia): (a) ingress X attenuation split into refractive defocusing
# and absorption, as in Oschlisniok's thesis Fig 6.3b; (b) retrieved T(p) against the DSN open-loop passes and VIRA;
# (c) absorption left after CO2 and SO2 (retrieved-T model) with H2SO4 vapor curves.
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
b = np.load(sys.argv[1]); m = np.load(sys.argv[2]); ba = np.load(sys.argv[3]); PL = m['PL']
cin, ceg, cgr = '#2a6fdb', '#e0702a', '#9a9a9a'
def sm(y, w=5): return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.8))
# (a)
o = np.argsort(b['t_0103in']); h = b['h_0103in'][o]; tot = -10 * np.log10(sm(b['xr_0103in'][o])); ref = -10 * np.log10(b['phi_0103in'][o])
ax[0].plot(tot, h, color='k', lw=1.4, label='total loss'); ax[0].plot(ref, h, color=cgr, lw=1.4, label='refractive defocusing')
ax[0].plot(tot - ref, h, color=cin, lw=1.6, label='absorption')
p1 = h[np.argmin(np.abs(b['p_0103in'][o] - 1))]; ax[0].axhline(p1, color='k', ls='--', lw=0.6); ax[0].text(28, p1 + 0.7, '1 bar', fontsize=8)
ax[0].set_ylim(40, 100); ax[0].set_xlim(-2, 40); ax[0].set_xlabel('X-band signal attenuation (dB)'); ax[0].set_ylabel('altitude (km)')
ax[0].set_title('(a) 2007-01-03 ingress, %.0f°N, IFMS closed loop' % b['lat_0103in'], fontsize=9, loc='left'); ax[0].legend(frameon=False, fontsize=8, loc='upper right')
# (b)
for lab in [str(x) for x in ba['labels']]:
    ax[1].plot(ba['T_' + lab], ba['p_' + lab], color=cgr, lw=0.7, alpha=0.6)
ax[1].plot([], [], color=cgr, lw=0.7, label='DSN open-loop passes, Jan 2007')
for lab, c, nm in (('0103in', cin, 'Jan 3 ingress, %.0f°N'), ('0103eg', ceg, 'Jan 3 egress, %.0f°S')):
    k = b['p_' + lab] > 0.02; ax[1].plot(b['T_' + lab][k], b['p_' + lab][k], color=c, lw=1.8, label=nm % abs(b['lat_' + lab]))
zt = np.array([40, 45, 50, 55, 60, 65, 70]); pt = np.array([3.5, 1.99, 1.066, 0.5314, 0.2357, 0.09765, 0.0369]); Tv = np.array([417.6, 385.4, 350.5, 302.3, 262.8, 243.2, 229.8])
ax[1].plot(Tv, pt, 'k--', lw=0.9, label='VIRA (low latitude)')
ax[1].set_yscale('log'); ax[1].set_ylim(3.5, 0.03); ax[1].set_xlim(200, 420); ax[1].set_xlabel('temperature (K)'); ax[1].set_ylabel('pressure (bar)')
ax[1].set_title('(b) retrieved temperature', fontsize=9, loc='left'); ax[1].legend(frameon=False, fontsize=8, loc='upper right')
ax[1].set_yticks([3, 2, 1, 0.5, 0.2, 0.1, 0.05]); ax[1].set_yticklabels(['3', '2', '1', '0.5', '0.2', '0.1', '0.05']); ax[1].minorticks_off()
# (c)
for lab, c in (('0103in', cin), ('0103eg', ceg)):
    r = m[lab]; ex = r[:, 1] - r[:, 4] - r[:, 5]; ok = np.isfinite(r[:, 1]) & (PL >= 1.0)
    ax[2].plot(ex[ok], PL[ok], color=c, marker='o', ms=4, lw=1.6, label={'0103in': 'ingress 86°N', '0103eg': 'egress 69°S'}[lab] + ': measured minus CO2, SO2')
r = m['0103in']
for qv, a_ in ((1, 0.45), (2, 0.7), (5, 1.0)):
    ax[2].plot(r[:, 6] * qv / 5, PL, color='k', ls='--', lw=0.9, alpha=a_)
    j = {1: -3, 2: -2, 5: -3}[qv]; ax[2].annotate('%d ppm' % qv, (r[j, 6] * qv / 5, PL[j]), xytext=(4, 0), textcoords='offset points', fontsize=7.5, va='center')
ax[2].axvline(0, color=cgr, lw=0.6); ax[2].set_yscale('log'); ax[2].set_ylim(3.2, 0.9); ax[2].set_xlim(-2, 12)
ax[2].set_xlabel('X absorption not explained by CO2 + SO2 (dB)'); ax[2].set_ylabel('tangent pressure (bar)')
ax[2].plot([], [], color='k', ls='--', lw=0.9, label='H2SO4 vapor term (peak mixing ratio)')
ax[2].set_title('(c) residual absorption vs H2SO4 vapor', fontsize=9, loc='left'); ax[2].legend(frameon=False, fontsize=7.5, loc='upper right')
ax[2].set_yticks([3, 2.5, 2, 1.5, 1]); ax[2].set_yticklabels(['3', '2.5', '2', '1.5', '1']); ax[2].minorticks_off()
fig.tight_layout(); fig.savefig(sys.argv[4], dpi=150)
