"""Catalogue census around the claimed glycine lines (Manna et al. 2020, v2 Table 1) and the window rest frequencies.
Usage: python3 -I 00_line_census.py CATDIR OUT.txt
CDMS .cat format: freq MHz, err, log10 I(300 K) nm^2 MHz, dof, E_low cm^-1, g_up, tag, qn format, quantum numbers."""
import sys, glob, os, numpy as np
names = {'075511': 'glycine I', '075512': 'glycine II', '096501': 'cis-S2O2 (OSSO)', '064502': 'SO2', '064503': 'SO2 v2=1',
         '066501': '34SO2', '065501': '33SO2', '066502': 'SO18O', '048501': 'SO', '048502': 'SO v=1', '050501': '34SO', '049501': '33SO',
         '080503': 'S2O', '060503': 'OCS'}
L = []
for f in glob.glob(os.path.join(sys.argv[1], 'c0*.cat')):
    tag = os.path.basename(f)[1:7]
    for s in open(f):
        try: L.append((float(s[0:13]), float(s[13:21]), float(s[21:29]), float(s[31:41]), names.get(tag, tag), s[55:].rstrip()))
        except ValueError: pass
L.sort()
F = np.array([l[0] for l in L])
claimed = [245.203, 245.234, 245.237, 245.311, 245.318, 260.888, 261.000, 261.034, 261.845, 261.879, 261.905]
spw = [245.256763, 245.325906, 245.384298, 245.954189, 247.500804, 248.502329, 258.255826, 259.024109, 259.869650, 260.987374, 261.880182]
out = []
def near(f0, tol):
    k = np.where(np.abs(F - f0 * 1e3) <= tol)[0]
    return [L[i] for i in k]
out.append('A. Window rest frequencies (set by the observers, proposal "Detecting and Mapping cis-OSSO on Venus"): strongest catalogue line within 0.5 MHz')
for f0 in spw:
    c = sorted(near(f0, 0.5), key=lambda l: -l[2])
    out.append('  %.6f GHz: ' % f0 + ('; '.join('%s %.4f MHz logI %.2f Elow %.0f K' % (l[4], l[0], l[2], l[3] * 1.4388) for l in c[:2]) or 'none'))
out.append('\nB. Claimed glycine lines: every catalogue line within +-3 MHz (about +-3.5 km/s), strongest first')
for f0 in claimed:
    c = sorted(near(f0, 3.0), key=lambda l: -l[2])
    out.append('  %.3f GHz:' % f0)
    for l in c[:6]:
        out.append('     %-16s %.4f MHz (%+5.2f km/s)  logI300 %6.2f  Elow %5.0f K  %s' % (l[4], l[0], (l[0] - f0 * 1e3) / (f0 * 1e3) * 2.998e5, l[2], l[3] * 1.4388, l[5][:40]))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
