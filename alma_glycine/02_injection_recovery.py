"""Glycine test on the ACA archive cubes of 2018.1.00879.S, same method as the phosphine test (../alma_injection_recovery):
polynomial baseline over +-W km/s excluding a +-w window, naive SNR = mean depth * sqrt(n_window) / rms(fit channels).
A. the recipe at each claimed glycine frequency covered by the cubes, and at each window's own OSSO/SO target line
B. the same recipe at line-free offsets in all 11 windows (false-positive rate on real data)
C. phase-randomised surrogates of each whole-disc spectrum (false positives with the real ripple spectrum)
D. injection of Gaussian absorption lines into surrogates of the 261.88 GHz window (recovery and detection rate)
E. relative strengths of the claimed glycine lines expected at 230 K and 300 K (from CDMS) vs the 261.879 GHz line
Units: Jy/beam (whole-disc mean); depths are also given in units of the per-channel rms.
Usage: python3 -I 02_injection_recovery.py spectra.npz CATDIR results.json"""
import sys, json, os, numpy as np
from numpy.polynomial import legendre as Lg
z = np.load(sys.argv[1]); CAT = sys.argv[2]; rng = np.random.default_rng(11); C = 299792.458
W = 30.0; ORDERS = [1, 3, 6]; HALFW = [0.7, 1.5, 3.0]; NS = 2000
FWHM = [1.38, 3.0, 6.0]; DEPTH_RMS = [0.25, 0.5, 1.0, 2.0]
GLY = [245.203, 245.234, 245.237, 245.311, 245.318, 260.888, 261.000, 261.034, 261.845, 261.879, 261.905]
SO_261 = 261.8437210
regs = [str(r) for r in z['region_names']]; patches = [str(p) for p in z['patch_names']]; spws = [str(s) for s in z['spws']]
def vel(spw, f0): return C * (f0 * 1e9 - z[spw + '_nu']) / (f0 * 1e9)
def ops(v, v0, order, w):
    x = (v - v0) / W; band = np.abs(x) <= 1; inn = np.abs(v - v0) < w; fit = band & ~inn
    if inn[band].sum() < 2 or fit[band].sum() < order + 10 or (v[band].max() - v0) < 0.7 * W or (v0 - v[band].min()) < 0.7 * W: return None
    P = Lg.legvander(x[band], order) @ np.linalg.pinv(Lg.legvander(x[fit], order)); return band, inn[band], fit[band], P
def rec(S, o):
    band, inn, fit, P = o; Sb = S[:, band]; r = Sb - Sb[:, fit] @ P.T
    d = r[:, inn].mean(1); sg = r[:, fit].std(1); return d, d * np.sqrt(inn.sum()) / sg, sg
def surr(s, v, n, mask):
    s = s.copy(); s[mask] = np.interp(v[mask], v[~mask], s[~mask])
    t = np.polyval(np.polyfit(v, s, 1), v); f = np.fft.rfft(s - t)
    ph = np.exp(2j * np.pi * rng.random((n, f.size))); ph[:, 0] = 1
    if s.size % 2 == 0: ph[:, -1] = 1
    return np.fft.irfft(np.abs(f) * ph, n=s.size, axis=1) + t
def g(v, v0, fw, dp): return -dp * np.exp(-4 * np.log(2) * ((v - v0) / fw) ** 2)
def spw_of(f0):
    for s in spws:
        nu = z[s + '_nu']
        if nu.min() <= f0 * 1e9 <= nu.max(): return s
targets = {s: float(z[s + '_rest']) / 1e9 for s in spws}
avoid = {s: [targets[s]] + [f for f in GLY if spw_of(f) == s] + ([SO_261] if s == 'spw36' else []) for s in spws}
out = dict(config=dict(W=W, orders=ORDERS, halfw=HALFW, nsurr=NS, fwhm=FWHM, depth_rms=DEPTH_RMS), coverage={}, rows=[])
for f0 in GLY: out['coverage'][str(f0)] = spw_of(f0)
print('coverage of claimed glycine lines:', out['coverage'])
for order in ORDERS:
    for w in HALFW:
        row = dict(order=order, halfw=w, glycine={}, target={}, offsets={}, surrogate={}, injection={})
        for f0 in GLY:                                             # A
            s = spw_of(f0)
            if s is None: continue
            v = vel(s, f0); o = ops(v, 0.0, order, w)
            if o is None: row['glycine'][str(f0)] = None; continue
            row['glycine'][str(f0)] = {r: float(rec(z[f'{s}|{r}'][None], o)[1][0]) for r in regs}
        for s, f0 in targets.items():
            v = vel(s, f0); o = ops(v, 0.0, order, w)
            if o is not None: row['target'][s] = {r: float(rec(z[f'{s}|{r}'][None], o)[1][0]) for r in regs}
        sn = []; snp = []                                          # B
        for s in spws:
            f0 = targets[s]; v = vel(s, f0)
            for v0 in np.arange(-60, 60.01, 1.0):
                fv = f0 * (1 - v0 / C)
                if min(abs(fv - a) * 1e9 / (a * 1e9) * C for a in avoid[s]) < 2 * w + 4: continue
                o = ops(v, v0, order, w)
                if o is None: continue
                sn.append(rec(z[f'{s}|whole disc'][None], o)[1][0])
                snp += [rec(z[f'{s}|{p}'][None], o)[1][0] for p in patches]
        sn = np.array(sn); snp = np.array(snp)
        row['offsets'] = dict(n=int(sn.size), sd=float(sn.std()), fp_neg3=float(np.mean(sn < -3)), fp_any3=float(np.mean(np.abs(sn) > 3)), fp_any5=float(np.mean(np.abs(sn) > 5)),
                              n_patch=int(snp.size), fp_any3_patch=float(np.mean(np.abs(snp) > 3)), fp_any5_patch=float(np.mean(np.abs(snp) > 5)))
        v = vel('spw36', 261.879); o = ops(v, 0.0, order, w)       # C, D
        msk = np.zeros(v.size, bool)
        for a in avoid['spw36']: msk |= np.abs(C * (a - 261.879) / 261.879 - v) < 6
        S0 = surr(z['spw36|whole disc'], v, NS, msk); d0, s0, sg0 = rec(S0, o)
        rms = float(np.median(sg0))
        row['surrogate'] = dict(sd=float(s0.std()), fp_neg3=float(np.mean(s0 < -3)), fp_any3=float(np.mean(np.abs(s0) > 3)), chan_rms=rms)
        for fw in FWHM:
            gg = g(v, 0, fw, 1.0); tin = -gg[o[0]][o[1]].mean()
            for dr in DEPTH_RMS:
                d, sn_, _ = rec(S0 + dr * rms * gg, o)
                row['injection'][f'{fw}|{dr}'] = dict(rec_frac=float(np.median(-(d - d0)) / (dr * rms * tin)), det3=float(np.mean(sn_ < -3)), det5=float(np.mean(sn_ < -5)))
        out['rows'].append(row)
        gl = row['glycine']['261.879']; ob = row['offsets']; su = row['surrogate']; i1 = row['injection']['1.38|1.0']; i2 = row['injection']['1.38|2.0']
        print(f"order {order} w {w:3.1f} | 261.879 SNR disc {gl['whole disc']:6.1f} eq {gl['equatorial (|y|<0.26R)']:6.1f} mid {gl['mid (0.26R<|y|<0.87R)']:6.1f}"
              f" | offsets |SNR|>3 {ob['fp_any3']:.2f} (n {ob['n']}) patches {ob['fp_any3_patch']:.2f} >5 {ob['fp_any5_patch']:.2f} | surr |SNR|>3 {su['fp_any3']:.2f}"
              f" | inj 1.38 km/s at 1x/2x chan rms: det3 {i1['det3']:.2f}/{i2['det3']:.2f} rec {i1['rec_frac']:.2f}")
# E. expected relative strengths (absorption line strength ~ integrated intensity; same molecule so Q(T) cancels in ratios)
L = []
for tag in ('075511', '075512'):
    for s in open(os.path.join(CAT, f'c{tag}.cat')):
        try: L.append((float(s[0:13]), float(s[21:29]), float(s[31:41]) * 1.4388, tag))
        except ValueError: pass
F = np.array([l[0] for l in L])
def strength(l, T):
    nu = l[0] * 1e6; hk = 6.62607e-34 * nu / 1.380649e-23
    return 10 ** l[1] * np.exp(-l[2] / T + l[2] / 300) * (1 - np.exp(-hk / T)) / (1 - np.exp(-hk / 300))
ref = L[int(np.argmin(np.abs(F - 261879.3851)))]
E = {}
for f0 in GLY:
    k = np.where(np.abs(F - f0 * 1e3) < 1.5)[0]
    best = max((L[i] for i in k), key=lambda l: strength(l, 230))
    E[str(f0)] = dict(freq=best[0], species='glycine ' + ('I' if best[3] == '075511' else 'II'), Elow=best[2],
                      rel230=float(strength(best, 230) / strength(ref, 230)), rel300=float(strength(best, 300) / strength(ref, 300)))
out['expected_relative'] = E
print('\nE. expected strength relative to 261.879 GHz glycine I (conformer II taken at equal abundance, which favours it):')
for f0, e in E.items(): print(f"  {f0} GHz  {e['species']:10s} Elow {e['Elow']:5.0f} K  rel(230 K) {e['rel230']:.3f}  rel(300 K) {e['rel300']:.3f}")
json.dump(out, open(sys.argv[3], 'w'), indent=1)
# F. what the published column densities would produce (optically thin absorption, depth ~ tau; rigid-rotor Q ~ T^1.5)
T = 230.0; nu = 261879.3851e6; hk = 6.62607e-34 * nu / 1.380649e-23
I300 = 10 ** ref[1] * 1e-14 * 1e6                     # nm^2 MHz -> cm^2 Hz
IT = I300 * (300 / T) ** 1.5 * np.exp(-ref[2] / T + ref[2] / 300) * (1 - np.exp(-hk / T)) / (1 - np.exp(-hk / 300))
dnu = 1.38 / C * nu; sig = IT * 0.9394 / dnu
rmsr = float(np.median([r['surrogate']['chan_rms'] for r in out['rows']])) / float(z['NOM'])
nch = max(1, 1.38 / (abs(np.diff(z['spw36_nu'][:2])[0]) / nu * C))
need = 16.7 / np.sqrt(nch) * rmsr
F_ = dict(T=T, sigma_peak_cm2=float(sig), chan_rms_frac_nominal=rmsr, channels_per_fwhm=float(nch), depth_for_16p7sigma=float(need), N_for_16p7sigma=float(need / sig))
for lab, N in (('v1 7.8e12', 7.8e12), ('v2 5e14', 5e14)): F_[lab] = dict(tau=float(N * sig), ratio_to_needed=float(N * sig / need))
out['published_column'] = F_
print(f"\nF. 261.879 GHz glycine I at {T:.0f} K: peak cross-section {sig:.2e} cm^2 for FWHM 1.38 km/s; per-channel rms {rmsr:.1e} of the nominal continuum")
print(f"   a 16.7 sigma line over {nch:.1f} channels needs depth {need:.1e}, i.e. N ~ {need/sig:.1e} cm^-2 (more if the interferometer filters the line as it does the disc)")
for k in ('v1 7.8e12', 'v2 5e14'): print(f"   published {k} cm^-2: tau {F_[k]['tau']:.1e} = {F_[k]['ratio_to_needed']:.4f} of that")
print('\nwindow target lines (OSSO except spw28 = SO), whole-disc SNR, order 3, w 1.5:')
r = [x for x in out['rows'] if x['order'] == 3 and x['halfw'] == 1.5][0]
print('  ' + '  '.join(f"{s} {r['target'][s]['whole disc']:+.1f}" for s in r['target']))
print('claimed glycine lines, whole-disc SNR, order 3, w 1.5:')
print('  ' + '  '.join(f"{f} {v['whole disc']:+.1f}" for f, v in r['glycine'].items() if v))
print('injection into 261.88 GHz surrogates (order 3, w 1.5): fraction detected at SNR < -3')
for fw in FWHM: print('  FWHM %.2f km/s: ' % fw + '  '.join('%.2fx rms %.2f' % (dr, r['injection'][f'{fw}|{dr}']['det3']) for dr in DEPTH_RMS))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
