"""Band excess test from held-out (leave one out) residuals.
Usage: python3 -I soir_ch_band_excess.py pw_nk_file out.json points1.json [points2.json ...]

For each run: residual per occultation and order (median over altitudes 65 to 110 km),
then the median over occultations per order. A smooth baseline (quadratic in wavenumber)
is fitted to the off-band orders; the on-band orders (128 to 132) are compared with it.
The expected pattern for organic fraction f goes through the same baseline step.
Uncertainty: bootstrap over occultations.
"""
import sys, os, json
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soir_mie as M
import soir_model as SM

PW, OUTJ = sys.argv[1:3]
ON = [128, 129, 130, 131, 132]
G = 22.44            # cm-1 per order number at the order centre
FREF = 0.1

def expected(orders, rg=0.3, wt=75.0):
    nu = np.arange(2600., 3300., 1.0)
    e0 = M.ext_table(nu, SM.index(PW, nu, wt, 0.0), [rg], 1.3)[0]
    e1 = M.ext_table(nu, SM.index(PW, nu, wt, FREF), [rg], 1.3)[0]
    k = 24.0 / 2.355; x = np.arange(-40, 41); w = np.exp(-0.5 * (x / k) ** 2); w /= w.sum()
    sig = np.convolve(np.log(e1 / e0), w, mode='same')
    # average over the order's own pixel span (about 25 cm-1)
    return np.array([np.mean(np.interp(np.linspace(n * G - 12, n * G + 12, 25), nu, sig)) for n in orders])

def table(points):
    occ = defaultdict(lambda: defaultdict(list))
    for p in points:
        if not (65 <= p['alt'] <= 110):
            continue
        for k, v in p['loo'].items():
            occ[p['obs']][int(k)].append(v)
    return {o: {n: float(np.median(v)) for n, v in d.items()} for o, d in occ.items()}

def excess(occtab, occs, exp):
    per = defaultdict(list)
    for o in occs:
        for n, v in occtab[o].items():
            per[n].append(v)
    orders = np.array(sorted(n for n in per if len(per[n]) >= 3))
    med = np.array([np.median(per[n]) for n in orders])
    nocc = np.array([len(per[n]) for n in orders])
    off = ~np.isin(orders, ON)
    on = np.isin(orders, ON)
    if off.sum() < 4 or on.sum() < 1:
        return None
    x = (orders - 130.5) * G / 100.
    c = np.polyfit(x[off], med[off], 2, w=np.sqrt(nocc[off]))
    ex = med - np.polyval(c, x)
    s = exp(orders)
    cs = np.polyfit(x[off], s[off], 2, w=np.sqrt(nocc[off]))
    sx = s - np.polyval(cs, x)
    w = nocc[on]
    f = FREF * np.sum(w * ex[on] * sx[on]) / np.sum(w * sx[on] ** 2)
    return dict(orders=orders.tolist(), median=med.tolist(), n_occ=nocc.tolist(), baseline=np.polyval(c, x).tolist(),
                excess=ex.tolist(), expected_f01=sx.tolist(), f=float(f),
                onband_mean_excess=float(np.sum(w * ex[on]) / np.sum(w)))

expcache = {}
def exp_fn(orders):
    key = tuple(orders)
    if key not in expcache:
        expcache[key] = expected(orders)
    return expcache[key]

res = {}
rng = np.random.default_rng(7)
for pj in sys.argv[3:]:
    pts = json.load(open(pj))
    occtab = table(pts)
    occs = sorted(occtab)
    base = excess(occtab, occs, exp_fn)
    if base is None:
        continue
    bs = []
    for _ in range(400):
        samp = list(rng.choice(occs, len(occs), replace=True))
        r = excess(occtab, samp, exp_fn)
        if r is not None:
            bs.append((r['f'], r['onband_mean_excess']))
    bs = np.array(bs)
    base.update(n_occ_total=len(occs), f_boot_sd=float(bs[:, 0].std()),
                f_p025=float(np.percentile(bs[:, 0], 2.5)), f_p975=float(np.percentile(bs[:, 0], 97.5)),
                f_upper95=float(np.percentile(bs[:, 0], 95)),
                excess_boot_sd=float(bs[:, 1].std()))
    name = os.path.basename(pj).replace('soir_ch_points_', '').replace('.json', '')
    res[name] = base
    print(name, 'n_occ', len(occs), 'f %.4f  95%% CI %.4f to %.4f  upper95 %.4f  on-band excess %.4f +- %.4f' % (
        base['f'], base['f_p025'], base['f_p975'], base['f_upper95'], base['onband_mean_excess'], base['excess_boot_sd']))
json.dump(res, open(OUTJ, 'w'), indent=1)
