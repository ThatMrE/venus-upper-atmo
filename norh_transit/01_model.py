import numpy as np
from scipy.ndimage import gaussian_filter
OS = 5  # oversampling for disc rasterisation

def model(p, xx, yy, pix):
    x0, y0, R, fwhm, depth, a, bx, by = p
    n = xx.shape[0]
    # oversampled grid
    sub = (np.arange(OS) + 0.5) / OS - 0.5
    X = (xx[:, :, None, None] + sub[None, None, None, :])
    Y = (yy[:, :, None, None] + sub[None, None, :, None])
    disc = (((X - x0) ** 2 + (Y - y0) ** 2) <= (R / pix) ** 2).mean(axis=(2, 3))
    sm = gaussian_filter(disc, fwhm / pix / 2.3548, mode='nearest')
    return a + bx * (xx - x0) + by * (yy - y0) - depth * sm

