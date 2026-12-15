# usage: python3 -I 06_lock_test.py VOLDIR T0 T1 OUTPNG
# Compares S and X residual Doppler (scaled to X) and carrier levels through an occultation,
# to see whether the receivers track the real carrier or coast on their predicts.
import sys, glob, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d, t0, t1, out = sys.argv[1:5]
def rows(pat, cols, tcol=1):
    o = []
    for f in sorted(glob.glob(f'{d}/{pat}')):
        for ln in open(f):
            p = ln.split()
            if len(p) > max(cols) and t0 <= p[tcol] <= t1:
                try: o.append([float(p[c]) for c in cols])
                except ValueError: pass
    return np.array(o)
X = rows('*ICL2L02_D2X*.TAB', (3, 4, 11, 13)); S = rows('*ICL3L02_D2S*.TAB', (3, 4, 11, 13))
AX = rows('*ICL2L1B_AG1*.TAB', (3, 4)); AS = rows('*ICL3L1B_AG1*.TAB', (3, 4))
off = X[0, 0] - AX[0, 0] if False else 0
X = X[np.abs(X[:, 2]) < 1e5]; S = S[np.abs(S[:, 2]) < 1e5]
fig, ax = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
ax[0].plot(X[:, 1] - 6051.8, X[:, 2], '.', ms=2, label='X residual')
ax[0].plot(S[:, 1] - 6051.8, S[:, 2] * 8.4189 / 2.2960, '.', ms=2, label='S residual x fX/fS')
ax[0].set_ylabel('Hz (X-equivalent)'); ax[0].legend()
ax[1].plot(S[:, 1] - 6051.8, S[:, 3], '.', ms=2, c='tab:green'); ax[1].set_ylabel('differential Doppler (Hz)')
hX = np.interp(AX[:, 0] + 1.0, X[:, 0], X[:, 1]) - 6051.8; hS = np.interp(AS[:, 0] + 1.0, S[:, 0], S[:, 1]) - 6051.8
ax[2].plot(hX, AX[:, 1], '.', ms=1, label='X carrier'); ax[2].plot(hS, AS[:, 1], '.', ms=1, label='S carrier')
ax[2].set_ylabel('dBm'); ax[2].set_xlabel('straight-line height (km)'); ax[2].legend()
for a in ax: a.set_xlim(-200, 150)
plt.tight_layout(); plt.savefig(out, dpi=90)
Si = np.interp(X[:, 0], S[:, 0], S[:, 2] * 8.4189 / 2.2960)
for q in [100, 60, 30, 0, -30, -60, -100, -150]:
    i = np.argmin(abs(X[:, 1] - 6051.8 - q)); j = np.argmin(abs(AS[:, 0] + 1.0 - X[i, 0])); k = np.argmin(abs(AX[:, 0] + 1.0 - X[i, 0]))
    print('h_sl %5d  X res %8.1f  S res(X-eq) %8.1f  diff %6.1f  S carrier %6.1f dBm  X carrier %6.1f dBm' % (q, X[i, 2], Si[i], Si[i] - X[i, 2], AS[j, 1], AX[k, 1]))
