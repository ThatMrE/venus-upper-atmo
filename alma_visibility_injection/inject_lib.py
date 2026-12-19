"""Visibility-plane injection of a synthetic absorption line into Venus visibilities.
V(nu) -> V(nu) * (1 - depth * G(v)), G a Gaussian in Venus-frame velocity, v = c (NU0 - nu_src)/NU0,
i.e. a disc-uniform line-to-continuum depth. The Venus-frame frequency of each visibility is
nu_src = nu_topo * (TOPO->GEO factor from casatools measures) * (1 + RadVel_geocentric/c),
with RadVel from the JPL ephemeris table attached to the MS FIELD table (this mirrors tclean specmode='cubesource').
The Gaussian is averaged over NSUB sub-channels to represent an injection made before 5-channel binning."""
import numpy as np, glob
from casatools import table, measures, quanta
C = 299792.458; NU0 = 266.9445e9; AU_D = 149597870.7 / 86400.0
def doppler_factor(ms, times):
    """nu_src/nu_topo for each time (MJD seconds UTC). Works on one MS that has the Venus ephemeris attached."""
    tb = table(); me = measures()
    eph = glob.glob(ms + '/FIELD/EPHEM*Venus*.tab')[0]
    tb.open(eph); mjd = tb.getcol('MJD'); ra = tb.getcol('RA'); dec = tb.getcol('DEC'); rv = tb.getcol('RadVel') * AU_D
    assert tb.getkeyword('obsloc') == 'GEOCENTRIC' and tb.getcolkeywords('RadVel')['UNIT'] == 'AU/d'; tb.close()
    assert mjd.min() < times.min() / 86400.0 and times.max() / 86400.0 < mjd.max(), 'ephemeris does not cover the data'
    grid = np.arange(times.min() - 30, times.max() + 60, 30.0); fac = np.empty(grid.size)
    me.doframe(me.observatory('ALMA'))
    for i, t in enumerate(grid):
        d = t / 86400.0
        me.doframe(me.epoch('UTC', {'value': d, 'unit': 'd'}))
        me.doframe(me.direction('ICRS', {'value': float(np.interp(d, mjd, ra)), 'unit': 'deg'}, {'value': float(np.interp(d, mjd, dec)), 'unit': 'deg'}))
        geo = me.measure(me.frequency('TOPO', {'value': NU0, 'unit': 'Hz'}), 'GEO')['m0']['value']
        fac[i] = geo / NU0 * (1.0 + float(np.interp(d, mjd, rv)) / C)
    return np.interp(times, grid, fac)
def line_profile(nu_topo, chanwidth, fac, fwhm, v0, nsub=5):
    """Mean of the Gaussian over nsub equal sub-channels. nu_topo (nchan,), fac (nrow,) -> (nchan, nrow)."""
    off = (np.arange(nsub) - (nsub - 1) / 2.0) / nsub * chanwidth
    g = 0.0
    for o in off:
        v = C * (NU0 - (nu_topo[:, None] + o) * fac[None, :]) / NU0
        g = g + np.exp(-4 * np.log(2) * ((v - v0) / fwhm) ** 2)
    return g / nsub
def inject(ms, fwhm, depth, v0, column='DATA', nsub=5, chunk=20000):
    tb = table()
    tb.open(ms + '/SPECTRAL_WINDOW'); freqs = [tb.getcell('CHAN_FREQ', i) for i in range(tb.nrows())]; widths = [abs(tb.getcell('CHAN_WIDTH', i)[0]) for i in range(tb.nrows())]; tb.close()
    tb.open(ms + '/DATA_DESCRIPTION'); dd2spw = tb.getcol('SPECTRAL_WINDOW_ID'); tb.close()
    tb.open(ms, nomodify=False); n = tb.nrows(); t = tb.getcol('TIME'); dd = tb.getcol('DATA_DESC_ID')
    fac = doppler_factor(ms, t)
    vmean = C * (1 - fac.mean()) ; gmax = 0.0
    for s in range(0, n, chunk):
        m = min(chunk, n - s); d = tb.getcol(column, s, m)          # (ncorr, nchan, nrow)
        for sp in np.unique(dd2spw[dd[s:s + m]]):
            sel = dd2spw[dd[s:s + m]] == sp
            g = line_profile(freqs[sp], widths[sp], fac[s:s + m][sel], fwhm, v0, nsub); gmax = max(gmax, float(g.max()))
            d[:, :, sel] *= (1.0 - depth * g)[None].astype(np.float32)
        tb.putcol(column, d, s, m)
    tb.close()
    return dict(fwhm_kms=fwhm, depth=depth, v0_kms=v0, rows=int(n), mean_topo_to_source_shift_kms=float(vmean), profile_peak=gmax)
