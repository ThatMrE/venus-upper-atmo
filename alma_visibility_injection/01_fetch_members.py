"""Fetch selected members of a remote ASDM tar using the index from 00_tar_index.py.
Adjacent members are fetched in one open-ended Range request that is cut locally.
Usage: python3 01_fetch_members.py <url> <index.json> <destdir> <regex> [<regex> ...]
A member is fetched if any regex matches its name. Files are written as
<destdir>/<path after 'raw/'>. Existing files with the right size are skipped."""
import sys, json, os, re, time, urllib.request
url, idxf, dest = sys.argv[1:4]; pats = [re.compile(p) for p in sys.argv[4:]]
idx = [m for m in json.load(open(idxf)) if m['type'] in ('0', '\0', '') and any(p.search(m['name']) for p in pats)]
def local(m): return os.path.join(dest, m['name'].split('/raw/', 1)[1])
todo = [m for m in idx if not (os.path.exists(local(m)) and os.path.getsize(local(m)) == m['size'])]
todo.sort(key=lambda m: m['offset'])
groups = []
for m in todo:
    if groups and m['offset'] - (groups[-1][-1]['offset'] + groups[-1][-1]['size']) < 4_000_000: groups[-1].append(m)
    else: groups.append([m])
tot = sum(m['size'] for m in todo); done = 0; t0 = time.time()
print(f'{len(todo)} members, {tot/1e9:.2f} GB, {len(groups)} requests', flush=True)
def stream(off):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={'Range': f'bytes={off}-'}), timeout=300)
    assert r.status == 206, r.status
    return r
for g in groups:
    for m in g: os.makedirs(os.path.dirname(local(m)), exist_ok=True)
    pos = g[0]['offset']; r = None; i = 0
    while i < len(g):
        m = g[i]; tmp = local(m) + '.part'; got = 0; ok = False
        for attempt in range(8):
            try:
                if r is None: r = stream(m['offset'] + got); pos = m['offset'] + got
                skip = m['offset'] + got - pos
                while skip > 0:
                    c = r.read(min(skip, 1 << 20)); assert c; skip -= len(c); pos += len(c)
                with open(tmp, 'ab' if got else 'wb') as f:
                    while got < m['size']:
                        c = r.read(min(1 << 22, m['size'] - got)); assert c, 'short read'
                        f.write(c); got += len(c); pos += len(c)
                ok = True; break
            except Exception as e:
                print('retry', m['name'][-40:], got, repr(e), flush=True)
                try: r.close()
                except Exception: pass
                r = None; got = os.path.getsize(tmp) if os.path.exists(tmp) else 0; time.sleep(5 * (attempt + 1))
        if not ok: raise SystemExit('failed ' + m['name'])
        os.replace(tmp, local(m)); done += m['size']; i += 1
        print(f"{m['name'][-48:]} {m['size']/1e6:.1f} MB | {done/1e9:.2f}/{tot/1e9:.2f} GB {done/1e6/(time.time()-t0):.1f} MB/s", flush=True)
    if r is not None: r.close()
print('done', flush=True)
