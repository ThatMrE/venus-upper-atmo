"""Amendment 8F: benzene nu12 Q branch (about 3048 cm-1) in SOIR order 136 (3039 to 3065 cm-1).
Per spectrum: tau = -ln T; a quadratic in pixel (pixels 30 to 289) is removed from tau and from the template;
pixels within 0.25 cm-1 of strong known lines are masked; tau residual is regressed on the template band part ->
slant column N (cm-2). Altitude bins 60-70, 70-80, 80-90, 90-110 km: mean N over occultations, error = standard
error over occultations. Nulls: template shifted by +2 and -2 cm-1. Detection rule as 8E.
Mixing ratio limit uses n(z) = 9.5e17 exp(-(z-70)/5.3) cm-3 and path 2 sqrt(2 R H), R 6122 km, H 5.3 km (rough).
AOTF leakage from neighbouring orders is ignored (it dilutes the band by a modest factor).
Usage: python3 -I soir_benzene.py npzdir hitran_dir benzene_xs.txt out.json"""
import sys, glob, json
import numpy as np
nd, hd, fx, out = sys.argv[1:5]
def rd(f):
    a = []
    for l in open(f, errors='replace'):
        p = l.replace(',', ' ').split()
        try: a.append([float(p[0]), float(p[1])])
        except (ValueError, IndexError): pass
    a = np.array(a); return a[np.argsort(a[:, 0])]
X = rd(fx)
if X[:, 0].max() < 100: X[:, 0] = 1e4 / X[:, 0]; X = X[np.argsort(X[:, 0])]   # micrometres -> cm-1
lines = []
for mol, smin in (('CO2', 1e-27), ('H2O', 1e-23), ('HCl', 1e-21), ('CH4', 1e-20)):
    for l in open(f'{hd}/{mol}.par'):
        try: nu, S = float(l[3:15]), float(l[15:25])
        except ValueError: continue
        if 3035 < nu < 3070 and S > smin: lines.append(nu)
lines = np.array(lines)
pix = np.arange(320); use = (pix >= 30) & (pix <= 289); FW = 0.13
def tmpl(nu, shift=0.0):
    s_ = FW / 2.3548; xs, ys = X[:, 0] + shift, X[:, 1]
    k = (xs > nu.min() - 2) & (xs < nu.max() + 2); xs, ys = xs[k], ys[k]
    return np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s_) ** 2)) / max(np.sum(np.exp(-0.5 * ((xs - w) / s_) ** 2)), 1e-30) for w in nu])
bins = [(60, 70), (70, 80), (80, 90), (90, 110)]; shifts = {'benzene': 0.0, 'shift+2': 2.0, 'shift-2': -2.0}
per = {k: {b: [] for b in bins} for k in shifts}; nspec = 0
for f in sorted(glob.glob(f'{nd}/*_136.npz')):
    d = np.load(f); occ = f.split('/')[-1][:12]
    acc = {k: {b: [] for b in bins} for k in shifts}
    for i in range(len(d['alt'])):
        T = d['T'][i].astype(float); z = d['alt'][i]
        b = next((bb for bb in bins if bb[0] <= z < bb[1]), None)
        if b is None or not np.all(np.isfinite(T[use])) or np.median(T[use]) < 0.05 or np.median(T[use]) > 0.995: continue
        nu = 136 * np.polyval(d['pixwn'][i], pix); tau = -np.log(np.clip(T, 1e-4, None))
        m = use & np.array([np.all(abs(lines - v) > 0.25) for v in nu]) if len(lines) else use
        P = np.vstack([pix ** 2, pix, np.ones(320)]).T
        r = tau - P @ np.linalg.lstsq(P[m], tau[m], rcond=None)[0]
        nspec += 1
        for k, sh in shifts.items():
            t = tmpl(nu, sh); tb = t - P @ np.linalg.lstsq(P[m], t[m], rcond=None)[0]
            if np.sum(tb[m] ** 2) <= 0: continue
            acc[k][b].append(np.sum(tb[m] * r[m]) / np.sum(tb[m] ** 2))
    for k in shifts:
        for b in bins:
            if acc[k][b]: per[k][b].append(float(np.mean(acc[k][b])))
outd = {'n_spectra': nspec, 'n_mask_lines': int(len(lines)), 'xs_peak_cm2': float(X[(X[:, 0] > 3040) & (X[:, 0] < 3056), 1].max()), 'bins': {}}
for b in bins:
    e = {}
    for k in shifts:
        v = np.array(per[k][b]); e[k] = dict(n_occ=len(v), N=float(v.mean()) if len(v) else None,
                                              se=float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else None)
    B = e['benzene']
    if B['se']:
        zz = B['N'] / B['se']; nul = max(abs(e[k]['N']) for k in ('shift+2', 'shift-2'))
        det = zz > 3 and nul < abs(B['N']) / 3; ul = max(B['N'], 0) + 3 * B['se']
        zc = 0.5 * (b[0] + b[1]); n = 9.5e17 * np.exp(-(zc - 70) / 5.3); L = 2 * np.sqrt(2 * 6122e5 * 5.3e5)
        e.update(z=zz, verdict='detected' if det else 'not detected', ul3_slant=ul, ul3_mixing_ratio=ul / (n * L))
    outd['bins']['%d-%d km' % b] = e
    print('%d-%d km' % b, json.dumps({k: e[k] for k in e if k not in shifts}, default=float), {k: (e[k]['n_occ'], e[k]['N'], e[k]['se']) for k in shifts})
json.dump(outd, open(out, 'w'), indent=1, default=float)
