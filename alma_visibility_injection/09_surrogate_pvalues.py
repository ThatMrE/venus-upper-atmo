"""Surrogate-calibrated chance probabilities for the visibility-plane spectra.
For each of the 15 baseline recipes (polynomial order x inner half-width) the naive SNR of an absorption at the phosphine
frequency (v0 = 0) is compared with the same statistic at line-free surrogate centres: every channel with
8 <= |v0| <= 25 km/s (the +-40 km/s fitting band must stay inside the +-65 km/s cube). Absorption is counted positive.
  p_recipe  = share of surrogates with t >= t(0) for that recipe
  p_global  = share of surrogates whose best recipe beats the best recipe at v0 = 0 (the look-elsewhere-corrected value
              for someone who picks the recipe after seeing the data)
  The same two numbers are also given two-sided (|t|), counting emission-like features as equally line-sized.
Neighbouring surrogates overlap (channel 0.55 km/s against inner windows of 5 to 16 km/s), so the effective number of
independent surrogates is roughly 34 km/s / (2 x half-width); the p-values are approximate at the 1/n level.
Usage: python3 -I 09_surrogate_pvalues.py <casedir> <out.json>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from extract_lib import spectra, operators, recover, ORDERS, HALFW
D, OUT = sys.argv[1:3]; res = {}
for sfx, name in (('', 'all baselines'), ('.uvmin33', 'baselines > 33 m')):
    B, regs, pats, _ = spectra(f'{D}/base{sfx}.cube.pbcor.fits', f'{D}/base{sfx}.cont.pbcor.fits', f'{D}/base.cont.pbcor.fits')
    v = B['v']; cen = [x for x in v if 8 <= abs(x) <= 25]
    S = np.array([B[r] for r in regs])
    def tstat(v0):
        out = np.zeros((len(regs), len(ORDERS) * len(HALFW))); k = 0
        for o in ORDERS:
            for w in HALFW:
                band, inn, fit, P = operators(v, v0, o, w); _, snr = recover(S, band, inn, fit, P); out[:, k] = -snr; k += 1
        return out
    t0 = tstat(0.0); ts = np.array([tstat(c) for c in cen])            # (nsur, nreg, nrecipe)
    var = {'n_surrogates': len(cen), 'regions': {}}
    for j, r in enumerate(regs):
        rows = []; k = 0
        for o in ORDERS:
            for w in HALFW:
                p = float((ts[:, j, k] >= t0[j, k]).mean()); rows.append(dict(order=o, halfw=w, snr_absorption=float(t0[j, k]), p_surrogate=p, p_two_sided=float((abs(ts[:, j, k]) >= abs(t0[j, k])).mean()),
                            surrogate_sd=float(ts[:, j, k].std()), n_eff=round(34 / (2 * w), 1))); k += 1
        best0 = t0[j].max(); pg = float((ts[:, j, :].max(1) >= best0).mean())
        pg2 = float((abs(ts[:, j, :]).max(1) >= abs(t0[j]).max()).mean())
        var['regions'][r] = dict(recipes=rows, best_snr_at_v0=float(best0), p_global=pg, p_global_two_sided=pg2, surrogate_t_min=float(ts[:, j, :].min()), surrogate_t_max=float(ts[:, j, :].max()))
        print('%-16s %-24s best SNR at v0 %.1f  p_global %.2f (two-sided %.2f)  per-recipe p: %s' % (name, r, best0, pg, pg2, ' '.join('%.2f' % x['p_surrogate'] for x in rows)))
    res[name] = var
json.dump(res, open(OUT, 'w'), indent=1)
