# usage: python3 -I 44_offset_figure.py OFFSET_DIAG_NPZ OUTPNG
# Local (Abel-inverted) vapor profiles from the closed-loop north polar passes vs the thesis Figure 7.14 means.
# Thesis values were read by eye off Fig 7.14 (open-loop means, 75-90 N); treat them as +-0.5 ppm.
import sys, numpy as np, matplotlib
from scipy.stats import spearmanr
matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = np.load(sys.argv[1], allow_pickle=True); rows = d['rows']
S = np.array([float(d['so2_' + r[0]]) for r in rows]); Ly = np.array([int(r[0][:2]) >= 9 or r[0][:4] >= '0810' for r in rows])
for nm, k in (('late', Ly), ('early 2008', ~Ly)): print('SO2 from 51-54 km, %s: median %.0f ppm, IQR %.0f to %.0f, n %d' % (nm, np.nanmedian(S[k]), *np.nanpercentile(S[k], [25, 75]), np.isfinite(S[k]).sum()))
TH = {'a': ([48, 47, 46, 45, 44, 43, 42], [0.5, 1.3, 2.8, 3.5, 3.3, 3.2, 3.8]),
      'b': ([48, 47, 46, 45, 44, 43.5, 43, 42], [1.0, 2.2, 4.0, 6.3, 8.6, 10.0, 10.0, 9.8])}
Z = np.arange(42, 50.01, 0.5)
def sm(y, w): return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')[:len(y)]
def grid(win, late):
    G, hm, t47 = [], [], []
    for r in rows:
        lab = r[0]; lt = int(lab[:2]) >= 9 or lab[:4] >= '0810'
        if lt != late: continue
        hg, pg, Tg, tg, al, co2, so2, q = d[lab]; qs = sm(q, win)
        # drop the last 0.5 km above loss of lock: the smoothing window runs off the end there
        G.append([qs[np.argmin(abs(hg - z))] if hg.min() <= z - 0.5 else np.nan for z in Z])
        hm.append(hg.min()); t47.append(tg[np.argmin(abs(hg - 47))] if hg.min() < 47 else np.nan)
    return np.array(G), np.array(hm), np.array(t47)
print('altitude | late (Oct 2008-2012): median local q [n], 1 km and 2 km smoothing | thesis b | early 2008: median [n] | thesis a')
res = {}
for late in (True, False):
    for w in (10, 20): res[(late, w)] = grid(w, late)
for i, z in enumerate(Z):
    if z % 1: continue
    G1, G2, Ge = res[(True, 10)][0][:, i], res[(True, 20)][0][:, i], res[(False, 10)][0][:, i]
    f = lambda v: '%5.1f [%2d]' % (np.nanmedian(v), np.isfinite(v).sum()) if np.isfinite(v).any() else '    . [ 0]'
    tb = np.interp(z, TH['b'][0][::-1], TH['b'][1][::-1]); ta = np.interp(z, TH['a'][0][::-1], TH['a'][1][::-1])
    print('  %4.1f km | %s %s | %4.1f | %s | %4.1f' % (z, f(G1), f(G2), tb, f(Ge), ta))
G, hm, t47 = res[(True, 10)]; k = np.isfinite(t47)
rho, pv = spearmanr(hm[k], t47[k])
print('late: loss-of-lock altitude median %.1f km; reach 45 km %d, 44 km %d, 43 km %d of %d' % (np.median(hm), (hm <= 45).sum(), (hm <= 44).sum(), (hm <= 43).sum(), len(hm)))
print('censoring: Spearman(loss-of-lock altitude, X absorption at 47 km) = %+.2f (p %.4f, n %d)' % (rho, pv, k.sum()))
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 3, figsize=(13, 4.6), gridspec_kw={'width_ratios': [1, 1, 0.9]})
cL, cE, cT = '#2a6fdb', '#e0702a', '#3a3a3a'
for j, (late, th, ttl) in enumerate(((True, 'b', '(a) Oct 2008 to 2012'), (False, 'a', '(b) Jan to Sep 2008'))):
    G = res[(late, 10)][0]; n = np.isfinite(G).sum(0); ok = n >= 3
    med = np.nanmedian(G, 0); lo, hi = np.nanpercentile(G, [25, 75], 0)
    c = cL if late else cE
    ax[j].fill_betweenx(Z[ok], lo[ok], hi[ok], color=c, alpha=0.18, linewidth=0, label='closed loop, interquartile')
    ax[j].plot(med[ok], Z[ok], color=c, lw=2, label='closed loop, median (this work)')
    for z, v, nn in zip(Z[ok], med[ok], n[ok]):
        if z % 1 == 0: ax[j].text(-1.85, z, '%d' % nn, fontsize=7, va='center', color='#6a6a6a')
    ax[j].plot(TH[th][1], TH[th][0], color=cT, lw=1.6, ls='--', marker='o', ms=3.5, label='thesis open loop mean (Fig 7.14%s, %s)' % (th, 'late 2008 to 2013' if th == 'b' else '2006 to 2007'))
    ax[j].axvline(0, color='#9a9a9a', lw=0.6); ax[j].set_ylim(41.5, 50); ax[j].set_xlim(-2, 13)
    ax[j].set_xlabel('local H2SO4 vapor (ppm)'); ax[j].set_ylabel('altitude (km)'); ax[j].set_title(ttl + ', 75-90°N', fontsize=9, loc='left')
    ax[j].text(-1.85, 49.6, 'n', fontsize=7, color='#6a6a6a'); ax[j].legend(frameon=False, fontsize=7.5, loc='upper right')
ax[2].scatter(hm[k], t47[k], s=16, color=cL, alpha=0.8, edgecolor='white', linewidth=0.4)
ax[2].set_xlabel('altitude where the closed loop lost lock (km)'); ax[2].set_ylabel('X absorption at 47 km (dB)')
ax[2].set_title('(c) censoring: wetter profiles drop out higher\nSpearman %+.2f, n %d' % (rho, k.sum()), fontsize=9, loc='left')
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=150)
