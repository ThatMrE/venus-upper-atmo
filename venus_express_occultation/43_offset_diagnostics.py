# usage: python3 -I 43_offset_diagnostics.py BEND_NP MODEL_NP META_TXT OUTNPZ
# Diagnostics for the ~2.5x offset vs the Oschlisniok thesis (north polar vapor, late 2008 to 2012).
#  (A) thesis method (SO2MODE=profile, default; fixed150 = the first pass): Abel-invert the measured X absorption tau(a) (dB) to a local absorptivity alpha(r) (dB/km),
#      subtract CO2 (Ho, eq 4.20a) and SO2 (eq 4.20e, per-profile value from 51-54 km), divide by the H2SO4 coefficient -> local vapor q(z) in ppm.
#  (B) altitude and pressure of the deepest usable level for each profile.
#  (C) sensitivity of our limb-shape q to the shape: what peak a sharper, deeper or higher shape would need.
import sys, importlib.util, numpy as np
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
L.FX = 8.4189; R = 6051.8
b = np.load(sys.argv[1], allow_pickle=True); m = np.load(sys.argv[2]); PL = list(m['PL'])
meta = {s.split()[0]: s.split() for s in open(sys.argv[3]) if s.strip()}
def sm(y, w):
    w = max(1, int(w)); return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')[:len(y)]
import os; SO2MODE = os.environ.get('SO2MODE', 'profile')   # 'profile' (thesis method) or 'fixed150'
out = {}; rows = []
for lab in [k for k in m.files if k != 'PL']:
    mt = meta[lab]; lat, sev = float(mt[3]), float(mt[6])
    if lat < 75 or 75 <= sev <= 95: continue           # polar, HGA1 only
    yr = int(mt[2][:4])
    a, h, p, T, phi, xr = (b[k + '_' + lab] for k in ('a', 'h', 'p', 'T', 'phi', 'xr'))
    ok = np.isfinite(a) & np.isfinite(h) & np.isfinite(p) & np.isfinite(T) & (phi > 0) & (xr > 0) & (T > 150) & (T < 600)
    if ok.sum() < 30: continue
    o = np.argsort(a[ok])[::-1]; a, h, p, T, phi, xr = (v[ok][o] for v in (a, h, p, T, phi, xr))
    tau = -10 * np.log10(xr / phi)
    # resample onto a uniform impact-parameter grid (0.1 km), smooth over 1 km
    ag = np.arange(a.min(), a.max(), 0.1)[::-1]
    tg = sm(np.interp(ag, a[::-1], tau[::-1]), 10)
    tg -= np.median(tg[:30])                         # zero absorption at the top of the segment (above ~70 km)
    hg = np.interp(ag, a[::-1], h[::-1]); pg = np.exp(np.interp(ag, a[::-1], np.log(p[::-1]))); Tg = sm(np.interp(ag, a[::-1], T[::-1]), 10)
    dt = np.gradient(tg, ag)
    alpha = np.full(len(ag), np.nan)
    for i in range(5, len(ag)):
        aa = ag[:i]; x = np.sqrt(np.maximum(aa ** 2 - ag[i] ** 2, 1e-9))
        alpha[i] = -1 / np.pi * np.trapezoid(dt[:i] / x, aa) * -1   # ag runs downward, so the integral flips sign
        alpha[i] += -1 / np.pi * dt[i] * 2 * np.sqrt(0.1 / (2 * ag[i]))    # half-cell next to the singularity
    co2 = L.co2_abs(L.FX, pg, Tg); kv = L.h2so4_k('X', pg, Tg) * 1e-6
    # SO2 as in thesis sec 7.2-7.3: eq 4.20e per ppm; one value per profile, chosen so the vapor at 51-54 km
    # matches the saturation abundance there (about 0.1 ppm or less over 98% acid, so 0 here), held constant below 55 km
    k2 = 4.3e6 * L.FX ** 2 * (pg / 1.01325) ** 1.28 * Tg ** -2.91 * 1e-6
    b5 = (hg >= 51) & (hg <= 54)
    so2ppm = np.sum((alpha[b5] - co2[b5]) * k2[b5]) / np.sum(k2[b5] ** 2) if b5.sum() > 5 else np.nan
    if SO2MODE == 'fixed150': so2ppm = 150.0
    so2 = k2 * so2ppm * (hg <= 55)
    q = (alpha - co2 - so2) / kv
    out[lab] = np.array([hg, pg, Tg, tg, alpha, co2, so2, q]); out['so2_' + lab] = so2ppm
    i43 = np.argmin(np.abs(hg - 43)) if hg.min() <= 43.5 else None
    deep = np.where(hg <= hg.min() + 1.0)[0]
    # our limb-shape result for this segment
    r = m[lab]; ex = r[:, 1] - r[:, 4] - r[:, 5]; qs = 5 * ex / r[:, 6]
    qlimb = np.nanmean([qs[PL.index(2.6)], qs[PL.index(3.0)]]) if np.isfinite([qs[PL.index(2.6)], qs[PL.index(3.0)]]).any() else qs[PL.index(1.99)]
    rows.append((lab, yr, lat, hg.min(), pg.max(), np.nanmedian(q[deep]), q[i43] if i43 is not None else np.nan,
                 np.nanmax(sm(np.where(hg < 50, q, np.nan), 10)) if (hg < 50).any() else np.nan, qlimb,
                 np.interp(2.6, pg[::-1] if pg[0] > pg[-1] else pg, hg[::-1] if pg[0] > pg[-1] else hg)))
R_ = np.array([r[1:] for r in rows], float)
print('polar (75N+, HGA1) profiles: %d' % len(R_))
print('columns: deepest h (km), deepest p (bar), local q at deepest km, local q at 43 km, local q max below 50 km, limb-shape q, h at 2.6 bar')
for y in range(2008, 2013):
    k = R_[:, 0] == y
    if not k.any(): continue
    print('  %d n %2d  hmin %4.1f  pmax %4.2f  q_deep %5.1f  q_43 %5.1f [%d]  q_max<50 %5.1f  q_limb %5.1f  h(2.6 bar) %4.1f' % (
        y, k.sum(), *[np.nanmedian(R_[k, j]) for j in (2, 3, 4)], np.nanmedian(R_[k, 5]), np.isfinite(R_[k, 5]).sum(), *[np.nanmedian(R_[k, j]) for j in (6, 7, 8)]))
late = R_[:, 0] >= 2009
print('late 2008-2012 (year>=2009 here) medians: q_deep %.1f  q_43 %.1f  q_max<50 %.1f  q_limb %.1f  ratio deep/limb %.2f' % (
    *[np.nanmedian(R_[late, j]) for j in (4, 5, 6, 7)], np.nanmedian(R_[late, 4] / R_[late, 7])))
np.savez(sys.argv[4], rows=np.array(rows, dtype=object), **out)
