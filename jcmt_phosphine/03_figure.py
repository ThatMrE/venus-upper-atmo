"""Figure for the pre-registered JCMT test. Usage: python3 -I 03_figure.py results_unblinded.json out.png"""
import sys, json, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open(sys.argv[1]))['datasets']
GRID = np.arange(-140.0, 140.0 + 1e-9, 0.5)
INK, MUTE, BLUE, ORANGE = '#1f2328', '#6b7280', '#257de0', '#f47230'
names = {'D1': '2017 (S16BP007)', 'D2': '2020 (M20AD002)', 'D3': 'Feb 2022 (M22AL006)', 'D4': 'May to Sep 2023 (M22AL006)', 'D5': 'Apr 2025 (R25AP008)'}
fig, axs = plt.subplots(2, 5, figsize=(17, 6.4), gridspec_kw=dict(height_ratios=[1.4, 1]))
for j, DS in enumerate(['D1', 'D2', 'D3', 'D4', 'D5']):
    v = r[DS]; st = np.array([np.nan if x is None else x for x in v['stack']])
    ax = axs[0, j]
    w = np.abs(GRID) <= 40; fin = np.isfinite(st)
    sel = w & fin & (np.abs(GRID) >= 5)
    c = np.polyfit(GRID[sel], st[sel], 3); res = st - np.polyval(c, GRID)
    ax.plot(GRID[w], 1000 * res[w], color=INK, lw=0.8)
    ax.axvspan(-5, 5, color=BLUE, alpha=0.12, lw=0)
    ax.axhline(0, color=MUTE, lw=0.5)
    ax.set_title(f"{names[DS]}\n{v['n_kept']} obs, one-sided p = {v['p_one_sided'][0]:.2f}", fontsize=9, color=INK)
    ax.set_xlabel('Venus-frame velocity rel. PH3 (km/s)', fontsize=8)
    if j == 0: ax.set_ylabel('residual after cubic, mK', fontsize=8)
    ax.tick_params(labelsize=7)
    ax = axs[1, j]
    ts = np.array([t for t in v['surrogate_T_one_sided'].values() if t is not None])
    ts = np.clip(ts, -30, 60)
    ax.hist(ts, bins=np.arange(-30, 61, 3), color=MUTE, alpha=0.7)
    ax.axvline(min(v['T0_one_sided'], 60), color=ORANGE, lw=2)
    ax.set_xlabel('statistic T (max naive SNR, absorption > 0)\nclipped to -30..60', fontsize=8)
    if j == 0: ax.set_ylabel('line-free surrogates', fontsize=8)
    ax.tick_params(labelsize=7)
fig.suptitle('Pre-registered phosphine test on public JCMT Venus spectra. Top: stack minus a cubic (window +/-40 km/s, |v|<5 excluded; shaded = PH3 position). '
             'Bottom: the same statistic at line-free positions (grey) and at PH3 (orange).', fontsize=9, color=INK)
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(sys.argv[2], dpi=150, facecolor='white')
