"""Empirical adjacent-order leakage test for SOIR, using gas lines as tracers.

Usage: python3 -I soir_leakage.py npzdir calibdir out.json

Principle. At detector pixel p, order n records light at nu_n(p) = n g(p) (main) plus
leaked light from order n+1 at nu_{n+1}(p) = (n+1) g(p). Order n+1, recorded in the
same occultation, has that same wavenumber as its main signal at (nearly) the same
pixel. So the gas-line pattern of order n+1 appears as a ghost in order n, with an
amplitude ratio set by the AOTF passband. Regressing the line residuals of order n on
the line residuals of order n+1 (interpolated onto nu_{n+1}(p)) measures that ratio.
We compare it with the ratio predicted from the calibration AOTF transfer function:
  scale = measured / predicted   (1 means the calibration leakage is right).
Done for n+1 leaking into n ('up') and n-1 into n ('down').
"""
import sys, os, glob, json
from collections import defaultdict
import numpy as np

NPZ, CAL, OUTJ = sys.argv[1:4]
PIX = np.arange(30, 290)

aotf = {}
for ln in open(os.path.join(CAL, 'AOTF_TF_BINNING16.TAB')):
    p = ln.split(',')
    aotf[(int(p[0]), int(p[1]))] = np.array([float(v) for v in p[5:]])
AOFF = np.arange(-100, 100.05, 0.1)[:2001]
f2wn = [np.array([float(v) for v in ln.split(',')[3:8]]) for ln in open(os.path.join(CAL, 'AOTF_F_WN.TAB'))
        if ln.startswith('"F->WN"') and int(ln.split(',')[1]) == 4]
F2WN = np.mean(f2wn, axis=0)

def nuA(af):
    return F2WN[2] * af ** 2 + F2WN[3] * af + F2WN[4]

def weights(n, b, g, af):
    """Normalised AOTF weights for orders n-4..n+4 at pixels with dispersion g (nu/order)."""
    A = aotf.get((n, b), aotf.get((n, 1)))
    ms = np.arange(n - 4, n + 5)
    W = np.array([np.interp(m * g - nuA(af), AOFF, A, left=0, right=0) for m in ms])
    return ms, W / W.sum(0, keepdims=True)

def line_resid(T):
    """High-pass line optical depth: -ln T minus a clipped quadratic continuum (lines positive)."""
    tau = -np.log(np.clip(T[PIX], 1e-4, None)); x = (PIX - 160) / 130.
    keep = np.isfinite(tau)
    for _ in range(6):
        c = np.polyfit(x[keep], tau[keep], 2); r = tau - np.polyval(c, x)
        s = 1.4826 * np.median(np.abs(r[keep])) + 1e-9
        keep = np.isfinite(tau) & (r < 2.5 * s) & (r > -4 * s)
    # remove residual slow ripple with a running median over 25 pixels
    from scipy.ndimage import median_filter
    r = tau - np.polyval(c, x)
    return r - median_filter(r, 25, mode='nearest'), s

files = defaultdict(dict)
for f in sorted(glob.glob(os.path.join(NPZ, '*.npz'))):
    st = os.path.basename(f)[:-4]; obs, order = st.rsplit('_', 1)
    d = ''.join(ch for ch in order if ch.isdigit())
    if d and int(d) not in files[obs]:
        files[obs][int(d)] = f

def load(f, b):
    d = np.load(f); s = d['bin'] == b
    if s.sum() < 5:
        return None
    alt = d['alt'][s]; T = d['T'][s].astype(float); pw = d['pixwn'][s]; af = float(np.median(d['aotf'][s]))
    o = np.argsort(alt); alt, T, pw = alt[o], T[o], pw[o]
    good = []
    for j in range(len(alt)):
        mt = np.nanmean(T[j, PIX])
        if 0.15 < mt < 0.92 and np.all(np.isfinite(T[j, PIX])):
            good.append(j)
    if len(good) < 4:
        return None
    R = []; S = []
    for j in good:
        r, s = line_resid(T[j]); R.append(r); S.append(s)
    g = np.polyval(np.median(pw, axis=0), PIX)
    return dict(alt=alt[good], R=np.array(R), S=np.array(S), g=g, af=af)

out = []
for obs in sorted(files):
    orders = sorted(files[obs])
    for b in (1, 2):
        dat = {n: load(files[obs][n], b) for n in orders}
        dat = {n: v for n, v in dat.items() if v is not None}
        for n in dat:
            for dn, tag in ((1, 'up'), (-1, 'down')):
                m = n + dn
                if m not in dat:
                    continue
                A, B = dat[n], dat[m]
                ms, W = weights(n, b, A['g'], A['af'])
                w_leak = W[list(ms).index(m)]                     # weight of order m in order n, per pixel
                msB, WB = weights(m, b, B['g'], B['af'])
                nu_B = m * B['g']                                   # order m main wavenumbers at its pixels
                w_mainB = np.interp(m * A['g'], nu_B, WB[list(msB).index(m)])
                pred = w_leak / w_mainB                             # predicted ghost / main amplitude ratio
                X, Y = [], []
                for k, z in enumerate(A['alt']):
                    if z < B['alt'].min() or z > B['alt'].max():
                        continue
                    i = np.searchsorted(B['alt'], z); i = np.clip(i, 1, len(B['alt']) - 1)
                    t = (z - B['alt'][i - 1]) / (B['alt'][i] - B['alt'][i - 1] + 1e-9)
                    rB = (1 - t) * B['R'][i - 1] + t * B['R'][i]
                    rB_at = np.interp(m * A['g'], nu_B, rB)         # order m line pattern at order n's ghost wavenumbers
                    X.append(pred * rB_at); Y.append(A['R'][k])
                if len(X) < 3:
                    continue
                X = np.concatenate(X); Y = np.concatenate(Y)
                # robust slope through the origin; own lines of order n are outliers (clip both signs)
                keep = np.isfinite(X) & np.isfinite(Y)
                for _ in range(8):
                    a = np.sum(X[keep] * Y[keep]) / np.sum(X[keep] ** 2)
                    r = Y - a * X; s = 1.4826 * np.median(np.abs(r[keep]))
                    keep = np.isfinite(X) & np.isfinite(Y) & (np.abs(r) < 3 * s)
                se = s / np.sqrt(np.sum(X[keep] ** 2))
                # signal level: how strong the ghost-tracer lines are relative to noise
                snr = np.sqrt(np.sum(X[keep] ** 2)) / s
                out.append(dict(obs=obs, bin=b, n=n, m=m, dir=tag, scale=float(a), se=float(se), snr=float(snr),
                                pred_mean=float(np.mean(pred)), npix=int(keep.sum())))
                print(obs, b, n, m, tag, 'scale %.2f +- %.2f  pred ratio %.3f  snr %.1f' % (a, se, np.mean(pred), snr), flush=True)

json.dump(out, open(OUTJ, 'w'), indent=1)
# summary by order and direction (inverse-variance weighted), strong tracers only
summ = defaultdict(list)
for r in out:
    if r['snr'] > 5 and np.isfinite(r['se']) and r['se'] > 0:
        summ[(r['n'], r['dir'])].append((r['scale'], r['se']))
print('ORDER DIR N weighted_scale se median')
for k in sorted(summ):
    v = np.array(summ[k]); w = 1 / v[:, 1] ** 2
    print(k[0], k[1], len(v), round(float(np.sum(w * v[:, 0]) / np.sum(w)), 3), round(float(1 / np.sqrt(np.sum(w))), 3), round(float(np.median(v[:, 0])), 3))
