# usage: python3 -I 23_bending_figure.py BENDING_NPZ OUTPNG
# Figure + table for the 0112 ingress bending inversion: retrieved T(p), absolute X absorption vs expectation
# (pressure-matched to VIRA), and the vapor / SO2 split in the (A_X, A_S) plane with the common-mode defocusing error.
import sys, importlib.util, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
sp_ = importlib.util.spec_from_file_location('exp18', '/home/user/venus_express_occultation/18_expected.py')
E = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(E)
L.FS, L.FX = 2.2960, 8.4189
d = np.load(sys.argv[1]); OUT = sys.argv[2]; R = 6051.8
h, p, T, phi, xr, t = d['h_0112in'], d['p_0112in'] / 1e5, d['T_0112in'], d['phi_0112in'], d['xr_0112in'], d['t_0112in']
B = d['B']; rV, rQ = float(d['rV']), float(d['rQ'])
zeq = lambda hh: np.interp(-np.log(np.interp(hh, h[::-1], p[::-1])), -np.log(E.pt), E.zt)   # VIRA altitude at the same pressure

def limb(h0, band, so2s=1.0, q=0.0, gas=None):
    s_ = np.linspace(0, 1500, 6001); z = np.sqrt((R + h0) ** 2 + s_ ** 2) - R; pp, TT = E.atm(z); f = L.FX if band == 'X' else L.FS
    k = {'co2': L.co2_abs(f, pp, TT), 'so2': np.ravel(L.so2_k(band, pp, TT)) * E.so2(z) * 1e-6 * so2s, 'vap': L.h2so4_k(band, pp, TT) * E.vap(z, q) * 1e-6}
    tot = sum(k.values()) if gas is None else k[gas]
    return 2 * np.trapezoid(np.where(z < 80, tot, 0), s_)

SYS = 1.5   # dB, common-mode defocusing systematic (from the 58-62 km and 46-49 km inconsistencies, see notes)
bins = [(51, 54), (48, 51), (45, 48), (42, 45)]   # in VIRA-equivalent (pressure-matched) altitude
rows = []
zb = zeq(B[:, 1])
for lo, hi in bins:
    m = (zb >= lo) & (zb < hi)
    X = B[m, 3] / B[m, 2]; S = B[m, 5] / B[m, 2]; ex = B[m, 4] / B[m, 2]; es = B[m, 6] / B[m, 2]
    Xm, Sm = np.average(X, weights=1 / ex ** 2), np.average(S, weights=1 / es ** 2)
    sx = max(1 / np.sqrt(np.sum(1 / ex ** 2)), np.std(X) / np.sqrt(m.sum())); ss = max(1 / np.sqrt(np.sum(1 / es ** 2)), np.std(S) / np.sqrt(m.sum()))
    AX, AS = -10 * np.log10(Xm), -10 * np.log10(max(Sm, 1e-3)); eAX, eAS = 4.343 * sx / Xm, 4.343 * ss / max(Sm, 1e-3)
    Dd = AX - AS; eD = np.hypot(eAX, eAS)
    # split with statistical errors, then with the common-mode systematic (adds equally to A_X and A_S)
    V = (AS - rQ * AX) / (rV - rQ); Q = AX - V
    eV = np.hypot(eAS, rQ * eAX) / (rV - rQ); eVsys = SYS * (1 - rQ) / (rV - rQ)
    hc = 0.5 * (lo + hi)
    ex_ = dict(co2=limb(hc, 'X', gas='co2'), so2=limb(hc, 'X', gas='so2'), v5=limb(hc, 'X', q=5, gas='vap'), v10=limb(hc, 'X', q=10, gas='vap'))
    rows.append((lo, hi, m.sum(), AX, eAX, AS, eAS, Dd, eD, V, eV, eVsys, ex_))
    print('%d-%d km (VIRA-eq)  n %2d  A_X %5.2f+-%4.2f  A_S %5.2f+-%4.2f  A_X-A_S %5.2f+-%4.2f  V %6.2f +-%5.2f (stat) +-%5.2f (sys)'
          '  | expected X: CO2 %.2f SO2(150) %.2f vapor(5) %.2f (10) %.2f' % (lo, hi, m.sum(), AX, eAX, AS, eAS, Dd, eD, V, eV, eVsys, ex_['co2'], ex_['so2'], ex_['v5'], ex_['v10']))

# 1 s absolute X absorption, binned at 1 km in VIRA-eq altitude
z1 = zeq(h); AX1 = -10 * np.log10(np.clip(xr / phi, 1e-6, None))
zc = np.arange(41.5, 66, 1.0); ax_b = []; ax_e = []
for zz in zc:
    m = (z1 >= zz - 0.5) & (z1 < zz + 0.5)
    if m.sum() >= 2:
        r_ = xr[m] / phi[m]; ax_b.append(-10 * np.log10(np.mean(r_))); ax_e.append(4.343 * np.std(r_) / np.sqrt(m.sum()) / np.mean(r_))
    else:
        ax_b.append(np.nan); ax_e.append(np.nan)
ax_b, ax_e = np.array(ax_b), np.array(ax_e)
zz = np.arange(41, 66, 0.5)
co2 = np.array([limb(z, 'X', gas='co2') for z in zz]); so2 = np.array([limb(z, 'X', gas='so2') for z in zz])
v5 = np.array([limb(z, 'X', q=5, gas='vap') for z in zz]); v10 = np.array([limb(z, 'X', q=10, gas='vap') for z in zz])

plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.8))
INK, GRID = '#222222', '#d9d9d9'; C1, C2, C3 = '#2a6fdb', '#e0702a', '#6b6b6b'
a = axs[0]
ok = (h < 60) & (h > 39)
a.plot(T[ok], p[ok], color=C1, lw=2, label='Retrieved (0112 ingress, 85°S)')
a.plot(E.Tt, E.pt, color=C3, lw=1.5, ls='--', label='VIRA low latitude')
a.set_yscale('log'); a.invert_yaxis(); a.set_xlabel('Temperature (K)'); a.set_ylabel('Pressure (bar)')
a.set_title('A. Bending inversion: temperature', loc='left', fontweight='bold'); a.legend(frameon=False, loc='lower left'); a.grid(color=GRID, lw=0.5)
a.set_ylim(4, 0.15); a.set_xlim(200, 460)

a = axs[1]
a.fill_betweenx(zz, co2 + so2 + v5, co2 + so2 + v10, color=C2, alpha=0.25, lw=0, label='+ H2SO4 vapor, 5 to 10 ppm peak')
a.plot(co2 + so2, zz, color=C2, lw=2, label='CO2 + SO2 150 ppm')
a.plot(co2, zz, color=C3, lw=1.5, ls='--', label='CO2 only')
a.errorbar(ax_b, zc, xerr=ax_e, fmt='o', ms=4, color=C1, ecolor=C1, elinewidth=1, label='Measured X absorption (defocusing removed)')
a.fill_betweenx([41, 66], -SYS, SYS, color=GRID, alpha=0.5, lw=0, label='±1.5 dB defocusing systematic')
a.axvline(0, color=INK, lw=0.5)
a.set_xlim(-4, 14); a.set_ylim(41, 64); a.set_xlabel('X-band absorption along the limb (dB)'); a.set_ylabel('Pressure-matched altitude (km, VIRA scale)')
a.set_title('B. Absolute X absorption', loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='center right', bbox_to_anchor=(1.0, 0.47)); a.grid(color=GRID, lw=0.5)

a = axs[2]
xx = np.linspace(-3, 8, 10)
a.plot(xx, rV * xx, color=C2, lw=2, label='All H2SO4 vapor (A_S = %.2f A_X)' % rV)
a.plot(xx, rQ * xx, color=C3, lw=2, ls='--', label='All SO2 + CO2 (A_S = %.2f A_X)' % rQ)
for (lo, hi, n, AX, eAX, AS, eAS, Dd, eD, *_), mk in zip(rows, ['o', 's', 'D', '^']):
    if eAS > 3: continue   # S at its noise floor in this bin
    a.errorbar(AX, AS, xerr=eAX, yerr=eAS, fmt=mk, ms=6, color=C1, ecolor=C1, elinewidth=1)
    a.annotate('', xy=(AX + SYS, AS + SYS), xytext=(AX - SYS, AS - SYS), arrowprops=dict(arrowstyle='<->', color=C1, alpha=0.5, lw=1))
    a.text(AX + 0.2, AS - 0.55, '%d-%d km' % (lo, hi), fontsize=7.5, color=INK)
a.axhline(0, color=INK, lw=0.5); a.axvline(0, color=INK, lw=0.5)
a.set_xlim(-3, 8); a.set_ylim(-3.5, 4)
a.set_xlabel('A_X, X-band absorption (dB)'); a.set_ylabel('A_S, S-band absorption (dB)')
a.set_title('C. Vapor vs SO2 split (arrows: ±1.5 dB defocusing)', loc='left', fontweight='bold'); a.legend(frameon=False, fontsize=7.5, loc='upper left'); a.grid(color=GRID, lw=0.5)
fig.suptitle('Venus Express VeRa open-loop pass 0112 (25 May 2007): bending-angle inversion and two-band split', x=0.01, ha='left', fontsize=11, fontweight='bold')
fig.text(0.01, 0.01, 'A defocusing error shifts A_X and A_S equally (along the 1:1 diagonal), which crosses both composition lines: the split amplifies it ~4.8x. '
         'Straight-path expectations. Panel C omits bins where S is at its noise floor (51-54 and 42-45 km).', fontsize=7.5, color=C3)
fig.tight_layout(rect=(0, 0.05, 1, 0.95)); fig.savefig(OUT, dpi=200)
np.savez(OUT.replace('.png', '.npz'), rows=np.array([r[:12] for r in rows]), zc=zc, ax_b=ax_b, ax_e=ax_e)
