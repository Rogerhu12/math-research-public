"""Construct approximate samples of the space-waist family on the actual B data."""
import hashlib
import json
import math
import sys
import zipfile
from pathlib import Path

import numpy as np
from flint import arb
from numba import njit
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import root
from scipy.spatial.transform import Rotation


def load_waist(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=='a10d651235b80ecf0b884666adfc406e445bdff9bc4e2a45258519829f0b8c40'
    with zipfile.ZipFile(path) as archive:
        rows=json.loads(archive.read('waist-jets-B.json'))
    a=np.array([[[float(arb(z)) for z in q] for q in r] for r in rows])
    q=np.linspace(0,np.pi/2,8193)
    m=np.arange(a.shape[1]);C=np.cos(q[:,None]*m);S=np.sin(q[:,None]*m)
    xq=-S@(m*a[0,:,0]); yq=C@(m*a[0,:,1])
    xqq=-C@(m*m*a[0,:,0]); yqq=-S@(m*m*a[0,:,1])
    xrr=C@a[2,:,0]; yrr=S@a[2,:,1]; zr=C@a[1,:,2]
    speed=np.hypot(xq,yq)
    arclength=cumulative_trapezoid(speed,q,initial=0)
    kappa=(xq*yqq-yq*xqq)/speed**3
    K=kappa*(xq*yrr-yq*xrr)/(speed*zr*zr)
    return arclength[-1],CubicSpline(arclength,kappa),CubicSpline(arclength,K)


def smooth(u):
    u=np.clip(u,0.,1.)
    return u**3*(10+u*(-15+6*u))


@njit
def integrate(kappa,torsion,step):
    # Quaternion order (w,x,y,z). Initial columns are e_y,-e_x,e_z.
    w=2**-.5;x=y=0.;z=2**-.5
    X=Y=Z=0.
    for k,tau in zip(kappa,torsion):
        norm=math.hypot(k,tau)
        th=step*norm/4
        # Two half-rotations. The middle tangent is used for the displacement.
        h=math.cos(th);ux=math.sin(th)*tau/norm;uz=math.sin(th)*k/norm
        for i in range(2):
            w,x,y,z=(w*h-x*ux-z*uz, w*ux+x*h+y*uz, y*h+z*ux-x*uz, w*uz+z*h-y*ux)
            if i==0:
                X+=step*(1-2*(y*y+z*z))
                Y+=step*2*(x*y+z*w)
                Z+=step*2*(x*z-y*w)
    return np.array([X,Y,Z]),np.array([x,y,z,w])


def make(t,periods,N,ell,old,gauss):
    s=(np.arange(N)+.5)*ell/N
    step=ell/N
    k_low=.001;k_high=1/.35;h=.0001
    center=(k_high*ell-math.pi/2)/(k_high-k_low)
    final=k_low+(k_high-k_low)*smooth((s-center+h)/(2*h))
    base=(1-t)*old(s)+t*final
    K=gauss(s);chi=smooth((.49-base)/.09)
    wave=np.tanh(periods*np.sin(2*np.pi*periods*s/ell))
    bend=base+.4*chi*chi*(1-wave*wave)
    twist=np.sqrt(-K)*chi*wave
    def bump(center):
        v=(s-center)/.025
        a=np.maximum(0.,1-v*v)**4
        return a/(step*np.sum(a))
    p,q,r=(bump(ell-u) for u in (.36,.27,.12))
    target=Rotation.from_rotvec([0,0,np.pi])
    def calc(u):
        return integrate(bend+u[0]*p,twist+u[1]*q+u[2]*r,step)
    def resid(u):
        _,Q=calc(u)
        return (target.inv()*Rotation.from_quat(Q)).as_rotvec()
    sol=root(resid,np.zeros(3),tol=1e-10)
    assert np.linalg.norm(resid(sol.x))<1e-8
    P,_=calc(sol.x)
    k=bend+sol.x[0]*p; zz=twist+sol.x[1]*q+sol.x[2]*r; h2=(K+zz**2)/k
    sr=(np.abs(k+h2)+np.hypot(k-h2,2*zz))/2
    return dict(time=t,N=periods,steps=N,axis_x=-P[0],axis_y=P[1],height_difference=P[2],
                rotation_controls=sol.x.tolist(),frame_error=float(np.linalg.norm(resid(sol.x))),
                max_abs_rate=float(np.max(sr)),max_torsion=float(np.max(abs(zz))))


if __name__=='__main__':
    ell,k0,K=load_waist(sys.argv[1])
    rows=[]
    for n in (24,64):
        for t in (0.,.25,.50,.75,1.):
            row=make(t,n,128*n*n,ell,k0,K)
            rows.append(row)
            print('SPACE_WAIST',json.dumps(row),flush=True)
    Path('space-waist-samples.json').write_text(json.dumps(rows,indent=2))
