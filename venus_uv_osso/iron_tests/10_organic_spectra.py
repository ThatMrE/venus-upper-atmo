"""Amendment 10B part 2: measured organic spectra against MESSENGER, same layered model and rule as 09_organic_shapes.py.
The model code is taken verbatim from 09 (its lines up to the FeCl3 definition are executed here, so nothing is retyped).
Spectra: Suwannee River fulvic acid I (IOCCG round robin, Napierian a, m^-1) and Khare 1984 Titan tholin k (alpha = 4 pi k / lambda).
Mass budget: column needed = tau365 floor / MAC.
Usage: python3 -I 10_organic_spectra.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt srfa.csv tholin.tsv out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
sys.argv = [sys.argv[0]] + sys.argv[2:]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
wl, fitlayer, json_ = g['wl'], g['fitlayer'], None
I = g['I']; fe = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def bestfit(sh): v = {w: fitlayer(sh, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w]
_, feb = bestfit([fe]); fes = fitlayer([fe, so2], 'upper')
vd = lambda x: 'favoured' if x < -0.005 else 'disfavoured' if x > 0.005 else 'comparable'
s = np.loadtxt(sys.argv[5], delimiter=',', comments='#', skiprows=3)
srfa = np.interp(wl, s[:, 0], s[:, 1], left=np.nan, right=0)
srfa = np.where(np.isnan(srfa), s[0, 1] * (s[0, 0] / wl) ** 7, srfa)  # below 250 nm not used (fit is 310 to 690)
rows = [l.split('\t') for l in open(sys.argv[6], encoding='utf-8') if l[:1].isdigit()]
t = np.array([[float(r[3]), float(r[4])] for r in rows if r[4].strip()]); t = t[(t[:, 0] > 0.2) & (t[:, 0] < 0.8)]
k = np.exp(np.interp(wl / 1000, t[:, 0], np.log(t[:, 1]))); thol = 4 * np.pi * k / (wl * 1e-9)
out = dict(fecl3=feb['rms'], fecl3_so2=fes['rms'])
# MAC at 365 nm, m^2/g: SRFA a / (0.5 g/m^3); tholin alpha / rho (1.4e6 g/m^3)
mac = dict(srfa=float(np.interp(365, s[:, 0], s[:, 1]) / 0.5), tholin=float(np.interp(365, wl, thol) / 1.4e6))
for name, sh in (('srfa', srfa), ('tholin', thol)):
    w, b = bestfit([sh]); s2 = fitlayer([sh, so2], 'upper')['rms']
    col = 0.238 / mac[name]  # g/m^2 for tau365 floor
    out[name] = dict(layer=w, rms=b['rms'], verdict=vd(b['rms'] - feb['rms']), rms_so2=s2, verdict_so2=vd(s2 - fes['rms']),
                     mac365_m2_per_g=mac[name], column_g_m2=col)
    print('%-7s layer %s rms %.4f (%+.4f %s); +SO2 %.4f (%+.4f %s); MAC365 %.3g m2/g, column %.3g g/m2' % (
        name, w, b['rms'], b['rms'] - feb['rms'], out[name]['verdict'], s2, s2 - fes['rms'], out[name]['verdict_so2'], mac[name], col))
json.dump(out, open(sys.argv[7], 'w'), indent=1)
