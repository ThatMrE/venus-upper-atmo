# usage: python3 -I 31_model_retrievedT.py BEND_ALL_NPZ OUTNPZ
# Limb absorption model rebuilt on each segment's RETRIEVED atmosphere instead of VIRA low latitude.
#  CO2 (collision-induced) goes as p^2 T^-5, so a colder polar atmosphere absorbs more at the same pressure.
#  The ray integral also uses the retrieved p(h), T(h): colder air has a smaller scale height, which shortens
#  the limb path at a given tangent pressure and partly offsets the T^-5 gain. Both effects are included.
#  SO2 and H2SO4 vapor use the same retrieved p, T; their mixing-ratio profiles (18_expected.py, defined on
#  VIRA altitude) are placed by pressure (VIRA altitude with the same pressure).
#  Above the top of the retrieval the profile continues isothermally at the top temperature.
import sys, importlib.util, numpy as np
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
sp_ = importlib.util.spec_from_file_location('exp18', '/home/user/venus_express_occultation/18_expected.py')
E = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(E)
L.FS, L.FX = 2.2960, 8.4189; R = 6051.8
d = np.load(sys.argv[1], allow_pickle=True); OUT = sys.argv[2]
def smooth(y, w=9): return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')
zeq = lambda p: np.interp(-np.log(p), -np.log(E.pt), E.zt)
def gases(f, band, pp, TT, q):
    zz = zeq(pp)
    return dict(co2=L.co2_abs(f, pp, TT), so2=np.ravel(L.so2_k(band, pp, TT)) * E.so2(zz) * 1e-6,
                vap=L.h2so4_k(band, pp, TT) * E.vap(zz, q) * 1e-6)
def limb(atm, h0, band, q=0.0):
    s_ = np.linspace(0, 1500, 6001); z = np.sqrt((R + h0) ** 2 + s_ ** 2) - R; pp, TT = atm(z)
    k = gases(L.FX if band == 'X' else L.FS, band, pp, TT, q)
    return {g: 2 * np.trapezoid(np.where(z < 90, v, 0), s_) for g, v in k.items()}
res = {}
PL = [0.24, 0.53, 1.07, 1.5, 1.99, 2.6, 3.0]
print('X-band limb absorption at tangent pressure (dB): measured | VIRA model CO2, SO2 | retrieved-T model CO2, SO2 | vapor 5 ppm (retrieved T)')
for lab in [str(x) for x in d['labels']]:
    h, p, T, phi, xr = d['h_' + lab], d['p_' + lab], d['T_' + lab], d['phi_' + lab], d['xr_' + lab]
    ok = np.isfinite(h) & np.isfinite(p) & np.isfinite(T) & (p > 0.02) & (T > 150) & (T < 600)
    if lab == '0102in': ok &= p < 1.5
    if ok.sum() < 10: print(lab, 'skipped: fewer than 10 valid levels'); continue
    o = np.argsort(h[ok]); hh, lp, TTs = h[ok][o], np.log(p[ok][o]), smooth(T[ok][o])
    hu, iu = np.unique(hh, return_index=True); lp, TTs = lp[iu], TTs[iu]
    top, Ttop, lptop = hu[-1], TTs[-1], lp[-1]; Hs = 1.380649e-23 * Ttop / (43.45 * 1.6605e-27 * 8.87) / 1e3
    def atm(z, hu=hu, lp=lp, TTs=TTs, top=top, Ttop=Ttop, lptop=lptop, Hs=Hs):
        lpz = np.where(z <= top, np.interp(z, hu, lp), lptop - (z - top) / Hs)
        return np.exp(lpz), np.where(z <= top, np.interp(z, hu, TTs), Ttop)
    rows = []
    for pl in PL:
        m = ok & (p > pl / 1.12) & (p < pl * 1.12)
        if m.sum() < 3: rows.append([pl] + [np.nan] * 8); continue
        meas = -10 * np.log10(np.mean(xr[m] / phi[m])) if np.mean(xr[m] / phi[m]) > 0 else np.nan
        h0 = np.median(h[m]); zv = zeq(pl)
        sV = np.linspace(0, 1500, 6001); zV = np.sqrt((R + zv) ** 2 + sV ** 2) - R; pV, TV = E.atm(zV)
        kV = gases(L.FX, 'X', pV, TV, 0.0); mV = {g: 2 * np.trapezoid(np.where(zV < 80, v, 0), sV) for g, v in kV.items()}
        mR = limb(atm, h0, 'X', 0.0); v5 = limb(atm, h0, 'X', 5.0)['vap']
        rows.append([pl, meas, mV['co2'], mV['so2'], mR['co2'], mR['so2'], v5, np.median(T[m]), np.interp(zv, E.zt, E.Tt)])
    rows = np.array(rows, float); res[lab] = rows
    print(lab)
    for r in rows:
        if np.isnan(r[1]): continue
        print('  %.2f bar  T %3.0f K (VIRA %3.0f)  meas %5.2f | VIRA %5.2f %5.2f | retT %5.2f %5.2f | vap5 %5.2f   CO2 ratio retT/VIRA %.2f' % (r[0], r[7], r[8], r[1], r[2], r[3], r[4], r[5], r[6], r[4] / r[2]))
np.savez(OUT, **res, PL=PL)
