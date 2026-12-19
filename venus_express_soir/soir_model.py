"""Acid plus organic C-H index model. Importable."""
import numpy as np
import soir_mie as M
# Liquid alkane C-H stretch bands: centre cm-1, peak k (pure), FWHM cm-1.
# Peak k values are estimates scaled from a CH2 absorptivity near 75 L/mol/cm.
CH_BANDS = [(2924., 0.26, 20.), (2853., 0.17, 15.), (2958., 0.10, 15.), (2872., 0.06, 15.)]

def organic_dm(wn, f, bands=CH_BANDS):
    """Complex index change for organic volume fraction f (Lorentz, KK consistent)."""
    wn = np.asarray(wn, float); dm = np.zeros(wn.shape, complex)
    for v0, k0, fw in bands:
        g = fw / 2
        dm += k0 * g / (v0 - wn - 1j * g)
    return f * (dm.real + 1j * dm.imag) * 1.0

def index(path, wn, wt, f=0.0):
    """path 'file' (Palmer and Williams, wt used) or 'file::column' (any lab set)."""
    if '::' in path:
        import soir_acid_nk as A
        fp, col = path.split('::')
        n, k = A.nk_at(fp, col, np.asarray(wn, float))
    else:
        n, k = M.acid_nk(path, wn, wt)
    return n + 1j * k + organic_dm(wn, f)
