"""Amendment 6B: more UV absorber candidates.
Part 1: minimum column test (Amendment 5 step 1 rule, tau365 floor from min_iron.json) for heme-family and the
missing iron species, with values from research_notes/iron_uv_cross_sections_2.md (status noted per row).
Part 2: layered fit (copied unchanged from iron_sulfate/01_fit_jiang.py) of every candidate with a digital
spectrum (OMLC PhotochemCAD files), 310 to 690 nm, rule of Amendment 3A/4B against FeCl3 and FeCl3 + SO2.
Usage: python3 -I 08_amendment6b.py min_iron.json refl.npz results.json results_iron.json so2.txt omlc_dir out.json"""
import sys, json
import numpy as np
from scipy.optimize import least_squares
M = json.load(open(sys.argv[1])); tau = M['tau365_floor']
d = np.load(sys.argv[2]); R = json.load(open(sys.argv[3])); I = json.load(open(sys.argv[4])); OD = sys.argv[6]
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan))
fit = (wl > 310) & (wl < 690) & np.isfinite(y)
e2s = lambda e: e * 3.824e-21
# name, eps per Fe (or per molecule if no Fe) near 365 nm, metal, status
T = [('hematin, acetic acid', 72800, 'Fe', 'verified at 365 (OMLC 121)'),
     ('hemin monomer, DMSO', 36000, 'Fe', 'figure at 365'),
     ('hemin pi-pi dimer, pH 10', 55000, 'Fe', 'figure at 365, path assumed'),
     ('hemin mu-oxo dimer, 40% DMSO', 46000, 'Fe', 'figure at 365, path assumed'),
     ('Fe(TPrP)Cl (Fe(TPP)Cl analogue)', 57500, 'Fe', 'at 378 nm (near-365 proxy)'),
     ('Fe2(OH)2 4+ (table, 370 nm)', 315, 'Fe', 'verified table, per Fe'),
     ('Fe2(OH)2 4+ (figure, 365 nm)', 500, 'Fe', 'figure, per Fe'),
     ('ferrioxalate', 625, 'Fe', 'figure at 365 (+-30%)'),
     ('FeSCN2+ (band max 460, CH2Cl2-MeOH)', 13700, 'Fe', 'band max (upper bound), not water'),
     ('protoporphyrin IX dimethyl ester', 42900, 'none', 'verified at 365 (OMLC 149)'),
     ('H4TPP2+ (porphyrin dication)', 25300, 'none', 'verified at 365 (OMLC 113)'),
     ('chlorin e6', 47800, 'none', 'verified at 365 (OMLC 140)'),
     ('vitamin B12 (Co)', 24900, 'Co', 'verified at 365 (OMLC 036)')]
rows = [dict(species=n, eps=e, metal=m, status=s, N_min=tau / e2s(e)) for n, e, m, s in T]
print('tau365 floor %.3f; 1e15 line needs eps > %.0f' % (tau, tau / 1e15 / 3.824e-21))
for r in rows: print('%-42s %8.0f %-5s N_min %.2e  %s' % (r['species'], r['eps'], r['metal'], r['N_min'], r['status']))
fe365 = [r['species'] for r in rows if r['metal'] == 'Fe' and r['N_min'] < 1e15 and 'upper bound' not in r['status']]
print('iron species under 1e15 (rule):', fe365 or 'none')
print('no data: ferrihydrite, schwertmannite, jarosite (no UV n,k found)')
# ---------- layered model (copied from 13_layered_rt.py) ----------
def layer(tau, w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; tau = tau * (1 - w * f); w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    k = 2 * np.sqrt((1 - w) * (1 - w * g)); rinf = (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
    e = np.exp(-k * tau); Rl = rinf * (1 - e * e) / (1 - rinf ** 2 * e * e); Tl = (1 - rinf ** 2) * e / (1 - rinf ** 2 * e * e)
    return Rl, Tl
def semi(w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    return (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
def add(R1, T1, R2): return R1 + T1 * T1 * R2 / (1 - R1 * R2)
def model(lc, th, le, ta, a, where):
    c, eps = np.exp(lc), np.exp(le)
    tR = 0.015 * (365 / wl) ** 4
    def lay(ts, g, absorb): tt = ts + (ta if absorb else 0); return layer(tt, ts / tt, g)
    Rb = semi(1 - eps - (ta / 10.0 if where == 'lower' else 0), 0.75)
    R3, T3 = lay(10.0, 0.75, where == 'upper'); Rt = add(R3, T3, Rb)
    th = max(th, 1e-6); R2, T2 = lay(th, 0.7, where == 'haze'); Rt = add(R2, T2, Rt)
    R1, T1 = layer(tR, np.ones_like(wl), 0.0); Rt = add(R1, T1, Rt)
    return np.log(c * Rt) + a * (wl - 500) / 100
def norm(s): s = np.clip(np.nan_to_num(s), 0, None); return s / max(s[fit].max(), 1e-30)
def fitlayer(shapes, where):
    S = [norm(s) for s in shapes]; n = len(S); best = None
    for l0 in (-6, -3, -1, 0.5):
        for th in (0.05, 0.5):
            p0 = [0.0, th, np.log(1e-3)] + [l0] * n + [0.0]
            lo = [-5, 0, np.log(1e-7)] + [-15] * n + [-2]; hi = [5, 2, np.log(0.2)] + [6] * n + [2]
            f = lambda p: (model(p[0], p[1], p[2], sum(np.exp(p[3 + i]) * S[i] for i in range(n)), p[-1], where) - y)[fit]
            r = least_squares(f, p0, bounds=(lo, hi))
            if best is None or r.cost < best.cost: best = r
    return dict(rms=float(np.sqrt(np.mean(best.fun ** 2))), amounts=[float(np.exp(v)) for v in best.x[3:3 + n]],
                tau_haze=float(best.x[1]), eps=float(np.exp(best.x[2])))

def omlc(f):
    a = np.array([[float(v) for v in l.split()[:2]] for l in open(f) if l.strip() and not l.startswith('#')])
    return np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
files = {'hematin (Fe protoporphyrin IX), acetic acid': '121', 'protoporphyrin IX dimethyl ester': '149',
         'H4TPP2+ porphyrin dication': '113', 'chlorin e6': '140', 'vitamin B12': '036'}
cand = {k: omlc(f'{OD}/{v}-abs.txt') for k, v in files.items()}
FE = 'FeCl3, 12.2 M HCl'; fe = np.array(I['single'][FE]['sigma'])
a = np.loadtxt(sys.argv[5]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def bestfit(shapes): v = {w: fitlayer(shapes, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w], v
_, feb, _ = bestfit([fe]); fes = fitlayer([fe, so2], 'upper')
vd = lambda x: 'favoured' if x < -0.005 else 'disfavoured' if x > 0.005 else 'comparable'
print('FeCl3 best rms %.4f; FeCl3 + SO2 %.4f' % (feb['rms'], fes['rms']))
fits = {}
for k, s in cand.items():
    w, b, allv = bestfit([s]); s2 = fitlayer([s, so2], 'upper')
    fits[k] = dict(best_layer=w, rms=b['rms'], vs_fecl3=b['rms'] - feb['rms'], verdict=vd(b['rms'] - feb['rms']),
                   rms_so2=s2['rms'], vs_fecl3_so2=s2['rms'] - fes['rms'], verdict_so2=vd(s2['rms'] - fes['rms']),
                   peak_nm=float(wl[fit][np.argmax(s[fit])]))
    f_ = fits[k]; print('%-44s %-5s rms %.4f (%+.4f %s)  +SO2 %.4f (%+.4f %s)  peak %.0f nm' % (k, w, f_['rms'], f_['vs_fecl3'], f_['verdict'], f_['rms_so2'], f_['vs_fecl3_so2'], f_['verdict_so2'], f_['peak_nm']))
json.dump(dict(tau365_floor=tau, nmin=rows, iron_under_1e15=fe365, fecl3_rms=feb['rms'], fecl3_so2_rms=fes['rms'], fits=fits),
          open(sys.argv[7], 'w'), indent=1)
