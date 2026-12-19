"""Amendment 12A (pre-registered): TD-DFT-locked enal cation ladder (317, 382, 445 nm; Gaussian in wavenumber,
FWHM 4000 cm-1; free amounts) against MESSENGER with the layered model of 09 (code executed, not retyped).
Usage: python3 -I 16_locked_ladder.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt ladder_rule.json out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
lad = json.load(open(sys.argv[6])); outp = sys.argv[7]
sys.argv = [sys.argv[0]] + sys.argv[2:6]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
wl, fitlayer, I = g['wl'], g['fitlayer'], g['I']
fe = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def best(sh): v = {w: fitlayer(sh, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w]
_, feb = best([fe]); fes = fitlayer([fe, so2], 'upper')
C = {n: lad['cations'][str(n)]['calibrated'] for n in (2, 3, 4)}
E = {n: lad['cations'][str(n)]['eps_max'] for n in (2, 3, 4)}
def G(c, fw):  # Gaussian in wavenumber, unit peak
    nu, nc = 1e7 / wl, 1e7 / c; return np.exp(-0.5 * ((nu - nc) / (fw / 2.3548)) ** 2)
def run(shift=0.0, fw=4000.0, keep=(2, 3, 4)):
    sh = [G(C[n] + shift, fw) for n in keep]; w, b = best(sh); s2 = fitlayer(sh + [so2], 'upper')
    return dict(layer=w, rms=b['rms'], amounts=b['amounts'], rms_so2=s2['rms'], amounts_so2=s2['amounts'])
FREE = 0.0303
m = run(); col = {n: m['amounts'][i] / E[n] for i, n in enumerate((2, 3, 4))}
c1 = m['rms'] <= FREE + 0.005; c2 = m['rms_so2'] <= fes['rms'] + 0.005
c3 = col[2] >= col[3] >= col[4]
out = dict(fecl3=feb['rms'], fecl3_so2=fes['rms'], free_ladder=FREE, centres=C, main=m, rel_columns=col,
           criteria=dict(i=c1, ii=c2, iii=c3), verdict='spectral fit confirmed' if (c1 and c2 and c3) else 'not confirmed')
print('centres', {k: round(v, 1) for k, v in C.items()})
print('main: layer %s rms %.4f (+SO2 %.4f); amounts %s; rel columns %s' % (m['layer'], m['rms'], m['rms_so2'],
      ['%.3g' % x for x in m['amounts']], {k: '%.3g' % v for k, v in col.items()}))
print('criteria i %s (<= %.4f), ii %s (<= %.4f), iii %s -> %s' % (c1, FREE + 0.005, c2, fes['rms'] + 0.005, c3, out['verdict']))
out['shift'] = {}; 
for s in range(-15, 16, 5):
    r = run(shift=s); out['shift'][s] = r; print('shift %+3d nm: rms %.4f  +SO2 %.4f' % (s, r['rms'], r['rms_so2']))
out['fwhm'] = {}
for fw in (3000, 5000):
    r = run(fw=fw); out['fwhm'][fw] = r; print('FWHM %d: rms %.4f  +SO2 %.4f' % (fw, r['rms'], r['rms_so2']))
out['drop'] = {}
for k in ((3, 4), (2, 4), (2, 3), (3,)):
    r = run(keep=k); out['drop'][str(k)] = r; print('bands %s: rms %.4f  +SO2 %.4f' % (k, r['rms'], r['rms_so2']))
print('FeCl3 %.4f, FeCl3+SO2 %.4f' % (feb['rms'], fes['rms']))
json.dump(out, open(outp, 'w'), indent=1, default=float)
