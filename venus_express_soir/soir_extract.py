"""Extract compact arrays from SOIR level 3 order TAB files.
Usage: python3 -I soir_extract.py outdir file1.TAB [file2.TAB ...]
Saves <outdir>/<stem>.npz with alt, bin, lat, lon, lst, aotf, pixwn(5), T(320), DT(320).
"""
import sys, os, numpy as np
out = sys.argv[1]
for f in sys.argv[2:]:
    rows = []
    with open(f, 'r', errors='replace') as fh:
        for line in fh:
            p = line.split(',')
            if len(p) < 663:
                continue
            try:
                v = np.array([np.nan if x.strip() == 'NULL' else float(x) for x in p[1:663]], dtype=np.float64)
            except ValueError:
                continue
            if not np.isfinite(v[22:342]).any() or not np.isfinite(v[2]):
                continue
            rows.append(v)
    if not rows:
        print('EMPTY', f); continue
    a = np.array(rows)
    # p[1:] index shift: original idx k -> k-1
    stem = os.path.basename(f).rsplit('.', 1)[0]
    np.savez_compressed(os.path.join(out, stem + '.npz'),
        bin=a[:, 0].astype(np.int8), alt=a[:, 2], lat=a[:, 7], lon=a[:, 8], lst=a[:, 9],
        aotf=a[:, 14], pixwn=a[:, 17:22], T=a[:, 22:342].astype(np.float32),
        DT=a[:, 342:662].astype(np.float32))
    print('OK', stem, a.shape[0])
