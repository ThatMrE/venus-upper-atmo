"""Injection-recovery and false-positive test of polynomial-baseline line extraction
on ALMA Venus spectra (image-plane; QA3 archive products).
Usage: python3 -I 02_injection_recovery.py spectra.npz results.json"""
import sys, json, numpy as np
from numpy.polynomial import legendre as L
z=np.load(sys.argv[1]); rng=np.random.default_rng(7)
W=40.0                                   # half-width of the fitted passband, km/s
ORDERS=[1,3,6,8,12]; HALFW=[2.5,5.0,8.0]  # polynomial order; half-width of the excluded "line" window
FWHM=[2.0,5.0,10.0]; DEPTH=[2e-5,5e-5,1e-4,2e-4]   # injected Gaussian absorption, line-to-continuum
NS=2000
def operators(v,v0,order,w):
    """Linear operators: baseline fitted outside the window, evaluated everywhere in the passband."""
    x=(v-v0)/W; band=np.abs(x)<=1; inn=np.abs(v-v0)<w; fit=band&~inn
    V=L.legvander(x[band],order); P=V@np.linalg.pinv(L.legvander(x[fit],order))   # maps fit-channels -> baseline on band
    return band,inn[band],fit[band],P
def recover(S,band,inn,fit,P):
    """S: (n,nchan). Returns mean depth in window, naive SNR (as in the disputed recipe)."""
    Sb=S[:,band]; res=Sb-Sb[:,fit]@P.T
    depth=res[:,inn].mean(1); sig=res[:,fit].std(1)
    return depth, depth*np.sqrt(inn.sum())/sig
def surrogates(s,v,n):
    """Phase-randomised copies: same power spectrum (same ripple statistics), no real line."""
    s=s.copy(); m=np.abs(v)<6; s[m]=np.interp(v[m],v[~m],s[~m])           # remove any real feature at v=0
    t=np.polyval(np.polyfit(v,s,1),v); f=np.fft.rfft(s-t)
    ph=np.exp(2j*np.pi*rng.random((n,f.size))); ph[:,0]=1
    if s.size%2==0: ph[:,-1]=1
    return np.fft.irfft(np.abs(f)*ph,n=s.size,axis=1)+t
def gauss(v,v0,fwhm,depth): return -depth*np.exp(-4*np.log(2)*((v-v0)/fwhm)**2)
out=dict(config=dict(W=W,orders=ORDERS,halfw=HALFW,fwhm=FWHM,depth=DEPTH,nsurr=NS),rows=[])
v=z['ph3_v']; regs=list(z['region_names']); patches=list(z['patch_names'])
for order in ORDERS:
  for w in HALFW:
    band,inn,fit,P=operators(v,0.0,order,w)
    row=dict(order=order,halfw=w,observed={},surrogate={},offset_nulls={},injection={})
    # A. what the recipe returns at the phosphine frequency
    for r in regs:
        d,snr=recover(z['ph3|'+r][None],band,inn,fit,P); row['observed'][r]=dict(depth=float(d[0]),snr=float(snr[0]))
    # B. false positives on line-free surrogates of the whole-disc spectrum
    for r in regs:
        S=surrogates(z['ph3|'+r],v,NS); d,snr=recover(S,band,inn,fit,P)
        o=row['observed'][r]['snr']
        row['surrogate'][r]=dict(snr_sd=float(snr.std()),fp_abs3=float(np.mean(snr<-3)),fp_abs5=float(np.mean(snr<-5)),fp_any3=float(np.mean(np.abs(snr)>3)),
                                 p_observed=float(np.mean(snr<=o)),depth_sd=float(d.std()))
    # C. false positives on real data at frequencies where no line is expected
    for tag,cube in (('ph3 cube, regions',[('ph3',r) for r in regs]),('ph3 cube, 16 patches',[('ph3',p) for p in patches]),('hdo cube, regions+patches',[('hdo',r) for r in regs+patches])):
        sn=[]
        for c,r in cube:
            vv=z[c+'_v']; s=z[f'{c}|{r}']
            for v0 in np.arange(-24,24.01,1.0):
                if abs(v0)<2*w+4: continue          # keep the window clear of the real line position
                b,i_,f_,P_=operators(vv,v0,order,w); sn.append(recover(s[None],b,i_,f_,P_)[1][0])
        sn=np.array(sn); row['offset_nulls'][tag]=dict(n=int(sn.size),snr_sd=float(sn.std()),fp_abs3=float(np.mean(sn<-3)),fp_any3=float(np.mean(np.abs(sn)>3)),fp_any5=float(np.mean(np.abs(sn)>5)))
    # D. injection and recovery (whole-disc surrogates, line injected at v=0)
    S0=surrogates(z['ph3|whole disc'],v,NS)
    for fw in FWHM:
        g=gauss(v,0,fw,1.0); true_in=-g[band][inn].mean()      # true mean depth in window per unit peak depth
        for dp in DEPTH:
            d,snr=recover(S0+dp*g,band,inn,fit,P)
            row['injection'][f'{fw}|{dp}']=dict(recovered_frac=float(np.median(-d)/(dp*true_in)),frac_16=float(np.percentile(-d,16)/(dp*true_in)),frac_84=float(np.percentile(-d,84)/(dp*true_in)),
                                               det3=float(np.mean(snr<-3)),det5=float(np.mean(snr<-5)))
    out['rows'].append(row)
    o=row['observed']['whole disc']; s_=row['surrogate']['whole disc']; n1=row['offset_nulls']['ph3 cube, 16 patches']; n2=row['offset_nulls']['hdo cube, regions+patches']
    i5=row['injection']['5.0|0.0001']; i10=row['injection']['10.0|0.0001']; i2=row['injection']['2.0|0.0001']
    print(f"order {order:2d} w {w:3.1f} | obs depth {o['depth']*1e5:6.2f}e-5 SNR {o['snr']:6.1f} p={s_['p_observed']:.3f} | surr FP(<-3) {s_['fp_abs3']:.3f} |SNR|>3 {s_['fp_any3']:.3f} sd {s_['snr_sd']:.1f} | offs |SNR|>3: patches {n1['fp_any3']:.2f} (n={n1['n']}) hdo {n2['fp_any3']:.2f} | rec frac fwhm2/5/10: {i2['recovered_frac']:.2f} {i5['recovered_frac']:.2f} {i10['recovered_frac']:.2f} det3@1e-4,5kms {i5['det3']:.2f}")
json.dump(out,open(sys.argv[2],'w'),indent=1)
