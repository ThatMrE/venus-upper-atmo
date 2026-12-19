"""Figure. Usage: python3 -I 03_figure.py"""
import json, numpy as np, importlib.util, sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.argv=['x','spectra.npz','/dev/null']
B,O,A,T,G='#257de0','#f47230','#00b894','#191919','#666666'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':G,'text.color':T,'axes.labelcolor':T,'xtick.color':G,'ytick.color':G})
z=np.load('spectra.npz'); v=z['ph3_v']; s=z['ph3|whole disc']; R=json.load(open('results.json'))['rows']
from numpy.polynomial import legendre as L
rng=np.random.default_rng(7)
def fitres(sp,order,w,W=40.):
    x=v/W; band=abs(x)<=1; fit=band&(abs(v)>=w); c=L.legfit(x[fit],sp[fit],order); return band,L.legval(x[band],c)
def surr(n):
    q=s.copy(); m=abs(v)<6; q[m]=np.interp(v[m],v[~m],q[~m]); t=np.polyval(np.polyfit(v,q,1),v); f=np.fft.rfft(q-t)
    ph=np.exp(2j*np.pi*rng.random((n,f.size))); ph[:,0]=1; ph[:,-1]=1; return np.fft.irfft(abs(f)*ph,n=q.size,axis=1)+t
fig,ax=plt.subplots(1,3,figsize=(15,4.6),gridspec_kw=dict(width_ratios=[1.3,1,1]))
a=ax[0]; a.plot(v,s*1e5,color=T,lw=1.5,label='Whole-disc spectrum (archive cube)')
for o_,c_ in ((3,O),(12,B)):
    b,m=fitres(s,o_,5.0); a.plot(v[b],m*1e5,color=c_,lw=2,label=f'Order-{o_} baseline')
a.axvspan(-5,5,color='#efefef',zorder=0); a.text(0,-14.5,'line\nwindow',ha='center',va='bottom',color=G,fontsize=9)
a.set_xlabel('Velocity from the phosphine frequency (km/s)'); a.set_ylabel('Line-to-continuum (units of 1e-5)')
a.set_title('Baseline ripple is as large as the claimed line',loc='left',fontsize=11); a.legend(frameon=False,fontsize=9,loc='lower center',bbox_to_anchor=(0.5,0.12))
a=ax[1]; S=surr(4000); x=v/40.; band=abs(x)<=1; inn=(abs(v)<5)[band]; fit=~inn
P=L.legvander(x[band],12)@np.linalg.pinv(L.legvander(x[band][fit],12)); Sb=S[:,band]; res=Sb-Sb[:,fit]@P.T
snr=res[:,inn].mean(1)*np.sqrt(inn.sum())/res[:,fit].std(1)
a.hist(snr,bins=np.linspace(-20,20,61),density=True,color=B,label='Line-free surrogate spectra')
g=np.linspace(-20,20,400); a.plot(g,np.exp(-g*g/2)/np.sqrt(2*np.pi),color=O,lw=2,label='What "sigma" assumes')
a.set_xlabel('Naive signal-to-noise at the line window'); a.set_ylabel('Probability density')
a.set_title(f'No line present, yet {np.mean(abs(snr)>3)*100:.0f}% exceed 3 sigma\n(order 12, window ±5 km/s)',loc='left',fontsize=11); a.legend(frameon=False,fontsize=9)
a=ax[2]; orders=sorted({r['order'] for r in R})
for fw,c_,mk in ((2.0,B,'o'),(5.0,O,'s'),(10.0,A,'D')):
    y=[next(r for r in R if r['order']==o_ and r['halfw']==5.0)['injection'][f'{fw}|0.0001']['recovered_frac'] for o_ in orders]
    a.plot(orders,y,marker=mk,color=c_,lw=2,ms=7,label=f'Injected line {fw:g} km/s wide'); a.text(12.3,y[-1],f'{y[-1]:.2f}',va='center',color=T,fontsize=9)
a.axhline(1,color=G,lw=0.8,ls='--'); a.set_ylim(0,1.25); a.set_xlim(0,13.6); a.set_xticks(orders); a.set_xlabel('Polynomial order of the baseline'); a.set_ylabel('Fraction of injected depth recovered')
a.set_title('Narrow lines survive the fit, broad ones are erased',loc='left',fontsize=11); a.legend(frameon=False,fontsize=9,loc='lower left')
fig.tight_layout(); fig.savefig('alma_injection_recovery.png',dpi=200)
