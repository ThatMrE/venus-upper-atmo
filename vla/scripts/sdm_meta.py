import sys, os, re, json, glob, math
import xml.etree.ElementTree as ET
root = sys.argv[1]
def rows(path):
    t = ET.parse(path).getroot()
    return [r for r in t.iter('row')]
def txt(r, tag):
    e = r.find(tag); return e.text.strip() if e is not None and e.text else None
def nums(s): return [float(x) for x in s.split()[2:]] if s else []
def mjd2date(m):
    import datetime; return (datetime.datetime(1858,11,17)+datetime.timedelta(days=m)).strftime('%Y-%m-%d')
out=[]
for eb in sorted(glob.glob(os.path.join(root,'TPLA0001','observation.*','*'))):
    if not os.path.isdir(eb): continue
    o={'eb':os.path.basename(eb)}
    m=float(re.search(r'\.(\d{5}\.\d+)$',eb).group(1)); o['date']=mjd2date(m)
    # spws
    sp=[]
    for r in rows(os.path.join(eb,'SpectralWindow.xml')):
        f=txt(r,'refFreq') or txt(r,'chanFreqStart'); bw=txt(r,'totBandwidth'); n=txt(r,'numChan')
        if f: sp.append((float(f)/1e9,float(bw)/1e6 if bw else None,int(n) if n else None))
    o['nspw']=len(sp); fr=sorted(x[0] for x in sp)
    o['freq_GHz']=[round(fr[0],2),round(fr[-1],2)] if fr else None
    o['bands']=sorted(set('L' if f<2 else 'S' if f<4 else 'C' if f<8 else 'X' if f<12 else 'Ku' if f<18 else 'K' if f<26.5 else 'Ka' if f<40 else 'Q' for f in fr))
    # fields
    o['fields']=sorted(set(txt(r,'fieldName') for r in rows(os.path.join(eb,'Field.xml'))))
    # scans: intents and duration per source
    dur={}; intents={}
    for r in rows(os.path.join(eb,'Scan.xml')):
        st=float(txt(r,'startTime')); en=float(txt(r,'endTime'))
        src=txt(r,'sourceName') or '?'; it=txt(r,'scanIntent') or ''
        dur[src]=dur.get(src,0)+(en-st)/1e9
        intents.setdefault(src,set()).update(re.findall(r'[A-Z_]+',it.split(' ',2)[-1] if it else ''))
    o['scan_s']={k:round(v) for k,v in dur.items()}
    o['intents']={k:sorted(v) for k,v in intents.items()}
    # stations -> max/min baselines
    try:
        pos=[nums(txt(r,'position')) for r in rows(os.path.join(eb,'Station.xml'))]
        ant_st=[txt(r,'stationId') for r in rows(os.path.join(eb,'Antenna.xml'))]
        st_rows=rows(os.path.join(eb,'Station.xml')); sid={txt(r,'stationId'):nums(txt(r,'position')) for r in st_rows}
        P=[sid[s] for s in ant_st if s in sid and len(sid[s])==3]
        bl=[math.dist(a,b) for i,a in enumerate(P) for b in P[i+1:]]
        o['nant']=len(P); o['bl_m']=[round(min(bl)),round(sorted(bl)[len(bl)//2]),round(max(bl))] if bl else None
    except Exception as e: o['bl_err']=str(e)
    # data size from Main
    sz=0; nb=0
    for r in rows(os.path.join(eb,'Main.xml')):
        d=txt(r,'dataSize'); 
        if d: sz+=int(d); nb+=1
    o['bdf_GB']=round(sz/1e9,2); o['nbdf']=nb
    out.append(o)
json.dump(out,open(sys.argv[2],'w'),indent=1)
for o in out:
    print(o['date'],o['eb'][-26:],o['bands'],o['freq_GHz'],'nspw',o['nspw'],'bl',o.get('bl_m'),'GB',o['bdf_GB'])
    print('   ',o['scan_s']); print('   ',{k:v for k,v in o['intents'].items()})
