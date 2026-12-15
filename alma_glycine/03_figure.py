"""Figure for the glycine test. Usage: python3 -I 03_figure.py spectra.npz results.json out.png"""
import sys, json, numpy as np, matplotlib
from numpy.polynomial import legendre as Lg
matplotlib.use('Agg'); import matplotlib.pyplot as plt
z = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); C = 299792.458; NOM = float(z['NOM'])
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.4))
cB, cO, cG = '#2a6fdb', '#e0702a', '#3a3a3a'
f0 = 261.879; v = C * (f0 * 1e9 - z['spw36_nu']) / (f0 * 1e9); s = z['spw36|whole disc']
k = np.abs(v) <= 30; x = v[k] / 30; m = k & (np.abs(v) > 1.5)
b = Lg.legval(x, Lg.legfit(v[m] / 30, s[m], 3)); r = (s[k] - b) / NOM * 1e3
ax[0].step(v[k], r, where='mid', color=cB, lw=0.9)
for vv, lab, c in ((0, 'glycine I (claimed)', cG), (C * (261.879 - 261.8801816) / 261.879, 'cis-OSSO (window target)', cO), ):
    ax[0].axvline(vv, color=c, ls='--', lw=1); ax[0].text(vv + 0.4, r.max() * (0.95 if 'gly' in lab else 0.8 if 'OSSO' in lab else 0.65), lab, fontsize=7.5, color=c)
need = R['published_column']['depth_for_16p7sigma'] * 1e3
ax[0].plot([-1.2, 1.2], [-need, -need], color=cG, lw=2); ax[0].text(1.6, -need, 'depth a 16.7σ line would need', fontsize=7.5, va='center')
ax[0].set_xlabel('velocity from 261.879 GHz (km/s)'); ax[0].set_ylabel('residual, 1e-3 of disc continuum')
ax[0].set_title('(a) whole-disc spectrum, cubic baseline', fontsize=9, loc='left')
row = [x for x in R['rows'] if x['order'] == 3 and x['halfw'] == 1.5][0]
ax[1].bar(['line-free\noffsets', 'line-free,\n12 patches', 'surrogates'], [row['offsets']['fp_any3'], row['offsets']['fp_any3_patch'], row['surrogate']['fp_any3']], color=cB, width=0.55)
for i, val in enumerate([row['offsets']['fp_any3'], row['offsets']['fp_any3_patch'], row['surrogate']['fp_any3']]): ax[1].text(i, val + 0.005, '%.0f%%' % (100 * val), ha='center', fontsize=8)
ax[1].set_ylim(0, 0.36); ax[1].set_ylabel('share of positions with |SNR| > 3'); ax[1].set_title('(b) "3σ features" where no line is expected', fontsize=9, loc='left')
gl = {f: v_['whole disc'] for f, v_ in row['glycine'].items() if v_}
ax[1].text(0.02, 0.98, 'SNR at the claimed glycine lines:\n' + '\n'.join('%s GHz  %+.1f' % (f, s_) for f, s_ in gl.items()), transform=ax[1].transAxes, ha='left', va='top', fontsize=7.5, family='monospace')
cr = row['surrogate']['chan_rms'] / NOM
for fw, c in ((1.38, cB), (3.0, cO), (6.0, '#2e9e6a')):
    dr = R['config']['depth_rms']; ax[2].plot(np.array(dr) * cr * 1e3, [row['injection'][f'{fw}|{d}']['det3'] for d in dr], marker='o', color=c, label='FWHM %.2f km/s' % fw)
ax[2].axhline(row['surrogate']['fp_neg3'], color='#9a9a9a', ls=':', lw=1); ax[2].text(0.06, row['surrogate']['fp_neg3'] + 0.02, 'false-alarm floor', fontsize=7.5, color='#6a6a6a')
for lab, key in (('published column, v2', 'v2 5e14'),):
    t = R['published_column'][key]['tau'] * 1e3; ax[2].axvline(t, color=cG, ls='--', lw=1); ax[2].text(t * 1.15, 0.88, lab + '\n(depth %.1e)' % (t / 1e3), fontsize=7.5)
ax[2].set_xscale('log'); ax[2].set_xlim(0.05, 4); ax[2].set_xticks([0.1, 0.2, 0.5, 1, 2]); ax[2].set_xticklabels(['0.1', '0.2', '0.5', '1', '2']); ax[2].minorticks_off(); ax[2].set_xlabel('injected depth, 1e-3 of disc continuum'); ax[2].set_ylabel('share detected at SNR < -3'); ax[2].set_ylim(0, 1)
ax[2].set_title('(c) injection and recovery at 261.879 GHz', fontsize=9, loc='left'); ax[2].legend(frameon=False, fontsize=7.5, loc='upper left', bbox_to_anchor=(0.25, 0.75))
fig.tight_layout(); fig.savefig(sys.argv[3], dpi=150)
