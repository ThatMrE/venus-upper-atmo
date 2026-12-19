# usage: python3 -I 17_rsr_stack.py KDIR OUTNPZ SEGSPEC [SEGSPEC ...]
#   SEGSPEC = label:XONLY_NPZ:S_SEG_NPZ:S_FREE_NPZ:FREE0:FREE1:NOISE0:NOISE1
# Multi-pass, multi-segment two-band differential, stacked in model ray-altitude bins.
# Per 4 s block:
#   X ratio  = (<px> - Xnoise) / (Xfree - Xnoise)                       (linear, noise-subtracted)
#   S ratio  = (sig - ctrl) / Sfree    ctrl = same estimator 7-11 Hz off the line (removes estimator bias per block)
#   errors   : X from the scatter of px in the no-signal window; S from the scatter of ctrl
#   geometry : straight-line height h_sl and spacecraft-limb distance D from SPICE (DSS-43), per block
#   altitude : VIRA-like refractivity model (as 15_model_mapping.py), thin screen, using the block's own D
# Per altitude bin and segment: d = 10 log10(<S>/<X>) = A_X - A_S (defocusing cancels). Segments are
# combined with inverse-variance weights. Blocks below the model's mapping range (super-refraction) go in one bin.
import sys, glob, numpy as np, spiceypy as sp
KD, OUT, SPECS = sys.argv[1], sys.argv[2], sys.argv[3:]
for k in glob.glob(KD + '/*.BSP') + glob.glob(KD + '/*.TLS') + glob.glob(KD + '/*.BPC') + glob.glob(KD + '/*.TPC'):
    sp.furnsh(k)
R = 6051.8

# ---- refractivity model (same as 15_model_mapping.py) ----
hz = np.arange(30, 120, 0.05)
H = np.interp(hz, [30, 50, 60, 70, 120], [6.4, 6.0, 5.2, 4.6, 4.2])
lnN = np.log(370.0) - np.cumsum(np.r_[0, np.diff(hz) / H[1:]]); N = np.exp(lnN - (lnN[np.argmin(abs(hz - 50))] - np.log(370.0)))
nref = 1 + N * 1e-6; a_ = nref * (R + hz)
dl = np.gradient(np.log(nref), a_)
alpha = np.array([-2 * a_[i] * np.trapezoid(dl[i:], np.arccosh(np.clip(a_[i:] / a_[i], 1, None))) for i in range(len(a_))])
OK = hz > 44.5
def ray_alt(hsl, D):
    hs = (a_ - D * np.tan(alpha) - R)[OK]
    return np.interp(hsl, hs, hz[OK], left=np.nan, right=np.nan) if hsl >= hs.min() else 40.0   # 40 = "below ~45 km"

rows = []
for spec in SPECS:
    lab, XN, SE, SF, f0, f1, n0, n1 = spec.split(':'); f0, f1, n0, n1 = map(float, (f0, f1, n0, n1))
    x = np.load(XN); T, px = x['T'], x['px']; t = T - T[0]
    se, sfr = np.load(SE), np.load(SF)
    Xf = np.median(px[(t > f0) & (t < f1)]); pn = px[(t > n0) & (t < n1)]; Xn = np.median(pn)
    Sf = np.median(sfr['sig'] - sfr['ctrl'])
    # per-4 s-block noise of the X mean (40 samples) and of the S estimate (from the off-line control scatter)
    xsd = np.std(pn[:len(pn) // 40 * 40].reshape(-1, 40).mean(1)) / (Xf - Xn)
    ssd = np.std(se['ctrl']) / Sf * np.sqrt(1.25)
    doy0 = int(T[0] // 86400); et0 = sp.str2et('2007-01-01T00:00:00') + (doy0 - 1) * 86400.0 + (T[0] - doy0 * 86400)
    for i, tb in enumerate(se['tb']):
        m = (t >= tb - 2) & (t < tb + 2)
        xr = (px[m].mean() - Xn) / (Xf - Xn); sr = (se['sig'][i] - se['ctrl'][i]) / Sf
        et = et0 + tb
        lt = sp.spkpos('-248', et, 'J2000', 'CN', 'DSS-43')[1]
        r = np.array(sp.spkpos('-248', et - lt, 'J2000', 'NONE', 'VENUS')[0])
        ve = np.array(sp.spkpos('VENUS', et - lt, 'J2000', 'NONE', 'SSB')[0]); gs = np.array(sp.spkpos('DSS-43', et, 'J2000', 'NONE', 'SSB')[0])
        e = (gs - ve) / np.linalg.norm(gs - ve); hsl = np.linalg.norm(r - (r @ e) * e) - R; D = abs(r @ e)
        rows.append((lab, tb, hsl, D, ray_alt(hsl, D), xr, xsd, sr, ssd))
    print('%-10s Xfree/noise %.1f dB  S free SNR %.1f dB  per-block sd: X %.4f  S %.4f   D %.0f km' %
          (lab, 10 * np.log10((Xf - Xn) / Xn), np.median(sfr['snr']), xsd, ssd, rows[-1][3]))

labs = sorted(set(r[0] for r in rows))
A = np.array([r[1:] for r in rows], dtype=float); L = np.array([r[0] for r in rows])
np.savez(OUT, A=A, L=L)
bins = [(64, 80), (60, 64), (57, 60), (54, 57), (51, 54), (48, 51), (45, 48), (39, 45)]
def seg_bin(l, lo, hi):
    m = (L == l) & (A[:, 3] >= lo) & (A[:, 3] < hi)
    if m.sum() < 2: return None, '  .'
    X, S = A[m, 4].mean(), A[m, 6].mean(); sx = np.sqrt(np.sum(A[m, 5] ** 2)) / m.sum(); ss = np.sqrt(np.sum(A[m, 7] ** 2)) / m.sum()
    if S <= 2 * ss: return None, '  n%d S<2sd' % m.sum()
    if X <= 2 * sx: return None, '  n%d X<2sd' % m.sum()
    d = 10 * np.log10(S / X); sd = 4.343 * np.sqrt((ss / S) ** 2 + (sx / X) ** 2 + 0.10 ** 2 / m.sum())
    return (d, sd), '  n%-3d %+5.1f +- %.1f' % (m.sum(), d, sd)
# per-segment anchor: weighted mean of its own bins at 57-80 km (expected A_X - A_S there: 0.1-0.3 dB)
anchor = {}
for l in labs:
    v = [seg_bin(l, lo, hi)[0] for lo, hi in bins[:3]]; v = [x for x in v if x]
    anchor[l] = (np.sum([d / e ** 2 for d, e in v]) / np.sum([1 / e ** 2 for d, e in v])) if v else 0.0
summary = {}
for mode in ('raw', 'anchored'):
    print('\nS-X differential = A_X - A_S (dB), %s%s' % (mode, ': each segment shifted so its 57-80 km bins average 0 (offsets ' +
          ', '.join('%s %+.2f' % (l, anchor[l]) for l in labs) + ')' if mode == 'anchored' else ''))
    print('combined error = statistical x sqrt(chi2/dof) when the segments disagree. Bin 39-45 = below the model mapping (super-refraction).')
    print('%-8s' % 'alt(km)' + ''.join('%-24s' % l for l in labs) + 'combined')
    out = []
    for lo, hi in bins:
        line = '%2d-%-5d' % (lo, hi); ds, ws = [], []
        for l in labs:
            r, txt = seg_bin(l, lo, hi)
            if r:
                d = r[0] - (anchor[l] if mode == 'anchored' else 0); ds.append(d); ws.append(1 / r[1] ** 2)
                txt = '  n%-3s %+5.1f +- %.1f' % (txt.split()[0][1:], d, r[1])
            line += '%-24s' % txt
        if ds:
            ds, ws = np.array(ds), np.array(ws); dm = np.sum(ds * ws) / np.sum(ws); sdm = 1 / np.sqrt(np.sum(ws))
            chi = np.sum((ds - dm) ** 2 * ws) / max(len(ds) - 1, 1); sdi = sdm * max(1, np.sqrt(chi))
            line += '%+5.2f +- %.2f  (chi2/dof %.1f, n_seg %d)' % (dm, sdi, chi, len(ds)); out.append((lo, hi, dm, sdi, len(ds), chi))
        print(line)
    summary[mode] = np.array(out)
np.savez(OUT, A=A, L=L, raw=summary['raw'], anchored=summary['anchored'], labs=np.array(labs), anchor=np.array([anchor[l] for l in labs]))
