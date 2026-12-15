"""List catalogue lines near the PH3 1-0 line (JPL format). Usage: python3 -I 00_linelist.py catdir out.json"""
import sys, os, json, glob
d, out = sys.argv[1], sys.argv[2]
names = {'c018003':'H2O','c019002':'HDO','c034002':'H2S','c034003':'PH3','c036001':'HCl','c048001':'SO','c048002':'SO v=1',
         'c050002':'S18O','c060001':'OCS','c064002':'SO2','c064005':'SO2 v2=1','c064008':'SO2 (other)','c065001':'33SO2','c066002':'34SO2','c045001':'?45','c080001':'?80'}
F0 = 266944.513
lines = []
for f in sorted(glob.glob(os.path.join(d, 'c0*.cat'))):
    tag = os.path.basename(f)[:-4]
    for L in open(f, errors='replace'):
        try:
            nu = float(L[0:13]); lgi = float(L[21:29]); elo = float(L[31:41])
        except ValueError:
            continue
        if 265200 < nu < 268700:
            v = (F0 - nu) / F0 * 299792.458   # velocity offset relative to PH3 (positive = line at lower freq)
            lines.append(dict(species=names.get(tag, tag), freq_MHz=nu, log10I300=lgi, Elow_cm=elo, v_rel_PH3_kms=round(v, 2)))
lines.sort(key=lambda x: x['freq_MHz'])
json.dump(dict(PH3_freq_MHz=F0, lines=lines), open(out, 'w'), indent=1)
for l in lines:
    if l['log10I300'] > -5.5 or l['species'] == 'PH3':
        print(f"{l['species']:10s} {l['freq_MHz']:12.4f} logI {l['log10I300']:7.3f} Elow {l['Elow_cm']:8.1f}  v {l['v_rel_PH3_kms']:8.2f}")
