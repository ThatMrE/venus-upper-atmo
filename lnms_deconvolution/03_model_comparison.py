"""Max-posterior comparison of nested models (both / no PH3 / no H2S) per scan.
Usage: python3 -I 03_model_comparison.py gas_samples.csv calibration_fits.csv"""
import sys, importlib.util, numpy as np
from scipy.optimize import minimize
spec=importlib.util.spec_from_file_location('d','02_deconvolve.py'); sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],'.']
d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
df,cal,CH,nA=d.df,d.cal,d.CH,d.nA
rng=np.random.default_rng(0)
def best(y,eps0,zero):
    lp=d.make_lp(y,eps0)
    def f(u):
        th=u.copy(); th[:nA]=u[:nA]**2
        for z in zero: th[z]=0
        v=lp(th); return 1e12 if not np.isfinite(v) else -v
    b=None
    for k in range(40):
        u=np.zeros(d.ndim); u[:nA]=np.sqrt(rng.uniform(0,1,nA)*(y.max()/3+3))
        u[nA]=rng.uniform(31.0,31.02); u[nA+1]=eps0; u[nA+2]=660
        o=minimize(f,u,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-6,fatol=1e-8))
        o=minimize(f,o.x,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-6,fatol=1e-8))
        if b is None or o.fun<b.fun: b=o
    th=b.x.copy(); th[:nA]=th[:nA]**2
    for z in zero: th[z]=0
    return -b.fun,th
print("alt   y(33.966,33.992,34.005)  lnP_both  dlnP(noPH3)  dlnP(noH2S)  dlnP(neither) | best PH3,H2S | eps_ppm(both,noPH3,noH2S)")
for i in range(5,len(df)):
    if df.eV[i]!=70: continue
    y=df.loc[i,CH].to_numpy(float)
    if np.any(np.isnan(y)): continue
    if not (df.alt[i]>=48 or df.alt[i] in (25.9,19.1,12.2,5.3,0.9)): continue
    e=cal.eps40_ppm[i]*1e-6
    a,ta=best(y,e,[]); b,tb=best(y,e,[0]); c,tc=best(y,e,[1]); n,tn=best(y,e,[0,1])
    print(f"{df.alt[i]:5.1f} {y[5]:5.0f}{y[6]:5.0f}{y[7]:5.0f}   {a:9.2f} {b-a:9.2f} {c-a:9.2f} {n-a:9.2f} | {ta[0]:7.1f} {ta[1]:7.1f} | {ta[nA+1]*1e6:6.0f} {tb[nA+1]*1e6:6.0f} {tc[nA+1]*1e6:6.0f}",flush=True)
