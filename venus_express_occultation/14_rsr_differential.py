# usage: python3 -I 14_rsr_differential.py XONLY_NPZ S_EGRESS_NPZ S_FREE_NPZ KDIR OUTNPZ
# Model-free two-band test: defocusing is the same at S and X, so
#   (S power loss) - (X power loss) = A_X - A_S  (differential absorption, dB),
# with both losses measured against free space after the egress. Height labels: straight-line (SPICE).
import sys, os, glob, numpy as np, spiceypy as sp
# pass-specific windows (seconds from record 0), defaults are pass 0123
FR0, FR1 = float(os.environ.get('FREE0', 3610)), float(os.environ.get('FREE1', 3800))
NZ0, NZ1 = float(os.environ.get('NOISE0', 2000)), float(os.environ.get('NOISE1', 3000))
XN, SE, SFR, KD, OUT = sys.argv[1:6]
for k in glob.glob(KD + '/*.BSP') + glob.glob(KD + '/*.TLS') + glob.glob(KD + '/*.BPC') + glob.glob(KD + '/*.TPC'):
    sp.furnsh(k)
x = np.load(XN); T, px = x['T'], x['px']; t = T - T[0]
se, sf = np.load(SE), np.load(SFR)
Xfree = np.median(px[(t > FR0) & (t < FR1)])
# X noise floor in the same 5 ms-average units: deep occultation (no signal)
Xnoise = np.median(px[(t > NZ0) & (t < NZ1)])
Sfree = np.median(sf['sig']); Sfree_sd = np.std(sf['sig']) / np.sqrt(len(sf['sig']))
doy0 = int(T[0] // 86400); et0 = sp.str2et('2007-01-01T00:00:00') + (doy0 - 1) * 86400.0
rows = []
for i, tb in enumerate(se['tb']):
    m = (t >= tb - 2) & (t < tb + 2)
    Px = px[m].mean() - Xnoise
    LX = 10 * np.log10(max(Px, 1e-12) / (Xfree - Xnoise))
    sig, nz = se['sig'][i], se['noise'][i]
    # S line power uncertainty: noise power in the 0.6 Hz-wide window (~3 bins), radiometer statistics over the block
    s_sd = nz * 3 / np.sqrt(3)
    et = et0 + (tb - doy0 * 86400 + T[0] % 86400 * 0) if False else et0 + (T[0] - doy0 * 86400) + tb
    st, lt = sp.spkpos('-248', et, 'J2000', 'CN', 'DSS-43')
    r = np.array(sp.spkpos('-248', et - lt, 'J2000', 'NONE', 'VENUS')[0])
    ve = np.array(sp.spkpos('VENUS', et - lt, 'J2000', 'NONE', 'SSB')[0]); gs = np.array(sp.spkpos('DSS-43', et, 'J2000', 'NONE', 'SSB')[0])
    e = (gs - ve) / np.linalg.norm(gs - ve); hsl = np.linalg.norm(r - (r @ e) * e) - 6051.8
    rows.append([tb, hsl, LX, sig / Sfree, s_sd / Sfree, se['snr'][i]])
rows = np.array(rows)
np.savez(OUT, rows=rows)
print('free-space S line SNR per 4 s block: %.1f dB' % np.median(sf['snr']))
print(' t(s)   h_sl(km)  X loss(dB)  S/Sfree (lin)  +-     S loss(dB)   S loss - X loss (dB)')
for r_ in rows:
    LS = 10 * np.log10(max(r_[3], 1e-6))
    print('%6.0f %8.1f %9.1f %10.3f %8.3f %9.1f %12.1f' % (r_[0], r_[1], r_[2], r_[3], r_[4], LS, LS - r_[2]))
# grouped linear-power estimate: mean S/Sfree vs mean X power ratio in bins of X loss
print('\nGrouped by X loss (linear averaging, so noise does not bias):')
print(' X-loss bin    n   <X ratio>  <S ratio> +- sd   S-X (dB)  95% range of S-X (dB)')
for lo, hi in [(-3, 0.5), (-6, -3), (-9, -6), (-12, -9), (-15, -12), (-20, -15), (-26, -20), (-40, -26)]:
    m = (rows[:, 2] >= lo) & (rows[:, 2] < hi)
    if m.sum() == 0: continue
    xr = np.mean(10 ** (rows[m, 2] / 10)); sr = rows[m, 3].mean(); sd = np.sqrt(np.sum(rows[m, 4] ** 2)) / m.sum()
    d = lambda s: 10 * np.log10(max(s, 1e-6) / xr)
    print('%4d..%4d  %3d  %8.4f  %8.4f +- %.4f  %8.1f   %6.1f .. %s   h_sl %.0f..%.0f' % (lo, hi, m.sum(), xr, sr, sd, d(sr),
          d(sr - 2 * sd), ('%.1f' % d(sr + 2 * sd)), rows[m, 1].min(), rows[m, 1].max()))
