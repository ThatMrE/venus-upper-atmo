"""Figure: OSSO cross sections at 0, 230, 300 K (this work) against the Frandsen 2016 Lorentzian and the Frandsen 2020
ensemble used in 13_layered_rt.py. Usage: python3 05_figure.py osso_xs_T.npz ../results.json out.png"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
X = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); wl = X['wl_nm']; wv = np.array(R['wl'])
fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for a, iso in zip(ax, ('cis', 'trans')):
    for T, c in (('0K', '#1f77b4'), ('230K', '#2ca02c'), ('300K', '#d62728')):
        a.plot(wl, X[f'{iso}_{T}'] * 1e17, color=c, label=f'this work, {T}')
    a.plot(wl, X[f'{iso}_230K_alt2020shift'] * 1e17, color='#2ca02c', ls=':', label='230 K, shifted to EOM-CCSD (2020)')
    a.plot(wl, X[f'{iso}_lorentz2016'] * 1e17, color='k', ls='--', label='Frandsen 2016 Lorentzian 0.6 eV')
    k = (wv > 250) & (wv < 600); a.plot(wv[k], np.array(R['sigma'][iso])[k] * 1e17, color='0.5', label='Frandsen 2020 ensemble (as in 13)')
    a.set_title(f'{iso}-OSSO'); a.set_xlabel('wavelength (nm)'); a.set_xlim(250, 600)
ax[0].set_ylabel('cross section (1e-17 cm2)'); ax[1].legend(fontsize=7)
plt.tight_layout(); plt.savefig(sys.argv[3], dpi=130)
