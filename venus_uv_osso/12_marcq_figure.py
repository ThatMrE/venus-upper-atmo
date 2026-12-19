import json, sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open(sys.argv[1])); out = sys.argv[2]
cR, cN, cM, cG = '#2a6fdb', '#9a9a9a', '#e0702a', '#3a3a3a'
fig, ax = plt.subplots(1, 2, figsize=(11, 4.3), dpi=150)
a = ax[0]
keys = ['real', 'mirror'] + ['shift%s' % s for s in ['-3.0','-2.0','-1.3','-0.6','0.6','1.3','2.0','3.0']]
labs = ['real SO2\ntemplate', 'mirrored'] + ['%s nm' % s.replace('-', '−') for s in ['-3.0','-2.0','-1.3','-0.6','+0.6','+1.3','+2.0','+3.0']]
a.axhspan(-0.3, -0.1, color=cM, alpha=0.18, lw=0)
a.text(9.4, -0.2, 'Marcq et al.\nexpected', color=cG, fontsize=8, va='center', ha='right')
for i, k in enumerate(keys):
    m, e = r[k]['grad_mean'], r[k]['grad_sem']
    a.errorbar(i, m, yerr=2*e, fmt='o', ms=6, color=cR if k == 'real' else cN, capsize=0, lw=2)
a.axhline(0, color=cG, lw=0.8)
a.set_xticks(range(len(keys))); a.set_xticklabels(labs, fontsize=7, rotation=0)
a.set_ylabel('poleward gradient of vertical SO2\n(µm-atm per degree, mean of 19 orbits, ±2 SE)', fontsize=8)
a.set_title('a. Fitted SO2 rises toward the pole; published SO2 falls', fontsize=9, loc='left')
a.set_ylim(-0.35, 0.08)
for s in ['top', 'right']: a.spines[s].set_visible(False)
b = ax[1]
for k, c, lab, dy in [('real', cR, 'real template', 0.35), ('mirror', cN, 'mirrored template', -0.35)]:
    p = [(x, y) for x, y, n in r[k]['profile'] if y is not None and n >= 20]
    b.plot(*zip(*p), '-o', color=c, lw=2, ms=5); b.text(p[-1][0]+1.5, p[-1][1]+dy, lab, color=cG, fontsize=8, va='center')
# expected within-orbit deviation from Marcq-like profile (10 um-atm to 25 deg, 3 at 70 deg)
x = np.array([q[0] for q in r['real']['profile']]); n = np.array([q[2] for q in r['real']['profile']])
v = np.interp(x, [0, 25, 70, 90], [10, 10, 3, 3]); v = v - np.sum(v*n)/n.sum(); k = n >= 20
b.plot(x[k], v[k], '--', color=cM, lw=2); b.text(x[k][-1]+1.5, v[k][-1], 'Marcq-like\nshape', color=cG, fontsize=8, va='center')
b.axhline(0, color=cG, lw=0.8)
b.set_xlabel('|latitude| (degrees)', fontsize=8); b.set_ylabel('vertical SO2 minus orbit mean (µm-atm)', fontsize=8)
b.set_title('b. Latitude profile: real and mirrored templates agree', fontsize=9, loc='left')
b.set_xlim(0, 85)
for s in ['top', 'right']: b.spines[s].set_visible(False)
for q in ax: q.tick_params(labelsize=8)
fig.tight_layout(); fig.savefig(out)
