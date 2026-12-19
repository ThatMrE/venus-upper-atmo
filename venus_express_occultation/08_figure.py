# usage: python3 -I 08_figure.py VOLDIR NPZ_KF1 OUTPNG
import sys, glob, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d, nz, out = sys.argv[1:4]; R = 6051.8; t0, t1 = '2008-11-07T09:41:30', '2008-11-07T09:46'
def rows(pat, cols):
    o = []
    for f in sorted(glob.glob(f'{d}/{pat}')):
        for ln in open(f):
            p = ln.split()
            if len(p) > max(cols) and t0 <= p[1] <= t1:
                try: o.append([float(p[c]) for c in cols])
                except ValueError: pass
    return np.array(o)
X = rows('*ICL2L02_D2X*.TAB', (3, 4, 11)); S = rows('*ICL3L02_D2S*.TAB', (3, 4, 11))
AX = rows('*ICL2L1B_AG1*.TAB', (3, 4)); AS = rows('*ICL3L1B_AG1*.TAB', (3, 4))
hX = np.interp(AX[:, 0] + 1.05, X[:, 0], X[:, 1]) - R; hS = np.interp(AS[:, 0] + 1.05, S[:, 0], S[:, 1]) - R
BLUE, ORANGE, INK, INK2, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(1, 3, figsize=(15, 4.8))
def sm(y, w=11): return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')
a = ax[0]
a.plot(hX, sm(AX[:, 1]), c=BLUE, lw=2); a.plot(hS, sm(AS[:, 1]), c=ORANGE, lw=2)
a.axhline(np.median(AS[:, 1][hS < 0]), c=INK2, lw=1, ls='--')
a.text(150, -63, 'X band (8.4 GHz)', color=INK, ha='right', va='bottom'); a.text(150, -90, 'S band (2.3 GHz)', color=INK, ha='right', va='bottom')
a.text(-195, np.median(AS[:, 1][hS < 0]) + 0.6, 'S-band noise floor', color=INK2, va='bottom', fontsize=9)
a.set_xlim(-200, 150); a.set_xlabel('straight-line height (km)'); a.set_ylabel('carrier level (dBm)')
a.set_title('A. Carrier power: S band sinks into noise first', loc='left', fontsize=11, color=INK)
a = ax[1]
mx = np.abs(X[:, 2]) < 1e5; ms = np.abs(S[:, 2]) < 1e5
a.plot(X[mx, 1] - R, X[mx, 2], c=BLUE, lw=2)
a.plot(S[ms, 1] - R, S[ms, 2] * 8.4189 / 2.2960, c=ORANGE, lw=2)
a.axvspan(-200, (S[ms, 1] - R).min(), color=ORANGE, alpha=.08)
a.text(-60, 1900, 'X band: tracked through\nthe atmosphere', color=INK, va='top')
a.text((S[ms, 1] - R).min() + 8, 900, 'S band: no valid\nDoppler below %.0f km' % (S[ms, 1] - R).min(), color=INK, ha='left', va='top')
a.set_xlim(-200, 300); a.set_xlabel('straight-line height (km)'); a.set_ylabel('residual Doppler, X-band equivalent (Hz)')
a.set_title('B. Frequency lock: S band never tracks the atmosphere', loc='left', fontsize=11, color=INK)
a = ax[2]; z = np.load(nz); pl, Phi, Ab, h = z['pl'], z['PhidB'], z['AbsX'], z['h']
ok = (pl - R > 20) & (pl - R < 140); o = np.argsort(h[ok])
a.plot(h[ok][o], Phi[ok][o], c=BLUE, lw=2); a.plot(h[ok][o], (Phi - Ab)[ok][o], '.', c=INK2, ms=4)
a.text(95, -3.5, 'defocusing predicted from\nX-band bending (line)', color=INK, fontsize=9)
a.text(95, -5.5, 'observed X power loss (dots)', color=INK2, fontsize=9)
a.set_xlabel('ray closest-approach altitude (km)'); a.set_ylabel('signal change (dB)')
a.set_title('C. Check: bending explains the X loss above 66 km', loc='left', fontsize=11, color=INK)
for a in ax:
    a.grid(c=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]
fig.suptitle('Venus Express VeRa, orbit of 7 Nov 2008, New Norcia closed-loop egress', x=0.01, ha='left', fontsize=12, color=INK)
plt.tight_layout(); plt.savefig(out, dpi=200)
