"""Amendment 17, step 3: latitude and local position of the slit centre for each Venus spectral frame, from the
guider disk fits (02). Slit centre in the guider image: x 235, y 282.7 (5 arcsec dekker assumed centred on the bar).
Two hemisphere conventions are reported: H1 (guider -x is Venus north) and H2 (+x is north).
Usage: python3 -I 03_frame_latitudes.py <guider_geom.json> <horizons.txt> <out.json> <venus frame fits ...>"""
import sys, json, numpy as np
from astropy.io import fits
sys.path.insert(0, '')
gj, hzf, out, files = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
G = json.load(open(gj))
def tsec(s): h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x)
gt = np.array([tsec(g['time']) for g in G]); gx = np.array([g['xc'] for g in G]); gy = np.array([g['yc'] for g in G]); gr = np.array([g['r_px'] for g in G])
ok = np.array([g['rms'] < 2 and g['nedge'] > 150 for g in G])
import datetime as dt
L = open(hzf).read().split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
hz = []
for l in L:
    p = [x.strip() for x in l.split(',')]; t = dt.datetime.strptime(p[0], '%Y-%b-%d %H:%M')
    nums = [float(x) for x in p[3:] if x]; hz.append([t.hour * 3600 + t.minute * 60] + nums[:10])
hz = np.array(hz)
SX, SY = 235.0, 282.7
res = []
for f in files:
    h = fits.getheader(f); t0 = tsec(h['TIME_OBS']); t1 = t0 + h['ITIME'] * h['CO_ADDS'] + 5
    sel = ok & (gt >= t0 - 20) & (gt <= t1 + 20)
    if sel.sum() == 0:
        j = np.argsort(np.abs(gt - t0)); sel = np.zeros(len(gt), bool); sel[j[:2]] = True
    xc, yc, rp = np.median(gx[sel]), np.median(gy[sel]), np.median(gr[sel])
    Rasec = np.interp(t0, hz[:, 0], hz[:, 4]) / 2; B = np.radians(np.interp(t0, hz[:, 0], hz[:, 6]))
    sc = Rasec / rp
    w = (SY - yc) * sc                       # toward +y: away from the bright limb (anti-solar, night side)
    out_h = {}
    for nm, sgn in (('H1', -1), ('H2', 1)):
        u = sgn * (SX - xc) * sc             # toward Venus north
        z2 = Rasec ** 2 - u ** 2 - w ** 2
        if z2 <= 0: out_h[nm] = None; continue
        z = np.sqrt(z2)
        lat = np.degrees(np.arcsin((u * np.cos(B) + z * np.sin(B)) / Rasec))
        out_h[nm] = round(float(lat), 1)
    mu = float(np.sqrt(max(Rasec ** 2 - ((SX - xc) * sc) ** 2 - w ** 2, 0)) / Rasec)
    res.append(dict(frame=f.split('/')[-1], t=h['TIME_OBS'][:8], itime=h['ITIME'], coadd=h['CO_ADDS'], am=h['TCS_AM'],
                    ngd=int(sel.sum()), u_abs_arcsec=round(float(abs(SX - xc) * sc), 2), w_arcsec=round(float(w), 2),
                    mu=round(mu, 3), lat_H1=out_h['H1'], lat_H2=out_h['H2'], R_arcsec=round(float(Rasec), 2)))
json.dump(res, open(out, 'w'), indent=1)
for r in res: print(r['frame'].split('.')[-3], r['t'], r['itime'], r['ngd'], 'w %+.1f' % r['w_arcsec'], 'mu %.2f' % r['mu'], 'H1 %s H2 %s' % (r['lat_H1'], r['lat_H2']))
