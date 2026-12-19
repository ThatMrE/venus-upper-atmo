"""Read MESSENGER MASCS VIRS CDR (visible channel) for the Venus 2 flyby.
Usage: python -I 01_read_virs.py VIS_DAT OUT_NPZ
Byte offsets from label/virsvc.fmt (1-based START_BYTE)."""
import sys, numpy as np
dat, out = sys.argv[1], sys.argv[2]
RB = 9562
raw = np.fromfile(dat, dtype=np.uint8)
n = raw.size // RB
raw = raw[:n*RB].reshape(n, RB)
def f32(start, items):
    return raw[:, start-1:start-1+4*items].copy().view('>f4').reshape(n, items).astype(float)
def f64(start, items=1):
    return raw[:, start-1:start-1+8*items].copy().view('>f8').reshape(n, items).astype(float)
def u16(start):
    return raw[:, start-1:start+1].copy().view('>u2').ravel().astype(int)
rad = f32(3136, 512); noise = f32(5184, 512); wl = f32(7236, 512)
utc = np.array([bytes(r[1070:1087]).decode('ascii', 'replace') for r in raw])
lat = f64(9311, 5); lon = f64(9351, 5)
inc = f64(9415)[:, 0]; emi = f64(9423)[:, 0]; pha = f64(9431)[:, 0]
dist = f64(9487)[:, 0]; inttime = u16(9); dq = np.array([bytes(r[9287:9306]).decode('ascii','replace') for r in raw])
np.savez(out, rad=rad, noise=noise, wl=wl, utc=utc, lat=lat, lon=lon, inc=inc, emi=emi, pha=pha, dist=dist, inttime=inttime, dq=dq)
print(n, 'spectra; wl', wl[0, :3], wl[0, -3:])
print('utc', utc[0], utc[-1]); print('inc', np.nanpercentile(inc, [0, 50, 100])); print('emi', np.nanpercentile(emi, [0, 50, 100]))
print('lat0', np.nanpercentile(lat[:, 0], [0, 50, 100])); print('dist km', dist[0], 'inttime', np.unique(inttime))
print('dq sample', dq[:3])
