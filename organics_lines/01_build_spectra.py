"""Build Venus-frame line-to-continuum spectra for the small-molecule search (see PREREGISTRATION.md).

JCMT (J22, J23, J25): same files, Doppler correction and quality cut as jcmt_phosphine/02_test.py. Each observation
is divided by its own continuum (median over the band), resampled onto a 0.5 MHz grid in Venus rest frequency, and
stacked with weights 1/rms^2 (rms after a first-order fit). Grid points covered by at least 90% of the total weight are kept.
ALMA 12 m (A12): whole-disc l:c from alma_injection_recovery/spectra.npz (SOURCE frame).
ACA: continuum-weighted template spectrum from alma_glycine/spectra.npz, divided by the nominal disc level.

Usage: python3 -I 01_build_spectra.py <jcmt fits dir> <jcmt index.json> <alma 12m spectra.npz> <aca spectra.npz> out.npz
Output keys per set S: S_f (MHz, Venus rest, ascending, may hold several segments), S_y (l:c minus 1), S_seg (segment id).
"""
import sys, os, json
import numpy as np
from astropy.io import fits

fdir, idxf, a12f, acaf, outf = sys.argv[1:6]
C = 299792.458
out = {}

# ---------------- JCMT ----------------
GRID = np.arange(265900.0, 267700.0 + 1e-9, 0.5)          # MHz, Venus rest
idx = json.load(open(idxf))


def load(r):
    h = fits.open(os.path.join(fdir, r['file']))
    H = h[0].header
    y = np.asarray(h[0].data, float).reshape(-1)
    p = np.arange(1, y.size + 1)
    fb = H['CRVAL3'] + (p - H['CRPIX3']) * H['CD3_3']      # GHz, barycentric
    ftopo = fb * (1.0 - r['velosys'] / 1000.0 / C)         # VELOSYSA, sign -1 as in the phosphine test
    frest = ftopo * 1e3 * (1.0 + r['venus_deldot_kms'] / C)  # MHz in Venus rest frame
    return frest, y


def resample(f, y):
    g = np.full(GRID.size, np.nan)
    ok = np.isfinite(y)
    i = np.round((f[ok] - GRID[0]) / 0.5).astype(int)
    k = (i >= 0) & (i < GRID.size)
    s = np.bincount(i[k], y[ok][k], GRID.size); n = np.bincount(i[k], None, GRID.size)
    g[n > 0] = s[n > 0] / n[n > 0]
    # fill single empty bins (0.55 km/s channels on a 0.5 MHz grid rarely leave any, kept for safety)
    f_ = np.isfinite(g)
    for j in range(1, g.size - 1):
        if not f_[j] and f_[j - 1] and f_[j + 1]:
            g[j] = 0.5 * (g[j - 1] + g[j + 1])
    return g


for S, DS in (('J22', 'D3'), ('J23', 'D4'), ('J25', 'D5')):
    rows = [r for r in idx if DS in r['datasets']]
    byobs = {}
    for r in rows:
        f, y = load(r)
        cont = np.nanmedian(y)
        if not np.isfinite(cont) or cont <= 10:            # continuum must be kept (> 10 K)
            continue
        byobs.setdefault(r['obsid'], []).append(resample(f, y / cont - 1.0))
    specs, rms, nanf = [], [], []
    for o, lst in byobs.items():
        with np.errstate(all='ignore'):
            g = np.nanmean(np.array(lst), axis=0)
        fin = np.isfinite(g)
        c = np.polyfit(GRID[fin], g[fin], 1)
        specs.append(g); rms.append(np.std(g[fin] - np.polyval(c, GRID[fin]))); nanf.append(1 - fin.mean())
    specs = np.array(specs); rms = np.array(rms); nanf = np.array(nanf)
    med = np.median(rms)
    keep = (rms <= 2 * med)
    # remove each observation's linear trend, then stack; keep grid points covered by >= 90% of the total weight
    Sk = specs[keep].copy()
    for j in range(Sk.shape[0]):
        fin = np.isfinite(Sk[j]); Sk[j] -= np.polyval(np.polyfit(GRID[fin], Sk[j][fin], 1), GRID)
    W = 1 / rms[keep] ** 2
    cov = np.sum(np.isfinite(Sk) * W[:, None], 0) / np.sum(W)
    with np.errstate(all='ignore'):
        st = np.nansum(Sk * W[:, None], 0) / np.sum(np.isfinite(Sk) * W[:, None], 0)
    st[cov < 0.9] = np.nan
    ok = np.isfinite(st)
    out[S + '_f'] = GRID[ok]; out[S + '_y'] = st[ok]; out[S + '_seg'] = np.zeros(ok.sum(), int)
    print(f'{S}: {len(byobs)} obs with continuum, kept {keep.sum()}, coverage {GRID[ok].min():.1f}..{GRID[ok].max():.1f} MHz '
          f'({ok.sum()} pts), stack rms after linear fit {np.std(st[ok] - np.polyval(np.polyfit(GRID[ok], st[ok], 1), GRID[ok])):.2e}')

# ---------------- ALMA 12 m ----------------
z = np.load(a12f)
f_, y_, s_ = [], [], []
for j, (tag, rest) in enumerate((('hdo', 266161.07), ('ph3', 266944.5))):
    v = z[tag + '_v']; y = z[tag + '|whole disc']
    f = rest * (1 - v / C); o = np.argsort(f)
    f_.append(f[o]); y_.append(y[o] - np.nanmedian(y)); s_.append(np.full(f.size, j))
out['A12_f'] = np.concatenate(f_); out['A12_y'] = np.concatenate(y_); out['A12_seg'] = np.concatenate(s_)
print(f"A12: {out['A12_f'].size} pts, rms {np.nanstd(out['A12_y']):.2e}")

# ---------------- ACA ----------------
z = np.load(acaf)
NOM = float(z['NOM'])
f_, y_, s_ = [], [], []
for j, s in enumerate([str(x) for x in z['spws']]):
    f = z[s + '_nu'] / 1e6; y = z[s + '|template'] / NOM
    ok = np.isfinite(y)
    f_.append(f[ok]); y_.append(y[ok]); s_.append(np.full(ok.sum(), j))
out['ACA_f'] = np.concatenate(f_); out['ACA_y'] = np.concatenate(y_); out['ACA_seg'] = np.concatenate(s_)
print(f"ACA: {out['ACA_f'].size} pts in {len(z['spws'])} windows")
np.savez(outf, **out)
