"""Extend the actual R329 threefold port through two smooth positive-slope pulses."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path

for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[var]='1'
import numpy as np
from scipy.integrate import solve_ivp

r0=.675
r1=1.04
parts=np.array([0.,.08,.29,.54,.76,1.])
width=(r1-r0)/2
w0=.000055*1.35**-17
eps=8e-11


def slope(r):
    v=np.clip((r-r0)/width,0,2)
    cell=np.minimum(np.floor(v).astype(int),1)
    u=v-cell
    j=np.clip(np.searchsorted(parts,u,side='right')-1,0,4)
    floor=.000003*12.**cell-w0
    lo=np.where(cell==0,0.,floor)
    hi=.025*2.1**cell
    nxt=.000003*12.**(cell+1)-w0
    vals=[lo,lo,hi,hi,nxt,nxt]
    a=np.choose(j,vals[:-1]);b=np.choose(j,vals[1:])
    t=(u-parts[j])/(parts[j+1]-parts[j])
    d=b-a
    base=w0*(r/r0)**-17
    return base+a+d*t**3*(10-15*t+6*t*t),-17*base/r+d*30*t**2*(1-t)**2/(width*(parts[j+1]-parts[j]))


def coefficients(r,Y):
    f,s=Y[:2]
    w,wr=slope(r)
    u=s/8
    fp=(9*f+s/w)/r
    fpp=-wr*s/(w*w*r)
    up=-w*fp
    upp=-9*wr*f/r
    gu,gf,eu=32/9,9/2,5/9
    g=gu*u*u+gf*f*f
    gp=2*(gu*u*up+gf*f*fp)
    gpp=2*(gu*(up*up+u*upp)+gf*(fp*fp+f*fpp))
    e=eu*up*up+fp*fp/2
    x=g/r**2;y=gp/(2*r)
    sa=np.sqrt(1-x)
    hp=(1-y)/sa
    ap=(x-2*y+y*y)/((1-x)*(hp+1))
    h=r*sa
    hpp=(-2*ap-ap*ap-gpp/2)/h
    value=w*w-e+(2*y-y*y-x)/(1-x)
    if np.any(value<=0):raise ValueError('The rotational mean loses its real derivative')
    W=np.sqrt(value)
    Wp=(w*wr-eu*up*upp-fp*fpp/2-hp*hpp)/W
    return ((h,hp,hpp),(Y[2],W,Wp),(u,up,upp),(f,fp,fpp)),w,wr


def right_hand(r,Y):
    (h,z,u,f),w,wr=coefficients(r,Y)
    return np.array([f[1],(-72*w*f[0]-8*Y[1])/r,z[1]])


def port_pva(r,Y):
    (h,z,u,f),_,_=coefficients(r,Y)
    jets=np.zeros((3,3,2))
    jets[:,0,0]=h;jets[:,2,0]=z
    jets[:,0,1]=u;jets[:,1,1]=-np.asarray(u)/3;jets[:,2,1]=f
    return jets


def propagate(port,n):
    p=json.loads(port.read_text())
    if p['fundamental']!=3 or p['physicalRadius']!=r0 or p['correctedAxisHeight']!=.85:
        raise ValueError('Require original R329 mouth at .675/.85')
    k=math.sqrt(72);phase=k*math.log(1.35)
    F=.5*eps*1.35**9*math.cos(phase)
    D=eps*1.35**8*(9*math.cos(phase)-k*math.sin(phase))
    Y=np.array([F,w0*(r0*D-9*F),.85])
    left_base=port_pva(r0,Y)
    old=np.array(p['cylindricalRadialPVA'])
    # This left Hermite lift on a length .018 vanishes before the first pulse is
    # complete; the exact incoming tables can replace these rounded values.
    lift=old.copy();lift[:,:,:2]-=left_base
    peak=dict(mode=0.,radial=0.,slope=0.,curvature=0.,fpp=0.,gram=0.,minMeanRatio=2.)
    ids=np.unique(np.r_[r0+width*parts,r0+width*(1+parts),r0+.018])
    for a,b in zip(ids,ids[1:]):
        sol=solve_ivp(right_hand,(a,b),Y,method='DOP853',rtol=3e-13,atol=[1e-23,1e-26,1e-16],dense_output=True)
        if not sol.success:raise RuntimeError(sol.message)
        rs=np.linspace(a,b,n);vv=sol.sol(rs)
        (h,z,u,f),w,wr=coefficients(rs,vv)
        peak['mode']=max(peak['mode'],np.max(abs(f[0])))
        peak['radial']=max(peak['radial'],np.max(abs(f[1])))
        peak['slope']=max(peak['slope'],np.max(w))
        peak['curvature']=max(peak['curvature'],np.max(abs(wr)/(1+w*w)**1.5))
        peak['fpp']=max(peak['fpp'],np.max(abs(f[2])))
        peak['minMeanRatio']=min(peak['minMeanRatio'],np.min((z[1]/w)**2))
        # Full angular Gram of the analytical mean-corrected first mode.
        for chi in np.linspace(0,np.pi/3,65):
            c,s=np.cos(3*chi),np.sin(3*chi)
            v=np.stack((h[1]+u[1]*c,-u[1]*s/3,z[1]+f[1]*c))
            t=np.stack((-8*u[0]*s/3,h[0]+u[0]*c-u[0]*c,-3*f[0]*s))
            e=(v*v).sum(axis=0)/(1+w*w)-1
            g=(t*t).sum(axis=0)/rs**2-1
            cross=(v*t).sum(axis=0)/(rs*np.sqrt(1+w*w))
            peak['gram']=max(peak['gram'],np.max(abs(e+g)/2+np.hypot((e-g)/2,cross)))
        Y=vv[:,-1]
    jets=port_pva(r1,Y);w,wr=slope(r1)
    return dict(schema='R329-D3-two-pulse-physical-extension',fundamental=3,physicalRadius=r1,sourceRadius=r0,
                correctedAxisHeight=float(Y[2]),physicalSlope=float(w),physicalTarget=[float(1+w*w),r1*r1],
                cylindricalRadialPVA=jets.tolist(),leftPrintedLift=lift.tolist(),cutoff=.018,
                sampledBackground=peak,innerMouthSHA=hashlib.sha256(port.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('inner',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--panels',type=int,default=400)
    a=ap.parse_args();d=propagate(a.inner,a.panels)
    a.out.write_text(json.dumps(d,separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in d.items() if k not in ['cylindricalRadialPVA','leftPrintedLift']},indent=2))
