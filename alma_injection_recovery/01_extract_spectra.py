"""Extract line-to-continuum spectra from the ALMA QA3 product cubes of project 2018.A.00023.S.
Usage: python3 -I 01_extract_spectra.py <dir with the three product FITS files> spectra.npz"""
import sys, glob, numpy as np
from astropy.io import fits
D=sys.argv[1]; C=299792.458
cont=np.squeeze(fits.getdata(glob.glob(D+'/*cont.I.manual.pbcor.fits')[0]))
ny,nx=cont.shape; pk=np.nanmax(cont)
disc=np.nan_to_num(cont)>0.3*pk
yy,xx=np.indices(cont.shape); y0=(yy*disc).sum()/disc.sum(); x0=(xx*disc).sum()/disc.sum()
R=np.sqrt(disc.sum()/np.pi); pix=abs(fits.getheader(glob.glob(D+'/*cont*')[0])['CDELT2'])*3600
print(f'continuum peak {pk:.2f} Jy/beam, disc centre ({x0:.1f},{y0:.1f}) px, radius {R:.1f} px = {R*pix:.2f} arcsec')
dy=(yy-y0)/R; dx=(xx-x0)/R
regions={'whole disc':disc,
 'equatorial (|y|<0.26R)':disc&(abs(dy)<0.26),
 'mid (0.26R<|y|<0.87R)':disc&(abs(dy)>=0.26)&(abs(dy)<0.87),
 'polar (|y|>0.87R)':disc&(abs(dy)>=0.87)}
# 16 patches (4x4 grid over the disc) as quasi-independent spatial samples
patches={}
for i in range(4):
    for j in range(4):
        m=disc&(dx>=-1+0.5*i)&(dx<-0.5+0.5*i)&(dy>=-1+0.5*j)&(dy<-0.5+0.5*j)
        if m.sum()>150: patches[f'patch {i}{j}']=m
out={}
for tag,pat,rest in (('ph3','*spw25_45_65.cube*',266.9445e9),('hdo','*spw27_47_67.cube*',266.16107e9)):
    f=glob.glob(D+'/'+pat)[0]; h=fits.getheader(f); cube=np.squeeze(fits.getdata(f))
    nu=h['CRVAL3']+(np.arange(cube.shape[0])+1-h['CRPIX3'])*h['CDELT3']; v=C*(rest-nu)/rest
    o=np.argsort(v); out[tag+'_v']=v[o]
    for grp in (regions,patches):
        for k,m in grp.items():
            s=np.nanmean(cube[:,m],axis=1)/np.nanmean(cont[m])
            out[f'{tag}|{k}']=s[o]
    s=out[f'{tag}|whole disc']
    print(tag,'v range',v.min().round(1),v.max().round(1),'whole-disc l:c  min/max',s.min(),s.max(),'rms',s.std())
out['region_names']=np.array(list(regions)); out['patch_names']=np.array(list(patches))
print('regions px:',{k:int(m.sum()) for k,m in regions.items()},'n patches',len(patches))
np.savez(sys.argv[2],**out)
