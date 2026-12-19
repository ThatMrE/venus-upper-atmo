# usage: python3 -I 09_rsr_scan.py OUTNPZ RSRFILE [RSRFILE ...]
# Native-rate quicklook of any DSN RSR file (any sample rate, 16-bit complex):
# per 1 s of data, FFT peak frequency (baseband, Hz) and peak/median SNR, plus header info.
# Several files are concatenated in time order (a pass split into pieces).
import sys, struct, numpy as np
OUT, FILES = sys.argv[1], sys.argv[2:]

def open_rsr(fn):
    with open(fn, 'rb') as f: h = f.read(300)
    rb = struct.unpack('>I', h[16:20])[0] + 20            # SFDU length + 20 = record bytes
    mm = np.memmap(fn, dtype=np.uint8, mode='r').reshape(-1, rb)
    return mm, rb

def hdr(rec):
    b = bytes(rec[:260]); u = lambda a, n: int.from_bytes(b[a - 1:a - 1 + n], 'big'); d = lambda a: struct.unpack('>d', b[a - 1:a + 7])[0]
    return dict(res=u(69, 1), rate=u(71, 2), t=u(79, 2) * 86400 + d(81), F1=d(177), F2=d(185), F3=d(193),
                RF1=d(129), SCF1=d(153), band=chr(u(52, 1)))

rows = []
for fn in FILES:
    mm, rb = open_rsr(fn)
    h0 = hdr(mm[0]); R = h0['rate'] * 1000; ns = (rb - 260) // 4; per = R // ns   # records per second
    print(fn.split('/')[-1], 'band', h0['band'], 'rate', R, 'res', h0['res'], 'records', len(mm), 'rec/s', per,
          'start %.2f h' % (h0['t'] % 86400 / 3600), 'K %.0f' % (h0['RF1'] + h0['SCF1']))
    for r in range(0, len(mm) - per + 1, per):
        t = hdr(mm[r])['t']
        if abs(t - round(t)) > 1e-6: continue
        s = np.asarray(mm[r:r + per, 260:]).copy().view('>i2').astype(np.float32).ravel()
        z = s[0::2] + 1j * s[1::2]
        P = np.abs(np.fft.fft(z * np.hanning(len(z)))) ** 2
        k = np.argmax(P); f = np.fft.fftfreq(len(z), 1 / R)[k]
        rows.append([t, f, 10 * np.log10(P[k] / np.median(P)), np.mean(np.abs(z) ** 2)])
rows = np.array(rows); rows = rows[np.argsort(rows[:, 0])]
np.savez(OUT, t=rows[:, 0], fbb=rows[:, 1], snr=rows[:, 2], pw=rows[:, 3])
t0 = rows[0, 0]
for i in range(0, len(rows), 60):
    print('%6.0f s  fbb %9.1f Hz  SNR %5.1f dB' % (rows[i, 0] - t0, rows[i, 1], rows[i, 2]))
