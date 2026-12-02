"""Analytic equatorial support curve and its physical coefficient differential at fixed material angle."""
import numpy as np
from numpy.polynomial import polynomial as P
from tensor_interval_center import H


def center(k,c,warp,theta,dc=None):
    # theta is the fixed raw chart angle; u is the true arclength material parameter on the equator.
    u=theta-warp*np.sin(2*theta)/2;du=1-warp*np.cos(2*theta);ddu=2*warp*np.sin(2*theta)
    phi=u.copy();w=(1-k*k)*c
    for _ in range(20):
        phase=np.outer(phi,k);rho=1+np.cos(phase)@w;phi-=(phi+np.sin(phase)@(w/k)-u)/rho
    C=np.cos(np.outer(phi,k));S=np.sin(np.outer(phi,k));rho=1+C@w
    assert rho.min()>0 and np.max(abs(phi+S@(w/k)-u))<2e-14
    er=np.stack([np.cos(phi),np.sin(phi),np.zeros_like(phi)],-1);et=np.stack([-np.sin(phi),np.cos(phi),np.zeros_like(phi)],-1)
    def times(v,a):return v*a[:,None]
    if dc is None:
        x=times(er,1+C@c)+times(et,-S@(k*c));xu=et;xuu=times(er,-1/rho)
    else:
        dw=(1-k*k)*dc;dph=-(S@(dw/k))/rho;drho=C@dw-(S@(k*w))*dph
        x=times(er,C@dc)+times(et,-S@(k*dc)+rho*dph);xu=times(er,-dph);xuu=times(et,-dph/rho)+times(er,drho/rho**2)
    return [x,times(xu,du),times(xuu,du**2)+times(xu,ddu)]


def lift(s,width,raw,angular,modes,coefficients,warp,theta,dc=None):
    # raw[(i,j)] has axes angle,radial,Cartesian. The left knot must be the physical equator.
    assert s[0]==0 and width>0
    original={key:value[:,0].copy() for key,value in raw.items()}
    targets=center(modes,coefficients,warp,theta,dc)
    inside=s<=width;t=s[inside]/width
    for (i,j),v in raw.items():
        for b in range(3):
            tgt=np.zeros_like(targets[0]);old=original[b,j] if (b,j) in original else angular(b,j)
            if b==0:tgt=targets[j]
            if b==1 and j==0 and dc is None:tgt[:,2]=1.
            weight=width**(b-i)*P.polyval(t,P.polyder(H[b],i));v[:,inside]+=(tgt-old)[:,None,:]*weight[None,:,None]
