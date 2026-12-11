"""A finite spherical map with arbitrary real coefficients and an explicit global inverse bound."""
import numpy as np
from scipy.linalg import expm

import r940_build_a_positive_det_one_spin_two_reference_on_the_centered_physical_spherical_movie as spin


def skew(v):
    x,y,z=v
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])


AXES=np.array([[1.,0.,0.],[0.,1.,0.],[1.,1.,0.],[1.,0.,1.],[0.,1.,1.]])
AXES/=np.linalg.norm(AXES,axis=1)[:,None]
GENERATORS=[skew(a) for a in AXES]


def projective(y,J,M):
    g=y@M.T
    # Bilinear lengths extend analytically from real parameters for differentiation.
    r=np.sqrt(np.sum(g*g,axis=1))
    z=g/r[:,None];K=M@J
    return z,(K-z[:,:,None]*np.einsum('ni,nij->nj',z,K)[:,None,:])/r[:,None,None]


def boost(y,J,b):
    a=b/(1+np.sqrt(1+b@b));aa=a@a;ay=y@a;den=1+aa+2*ay
    z=((1-aa)*y+2*(1+ay[:,None])*a)/den[:,None]
    return z,((1-aa)*J+2*(a-z)[:,:,None]*np.einsum('i,nij->nj',a,J)[:,None,:])/den[:,None,None]


def twist(y,J,a,A,k):
    theta=k*(y@a)
    R=np.eye(3)+np.sin(theta)[:,None,None]*A+(2*np.sin(theta/2)**2)[:,None,None]*(A@A)
    K=J+k*(y@A.T)[:,:,None]*np.einsum('i,nij->nj',a,J)[:,None,:]
    return np.einsum('nij,nj->ni',R,y),R@K


def jets(y,J,coeff):
    U=np.einsum('i,ijk->jk',coeff[6:11],spin.COEFFICIENTS)
    M=expm(U+skew(coeff[3:6]))
    z,K=projective(y,J,M)
    z,K=boost(z,K,coeff[:3])
    for a,A,k in zip(AXES,GENERATORS,coeff[11:]):
        z,K=twist(z,K,a,A,k)
    return z,K


def flow(y,J,coeff,derivatives=False):
    z,K=jets(y,J,coeff)
    if not derivatives:return z,K
    dz=[];dK=[];h=1e-19
    for j in range(16):
        trial=np.asarray(coeff,dtype=complex).copy()
        trial[j]+=1j*h
        p,D=jets(y,J,trial)
        dz.append(p.imag/h)
        dK.append(D.imag/h)
    return z,K,np.asarray(dz),np.asarray(dK)


def inverse(y,coeff):
    for a,A,k in reversed(list(zip(AXES,GENERATORS,coeff[11:]))):
        v=-k*(y@a)
        y=(y+np.sin(v)[:,None]*(y@A.T)
           +(2*np.sin(v/2)**2)[:,None]*(y@(A@A).T))
    b=-coeff[:3]
    a=b/(1+np.sqrt(1+b@b));aa=a@a;ay=y@a
    y=((1-aa)*y+2*(1+ay[:,None])*a)/(1+aa+2*ay[:,None])
    U=np.einsum('i,ijk->jk',coeff[6:11],spin.COEFFICIENTS)
    y=y@expm(-U-skew(coeff[3:6])).T
    return y/np.linalg.norm(y,axis=1)[:,None]


def bounds(coefficients):
    # All four real interpolation weights have absolute value at most one.
    s,b,k=0.,0.,np.zeros(5)
    for c in coefficients:
        s+=np.linalg.norm(np.einsum('i,ijk->jk',c[6:11],spin.COEFFICIENTS),2)
        b+=np.linalg.norm(c[:3])
        k+=np.abs(c[11:])
    rapid=np.arcsinh(b)
    jac_lower=np.exp(-3*s-2*rapid)
    inverse_lip=np.exp(2*s+rapid+np.sum(np.arcsinh(k/2)))
    return jac_lower,inverse_lip


def check():
    rng=np.random.default_rng(19023)
    q=rng.normal(size=(105,3));q[-2:]=[[0.,0.,1.],[0.,0.,-1.]]
    q/=np.linalg.norm(q,axis=1)[:,None]
    t=rng.normal(size=q.shape);t-=np.sum(q*t,axis=1)[:,None]*q
    t/=np.linalg.norm(t,axis=1)[:,None];J=np.stack((t,np.cross(q,t)),axis=2)
    c=rng.normal(size=16)*.39;dc=rng.normal(size=16);dc/=np.linalg.norm(dc)
    z,K,v,D=flow(q,J,c,True)
    err0=np.max(abs(inverse(z,c)-q))
    h=2e-5
    zp,Kp=jets(q,J,c+h*dc);zm,Km=jets(q,J,c-h*dc)
    err1=np.max(abs((zp-zm)/(2*h)-np.einsum('k,kni->ni',dc,v)))
    err2=np.max(abs((Kp-Km)/(2*h)-np.einsum('k,knij->nij',dc,D)))
    mindet=min(np.einsum('ni,ni->n',z,np.cross(K[:,:,0],K[:,:,1])))
    lower,upper=bounds(c[None])
    assert err0<2e-12 and max(err1,err2)<2e-7 and mindet>=lower
    return err0,err1,err2,mindet,lower,upper
