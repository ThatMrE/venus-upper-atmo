"""POST HOC: Gaussian band approximations of acid-stable dye candidates (research_notes/acid_stable_dyes.md) against MESSENGER,
same layered model and plus or minus 0.005 rule as 09/10 (model code executed from 09_organic_shapes.py, not retyped).
Multi-band candidates are fitted as fixed-shape sums (relative heights fixed) unless marked 'free', where each band
gets its own amount.
Usage: python3 -I 11_dye_bands.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
sys.argv = [sys.argv[0]] + sys.argv[2:]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
wl, fitlayer, I = g['wl'], g['fitlayer'], g['I']
fe = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def bestfit(sh): v = {w: fitlayer(sh, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w]
_, feb = bestfit([fe]); fes = fitlayer([fe, so2], 'upper')
vd = lambda x: 'favoured' if x < -0.005 else 'disfavoured' if x > 0.005 else 'comparable'
G = lambda c, f: np.exp(-0.5 * ((wl - c) / (f / 2.3548)) ** 2)
cands = {
 '1 protonated dienal/dienone 372/60': [G(372, 60)],
 '1 narrow end 362/50': [G(362, 50)], '1 wide end 388/70': [G(388, 70)],
 '1 + 300/45 wing (free)': [G(372, 60), G(300, 45)],
 '1 + 300/45 + 455/70 next oligomer (free)': [G(372, 60), G(300, 45), G(455, 70)],
 '2 polymethylbenzenium/naphthalenium 380/65': [G(380, 65)],
 '3 dienyl cation 396/60': [G(396, 60)],
 '4 triphenylpyrylium 356/50 + 0.8 x 404/55': [G(356, 50) + 0.8 * G(404, 55)],
 '5 quinine-like 348/45': [G(348, 45)],
 'Perez-Hoyos 340/140 (reference shape)': [G(340, 140)],
}
out = dict(fecl3=feb['rms'], fecl3_so2=fes['rms'], cands={})
for k, sh in cands.items():
    w, b = bestfit(sh); s2 = fitlayer(sh + [so2], 'upper')
    out['cands'][k] = dict(layer=w, rms=b['rms'], verdict=vd(b['rms'] - feb['rms']), amounts=b['amounts'],
                           rms_so2=s2['rms'], verdict_so2=vd(s2['rms'] - fes['rms']), amounts_so2=s2['amounts'])
    print('%-44s %-5s rms %.4f (%+.4f %-11s) +SO2 %.4f (%+.4f %s)' % (k, w, b['rms'], b['rms'] - feb['rms'], out['cands'][k]['verdict'],
          s2['rms'], s2['rms'] - fes['rms'], out['cands'][k]['verdict_so2']))
print('FeCl3 %.4f, FeCl3+SO2 %.4f' % (feb['rms'], fes['rms']))
json.dump(out, open(sys.argv[5], 'w'), indent=1)
