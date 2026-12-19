"""Readers for Venus Express VIRTIS-H calibrated (.CAL) and geometry (.GEO) PDS3 files (EAICD VVX-LES-IC-2269,
geometry doc VVX-LES-SW-2268). CAL: table of (wavelength um, FWHM um, uncertainty) per band, then a QUBE
(BAND=3456, SAMPLE=1, LINE=N) of radiance in W m-2 sr-1 um-1, big-endian float32, with optional suffix.
GEO: QUBE (41, 64, L) big-endian int32; angles x 1e4. CAL line i matches GEO sample i % 64, line i // 64."""
import re, numpy as np
def label(fn, n=200000):
    t = open(fn, 'rb').read(n).decode('latin-1'); return t[:t.find('\nEND\r') + 5 if '\nEND\r' in t else len(t)]
def kv(t, key):
    m = re.search(r'\n\s*' + re.escape(key) + r'\s*=\s*([^\r\n]+)', t); return m.group(1).strip() if m else None
def tup(s): return [int(x) for x in re.findall(r'-?\d+', s)]
def read_cal(fn):
    t = label(fn); rb = int(kv(t, 'RECORD_BYTES'))
    tab = int(kv(t, '^TABLE')); qb = int(kv(t, '^QUBE'))
    nb = int(kv(t, 'ROWS'))
    T = np.frombuffer(open(fn, 'rb').read()[(tab - 1) * rb:(tab - 1) * rb + nb * 12], '>f4').reshape(nb, 3)
    qt = t[t.rfind('OBJECT') if False else t.find('OBJECT', t.find('^QUBE')):]
    qt = t[t.find('AXIS_NAME', t.find('END_OBJECT  = TABLE') if 'END_OBJECT  = TABLE' in t else 0):]
    core = tup(kv(qt, 'CORE_ITEMS')); suf = tup(kv(qt, 'SUFFIX_ITEMS')) if kv(qt, 'SUFFIX_ITEMS') else [0, 0, 0]
    sb = int(kv(qt, 'SUFFIX_BYTES') or 4)
    B, S, L = core; Bs, Ss, Ls = suf
    raw = open(fn, 'rb').read()[(qb - 1) * rb:]
    # per line: S samples x (B core x 4 bytes + Bs suffix x sb bytes); suffix samples/lines are absent for H (0, 0)
    pl = S * (B * 4 + Bs * sb); a = np.frombuffer(raw[:L * pl], np.uint8).reshape(L, S, B * 4 + Bs * sb)
    a = np.ascontiguousarray(a[:, :, :B * 4]).view('>f4').reshape(L, S, B)
    return dict(wl=T[:, 0].astype(float), fwhm=T[:, 1].astype(float), unc=T[:, 2].astype(float),
                rad=a[:, :S, :B].reshape(L * S, B).astype(float), label=t)
def read_geo(fn):
    t = label(fn, 20000); rb = int(kv(t, 'RECORD_BYTES')); qb = int(kv(t, '^QUBE'))
    B, S, L = tup(kv(t, 'CORE_ITEMS'))
    a = np.frombuffer(open(fn, 'rb').read()[(qb - 1) * rb:(qb - 1) * rb + B * S * L * 4], '>i4').reshape(L, S, B)
    return a.reshape(L * S, B)   # row = spectrum index, column = plane - 1
