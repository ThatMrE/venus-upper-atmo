# usage: python3 -I 41_merge_np.py SCREEN_SEV_TXT OUT_BEND_NPZ OUT_META_TXT
# Merge per-volume bend_in/bend_eg (out/ifms_np/<volume>/) into one file like out/bend_all.npz, keeping segments whose
# tangent latitude is 60N or more. Label = yyddd + in/eg. Meta: label, volume, date, lat, LST, D, SVE angle, deepest p.
import sys, glob, os, numpy as np
sev = {}
for ln in open(sys.argv[1]):
    s = ln.split(); sev[(s[0], s[4])] = (s[5], float(s[8]))
res = {}; meta = []
for d in sorted(glob.glob('out/ifms_np/*/')):
    v = os.path.basename(d[:-1])
    for k in ('in', 'eg'):
        f = d + 'bend_%s.npz' % k
        if not os.path.exists(f) or (v, k) not in sev: continue
        b = np.load(f)
        if k not in [str(x) for x in b['labels']]: continue
        lat = float(b['lat_' + k])
        if not np.isfinite(lat) or lat < 60: continue
        date, ang = sev[(v, k)]; lab = date[2:4] + date[5:7] + date[8:10] + k
        res[lab] = {x: b[x + '_' + k] for x in ('t', 'a', 'P', 'al', 'h', 'N', 'p', 'T', 'phi', 'xr', 'lat', 'lst', 'D', 'T0')}
        meta.append('%s %s %s %.1f %.1f %.0f %.1f %.2f' % (lab, v, date, lat, float(b['lst_' + k]), float(b['D_' + k]), ang, np.nanmax(b['p_' + k])))
np.savez(sys.argv[2], labels=np.array(list(res)), **{x + '_' + lab: v for lab, dd in res.items() for x, v in dd.items()})
open(sys.argv[3], 'w').write('\n'.join(meta) + '\n'); print(len(res), 'segments at 60N or more')
