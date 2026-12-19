"""Amendment 18, step 1: stream VIRTIS-H calibrated cubes from the PSA, keep night-side spectra that pass the
registered selection (incidence > 95 deg, emission < 60 deg, |lat| < 50 deg, valid geometry, no flagged values in
the index windows), and store per-spectrum window means. Files are deleted after reading.
Windows (um): order 5 (2.19-2.73 um): SO2 2.455-2.465 / 2.440-2.446, H2O 2.385-2.395 / 2.360-2.370;
order 6 (2.00-2.50 um): CO 2.305-2.320 / 2.290-2.300, noise 2.20-2.27 (robust sd about a line, relative to mean).
Order choice rule: the order whose centre is nearest the window centre.
Usage: python3 -I 01_extract.py <list.json> <set: ref|test> <work dir> <out.npz> [n_workers=4]"""
import sys, os, json, subprocess, tempfile, shutil, numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vh_read import read_cal, read_geo
lf, which, work, out = sys.argv[1:5]; NW = int(sys.argv[5]) if len(sys.argv) > 5 else 4
B = 'https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VIRTIS/'
items = json.load(open(lf))[which]; os.makedirs(work, exist_ok=True)
W = {'so2_f': (5, 2.455, 2.465), 'so2_r': (5, 2.440, 2.446), 'h2o_f': (5, 2.385, 2.395), 'h2o_r': (5, 2.360, 2.370),
     'co_f': (6, 2.305, 2.320), 'co_r': (6, 2.290, 2.300)}
CACHE = os.path.join(work, 'cache_' + which); os.makedirs(CACHE, exist_ok=True)
def one(it):
    cp = os.path.join(CACHE, it[2].replace('/', '_') + '.pkl')
    if os.path.exists(cp):
        import pickle; return pickle.load(open(cp, 'rb'))
    r = one_(it)
    if 'error' not in r:
        import pickle; pickle.dump(r, open(cp, 'wb'))
    return r
def one_(it):
    date, ds, path = it[0], it[1], it[2]
    d = tempfile.mkdtemp(dir=work)
    try:
        cal = os.path.join(d, 'a.CAL'); geo = os.path.join(d, 'a.GEO')
        gp = path.replace('/CALIBRATED/', '/GEOMETRY/').replace('.CAL', '.GEO')
        for u, f in ((B + ds + '/' + path, cal), (B + ds + '/' + gp, geo)):
            for k in range(4):
                r = subprocess.run(['curl', '-s', '-f', '--max-time', '900', '-o', f, u])
                if r.returncode == 0: break
            else: return dict(file=path, error='download failed')
        c = read_cal(cal); g = read_geo(geo)
        n = min(len(c['rad']), len(g)); rad = c['rad'][:n]; g = g[:n]; wl = c['wl']
        lat, inc, em = g[:, 9] / 1e4, g[:, 10] / 1e4, g[:, 11] / 1e4
        ok = (g[:, 9] > -2147483648) & (inc > 95) & (em < 60) & (np.abs(lat) < 50)
        if not ok.any(): return dict(file=path, n=0)
        rad = rad[ok]; res = {'lat': lat[ok], 'inc': inc[ok], 'em': em[ok]}
        good = np.ones(len(rad), bool)
        for k, (o, lo, hi) in W.items():
            s = np.zeros(len(wl), bool); s[o * 432:(o + 1) * 432] = True; s &= (wl >= lo) & (wl <= hi)
            v = rad[:, s]; good &= (v > -900).all(1); res[k] = v.mean(1); res['nb_' + k] = int(s.sum())
        s = np.zeros(len(wl), bool); s[6 * 432:7 * 432] = True; s &= (wl >= 2.20) & (wl <= 2.27); x = wl[s]
        v = rad[:, s]; good &= (v > -900).all(1)
        A = np.vstack([np.ones_like(x), x]).T; cf, *_ = np.linalg.lstsq(A, v.T, rcond=None); rr = v - (A @ cf).T
        res['noise'] = 1.4826 * np.median(np.abs(rr - np.median(rr, 1)[:, None]), 1) / np.maximum(np.abs(v.mean(1)), 1e-12)
        res['noise_abs'] = 1.4826 * np.median(np.abs(rr - np.median(rr, 1)[:, None]), 1)
        out = {k: (v[good] if isinstance(v, np.ndarray) else v) for k, v in res.items()}
        out.update(file=path, date=date, n=int(good.sum()))
        return out
    except Exception as e:
        return dict(file=path, error=repr(e)[:200])
    finally:
        shutil.rmtree(d, ignore_errors=True)
R = []
with ThreadPoolExecutor(NW) as ex:
    for i, r in enumerate(ex.map(one, items)):
        R.append(r); print('%d/%d %s n=%s %s' % (i + 1, len(items), r['file'].split('/')[-1], r.get('n'), r.get('error', '')), flush=True)
keys = ['lat', 'inc', 'em', 'so2_f', 'so2_r', 'h2o_f', 'h2o_r', 'co_f', 'co_r', 'noise', 'noise_abs']
rows = [r for r in R if r.get('n')]
cat = {k: np.concatenate([r[k] for r in rows]) for k in keys}
cat['date'] = np.concatenate([[r['date']] * r['n'] for r in rows]); cat['file'] = np.concatenate([[r['file']] * r['n'] for r in rows])
np.savez(out, **{('src' if k == 'file' else k): v for k, v in cat.items()})  # 'file' clashes with savez's own argument
json.dump(dict(files=len(items), used=len(rows), errors=[r for r in R if 'error' in r], nbands={k: rows[0]['nb_' + k] for k in ['so2_f', 'so2_r', 'h2o_f', 'h2o_r', 'co_f', 'co_r']} if rows else {}),
          open(out.replace('.npz', '_log.json'), 'w'), indent=1)
print('spectra kept', len(cat['lat']))
