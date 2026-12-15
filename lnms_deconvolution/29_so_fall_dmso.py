"""SO+/SO2+ fall at low energy from published cross sections, and dimethyl sulfoxide (DMSO) as the mass-47 carrier.
A. Lindsay, Straub, Smith and Stebbings 1996 (JGR 101, 21151; doi 10.1029/96JE02264; table via the Rice University atomic
   collisions data page) give absolute SO2+ and SO+ cross sections. Their SO+/SO2+ at 22 and 30 eV relative to 70 eV is compared
   with what scans 39 (30 eV) and 40 (22 eV) allow, for an offset between nominal and effective electron energy.
B. DMSO (NIST C67685): companion ions per m/z 47 against the channels, summed and scan by scan (as script 27 part C).
Usage: python3 -I 29_so_fall_dmso.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_m47_dir dmso_jdx"""
import sys, numpy as np
from scipy.stats import gamma, poisson
DM = sys.argv[5]; S28 = sys.argv[3]
src = open(S28).read().split("NS = len(B70)")[0]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], '.', sys.argv[4]]
exec(src)
print('A. SO+ fall')
rho = 0.576
for i in [39, 40]:
    so2 = amp('63.962', 63.96202, i) * resp('47.966', 47.96699, i); N = df.loc[i, '47.966']
    print(i, df.loc[i, 'eV'], 'counts', N, 'SO+ at 70 eV ratio %.0f' % (rho * so2), 'k_max %.2f' % ((N - bk['47.966']) / (rho * so2)))
# Lindsay 1996 SO+/SO2+
E = np.array([15, 20, 25, 30, 35, 40, 50, 60, 80, 100]); s2 = np.array([.258, .782, 1.13, 1.40, 1.50, 1.60, 1.73, 1.83, 1.90, 1.92]); s1 = np.array([.005, .212, .712, 1.12, 1.26, 1.35, 1.44, 1.52, 1.55, 1.59])
r = s1 / s2; r70 = np.interp(70, E, r)
for e in [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]: print(e, 'ratio %.3f fall %.2f' % (np.interp(e, E, r), np.interp(e, E, r) / r70))
print('70 eV ratio', r70)
print('offset | 30 eV: fall, implied f48 | 22 eV: fall, implied f48')
for off in [0, 1, 1.5, 2, 2.5, 3, 4]:
    row = []
    for i, e in [(39, 30), (40, 22)]:
        k = np.interp(e - off, E, r) / r70
        so2 = amp('63.962', 63.96202, i) * resp('47.966', 47.96699, i); N = df.loc[i, '47.966']
        a47 = amp('47.000', 46.99555, i) - (pred47(i) - bk['47.000']) / resp('47.000', 46.99555, i)
        f = (N - bk['47.966'] - k * rho * so2) / (a47 * resp('47.966', 48.00337, i)); row.append('%.2f, %.2f' % (k, f))
    print(off, ' | '.join(row))
print('\nB. DMSO')
pat = nist_pat(DM); r = lambda m: pat.get(m, 0) / pat[47]
print('DMSO per m/z 47: 48 %.2f, 61 %.2f, 62 %.2f, 63 %.2f, 78 %.2f, 35 %.2f, 34 %.2f, 29 %.2f, 45 %.2f' % tuple(r(m) for m in [48, 61, 62, 63, 78, 35, 34, 29, 45]))
A = {i: max((df.loc[i, '47.000'] - pred47(i)) / resp('47.000', 46.99555, i), 0) for i in B70}
for ch, m, mass in [('62.994', 63, 62.99042), ('60.968', 61, 61.01120), ('61.977', 62, 62.01902), ('35.005', 35, 34.99500)]:
    need = sum(A[i] * r(m) * resp(ch, mass, i) for i in B70); obs = df.loc[B70, ch].sum(); room = obs - bk[ch] * len(B70)
    print('%s m/z %d: needs %.0f, holds %.0f above background (95%% up to %.0f), resp %.2f' % (ch, m, need, room, gamma.ppf(.95, obs + 1) - bk[ch] * len(B70), np.median([resp(ch, mass, i) for i in B70])))
    bad = [(df.loc[i, 'alt'], A[i] * r(m) * resp(ch, mass, i), df.loc[i, ch]) for i in B70 if poisson.cdf(df.loc[i, ch], bk[ch] + A[i] * r(m) * resp(ch, mass, i)) < 0.01]
    if bad: print('   scans short (p<0.01): ' + '; '.join('%.1f km needs %.0f has %d' % b for b in bad))
x = np.array([A[i] for i in B70]); y = np.array([df.loc[i, '62.994'] - bk['62.994'] for i in B70]); ok = (x > 3) & (y > 3)
print('63/47 ratio per scan median %.2f, log scatter %.2f, corr %.2f (n %d)' % (np.median(y[ok] / x[ok]), np.std(np.log(y[ok] / x[ok])), np.corrcoef(x[ok], y[ok])[0, 1], ok.sum()))
