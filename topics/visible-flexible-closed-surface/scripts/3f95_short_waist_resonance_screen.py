"""Screen distinct resonant angular modes with their own actual surface and curvature."""
import importlib.util
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from scipy.spatial import cKDTree


def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


H=module('3f95_short_waist_held_positions')
O=module('3f95_short_waist_single_outer')


def screen(n,aspect=1.25,rx=.75,amplitude=.103,flat=.12,width=.045):
    H.N=n;H.K=n*n-1;H.C=aspect;H.A=rx
    K=n*n-1;rf=1+flat;ri=1.02
    def shoot(b):return H.interval(b,1,rf,width)
    ar=np.linspace(-.93,.15,16);vs=[shoot(b) for b in ar]
    roots=[brentq(shoot,a,b,xtol=3e-14) for a,b,v,w in zip(ar,ar[1:],vs,vs[1:]) if v*w<0]
    if not roots:return []
    b=roots[-1];sol=H.interval(b,1,rf,width,True);pout=rf**4
    f1=H.F(1.,width)[0];beq=-aspect*f1*sol.sol(1.)[1]*pout
    eps=amplitude/abs(n*beq)
    poly=BPoly.from_derivatives([ri,rf],[[0,0,0],[pout*rf/n,n*pout,n*K*.8*pout/rf]])
    nv=151;nu=420;u=2*np.pi*np.arange(nu)/nu
    er=np.stack([np.cos(u),np.sin(u),0*u],axis=1);et=np.stack([-np.sin(u),np.cos(u),0*u],axis=1);ez=np.array([0.,0.,1.])
    cs=np.cos(n*u);sn=np.sin(n*u)
    saved=[];dmax=0.;kmax=0.;emax=0.;k_at=None;lowflat=0.
    for patch in range(3):
        v=np.linspace(0,1,nv)
        if patch==0:
            r,rv,rvv,f,fp,fpp=H.terms(v,b,1,rf,width)
            z=aspect*(f1-f);zv=-aspect*fp;zvv=-aspect*fpp
            p,q=sol.sol(v)*pout
            ff=np.divide(f,fp,out=np.zeros_like(v),where=fp>0)
            af=np.divide(f*fpp,fp**2,out=np.full_like(v,.8),where=fp>0)
            pv=K*(af*rv-ff*rvv)*q/r
            B=-aspect*f*q;Bv=-aspect*fp*p;Bvv=-aspect*(fpp*p+fp*pv)
            C=(r*p+K*rv*ff*q)/n;Cv=n*rv*p;Cvv=n*(rvv*p+rv*pv)
        elif patch==1:
            r=1+flat*v;rv=.0*v+flat;rvv=0*v;z=0*v+f1*aspect;zv=zvv=0*v;B=Bv=Bvv=0*v
            C,Cv,Cvv=[np.where(r>=ri,poly(r,j)*flat**j,0.) for j in range(3)]
        else:
            r,rv,rvv,f,fp,fpp=H.terms(v,.2,-1,1,width)
            z=aspect*(f1-f);zv=-aspect*fp;zvv=-aspect*fpp;B=Bv=Bvv=C=Cv=Cvv=0*v
        def radial(z):return z[:,None]*cs[None,:]
        def tangential(z):return z[:,None]*sn[None,:]
        def xyz(a,b,c):return a[...,None]*er+b[...,None]*et+c[...,None]*ez
        P=xyz(r[:,None]-n*eps*radial(B),eps*tangential(B),z[:,None]+eps*radial(C))
        V=xyz(rv[:,None]-n*eps*radial(Bv),eps*tangential(Bv),zv[:,None]+eps*radial(Cv))
        U=xyz(eps*K*tangential(B),r[:,None],-eps*n*tangential(C))
        A=xyz(rvv[:,None]-n*eps*radial(Bvv),eps*tangential(Bvv),zvv[:,None]+eps*radial(Cvv))
        M=xyz(eps*K*tangential(Bv),rv[:,None],-eps*n*tangential(Cv))
        D=xyz(eps*n*K*radial(B)-r[:,None],eps*K*tangential(B),-eps*n*n*radial(C))
        nrm=np.cross(V,U);nrm/=np.linalg.norm(nrm,axis=2)[...,None]
        dot=lambda a,b:np.sum(a*b,axis=2)
        e=dot(V,V);g=dot(U,U);mix=dot(U,V);det=e*g-mix**2
        h,j,k=[dot(nrm,X) for X in (A,M,D)]
        tr=(g*h-2*mix*j+e*k)/det;dg=(h*k-j*j)/det
        curv=.5*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*dg)))
        peak=float(curv.max())
        if peak>kmax:
            kmax=peak;i,j=np.unravel_index(curv.argmax(),curv.shape);k_at=[patch,float(v[i]),float(u[j])]
        Em=e/e.mean(axis=1)[:,None]-1;Gm=g/g.mean(axis=1)[:,None]-1
        Fm=mix/np.sqrt(e.mean(axis=1)*g.mean(axis=1))[:,None]
        gr=.5*(abs(Em+Gm)+np.hypot(Em-Gm,2*Fm))
        emax=max(emax,float(gr.max()))
        if patch==1:lowflat=float(gr.max())
        saved.extend([P.reshape(-1,3),(P*np.array([1.,1.,-1.])).reshape(-1,3)]);dmax=max(dmax,np.linalg.norm(P,axis=2).max())
    x=np.concatenate(saved);phi=np.pi/n;z=np.array([[np.cos(phi),np.sin(phi),0.],[-np.sin(phi),np.cos(phi),0.],[0.,0.,1.]])
    hval=float(cKDTree(x@z).query([np.array([rf+rx+b+amplitude,0.,0.])])[0][0])
    return dict(mode=n,b=b,aspect=aspect,rx=rx,amp=amplitude,eps=eps,diameter_bound_sample=2*dmax,K=kmax,K_at=k_at,
                curvature_diameter=kmax*2*dmax,held_lower_sample_trial=hval/(2*dmax),Gram=emax,flat_Gram=lowflat)


if __name__=='__main__':
    import json
    for n in (2,3,4,5,6,7):
        print(json.dumps(screen(n)),flush=True)
