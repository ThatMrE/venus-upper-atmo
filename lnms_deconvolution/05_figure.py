"""Figure for the report. Usage: python3 -I 05_figure.py"""
import json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
B,O,T,G='#257de0','#f47230','#191919','#666666'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':G,'text.color':T,'axes.labelcolor':T,'xtick.color':G,'ytick.color':G})
k=json.load(open('key_scan_51km.json')); r=pd.read_csv('results.csv').sort_values('alt'); c=np.load('chain_51km_baseline.npy')
fig,ax=plt.subplots(1,3,figsize=(15,4.8),gridspec_kw=dict(width_ratios=[1.5,1,1.1]))
a=ax[0]; ch=k['channels']; y=np.array(k['data']); x=np.arange(len(ch))
a.errorbar(x,y,yerr=np.sqrt(y+1),fmt='o',color=T,ms=5,lw=1,label='Measured counts (51.3 km)',zorder=3)
a.plot(x-0.15,k['nested']['no PH3']['model'],'s',color=O,ms=7,mfc='none',mew=2,label='Best fit, hydrogen sulfide only')
a.plot(x+0.15,k['nested']['no H2S']['model'],'D',color=B,ms=6,mfc='none',mew=2,label='Best fit, phosphine only')
a.set_yscale('log'); a.set_xticks(x); a.set_xticklabels(ch,rotation=60,ha='right'); a.set_xlabel('Mass channel (amu)'); a.set_ylabel('Counts per scan')
a.set_title('Both single-gas models fit the 51.3 km scan',loc='left',fontsize=11); a.legend(frameon=False,fontsize=9); a.grid(axis='y',color='#e5e5e5',lw=0.6)
a=ax[1]; f=c[:,0]/np.maximum(c[:,0]+c[:,1],1e-9)
a.hist(f,bins=25,range=(0,1),color=B,density=True); a.set_xlabel('Phosphine share of the mass-34 parent signal'); a.set_ylabel('Posterior density')
lo,hi=np.percentile(f,[2.5,97.5]); a.axvline(lo,color=G,ls='--',lw=1); a.axvline(hi,color=G,ls='--',lw=1)
a.set_title(f'51.3 km: share is unconstrained\n(95% interval {lo:.2f} to {hi:.2f})',loc='left',fontsize=11)
a=ax[2]
for col,nm,colr in (('H2S','Hydrogen sulfide',O),('PH3','Phosphine',B)):
    m=r[col+'_med'].clip(lower=0.2); a.errorbar(m,r.alt,xerr=[m-r[col+'_lo'].clip(lower=0.1),r[col+'_hi']-m],fmt='o',color=colr,ms=4,lw=1,label=nm)
a.set_xscale('log'); a.set_xlabel('Fitted parent-ion counts (median, 68% interval)'); a.set_ylabel('Altitude (km)')
a.axhspan(48,60,color='#efefef',zorder=0); a.text(0.97,54,'48 to 60 km',color=G,fontsize=9,ha='right',va='center',transform=a.get_yaxis_transform())
a.axhspan(26,50,facecolor='none',edgecolor=G,hatch='///',lw=0,alpha=0.35,zorder=0); a.text(0.97,38,'inlet clogged',color=G,fontsize=9,ha='right',va='center',transform=a.get_yaxis_transform())
a.set_title('Below 22 km the fit prefers hydrogen sulfide',loc='left',fontsize=11); a.legend(frameon=False,fontsize=9,loc='lower left')
fig.tight_layout(); fig.savefig('lnms_deconvolution.png',dpi=200)
