"""Amendment 22: O2 A band (759-771 nm) at the Venus cloud tops in archive ESPRESSO spectra.

Usage: python3 -I o2_aband.py <data_dir> <hitran_dir> <kurucz_file> <out_dir> [stage]
  data_dir: holds dl_<ADP id>/spec.fits (ESO Phase 3 ESPRESSO products, untrusted input)
  hitran_dir: holds o2a.par and h2o.par (HITRAN 160-character records)
  kurucz_file: Kurucz 2005 high-resolution solar irradiance, irradthuwl.dat (vacuum nm; telluric lines removed).
    Deviation from the registration: the registered flux atlas contains Earth's O2 A band, so it cannot be used.
  stage: 'validate' (null scan + injections only) or 'final' (also reads f at v_ven if validation passed)

See organics_lines/PREREGISTRATION.md, Amendment 22, for the registered method and decision rules.
"""
import glob
import json
import os
import sys
import urllib.parse
import urllib.request

import numpy as np
from astropy import units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.time import Time
from numpy.polynomial import legendre
from scipy.optimize import least_squares
from scipy.special import voigt_profile

C_KMS = 299792.458
C2 = 1.4387769  # cm K
KB = 1.380649e-23
AMU = 1.66053907e-27
PARANAL = EarthLocation.from_geodetic(lon=-70.4045 * u.deg, lat=-24.6272 * u.deg, height=2635 * u.m)

# Model grid in vacuum wavenumber (cm-1); window 759.0 to 771.0 nm vacuum, padded
NU_LO, NU_HI, DNU = 12960.0, 13178.0, 0.002
NU = np.arange(NU_LO, NU_HI, DNU)
WIN_NM = (759.0, 771.0)
SUBWIN = 4
POLYDEG = 3

# Earth atmosphere layers (fixed shape; scales fitted). Paranal surface ~743 hPa.
EARTH_LAYERS = {'low': dict(p=0.60, T=272.0), 'high': dict(p=0.22, T=222.0)}
# Venus reflecting level (registered): 70 km, 230 K, 36 mbar; column above = p / (m g)
VENUS = dict(z_km=70.0, T=230.0, p_bar=0.036, g=8.87, m_amu=43.45, airmass=3.5, co2_broad=1.3)
VENUS_ALT = {'65km': dict(T=243.0, p_bar=0.098), '70km': dict(T=230.0, p_bar=0.036)}


def read_hitran(path, nu_lo, nu_hi):
    rows = []
    with open(path) as fh:
        for ln in fh:
            if len(ln) < 100:
                continue
            nu = float(ln[3:15])
            if nu < nu_lo or nu > nu_hi:
                continue
            rows.append((nu, float(ln[15:25]), float(ln[35:40]), float(ln[40:45]), float(ln[45:55]),
                         float(ln[55:59]), float(ln[59:67])))
    a = np.array(rows) if rows else np.zeros((0, 7))
    return dict(nu=a[:, 0], S=a[:, 1], gair=a[:, 2], gself=a[:, 3], E=a[:, 4], nair=a[:, 5], dair=a[:, 6])


def cross_section(lines, T, p_bar, m_amu, broad_factor=1.0, shift_on=True):
    """Absorption cross section (cm2/molecule) on NU at temperature T and pressure p_bar."""
    sig = np.zeros_like(NU)
    if len(lines['nu']) == 0:
        return sig
    Tref = 296.0
    S = (lines['S'] * (Tref / T) * np.exp(-C2 * lines['E'] / T) / np.exp(-C2 * lines['E'] / Tref)
         * (1 - np.exp(-C2 * lines['nu'] / T)) / (1 - np.exp(-C2 * lines['nu'] / Tref)))
    gam = broad_factor * lines['gair'] * p_bar * (Tref / T) ** lines['nair']  # HWHM, cm-1 (p in atm ~ bar)
    nu0 = lines['nu'] + (lines['dair'] * p_bar if shift_on else 0.0)
    sdop = nu0 * np.sqrt(KB * T / (m_amu * AMU)) / (C_KMS * 1e3)  # Gaussian sigma, cm-1
    half = 8.0
    for k in range(len(nu0)):
        i0 = np.searchsorted(NU, nu0[k] - half)
        i1 = np.searchsorted(NU, nu0[k] + half)
        if i1 <= i0:
            continue
        sig[i0:i1] += S[k] * voigt_profile(NU[i0:i1] - nu0[k], sdop[k], gam[k])
    return sig


def shift_to(arr, v_kms):
    """Return arr (defined on NU at rest) as seen with source velocity v (receding > 0): nu_obs = nu0/(1+v/c)."""
    nu_src = NU * (1 + v_kms / C_KMS)
    return np.interp(nu_src, NU, arr, left=arr[0], right=arr[-1])


def gauss_conv(arr, sigma_nu):
    n = int(np.ceil(5 * sigma_nu / DNU))
    x = np.arange(-n, n + 1) * DNU
    k = np.exp(-0.5 * (x / sigma_nu) ** 2)
    k /= k.sum()
    return np.convolve(arr, k, mode='same')


def air_to_vac_nm(lam_nm):
    s2 = (1e3 / lam_nm) ** 2  # 1/um^2
    n = 1 + 0.0000834254 + 0.02406147 / (130 - s2) + 0.00015998 / (38.9 - s2)
    return lam_nm * n


def load_solar(path):
    """Kurucz 2005 high-resolution irradiance (irradthuwl.dat: vacuum nm, W/m2/nm, telluric lines removed).
    Normalised to its local continuum (running 98th percentile over 0.4 nm)."""
    lam, flux = [], []
    with open(path) as fh:
        for ln in fh:
            p = ln.split()
            if len(p) != 2 or not (_isnum(p[0]) and _isnum(p[1])):
                continue
            w = float(p[0])
            if 755.0 < w < 775.0:
                lam.append(w)
                flux.append(float(p[1]))
    lam, flux = np.array(lam), np.array(flux)
    cont = np.array([np.percentile(flux[np.abs(lam - x) < 0.2], 98) for x in lam])
    nu = 1e7 / lam
    o = np.argsort(nu)
    return np.interp(NU, nu[o], (flux / cont)[o])


def horizons(jd_list):
    q = {'format': 'text', 'COMMAND': "'299'", 'CENTER': "'309@399'", 'EPHEM_TYPE': 'OBSERVER',
         'TLIST': ' '.join("'%.6f'" % j for j in jd_list), 'QUANTITIES': "'19,20,24'"}
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
    txt = urllib.request.urlopen(url, timeout=120).read().decode()
    body = txt.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
    out = []
    for ln in body:
        p = ln.split()
        # date time [flags] r rdot delta deldot S-T-O
        nums = [float(x) for x in p[2:] if _isnum(x)]
        r, rdot, delta, deldot, phase = nums[-5:]
        out.append(dict(rdot=rdot, deldot=deldot, phase=phase))
    return out


def _isnum(x):
    try:
        float(x)
        return True
    except ValueError:
        return False


def load_spectrum(path, air):
    with fits.open(path) as h:
        hd = h[0].header
        d = h[1].data
        lam = np.array(d['WAVE'][0], float) / 10.0  # nm, barycentric
        flux = np.array(d['FLUX'][0], float)
        err = np.array(d['ERR'][0], float)
        qual = np.array(d['QUAL'][0], int)
        mjd0, mjd1 = hd['MJD-OBS'], hd['MJD-END']
        ra, dec = hd['RA'], hd['DEC']
    tmid = Time(0.5 * (mjd0 + mjd1), format='mjd', scale='utc')
    berv = SkyCoord(ra * u.deg, dec * u.deg).radial_velocity_correction(
        'barycentric', obstime=tmid, location=PARANAL).to(u.km / u.s).value
    lam_topo = lam / (1 + berv / C_KMS)
    if air:
        lam_topo = air_to_vac_nm(lam_topo)
    m = (lam_topo > WIN_NM[0]) & (lam_topo < WIN_NM[1]) & np.isfinite(flux) & (err > 0)
    nu = 1e7 / lam_topo[m]
    o = np.argsort(nu)
    scale = np.median(flux[m])  # normalise so the linear solve is well conditioned
    return dict(nu=nu[o], flux=flux[m][o] / scale, err=err[m][o] / scale, qual=qual[m][o], jd=tmid.jd, berv=berv,
                mjd=float(tmid.mjd))


class Model:
    def __init__(self, xs, solar):
        self.xs = xs  # dict of cross sections on NU
        self.solar = solar

    def components(self, p, sp, v_ven, f_inject=0.0, v_inject=None):
        a_lo, a_hi, a_w, sig_kms, dv_cal, s_sol = p
        tau_e = np.exp(a_lo) * self.xs['o2_low'] + np.exp(a_hi) * self.xs['o2_high'] + np.exp(a_w) * self.xs['h2o']
        TE = np.exp(-tau_e)
        S = 1 - s_sol * (1 - shift_to(self.solar, sp['v_sol']))
        base = S * TE
        sig_nu = sig_kms / C_KMS * 13070.0
        A = gauss_conv(base, sig_nu)
        TEc = gauss_conv(TE, sig_nu)
        return base, A, TEc, sig_nu

    def template(self, base, sig_nu, v):
        tau_v = shift_to(self.xs['venus_unit'], v)  # optical depth per unit f (f = 1 means 1 ppm here)
        return gauss_conv(base * tau_v, sig_nu)


def design(nu_pix, nsub=SUBWIN, deg=POLYDEG):
    edges = np.linspace(nu_pix.min(), nu_pix.max() + 1e-9, nsub + 1)
    cols = []
    for k in range(nsub):
        m = (nu_pix >= edges[k]) & (nu_pix < edges[k + 1])
        x = np.zeros_like(nu_pix)
        x[m] = 2 * (nu_pix[m] - edges[k]) / (edges[k + 1] - edges[k]) - 1
        for d in range(deg + 1):
            c = np.zeros_like(nu_pix)
            c[m] = legendre.legval(x[m], [0] * d + [1])
            cols.append(c)
    return np.array(cols).T


def fit_spectrum(model, sp, v_ven, flux=None):
    flux = sp['flux'] if flux is None else flux
    nu_pix = sp['nu']
    w = 1.0 / sp['err']
    good0 = sp['qual'] == 0
    D = design(nu_pix)
    state = {}

    def resid(p):
        base, A, TEc, sig_nu = model.components(p, sp, v_ven)
        nu_obs = nu_pix * (1 + p[4] / C_KMS)
        Ap = np.interp(nu_obs, NU, A)
        Tp = np.interp(nu_obs, NU, TEc)
        good = good0 & (Tp > 0.3)
        X = D * Ap[:, None]
        coef, *_ = np.linalg.lstsq(X[good] * w[good, None], flux[good] * w[good], rcond=None)
        r = np.zeros_like(flux)
        r[good] = (flux[good] - X[good] @ coef) * w[good]
        state.update(coef=coef, good=good, base=base, sig_nu=sig_nu, nu_obs=nu_obs, P=D @ coef / 1.0, Ap=Ap)
        return r

    p0 = np.array([np.log(1.0), np.log(1.0), np.log(1.0), 0.67, 0.0, 1.0])
    lo = [np.log(0.05), np.log(0.05), np.log(1e-3), 0.3, -5.0, 0.0]
    hi = [np.log(20.0), np.log(20.0), np.log(50.0), 1.5, 5.0, 2.0]
    res = least_squares(resid, p0, bounds=(lo, hi), x_scale=[0.3, 0.3, 1.0, 0.1, 0.3, 0.2], max_nfev=200)
    resid(res.x)
    st = dict(state)
    st['p'] = res.x
    st['chi2'] = float(np.sum(res.fun ** 2))
    st['ngood'] = int(st['good'].sum())
    return st


def f_at(model, sp, st, v, flux=None):
    """Linear fit of f (ppm) at Venus velocity v with nuisance fixed; polynomial refit jointly."""
    flux = sp['flux'] if flux is None else flux
    G = model.template(st['base'], st['sig_nu'], v)
    Gp = np.interp(st['nu_obs'], NU, G)
    D = design(sp['nu'])
    g = st['good']
    w = 1.0 / sp['err']
    X = np.column_stack([D * st['Ap'][:, None], -(D @ st['coef']) * Gp])
    Xw = X[g] * w[g, None]
    nrm = np.linalg.norm(Xw, axis=0)
    nrm[nrm == 0] = 1.0
    Xs = Xw / nrm
    coef, *_ = np.linalg.lstsq(Xs, flux[g] * w[g], rcond=None)
    cov = np.linalg.pinv(Xs.T @ Xs)
    return float(coef[-1] / nrm[-1]), float(np.sqrt(cov[-1, -1]) / nrm[-1])


def inject(model, sp, st, f_ppm, v):
    """Multiply the observed flux by the ratio of model with and without Venus O2 at f_ppm, velocity v."""
    base = st['base']
    tau_v = shift_to(model.xs['venus_unit'], v) * f_ppm
    with_ = gauss_conv(base * np.exp(-tau_v), st['sig_nu'])
    without = gauss_conv(base, st['sig_nu'])
    ratio = np.interp(st['nu_obs'], NU, with_ / np.maximum(without, 1e-6))
    return sp['flux'] * ratio


def build_xs(hitran_dir, venus_level='70km', airmass=VENUS['airmass']):
    o2 = read_hitran(os.path.join(hitran_dir, 'o2a.par'), NU_LO - 2, NU_HI + 2)
    h2o = read_hitran(os.path.join(hitran_dir, 'h2o.par'), NU_LO - 2, NU_HI + 2)
    # Earth unit columns: total O2 column at Paranal (~3.3e24 cm-2) split by layer, times airmass ~2 absorbed in scales
    n_o2 = 3.3e24 * 2.0
    xs = {
        'o2_low': 0.6 * n_o2 * cross_section(o2, EARTH_LAYERS['low']['T'], EARTH_LAYERS['low']['p'], 32.0),
        'o2_high': 0.4 * n_o2 * cross_section(o2, EARTH_LAYERS['high']['T'], EARTH_LAYERS['high']['p'], 32.0),
        'h2o': 2.0 * 5e21 * cross_section(h2o, EARTH_LAYERS['low']['T'], EARTH_LAYERS['low']['p'], 18.0),
    }
    lv = VENUS_ALT[venus_level]
    col = lv['p_bar'] * 1e5 / (VENUS['m_amu'] * AMU * VENUS['g']) * 1e-4  # molecules cm-2 above level
    xs['venus_unit'] = 1e-6 * col * airmass * cross_section(o2, lv['T'], lv['p_bar'], 32.0,
                                                             broad_factor=VENUS['co2_broad'], shift_on=False)
    xs['meta'] = dict(n_o2_lines=int(len(o2['nu'])), n_h2o_lines=int(len(h2o['nu'])), venus_col=col,
                      venus_level=venus_level, airmass=airmass)
    return xs


def main():
    data_dir, hitran_dir, kurucz, out_dir = sys.argv[1:5]
    stage = sys.argv[5] if len(sys.argv) > 5 else 'validate'
    os.makedirs(out_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(data_dir, 'dl_*', 'spec.fits')))
    solar = load_solar(kurucz)
    xs = build_xs(hitran_dir)
    model = Model(xs, solar)

    # Air or vacuum: decide by the f = 0 telluric fit quality on the first 10 s spectrum (calibration only)
    probe = [f for f in files if '33.991' in f][0]
    chi = {}
    for air in (False, True):
        sp = load_spectrum(probe, air)
        sp['v_sol'] = 0.0
        chi[air] = fit_spectrum(model, sp, 0.0)['chi2']
    air = chi[True] < chi[False]

    specs = [load_spectrum(f, air) for f in files]
    eph = horizons([s['jd'] for s in specs])
    for s, e, f in zip(specs, eph, files):
        s['v_ven'] = e['deldot']
        s['v_sol'] = e['deldot'] + e['rdot']
        s['phase'] = e['phase']
        s['file'] = os.path.basename(os.path.dirname(f))
        s['night'] = 1 if s['mjd'] < 58364.5 else 2

    fits_ = []
    for s in specs:
        st = fit_spectrum(model, s, s['v_ven'])
        fits_.append(st)
        print('fit', s['file'], 'chi2/n %.2f' % (st['chi2'] / st['ngood']), 'p', np.round(st['p'], 3), flush=True)

    vbar = float(np.mean([s['v_ven'] for s in specs]))
    trials = np.arange(-60, 60.01, 0.5)

    def combined(fvals, svals):
        wv = 1 / np.array(svals) ** 2
        return float(np.sum(wv * np.array(fvals)) / np.sum(wv)), float(np.sqrt(1 / np.sum(wv)))

    def scan(flux_list, offsets):
        """Combined f at Venus velocity v_ven + offset for each offset (each spectrum at its own v_ven)."""
        out = []
        for dv in offsets:
            fv, sv = [], []
            for s, st, fl in zip(specs, fits_, flux_list):
                a, b = f_at(model, s, st, s['v_ven'] + dv, fl)
                fv.append(a)
                sv.append(b)
            out.append(combined(fv, sv))
        return np.array(out)

    offsets = trials - vbar
    null_mask = (np.abs(trials) > 8) & (np.abs(trials - vbar) > 8)
    real_flux = [s['flux'] for s in specs]
    sc = scan(real_flux, offsets[null_mask])
    f_null = sc[:, 0]
    sigma_emp = float(1.4826 * np.median(np.abs(f_null - np.median(f_null))))
    sigma_formal = float(np.median(sc[:, 1]))
    print('sigma_emp (ppm) %.4f  formal %.4f  null median %.4f' % (sigma_emp, sigma_formal, np.median(f_null)))

    # Injections (refit nuisance on injected flux: full pipeline)
    inj_results = []
    for f_inj, dv_inj in [(0.1, 0), (0.3, 0), (1.0, 0), (3.0, 0), (10.0, 0), (1.0, 25.0)]:
        inj_flux, inj_fits = [], []
        for s, st in zip(specs, fits_):
            fl = inject(model, s, st, f_inj, s['v_ven'] + dv_inj)
            inj_flux.append(fl)
            s2 = dict(s)
            s2['flux'] = fl
            inj_fits.append(fit_spectrum(model, s2, s['v_ven']))
        fv, sv = [], []
        for s, st, fl in zip(specs, inj_fits, inj_flux):
            a, b = f_at(model, s, st, s['v_ven'] + dv_inj, fl)
            fv.append(a)
            sv.append(b)
        frec, srec = combined(fv, sv)
        # velocity peak near injected velocity (scan +-10 km/s around it)
        dvs = np.arange(dv_inj - 10, dv_inj + 10.01, 0.5)
        pk = []
        for dv in dvs:
            a2 = [f_at(model, s, st, s['v_ven'] + dv, fl) for s, st, fl in zip(specs, inj_fits, inj_flux)]
            pk.append(combined([x[0] for x in a2], [x[1] for x in a2])[0])
        vpk = float(dvs[int(np.argmax(pk))] - dv_inj)
        snr = f_inj / sigma_emp
        need = snr >= 5
        ok = (abs(frec - f_inj) <= 0.3 * f_inj and abs(vpk) <= 3) if need else None
        inj_results.append(dict(f_inj=f_inj, dv_inj=dv_inj, f_rec=frec, sig_formal=srec, v_peak_offset=vpk,
                                inj_over_sigma_emp=snr, required=bool(need), passed=ok))
        print('inject', f_inj, dv_inj, 'rec %.4f' % frec, 'vpk %.1f' % vpk, 'S/N %.1f' % snr, 'pass', ok, flush=True)

    req = [r for r in inj_results if r['required']]
    valid = bool(req) and all(r['passed'] for r in req)
    result = dict(stage=stage, air_wavelengths=bool(air), chi2_air_vs_vac={str(k): v for k, v in chi.items()},
                  n_spectra=len(specs), v_ven_mean=vbar, xs_meta=xs['meta'],
                  per_spectrum=[dict(file=s['file'], night=s['night'], v_ven=s['v_ven'], v_sol=s['v_sol'],
                                     phase=s['phase'], berv=s['berv'], chi2_per_pix=st['chi2'] / st['ngood'],
                                     ngood=st['ngood'], params=st['p'].tolist()) for s, st in zip(specs, fits_)],
                  null=dict(trial_v=trials[null_mask].tolist(), f=f_null.tolist(), sigma_emp=sigma_emp,
                            sigma_formal=sigma_formal),
                  injections=inj_results, validation_passed=valid)

    if stage == 'final' and valid:
        fv, sv, nights = [], [], []
        for s, st in zip(specs, fits_):
            a, b = f_at(model, s, st, s['v_ven'])
            fv.append(a)
            sv.append(b)
            nights.append(s['night'])
        f0, s0 = combined(fv, sv)
        per_night = {}
        for n in (1, 2):
            idx = [i for i, x in enumerate(nights) if x == n]
            per_night[n] = combined([fv[i] for i in idx], [sv[i] for i in idx])
        dvs = np.arange(-10, 10.01, 0.5)
        sc2 = scan(real_flux, dvs)
        vpk = float(dvs[int(np.argmax(sc2[:, 0]))])
        # per-night empirical sigma scales as formal ratio
        night_sig = {n: sigma_emp * per_night[n][1] / s0 for n in (1, 2)}
        det = (f0 / sigma_emp >= 5 and f0 > 0 and abs(vpk) <= 3 and all(
            per_night[n][0] / night_sig[n] >= 2 for n in (1, 2)))
        lim = max(f0, 0) + 2 * sigma_emp
        # systematic range: airmass 2.5 and 5 (f scales as 3.5/airmass); level 65 km (column ratio)
        col65 = VENUS_ALT['65km']['p_bar'] / VENUS_ALT['70km']['p_bar']
        result['final'] = dict(f_ppm=f0, sigma_formal=s0, sigma_emp=sigma_emp, snr_emp=f0 / sigma_emp,
                               v_peak_offset=vpk, per_night={str(n): dict(f=per_night[n][0], sig_emp=night_sig[n])
                                                             for n in (1, 2)},
                               scan_dv=dvs.tolist(), scan_f=sc2[:, 0].tolist(), detection=bool(det),
                               limit_2sigma_ppm=lim,
                               limit_range_ppm=dict(airmass_2p5=lim * 3.5 / 2.5, airmass_5=lim * 3.5 / 5.0,
                                                    level_65km=lim / col65))
        print(json.dumps(result['final'], indent=1)[:2000])
    elif stage == 'final':
        result['final'] = 'validation failed: f at v_ven not read'
    with open(os.path.join(out_dir, 'o2_aband_%s.json' % stage), 'w') as fh:
        json.dump(result, fh, indent=1)
    print('validation_passed', valid)


if __name__ == '__main__':
    main()
