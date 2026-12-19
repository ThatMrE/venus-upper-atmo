"""Amendment 17, step 5i: write the per-order wavenumber grid (27 x 2048, vacuum cm-1, telluric frame) from the
05h solution and a check plot of star and Venus spectra against the telluric template.
Usage: python3 -I 05i_write_wavegrid.py <05h json> <template_T.npy> <star.npz> <venus.npz> <out.npz> <out.png>"""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
jf, tf, sf, vf, out, png = sys.argv[1:7]
p = np.array(json.load(open(jf))['params']); nord = 27
k = np.repeat(np.arange(nord), 2048).astype(float); xp = np.tile(np.arange(2048) - 1024.0, nord); m = 207 + k
nu = (np.vstack([m, m * xp, m * xp ** 2, m * xp ** 3, np.ones_like(k), k]).T @ p).reshape(nord, 2048)
np.savez(out, nu=nu, m=207 + np.arange(nord), params=p)
grid = np.arange(3800, 5400, 0.005); T = np.load(tf); s = np.load(sf)['spec']; v = np.load(vf)['spec']
def norm(y): c = uniform_filter1d(maximum_filter1d(y, 101), 101); return y / c
show = [2, 8, 13, 17, 21, 25]
f, ax = plt.subplots(len(show), 1, figsize=(16, 3 * len(show)))
for a, o in zip(ax, show):
    a.plot(nu[o], norm(s[o]) + 0.0, lw=.6, c='b', label='star'); a.plot(nu[o], norm(v[o]) + 1.0, lw=.6, c='k', label='Venus 96-103')
    mm = (grid > nu[o, 140]) & (grid < nu[o, 1890]); a.plot(grid[mm], T[mm] - 1.0, lw=.6, c='r', label='telluric template')
    a.set_xlim(nu[o, 140], nu[o, 1890]); a.set_ylim(-1.1, 2.2); a.set_title(f'order index {o}, m = {207 + o}', fontsize=9)
ax[0].legend(fontsize=8, ncol=3); ax[-1].set_xlabel('wavenumber (cm-1, vacuum)')
plt.tight_layout(); plt.savefig(png, dpi=70)
print('order centres', nu[:, 1024].round(2).tolist()); print('dispersion at centre', (nu[:, 1025] - nu[:, 1023]).round(5)[[0, 13, 26]] / 2)
