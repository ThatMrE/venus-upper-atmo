# usage: python3 -I 28_multi_figure.py BEND_ALL_NPZ TWO_BAND_NPZ OUTPNG
# Ten X-band bending segments (5 VEX passes): T(p), absolute X absorption vs p, and the defocus-free
# two-band difference A_X - A_S for the segments with a detectable S carrier.
import sys, importlib.util, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
sp_ = importlib.util.spec_from_file_location('exp18', '/home/user/venus_express_occultation/18_expected.py')
E = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(E)
L.FX = 8.4189; R = 6051.8
d = np.load(sys.argv[1], allow_pickle=True); tb = np.load(sys.argv[2]); OUT = sys.argv[3]
labs = [str(x) for x in d['labels']]
def limb(h0, q=0.0, gas=None):
    s_ = np.linspace(0, 1500, 6001); z = np.sqrt((R + h0) ** 2 + s_ ** 2) - R; pp, TT = E.atm(z)
    k = {'co2': L.co2_abs(L.FX, pp, TT), 'so2': np.ravel(L.so2_k('X', pp, TT)) * E.so2(z) * 1e-6, 'vap': L.h2so4_k('X', pp, TT) * E.vap(z, q) * 1e-6}
    tot = sum(k.values()) if gas is None else k[gas]
    return 2 * np.trapezoid(np.where(z < 80, tot, 0), s_)
zz = np.arange(40, 62, 0.5); pz = np.interp(zz, E.zt, E.pt)
base = np.array([limb(z, gas='co2') + limb(z, gas='so2') for z in zz]); v5 = np.array([limb(z, q=5, gas='vap') for z in zz]); v10 = np.array([limb(z, q=10, gas='vap') for z in zz])

plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(1, 3, figsize=(14, 5))
GRID, C3 = '#d9d9d9', '#6b6b6b'
pol = {'0112', '0114', '0117'}
cin, ceg = '#2a6fdb', '#e0702a'
pb = np.exp(np.linspace(np.log(0.3), np.log(3.6), 14)); pc = np.sqrt(pb[1:] * pb[:-1])
for lab in labs:
    p, T, phi, xr = d['p_' + lab], d['T_' + lab], d['phi_' + lab], d['xr_' + lab]
    c = cin if lab.endswith('in') else ceg; ls = '-' if lab[:4] in pol else ':'
    ok = (p > 0.2) & (p < 3.6)
    if lab == '0102in': ok &= p < 1.5   # bad below 1.5 bar (A_X -15 dB)
    axs[0].plot(T[ok], p[ok], color=c, lw=1, ls=ls, alpha=0.8)
    A = []
    for lo, hi in zip(pb[:-1], pb[1:]):
        m = (p >= lo) & (p < hi) & ok
        A.append(-10 * np.log10(np.mean(xr[m] / phi[m])) if m.sum() >= 3 and np.mean(xr[m] / phi[m]) > 0 else np.nan)
    A = np.where(np.array(A) < -3, np.nan, A)   # drop lost-carrier bins
    axs[1].plot(A, pc, color=c, lw=1, ls=ls, marker='o', ms=2.5, alpha=0.8)
a = axs[0]
a.plot(E.Tt, E.pt, color='k', lw=1.5, ls='--', label='VIRA low latitude')
a.plot([], [], color=cin, label='Ingress (south)'); a.plot([], [], color=ceg, label='Egress (north)')
a.plot([], [], color=C3, ls='-', label='Polar passes 0112, 0114, 0117'); a.plot([], [], color=C3, ls=':', label='Mid-latitude 0102, 0123')
a.set_yscale('log'); a.set_ylim(3.6, 0.2); a.set_xlim(200, 470); a.set_xlabel('Temperature (K)'); a.set_ylabel('Pressure (bar)')
a.set_title('A. Temperature, 10 segments', loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='lower left'); a.grid(color=GRID, lw=0.5)
a = axs[1]
a.fill_betweenx(pz, base + v5, base + v10, color='#999999', alpha=0.3, lw=0, label='Model: + H2SO4 vapor 5 to 10 ppm')
a.plot(base, pz, color='k', lw=1.5, label='Model: CO2 + SO2 150 ppm (VIRA)')
a.fill_betweenx([0.2, 3.6], -1.5, 1.5, color=GRID, alpha=0.4, lw=0, label='±1.5 dB defocus systematic')
a.set_yscale('log'); a.set_ylim(3.6, 0.2); a.set_xlim(-4, 22); a.axvline(0, color='k', lw=0.5)
a.set_xlabel('X-band limb absorption (dB)'); a.set_ylabel('Pressure (bar)')
a.set_title('B. Absolute X absorption, 10 segments', loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='upper right'); a.grid(color=GRID, lw=0.5)
a = axs[2]; rV, rQ = float(tb['rV']), float(tb['rQ'])
xx = np.linspace(0, 14, 10)
a.plot(xx, (1 - rQ) * xx, color=C3, lw=2, ls='--', label='All SO2 + CO2 (slope %.2f)' % (1 - rQ))
a.plot(xx, (1 - rV) * xx, color='k', lw=2, label='All H2SO4 vapor (slope %.2f)' % (1 - rV))
mk = {'0112in': ('o', cin), '0112eg': ('o', ceg), '0123in': ('s', cin), '0123eg': ('s', ceg)}
for seg, (m_, c) in mk.items():
    r = tb[seg]; g = np.isfinite(r[:, 4]) & (r[:, 6] < 2)
    for row in r[g]:
        bad = seg.startswith('0123')   # S fails the above-cloud check (A_S < 0 at p < 0.5 bar): shown hollow
        a.errorbar(row[3], row[7], xerr=row[4], yerr=row[8], fmt=m_, color=c, ms=5, elinewidth=1, mfc='white' if bad else c, alpha=0.5 if bad else 1)
        a.annotate('%.1f-%.1f bar' % (row[0], row[1]), (row[3], row[7]), xytext=(4, -9), textcoords='offset points', fontsize=6.5, color=C3)
    a.plot([], [], m_, color=c, mfc='white' if seg.startswith('0123') else c, label=seg + (' (S fails check)' if seg.startswith('0123') else ''))
a.set_xlim(-1, 8); a.set_ylim(-2, 9); a.set_xlabel('A_X (dB)'); a.set_ylabel('A_X minus A_S (dB, free of defocusing)')
a.set_title('C. Two-band test, segments with S', loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='lower right'); a.grid(color=GRID, lw=0.5)
fig.tight_layout(); fig.savefig(OUT, dpi=170)
