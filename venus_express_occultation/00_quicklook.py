import sys, glob, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = sys.argv[1]
fig, ax = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
groups = {}
for f in sorted(glob.glob(os.path.join(d, '*AG*.TAB'))):
    k = os.path.basename(f)[:17]
    groups.setdefault(k, []).append(np.loadtxt(f, usecols=(3, 4)))
for k, v in groups.items():
    a = np.vstack(v); ax[0].plot(a[:, 0] - 205854000, a[:, 1], lw=0.5, label=k)
ax[0].legend(); ax[0].set_ylabel('carrier level dBm')
for f in sorted(glob.glob(os.path.join(d, '*L02_D*.TAB'))):
    a = np.genfromtxt(f, usecols=(3, 4, 6, 7, 8, 9, 10, 11))
    ax[1].plot(a[:, 0] - 205854000, a[:, 1] - 6051.8, label=os.path.basename(f)[:20])
    print(os.path.basename(f), 'ET', a[0, 0], a[-1, 0], 'impact', a[0, 1], a[-1, 1], 'cols6-11 first row', a[0, 2:])
ax[1].set_ylabel('impact param - 6051.8 km'); ax[1].legend(); ax[1].set_ylim(-50, 300)
fig.savefig(sys.argv[2], dpi=110)
