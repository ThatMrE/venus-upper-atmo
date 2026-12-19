# usage: python3 -I 09c_mixtrack.py XFILE XSCAN_NPZ OUT_NPZ SFILE [SFILE ...]
# Predicted raw S-band baseband frequency per second from the X carrier (one-way/coherent ratio 3/11, G=+1):
#   f_S,bb(t) = (3/11) * skyX(t) - (K_S,file - fsub_S(t)),   skyX = K_X - fsub_X + f_X,bb
# X baseband is taken from the native-rate scan where X SNR > 25 dB, linearly interpolated elsewhere.
import sys, struct, numpy as np
XF, XS, OUT, SFS = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
def table(fn):
    with open(fn, 'rb') as f: rb = struct.unpack('>I', f.read(20)[16:20])[0] + 20
    mm = np.memmap(fn, dtype=np.uint8, mode='r').reshape(-1, rb); out = {}
    for r in range(len(mm)):
        h = bytes(mm[r, :260]); t = int.from_bytes(h[78:80], 'big') * 86400 + struct.unpack('>d', h[80:88])[0]
        if abs(t - round(t)) < 1e-6: out[round(t)] = (struct.unpack('>d', h[176:184])[0], struct.unpack('>d', h[128:136])[0] + struct.unpack('>d', h[152:160])[0])
    return out
tx = table(XF); sc = np.load(XS); good = sc['snr'] > 25
fx = np.interp(sc['t'], sc['t'][good], sc['fbb'][good])
T, F = [], []
for sf in SFS:
    ts = table(sf)
    for t, (F1s, Ks) in sorted(ts.items()):
        if t not in tx: continue
        F1x, Kx = tx[t]; skyX = Kx - F1x + np.interp(t, sc['t'], fx)
        T.append(t); F.append((3 / 11) * skyX - (Ks - F1s))
T, F = np.array(T, float), np.array(F)
np.savez(OUT, t=T, f=F)
for i in range(0, len(T), 150): print('%6.0f s  predicted S bb %9.1f Hz' % (T[i] - T[0], F[i]))
