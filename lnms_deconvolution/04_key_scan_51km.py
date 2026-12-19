"""Long chains for the 51.3 km scan with prior-sensitivity variants, plus nested max-posterior comparison.
Usage: python3 -I 04_key_scan_51km.py gas_samples.csv calibration_fits.csv"""
import sys, importlib.util, numpy as np, emcee, json, multiprocessing as mp
from scipy.optimize import minimize
spec=importlib.util.spec_from_file_location('d','02_deconvolve.py'); sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],'.']
d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
df,cal,CH,nA=d.df,d.cal,d.CH,d.nA
i=int(np.where(df.alt==51.3)[0][0]); y=df.loc[i,CH].to_numpy(float); e40=cal.eps40_ppm[i]*1e-6
base=d.make_lp(y,e40)
VAR={'baseline (eps from 40Ar fit, sd 90 ppm)':(e40,90e-6,0.25),
     'wide mass-scale prior (sd 250 ppm)':(e40,250e-6,0.25),
     'no mass-scale offset (eps=0, sd 90 ppm)':(0.0,90e-6,0.25),
     'loose fragment ratios (factor ~2)':(e40,90e-6,0.7)}
def mk(v):
    e1,s1,fs=VAR[v]
    def lp(th):
        b=base(th)
        if not np.isfinite(b): return b
        eps=th[nA+1]; fr=th[nA+3:nA+8]
        return b+0.5*((eps-e40)/90e-6)**2-0.5*((eps-e1)/s1)**2+0.5*np.sum((fr/0.25)**2)-0.5*np.sum((fr/fs)**2)
    return lp
def run(v):
    lp=mk(v); rng=np.random.default_rng(3); nw=64; p0=np.zeros((nw,d.ndim))
    p0[:,:nA]=rng.uniform(0,1,(nw,nA))*(y.max()/3+3); p0[:,nA]=rng.uniform(31.0,31.02,nw)
    p0[:,nA+1]=VAR[v][0]+rng.normal(0,30e-6,nw); p0[:,nA+2]=rng.normal(660,30,nw); p0[:,nA+3:nA+8]=rng.normal(0,0.05,(nw,5))
    s=emcee.EnsembleSampler(nw,d.ndim,lp); s.run_mcmc(p0,60000,progress=False)
    c=s.get_chain(discard=15000,thin=20,flat=True); tau=float(np.max(s.get_autocorr_time(tol=0)))
    ph3,h2s=c[:,0],c[:,1]; f=ph3/np.maximum(ph3+h2s,1e-9)
    r=dict(variant=v,tau=tau,PH3_med=float(np.median(ph3)),PH3_68=[float(np.percentile(ph3,16)),float(np.percentile(ph3,84))],PH3_95up=float(np.percentile(ph3,95)),
           H2S_med=float(np.median(h2s)),H2S_68=[float(np.percentile(h2s,16)),float(np.percentile(h2s,84))],H2S_95up=float(np.percentile(h2s,95)),
           sum_med=float(np.median(ph3+h2s)),frac_med=float(np.median(f)),frac_95=[float(np.percentile(f,2.5)),float(np.percentile(f,97.5))],P_PH3_gt_H2S=float(np.mean(ph3>h2s)),
           eps_ppm=float(np.median(c[:,nA+1])*1e6),R=float(np.median(c[:,nA+2])))
    if v.startswith('baseline'): np.save('chain_51km_baseline.npy',c)
    return r
def best(zero):
    rng=np.random.default_rng(0)
    def f(u):
        th=u.copy(); th[:nA]=u[:nA]**2
        for z in zero: th[z]=0
        val=base(th); return 1e12 if not np.isfinite(val) else -val
    b=None
    for k in range(30):
        u=np.zeros(d.ndim); u[:nA]=np.sqrt(rng.uniform(0,1,nA)*(y.max()/3+3)); u[nA]=rng.uniform(31.0,31.02); u[nA+1]=e40; u[nA+2]=660
        for _ in range(3): o=minimize(f,u,method='Nelder-Mead',options=dict(maxiter=30000,maxfev=30000,xatol=1e-7,fatol=1e-9)); u=o.x
        if b is None or o.fun<b.fun: b=o
    th=b.x.copy(); th[:nA]=th[:nA]**2
    for z in zero: th[z]=0
    return -b.fun, th
if __name__=='__main__':
    with mp.Pool(4) as p: res=p.map(run,list(VAR))
    for r in res: print(json.dumps(r))
    with mp.Pool(4) as p: mm=p.map(best,[[],[0],[1],[0,1]])
    lab=['both','no PH3','no H2S','neither']
    out={}
    for l,(v,th) in zip(lab,mm):
        mu=d.model(th); out[l]=dict(lnpost=v,dln=v-mm[0][0],PH3=th[0],H2S=th[1],eps_ppm=th[nA+1]*1e6,model=[round(float(m),1) for m in mu])
        print(l,json.dumps(out[l]))
    print('channels',CH); print('data',y.tolist()); print('bkg',d.bkg.round(2).tolist())
    json.dump(dict(variants=res,nested=out,channels=CH,data=y.tolist()),open('key_scan_51km.json','w'),indent=1)
