"""Figure: recovered fraction of an injected line, image-plane test versus full visibility-plane chain.
Usage: python3 -I 08_figure.py results.json alma_visibility_injection.png"""
import sys, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
r = json.load(open(sys.argv[1])); BLUE, ORANGE, INK, MUTE = '#257de0', '#f47230', '#1f2328', '#6b7280'
full = r['variants']['all baselines']['injection']; cut = r['variants'].get('baselines > 33 m', {}).get('injection', [])
def pick(lst, fw):
    c = [x for x in lst if x['fwhm'] == fw and x['v0'] == 0 and abs(x['depth'] - 1e-4) < 1e-12]
    return c[0] if c else None
fws = [fw for fw in (2.0, 5.0, 10.0) if pick(full, fw)]
fig, axes = plt.subplots(1, len(fws), figsize=(5.2 * len(fws), 5.4), sharey=True, facecolor='white')
axes = np.atleast_1d(axes)
for ax, fw in zip(axes, fws):
    c = pick(full, fw); k = pick(cut, fw); x = np.arange(len(c['recipes']))
    img = [q.get('image_plane_recovered_frac', np.nan) for q in c['recipes']]; vis = [q['recovered_frac_of_injected'] for q in c['recipes']]
    ax.plot(x, img, '-o', color=BLUE, lw=2, ms=7, mec='white', mew=1.5, label='Image-plane test (line added to the archive cube spectrum)')
    ax.plot(x, vis, '-o', color=ORANGE, lw=2, ms=7, mec='white', mew=1.5, label='Visibility-plane test, full chain, all baselines')
    if k: ax.plot(x, [q['recovered_frac_of_injected'] for q in k['recipes']], '--s', color=ORANGE, lw=1.5, ms=6, mfc='white', mew=1.5, label='Visibility-plane test, baselines > 33 m only')
    for i in (0, len(x) - 1):
        ax.annotate(f'{img[i]:.2f}', (x[i], img[i]), textcoords='offset points', xytext=(0, 9), ha='center', fontsize=9, color=INK)
        ax.annotate(f'{vis[i]:.2f}', (x[i], vis[i]), textcoords='offset points', xytext=(0, -15), ha='center', fontsize=9, color=INK)
    ax.set_xticks(x); ax.set_xticklabels([f"{q['order']}\n{q['halfw']:g}" for q in c['recipes']], fontsize=8, color=INK)
    ax.set_title(f'Injected line FWHM {fw:g} km/s, depth 1e-4', fontsize=11, color=INK, loc='left')
    ax.set_xlabel('Baseline recipe: polynomial order (top), excluded half-window in km/s (bottom)', fontsize=9, color=INK)
    ax.set_ylim(0, 1.12); ax.grid(axis='y', color='#e5e7eb', lw=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'): ax.spines[s].set_color('#9ca3af')
    ax.tick_params(colors=INK)
axes[0].set_ylabel('Recovered fraction of the injected line-to-continuum depth', fontsize=10, color=INK)
T = pick(full, 5.0)['regions']['whole disc']['pipeline_response']['amp_over_depth'] if pick(full, 5.0) else float('nan')
fig.suptitle(f'A disc-uniform line injected into the raw-calibrated Venus visibilities comes out at about {100*T:.0f}% of its depth in the\n'
             'archive-style product (dirty cube over cleaned continuum); polynomial baselines then remove the same share as in the image-plane test',
             fontsize=12.5, color=INK, x=0.01, ha='left', y=0.995)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower left', bbox_to_anchor=(0.01, 0.0), ncol=3, frameon=False, fontsize=9.5)
fig.text(0.99, 0.005, 'ALMA 2018.A.00023.S, whole-disc spectrum, both execution blocks, CASA 6.7.6', ha='right', fontsize=8, color=MUTE)
fig.tight_layout(rect=(0, 0.06, 1, 0.9)); fig.savefig(sys.argv[2], dpi=150, facecolor='white')
