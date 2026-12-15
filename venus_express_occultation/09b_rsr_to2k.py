# usage: python3 -I 09b_rsr_to2k.py OUTFILE G FMIX RSRFILE [RSRFILE ...]
# Converts a DSN RSR recording at any sample rate into the 2 ksps, 1 s record layout used for pass 0123
# (8260-byte records: 260-byte header + 2000 complex int16), so 10-14_*.py run unchanged.
#  - groups native records into whole-second windows (the tuning polynomial F1..F3 is per whole second)
#  - G = +1/-1: sign in sky = K - fsub + G*fbb. With G = -1 the samples are conjugated so that G = +1 afterwards.
#  - mixes by FMIX Hz (phase-continuous), keeps |f| < 1000 Hz by FFT, decimates to 2 ksps
#  - folds the mix and any receiver LO retune (K change between files) into F1 so that
#    sky = K0 - fsub' + fbb' holds with one constant K0 (RF1/SCF1 of the first record are copied everywhere).
import sys, struct, numpy as np
OUT, G, FMARG, FILES = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
# FMIX is a number (constant mix, Hz) or a .npz with arrays t (absolute s, same clock as the SFDU time) and f (Hz):
# a time-varying mix track, integrated phase-continuously; the per-second linear part is folded into F1/F2.
if FMARG.endswith('.npz'):
    _m = np.load(FMARG); FMT, FMF = _m['t'], _m['f']
else:
    FMT, FMF = None, float(FMARG)

def d(b, a): return struct.unpack('>d', bytes(b[a - 1:a + 7]))[0]
def u(b, a, n): return int.from_bytes(bytes(b[a - 1:a - 1 + n]), 'big')

recs = []; nclip = 0; K0 = None; hdr0 = None; tstart = None; scale = None
for fn in FILES:
    with open(fn, 'rb') as f: rb = struct.unpack('>I', f.read(20)[16:20])[0] + 20
    mm = np.memmap(fn, dtype=np.uint8, mode='r').reshape(-1, rb)
    R = u(mm[0], 71, 2) * 1000; ns = (rb - 260) // 4; per = R // ns
    for r in range(len(mm)):
        h = bytes(mm[r, :260]); t = u(h, 79, 2) * 86400 + d(h, 81)
        if abs(t - round(t)) > 1e-6 or r + per > len(mm): continue
        if any(abs(u(mm[r + k], 79, 2) * 86400 + d(mm[r + k], 81) - t - k * ns / R) > 1e-6 for k in range(per)): continue
        if K0 is None: K0 = d(h, 129) + d(h, 153); hdr0 = h; tstart = t
        dK = (d(h, 129) + d(h, 153)) - K0
        s = np.asarray(mm[r:r + per, 260:]).copy().view('>i2').astype(np.float64).ravel()
        z = s[0::2] + 1j * s[1::2]
        if G < 0: z = np.conj(z)
        tt = (t - tstart) + np.arange(R) / R
        if FMT is None:
            z = z * np.exp(-2j * np.pi * FMF * tt); FM, FMR = FMF, 0.0
        else:
            fa, fb = np.interp([t, t + 1], FMT, FMF); FMR = fb - fa; FM = fa          # linear within the second
            ph0 = phacc if 'phacc' in dir() else 0.0
            z = z * np.exp(-2j * np.pi * (ph0 + FM * (tt - (t - tstart)) + 0.5 * FMR * (tt - (t - tstart)) ** 2))
            phacc = ph0 + FM + 0.5 * FMR
        Z = np.fft.fft(z); f = np.fft.fftfreq(R, 1 / R)
        keep = np.concatenate([np.arange(0, 1000), np.arange(R - 1000, R)])      # 0..999 Hz, -1000..-1 Hz
        z2 = np.fft.ifft(Z[keep]) * (2000 / R)
        if scale is None: scale = 150.0 / np.sqrt(np.mean(np.abs(z2) ** 2))     # first-second rms -> 150 counts
        nclip += int((np.abs(z2.real * scale) > 32767).sum() + (np.abs(z2.imag * scale) > 32767).sum())
        q = np.empty(4000, dtype='>i2')
        q[0::2] = np.clip(np.round(z2.real * scale), -32767, 32767); q[1::2] = np.clip(np.round(z2.imag * scale), -32767, 32767)
        hb = bytearray(h)
        hb[70:72] = (2).to_bytes(2, 'big')                                  # sample rate 2 ksps
        hb[128:136] = struct.pack('>d', d(hdr0, 129)); hb[152:160] = struct.pack('>d', d(hdr0, 153))
        hb[176:184] = struct.pack('>d', d(h, 177) - dK - FM)                # F1' = F1 - dK - FMIX
        hb[184:192] = struct.pack('>d', d(h, 185) - FMR)                    # F2' = F2 - mix rate
        hb[16:20] = struct.pack('>I', 8260 - 20)
        recs.append((t, bytes(hb[:260]) + q.tobytes()))
    print(fn.split('/')[-1], 'rate', R, 'windows so far', len(recs), 'dK %.1f' % dK)
recs.sort(key=lambda x: x[0])
ts = np.array([x[0] for x in recs]); gaps = np.where(np.diff(ts) != 1)[0]
print('clipped samples', nclip); print('seconds', len(recs), 'from %.0f to %.0f, gaps at' % (ts[0], ts[-1]), [(ts[i], ts[i + 1]) for i in gaps][:10])
with open(OUT, 'wb') as f:
    for _, b in recs: f.write(b)
