"""Aerosol extinction near 3.0 um from SOIR orders 148 to 150, for comparison with Wilquet et al. 2012.
Per occultation and bin: slant opacity tau = -ln(median T over pixels 100 to 220) at each tangent altitude; a fit of
ln tau = a - z/H over 74 to 90 km (tau 0.02 to 5) gives an exponential extinction beta(z) = tau(z) / sqrt(2 pi (R+z) H).
Reports beta at 80 km and the altitude where slant opacity is 1, by latitude band.
Usage: python3 -I soir_ext30.py npzdir out.json"""
import sys, glob, os, json, numpy as np
R = 6051.8; rows = []
for f in sorted(glob.glob(sys.argv[1] + '/*_1[45][890]*.npz')):
    o = int(''.join(c for c in os.path.basename(f).split('_')[2][:3] if c.isdigit()))
    if o not in (148, 149, 150): continue
    d = np.load(f)
    for b in np.unique(d['bin']):
        m = d['bin'] == b; z = d['alt'][m]; T = np.nanmedian(d['T'][m][:, 100:220], axis=1)
        ok = np.isfinite(T) & (T > np.exp(-5)) & (T < np.exp(-0.02)) & (z > 74) & (z < 90)
        if ok.sum() < 6: continue
        tau = -np.log(T[ok]); p = np.polyfit(z[ok], np.log(tau), 1); H = -1 / p[0]
        if not 1 < H < 15: continue
        tau80 = np.exp(np.polyval(p, 80)); beta80 = tau80 / np.sqrt(2 * np.pi * (R + 80) * H)
        z1 = -p[1] / p[0]
        rows.append(dict(file=os.path.basename(f), bin=int(b), lat=float(np.nanmean(d['lat'][m])), H=float(H), beta80=float(beta80), z_tau1=float(z1)))
out = {}
for nm, lo, hi in [('|lat|<30', 0, 30), ('30-60', 30, 60), ('|lat|>60', 60, 91)]:
    s = [r for r in rows if lo <= abs(r['lat']) < hi]
    if not s: continue
    b = np.array([r['beta80'] for r in s]); z1 = np.array([r['z_tau1'] for r in s]); H = np.array([r['H'] for r in s])
    out[nm] = dict(n=len(s), beta80_median=float(np.median(b)), beta80_p10=float(np.percentile(b, 10)), beta80_p90=float(np.percentile(b, 90)),
                   z_tau1_median=float(np.median(z1)), H_median=float(np.median(H)))
    print('%-9s n %3d  beta(80 km) median %.2e km-1 (10-90%% %.2e to %.2e)  slant tau=1 at %.1f km  H %.1f km' % (nm, len(s), *[out[nm][k] for k in ('beta80_median', 'beta80_p10', 'beta80_p90', 'z_tau1_median', 'H_median')]))
json.dump(dict(rows=rows, bands=out), open(sys.argv[2], 'w'), indent=1)
