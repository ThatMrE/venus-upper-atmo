# usage: python3 -I 02_survey.py DATADIR OUTPNG
# For each volume dir, plots L02 signal level vs straight-line impact height and reports S and X levels.
import sys, os, glob, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=6051.8
def load(f):
    a=np.genfromtxt(f, usecols=(4,13), invalid_raise=False)
    a=a[np.isfinite(a).all(1)]; a=a[a[:,1]>-150]; return a
D=sys.argv[1]; vols=sorted(os.listdir(D)); n=len(vols)
fig,ax=plt.subplots((n+3)//4,4,figsize=(16,3.2*((n+3)//4)),squeeze=False)
for i,v in enumerate(vols):
    a_=ax.flat[i]
    for f in sorted(glob.glob(f'{D}/{v}/*L02_D*.TAB')):
        band=f.split('_D')[1][1]; a=load(f)
        if len(a)==0: continue
        h=a[:,0]-R; c='tab:red' if band=='S' else 'tab:blue'
        a_.plot(h,a[:,1],'.',ms=1,c=c,alpha=.5)
        def med(lo,hi):
            m=(h>lo)&(h<hi); return np.median(a[m,1]) if m.sum()>20 else np.nan
        print(v, os.path.basename(f)[:30], band, 'n=%d'%len(a), 'free(>300km)=%.1f'%med(300,5000), 'h0-40=%.1f'%med(0,40), 'h40-80=%.1f'%med(40,80), 'deep(<-500)=%.1f'%med(-5000,-500))
    a_.set_xlim(-150,300); a_.set_title(v); a_.axvline(0,c='k',lw=.5)
for a_ in ax.flat: a_.set_xlabel('straight-line height (km)')
plt.tight_layout(); plt.savefig(sys.argv[2],dpi=80)
