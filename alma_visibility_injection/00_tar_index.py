"""Build an index (name, data offset, size) of a remote ALMA ASDM tar by hopping from
tar header to tar header with small open-ended HTTP Range reads (closed ranges give 416).
Usage: python3 00_tar_index.py <url> <index.json>"""
import sys, json, urllib.request, time
url, out = sys.argv[1], sys.argv[2]
def rd(off, n):
    for k in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'Range': f'bytes={off}-'}), timeout=120)
            assert r.status == 206, r.status
            b = b''
            while len(b) < n:
                c = r.read(n - len(b))
                if not c: break
                b += c
            r.close(); return b
        except Exception as e:
            print('retry', off, e, flush=True); time.sleep(5 * (k + 1))
    raise SystemExit('read failed at %d' % off)
def fld(h, a, b): return h[a:b].split(b'\0')[0].decode()
off = 0; idx = []; longname = None; t0 = time.time()
while True:
    h = rd(off, 2048)
    if len(h) < 512 or h[:512] == b'\0' * 512: break
    p = 0
    while p + 512 <= len(h):
        hd = h[p:p + 512]
        if hd == b'\0' * 512: p = None; break
        name = fld(hd, 0, 100); size = int(fld(hd, 124, 136).strip() or '0', 8); typ = hd[156:157]
        pre = fld(hd, 345, 500)
        if typ == b'L':
            longname = h[p + 512:p + 512 + size].split(b'\0')[0].decode(); p += 512 + ((size + 511) // 512) * 512; continue
        full = longname or ((pre + '/' if pre else '') + name); longname = None
        idx.append(dict(name=full, type=typ.decode(), offset=off + p + 512, size=size))
        nxt = off + p + 512 + ((size + 511) // 512) * 512
        break
    if p is None: break
    if len(idx) % 20 == 0: print(len(idx), full[-60:], size, f'{time.time()-t0:.0f}s', flush=True)
    off = nxt
json.dump(idx, open(out, 'w'), indent=0)
print('members', len(idx), 'end offset', off)
