"""Amendment 21 figure: HCHO carbon flux into droplets vs O2, with and without NO. Usage: python3 -I fig_o2.py <out_dir>"""
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hcho_no as m
out = sys.argv[1]
o2s = np.logspace(-11, np.log10(3e-7), 25)
cases = [(1e-8, 1e-5, 'H2S 10 ppb, slow H2S photolysis'), (1e-8, 1e-4, 'H2S 10 ppb, fast H2S photolysis')]
C1, C2 = '#257de0', '#f47230'
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
for ax, (h2s, j, title) in zip(axs, cases):
    for no, c, lab in [(0.0, C1, 'no nitric oxide'), (5.5e-9, C2, 'nitric oxide 5.5 ppb')]:
        col = []
        for o2 in o2s:
            col.append(2 * sum(m.steady(z, h2s, j, o2, 0, no)['P_HCHO'] for z in m.LEVELS) * 5e5 * 10 / 15)
        ax.loglog(o2s * 1e9, col, color=c, lw=2, label=lab)
    ax.axhspan(4e8, 7e9, color='#bbbbbb', alpha=0.5, lw=0, label='carbon flux the dyes need (all carbon used)')
    ax.axvline(300, color='#555555', ls='--', lw=1); ax.text(280, 1e12, 'observed upper\nlimit above 58 km', ha='right', fontsize=8, color='#333333')
    ax.set_title(title, fontsize=10); ax.set_xlabel('Oxygen at 60 to 70 km (ppb)')
    ax.set_ylim(1e3, 1e13); ax.grid(alpha=0.25, lw=0.5)
axs[0].set_ylabel('Carbon delivered to droplets (atoms per cm2 per s)')
axs[0].legend(fontsize=8, loc='lower left', frameon=False)
fig.suptitle('Formaldehyde route: oxygen, not nitric oxide, sets the carbon supply (my reduced model, Amendment 21)', fontsize=10)
fig.tight_layout(); fig.savefig(f'{out}/hcho_o2_no.png', dpi=200)
