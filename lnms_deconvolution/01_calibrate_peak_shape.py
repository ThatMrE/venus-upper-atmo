import sys, pandas as pd, numpy as np
from scipy.optimize import least_squares
df=pd.read_csv(sys.argv[1])
def cols(names): return df[names].to_numpy(float)
def fit(names, m0, extra=None):
    x=np.array([float(n) for n in names]); Y=cols(names); out=[]
    for y in Y:
        if np.any(np.isnan(y)): out.append((np.nan,)*4); continue
        s=np.sqrt(y+1+(0.04*y)**2)
        def r(p):
            A,eps,R=p; fw=m0/R; c=m0*(1+eps)
            return (A*np.exp(-4*np.log(2)*((x-c)/fw)**2)-y)/s
        best=None
        for R0 in (300,500,800):
          for e0 in (-3e-4,0,3e-4):
            o=least_squares(r,[y.max(),e0,R0],bounds=([0,-2e-3,100],[np.inf,2e-3,3000]))
            if best is None or o.cost<best.cost: best=o
        out.append((*best.x, 2*best.cost))
    return np.array(out)
c15=fit(['15.013','15.018','15.023','15.028','15.033'],15.02348)
c136=fit(['135.742','135.824','135.907','135.990','136.073'],135.90722)
c40=fit(['39.950','39.958','39.965','39.972','40.029'],39.96238)
pd.set_option('display.width',250); pd.set_option('display.max_rows',100)
o=pd.DataFrame({'alt':df.alt,'eV':df.eV,'eps15_ppm':c15[:,1]*1e6,'R15':c15[:,2],'chi15':c15[:,3],'eps40_ppm':c40[:,1]*1e6,'R40':c40[:,2],'chi40':c40[:,3],'eps136_ppm':c136[:,1]*1e6,'R136':c136[:,2],'chi136':c136[:,3]})
print(o.iloc[5:].round(1).to_string())
g=o.iloc[5:].dropna()
print(g[['eps15_ppm','eps40_ppm','eps136_ppm','R15','R40','R136']].describe().round(1))
print(g[['eps15_ppm','eps40_ppm','eps136_ppm']].corr().round(2))
o.to_csv(sys.argv[2],index=False)
