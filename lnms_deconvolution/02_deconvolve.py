"""Forward-model deconvolution of Pioneer Venus LNMS counts, m/z 31-38.
Usage: python3 -I 02_deconvolve.py gas_samples.csv calibration_fits.csv outdir [h2o2]
"""
import sys, numpy as np, pandas as pd, emcee
from scipy.special import gammaln
df=pd.read_csv(sys.argv[1]); cal=pd.read_csv(sys.argv[2]); out=sys.argv[3]
WITH_H2O2 = len(sys.argv)>4 and sys.argv[4]=='h2o2'
CH=['30.973','31.006','31.972','31.990','32.985','33.966','33.992','34.005','34.972','35.005','35.966','35.981','36.966','37.968']
x=np.array([float(c) for c in CH])
bkg=np.nanmean(df[CH].iloc[0:4].to_numpy(float),axis=0)   # pre-entry scans
# exact ion masses (u)
P,PH,PH2,PH3=30.97376,31.98159,32.98941,33.99724
S32,S33,S34=31.97207,32.97146,33.96787
HS,H2S=32.97990,33.98772
H33S,H34S,H2S33,H2S34=33.97929,34.97570,34.98711,35.98352
O2,O17O,O18O=31.98983,32.99404,33.99408
Cl35,Cl37,HCl35,HCl37=34.96885,36.96590,35.97668,37.97373
Ar36,Ar38=35.96755,37.96273
H2O2,HO2=34.00548,32.99765
r33,r34=0.0079,0.0447          # 33S/32S, 34S/32S (terrestrial, assumed)
# NIST 70 eV patterns relative to parent (webbook.nist.gov, MS nos. PH3, H2S, HCl)
PH3_F=np.array([0.3313,0.1271,0.3213])   # 33,32,31
H2S_F=np.array([0.4204,0.4444])          # 33,32
names=['PH3','H2S','S_other','O2','HCl','Ar36','N31','N35']+(['H2O2'] if WITH_H2O2 else [])
nA=len(names)
# params: log-free amplitudes are NOT used; amplitudes linear >=0 (flat prior) so upper limits are honest
# theta = [A*nA, mN31, eps, R, g1,g2,g3 (PH3 frag log-mult), h1,h2 (H2S frag log-mult), q (H2O2 HO2 frac)]
def model(th):
    A=th[:nA]; mN31,eps,R=th[nA:nA+3]; g=np.exp(th[nA+3:nA+6]); h=np.exp(th[nA+6:nA+8])
    def pk(m): 
        fw=m/R; return np.exp(-4*np.log(2)*((x-m*(1+eps))/fw)**2)
    mu=bkg.copy()
    a=A[0]; mu+=a*(pk(PH3)+PH3_F[0]*g[0]*pk(PH2)+PH3_F[1]*g[1]*pk(PH)+PH3_F[2]*g[2]*pk(P))
    a=A[1]; f33,f32=H2S_F[0]*h[0],H2S_F[1]*h[1]
    mu+=a*(pk(H2S)+f33*pk(HS)+f32*pk(S32)
           +r34*(pk(H2S34)+f33*pk(H34S)+f32*pk(S34))
           +r33*(pk(H2S33)+f33*pk(H33S)+f32*pk(S33)))
    mu+=A[2]*(pk(S32)+r33*pk(S33)+r34*pk(S34))
    mu+=A[3]*(pk(O2)+0.00076*pk(O17O)+0.0041*pk(O18O))
    mu+=A[4]*(pk(HCl35)+0.17*pk(Cl35)+0.324*pk(HCl37)+0.054*pk(Cl37))
    mu+=A[5]*(pk(Ar36)+0.18*pk(Ar38))
    mu+=A[6]*pk(mN31)+A[7]*pk(35.005)
    if WITH_H2O2: mu+=A[8]*(pk(H2O2)+th[nA+8]*pk(HO2))
    return mu
def loglike(y,mu):
    mu=np.maximum(mu,1e-6)
    lo=y<50
    ll=np.sum(y[lo]*np.log(mu[lo])-mu[lo]-gammaln(y[lo]+1))
    v=mu[~lo]+(0.03*mu[~lo])**2
    ll+=np.sum(-0.5*(y[~lo]-mu[~lo])**2/v-0.5*np.log(2*np.pi*v))
    return ll
ndim=nA+8+(1 if WITH_H2O2 else 0)
def make_lp(y,eps0,fix=None):
    amax=3*y.max()+50
    def lp(th):
        A=th[:nA]
        if np.any(A<0) or np.any(A>amax): return -np.inf
        mN31,eps,R=th[nA:nA+3]
        if not (30.99<mN31<31.03) or not (350<R<1100): return -np.inf
        if WITH_H2O2 and not (0<=th[nA+8]<=1): return -np.inf
        if fix is not None and th[fix]>1e-3: return -np.inf
        p=-0.5*((eps-eps0)/90e-6)**2-0.5*((R-660)/70)**2
        p+=-0.5*np.sum((th[nA+3:nA+8]/0.25)**2)   # 25% tolerance on fragment ratios
        return p+loglike(y,model(th))
    return lp
eps_mean=np.nanmean(cal.eps40_ppm)*1e-6
def run(i):
    rng=np.random.default_rng(i)
    y=df.loc[i,CH].to_numpy(float)
    e40=cal.eps40_ppm[i]*1e-6
    eps0=e40 if np.isfinite(e40) else eps_mean
    lp=make_lp(y,eps0)
    nw=64; p0=np.zeros((nw,ndim))
    p0[:,:nA]=rng.uniform(0,1,(nw,nA))*(y.max()/3+3)
    p0[:,nA]=rng.uniform(31.0,31.02,nw); p0[:,nA+1]=eps0+rng.normal(0,30e-6,nw); p0[:,nA+2]=rng.normal(660,30,nw)
    p0[:,nA+3:nA+8]=rng.normal(0,0.05,(nw,5))
    if WITH_H2O2: p0[:,nA+8]=rng.uniform(0.1,0.9,nw)
    s=emcee.EnsembleSampler(nw,ndim,lp); s.run_mcmc(p0,NSTEP,progress=False)
    c=s.get_chain(discard=NSTEP//3,thin=10,flat=True); lnp=s.get_log_prob(discard=NSTEP//3,thin=10,flat=True)
    try: tau=float(np.max(s.get_autocorr_time(tol=0)))
    except Exception: tau=np.nan
    ph3,h2s=c[:,0],c[:,1]; frac=ph3/np.maximum(ph3+h2s,1e-9)
    best=c[np.argmax(lnp)]; mu=model(best)
    r=dict(alt=df.alt[i],P_bar=df['P(BARS)'][i],y34_992=y[6],
           PH3_med=np.median(ph3),PH3_lo=np.percentile(ph3,16),PH3_hi=np.percentile(ph3,84),PH3_95=np.percentile(ph3,95),
           H2S_med=np.median(h2s),H2S_lo=np.percentile(h2s,16),H2S_hi=np.percentile(h2s,84),H2S_95=np.percentile(h2s,95),
           fracPH3_med=np.median(frac),fracPH3_lo=np.percentile(frac,2.5),fracPH3_hi=np.percentile(frac,97.5),
           P_PH3_gt_H2S=np.mean(ph3>h2s),eps_ppm=np.median(c[:,nA+1])*1e6,R=np.median(c[:,nA+2]),
           chi2_best=float(np.sum((y-mu)**2/(mu+1+(0.03*mu)**2))),tau=tau)
    if WITH_H2O2: r.update(H2O2_med=np.median(c[:,8]),H2O2_95=np.percentile(c[:,8],95))
    for k,n in enumerate(names):
        if n not in('PH3','H2S','H2O2'): r[n+'_med']=np.median(c[:,k])
    print(f"{df.alt[i]:5.1f} km  PH3 {r['PH3_med']:8.1f} [{r['PH3_lo']:.1f},{r['PH3_hi']:.1f}] 95%<{r['PH3_95']:.1f} | H2S {r['H2S_med']:8.1f} [{r['H2S_lo']:.1f},{r['H2S_hi']:.1f}] 95%<{r['H2S_95']:.1f} | fPH3 {r['fracPH3_med']:.2f} [{r['fracPH3_lo']:.2f},{r['fracPH3_hi']:.2f}] P(PH3>H2S)={r['P_PH3_gt_H2S']:.2f} chi2={r['chi2_best']:.1f} tau={tau:.0f}",flush=True)
    return r,c[:, :nA+3]
NSTEP=6000
if __name__=='__main__':
    import multiprocessing as mp
    idx=[i for i in range(5,len(df)) if df.eV[i]==70 and not np.any(np.isnan(df.loc[i,CH].to_numpy(float)))]
    with mp.Pool(min(len(idx),mp.cpu_count())) as p: res=p.map(run,idx)
    rows=[r for r,_ in res]; chains={r['alt']:c for r,c in res}
    tag='_h2o2' if WITH_H2O2 else ''
    pd.DataFrame(rows).to_csv(f'{out}/results{tag}.csv',index=False)
    np.savez_compressed(f'{out}/chains{tag}.npz',**{f'alt_{k}':v for k,v in chains.items()},names=np.array(names+['mN31','eps','R']))
