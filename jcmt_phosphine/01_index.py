"""Index the reduced JCMT spectra (headers only) and fetch Venus topocentric range rate from JPL Horizons.

Usage: python3 -I 01_index.py <fits dir> <out index.json>
Assigns each observation to a pre-registered dataset (PREREGISTRATION.md, Section 2).
"""
import sys, os, glob, json, time, urllib.request, urllib.parse
from astropy.io import fits
from astropy.time import Time

d, out = sys.argv[1], sys.argv[2]
D1_OBS = {'acsis_00049_20170609T201310', 'acsis_00096_20170611T185223', 'acsis_00097_20170611T192947',
          'acsis_00097_20170612T182309', 'acsis_00100_20170612T185758', 'acsis_00076_20170614T151605',
          'acsis_00078_20170614T155542', 'acsis_00049_20170616T165204', 'acsis_00052_20170616T173632',
          'acsis_00055_20170616T182131', 'acsis_00059_20170616T190940'}

def dataset(obsid, date):
    y = date[:4]
    out = []
    if date.startswith('2017-06'):
        out.append('D1all')
        if obsid in D1_OBS:
            out.append('D1')
    elif date.startswith('2020-07'):
        out.append('D2')
    elif '2022-01-25' <= date[:10] <= '2022-02-20':
        out.append('D3')
    elif '2023-05-16' <= date[:10] <= '2023-09-24':
        out.append('D4')
    elif '2025-04-21' <= date[:10] <= '2025-05-01':
        out.append('D5')
    return out

rows = []
for f in sorted(glob.glob(os.path.join(d, '*_obs_*.fits'))):
    try:
        H = fits.getheader(f)
    except Exception as e:
        print('unreadable', os.path.basename(f), e); continue
    t0 = Time(H['DATE-OBS']); t1 = Time(H['DATE-END'])
    tm = t0 + (t1 - t0) / 2
    rows.append(dict(file=os.path.basename(f), obsid=H.get('OBSID'), date=H['DATE-OBS'], jd_mid=tm.jd,
                     instr=H.get('INSTRUME'), specsys=H.get('SPECSYS'), velosys=H.get('VELOSYSA', H.get('VELOSYS')), velosys_primary=H.get('VELOSYS'), lo=H.get('LOFREQS'), iff=H.get('IFFREQ'), sb=H.get('TRACK_SB'),
                     restfrq=H.get('RESTFRQ'), subsys=H.get('SUBSYSNR'), datasets=dataset(H.get('OBSID'), H['DATE-OBS'])))

# Horizons: Venus (299) from Mauna Kea (568), quantity 20 (range, range rate), in chunks
jds = [r['jd_mid'] for r in rows]
deldot = {}
for i in range(0, len(jds), 40):
    chunk = jds[i:i + 40]
    q = {'format': 'text', 'COMMAND': "'299'", 'EPHEM_TYPE': 'OBSERVER', 'CENTER': "'568'", 'QUANTITIES': "'20'",
         'TLIST': ' '.join(f"'{j:.6f}'" for j in chunk), 'TIME_TYPE': 'UT', 'CSV_FORMAT': 'YES', 'OBJ_DATA': 'NO'}
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
    for attempt in range(5):
        try:
            txt = urllib.request.urlopen(url, timeout=120).read().decode(); break
        except Exception as e:
            time.sleep(5 * (attempt + 1))
    body = txt.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
    assert len(body) == len(chunk), (len(body), len(chunk), txt[:500])
    for j, line in zip(chunk, body):
        parts = [p.strip() for p in line.split(',')]
        nums = [p for p in parts if p not in ('',)]
        deldot[j] = float(nums[-1])   # km/s, positive = receding
for r in rows:
    r['venus_deldot_kms'] = deldot[r['jd_mid']]
json.dump(rows, open(out, 'w'), indent=1)
from collections import Counter
c = Counter(ds for r in rows for ds in r['datasets'])
print(len(rows), 'files;', dict(c))
