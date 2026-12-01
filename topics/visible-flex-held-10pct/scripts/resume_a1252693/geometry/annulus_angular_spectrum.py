"""Angular spectra at named radial samples of an accepted field. All computations here use binary64."""
import argparse,json,sys
from pathlib import Path

import numpy as np

from annulus_lobatto import Annulus,Q,R,W,fl,SOURCES,digest,interpolated
from affine_macro_model import BASE,metric_key,specification,install_background


def sample(model,t,y,v,m,angles):
    # Output columns k are physical angular frequencies 2k, not frequency k.
    freq=2*np.arange(1,m+1)
    theta=2*np.pi*np.arange(angles)/angles
    cosine=np.cos(freq[:,None]*theta);sine=np.sin(freq[:,None]*theta)
    r,w,A=model.background(t)
    e=1+w*w;a=w/r
    U=y[:,:m];P=y[:,m+1:];V=v[:,m+1:]
    p=y[:,m,None]+P@cosine
    vp=v[:,m,None]+V@cosine
    c2=-(U*freq**2)@cosine
    ct=-(U*freq)@sine
    mixed=-((P-U)*freq)@sine
    S=1+p+e[:,None]*c2
    n=S*vp+A[:,None]*(2*p+p*p+(1+p)*c2+(w[:,None]*ct)**2)-e[:,None]*mixed**2
    # F is the undivided Darboux residual in covariant Hessian form.
    # E*F/w^2=n, and F/det(g)=a^2*n/E^2.
    raw=n*(a/e)[:,None]**2
    spec=np.fft.rfft(raw,axis=-1)/angles
    modes=np.arange(2,4*m+1,2)
    cos_coeff=2*spec[:,modes].real
    omitted=cos_coeff[:,m:]
    rms=np.sqrt(np.sum(omitted**2,axis=1)/2)
    l1=np.sum(abs(omitted),axis=1)
    low=np.sqrt(spec[:,0].real**2+np.sum(cos_coeff[:,:m]**2,axis=1)/2)
    allrms=np.sqrt(np.mean(raw**2,axis=1))
    parseval=abs(allrms-np.hypot(rms,low))
    k=min(m,8);slice8=slice(m-k,m)
    hessian=(abs(a)[:,None]*(abs(U)*freq**2))[:,slice8]
    angular=(abs(a)[:,None]*abs(P/e[:,None]-U*freq**2))[:,slice8]
    shear=(abs(a/np.sqrt(e))[:,None]*(abs(P-U)*freq))[:,slice8]
    radial=(abs(a/e)[:,None]*abs(V+A[:,None]*P/e[:,None]))[:,slice8]
    return dict(raw=raw,S=S,physical_r=r,theta=theta,root_mean_square_high=rms,
                sum_abs_high=l1,root_mean_square_projected=low,rms_parseval_roundoff=parseval,
                high8_angular_hessian=np.sum(angular,axis=1),high8_mixed_hessian=np.sum(shear,axis=1),
                high8_radial_hessian=np.sum(radial,axis=1),coefficients=cos_coeff,constant=spec[:,0].real,
                high8_angular_by_mode=angular,high8_height_theta_theta_by_mode=hessian)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--fractions',default='0,.25,.5,.75,1')
    ns=p.parse_args();f=np.load(ns.field);s=json.loads(ns.geometry.read_text());m=len(f['Hphysical'])
    good=next(x for x in json.loads((ns.field.parent/'history.json').read_text()) if x.get('accepted') and x['field_sha256']==digest(ns.field))
    assert good['modes']==m and tuple(good['source_sha256'])==SOURCES and ns.angles>8*m
    key=f['geometry'].item();c=None
    if 'macro_affine' in s:
        c=f['coefficients'];cells=s['log_bernstein']
        assert s==specification(cells,c) and key==metric_key(s) and metric_key(cells)==BASE
    else:
        cells=s['geometry'];assert key==metric_key(cells) and tuple(s['source_sha256'])==SOURCES
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(u),list(map(Q,b))) for l,u,b in cells])
    md=Annulus(mesh,f['Hphysical'],np.zeros(m),ns.angles)
    if c is not None:install_background(md,c)
    x=f['x'];y=f['y'].T;v=f['dy'].T
    assert x[0]==0 and x[-1]==mesh[1] and y.shape==v.shape==(len(x),2*m+1)
    records={};best={};h8=np.zeros(min(8,m));fracs=list(map(float,ns.fractions.split(',')))
    assert all(0<=z<=1 for z in fracs)
    for frac in fracs:
        yt,vt=interpolated(y,v,np.diff(x),frac)
        xt=x[:-1]+frac*np.diff(x)
        for left in range(0,len(xt),16):
            sl=slice(left,left+16);d=sample(md,xt[sl],yt[sl],vt[sl],m,ns.angles)
            h8=np.maximum(h8,d['high8_angular_by_mode'].max(axis=0))
            for name in ('raw','S','root_mean_square_high','sum_abs_high','root_mean_square_projected','rms_parseval_roundoff','high8_angular_hessian','high8_mixed_hessian','high8_radial_hessian'):
                data=d[name];metric=-data if name=='S' else abs(data)
                ii=np.unravel_index(np.argmax(metric),metric.shape);score=float(metric[ii]);idx=int(ii[0])
                if name in best and score<=best[name]:continue
                best[name]=score;row=dict(value=float(data[ii]),radial_cell=left+idx,radial_fraction=frac,
                                          x=float(xt[left+idx]),r=float(d['physical_r'][idx]))
                if len(ii)==2:row['angle_radians']=float(d['theta'][ii[1]])
                if name=='raw':
                    row.update(cosine_coefficients_frequency_2_through_4M=d['coefficients'][idx].tolist(),constant=float(d['constant'][idx]))
                records[name]=row
    out=dict(field_sha256=digest(ns.field),geometry_sha256=key,geometry_file_sha256=digest(ns.geometry),modes=m,
             angle_count=ns.angles,radial_fractions=fracs,radial_nodes=len(x),actual_scale=float(f['scale']),
             high8_frequencies=(2*np.arange(max(1,m-7),m+1)).tolist(),high8_angular_per_mode_max=h8.tolist(),extrema=records,
             scope='Sampled radii only. For exact coefficients the unprojected residual above the represented modes has supremum between its L2 RMS and Fourier l1. On each sampled circle N>8M is alias-free for the degree-4M Darboux polynomial. Binary64 coefficient and evaluation errors are not interval-enclosed. The three high-eight envelopes bound the nonconstant contribution to the covariant height Hessian in the g-orthonormal frame, not the complete shape operator.')
    ns.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':main()
