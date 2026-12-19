# usage: python3 -I 03_agc_survey.py DATADIR OUTPNG OUTNPZ
# Builds per-channel carrier level vs straight-line height for each volume (ICL3 = S band, ICL1/2 = X band).
import sys, os, glob, re, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=6051.8; D=sys.argv[1]
def rd(f, cols):
    out=[]
    for ln in open(f):
        p=ln.split()
        if len(p)>max(cols):
            try: out.append([float(p[c]) for c in cols])
            except ValueError: pass
    return np.array(out)
res={}; vols=sorted(v for v in os.listdir(D) if glob.glob(f'{D}/{v}/*L02_D*.TAB'))
fig,ax=plt.subplots((len(vols)+3)//4,4,figsize=(16,3.2*((len(vols)+3)//4)),squeeze=False)
for i,v in enumerate(vols):
    geo=np.vstack([rd(f,(3,4)) for f in glob.glob(f'{D}/{v}/*L02_D*.TAB')]); geo=geo[np.argsort(geo[:,0])]
    geo=geo[np.r_[True,np.diff(geo[:,0])>0]]
    chans={}
    for f in glob.glob(f'{D}/{v}/*L1B_AG*.TAB'):
        m=re.search(r'(ICL\d)L1B_(AG\d)',f); chans.setdefault(m.group(1)+m.group(2),[]).append(rd(f,(3,4)))
    a_=ax.flat[i]
    for ch,L in sorted(chans.items()):
        a=np.vstack(L); a=a[np.argsort(a[:,0])]
        ok=(a[:,0]>geo[0,0])&(a[:,0]<geo[-1,0]); a=a[ok]
        if len(a)<100: continue
        h=np.interp(a[:,0],geo[:,0],geo[:,1])-R
        res[f'{v}_{ch}']=np.c_[a[:,0],h,a[:,1]]
        free=np.median(a[h>400,1]) if (h>400).sum()>50 else np.nan
        def med(lo,hi):
            m=(h>lo)&(h<hi); return np.median(a[m,1]) if m.sum()>20 else np.nan
        print(v,ch,'band',('S' if ch.startswith('ICL3') else 'X'),'free %.1f'%free,'60-80 %.1f'%med(60,80),'40-60 %.1f'%med(40,60),'20-40 %.1f'%med(20,40),'0-20 %.1f'%med(0,20),'noise(<-300) %.1f'%med(-3000,-300))
        a_.plot(h,a[:,1],'.',ms=1,label=ch,c=('tab:red' if ch.startswith('ICL3') else None))
    a_.set_xlim(-100,250); a_.set_title(v); a_.axvline(0,c='k',lw=.5); a_.legend(fontsize=6,markerscale=8)
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=80); np.savez_compressed(sys.argv[3],**res)
