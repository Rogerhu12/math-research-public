"""Real returned meridian and full material parallel coordinates for R842."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

import r760_meridian_moments as meridian
import r811_literal_periodic_displacement as tensor

CENTRE=.685
FOOT=.620
END=.750
PARAM=.003
K=-2*np.pi
DISTS=np.array([.018,.047])
WIDTH=np.array([.009,.012])
KAP=np.pi/(2*.174*.998)


def profile_mesh(original,ref):
    breaks=np.r_[FOOT,END,CENTRE,CENTRE+(DISTS-WIDTH),CENTRE+(DISTS+WIDTH),
                 CENTRE-(DISTS-WIDTH),CENTRE-(DISTS+WIDTH)]
    cuts=np.unique(breaks)
    return tensor.merge_labels(cuts,np.r_[original['ell'][(original['ell']>FOOT)&(original['ell']<END)],
                                    *[np.linspace(a,b,3+2*ref) for a,b in zip(cuts[:-1],cuts[1:])]])


def shapes(v):
    v=np.asarray(v)
    w=(abs(v)[...,None]-DISTS)/WIDTH
    return np.sign(v)[...,None]*np.maximum(0.,1.-w*w)**4


def real_profile(build,e,t,order):
    e=np.asarray(e)
    q,w=leggauss(order)
    def panel(a,b):
        return (a+b)/2+(b-a)*q/2,(b-a)*w/2
    vp=np.concatenate([panel(d-w0,d+w0)[0] for d,w0 in zip(DISTS,WIDTH)])
    wg=np.concatenate([panel(d-w0,d+w0)[1] for d,w0 in zip(DISTS,WIDTH)])
    B=shapes(vp);original=KAP*vp
    def moment(c):
        delta=t*B[:,0]+c*B[:,1]
        return float((-2*np.sin(original+delta/2)*np.sin(delta/2))@wg)
    c=0. if t==0 else brentq(moment,-.62*abs(t),.62*abs(t),xtol=2.e-15)
    slope=float(-(np.sin(original+t*B[:,0]+c*B[:,1])*B[:,1])@wg)
    if not slope<-.30*256*WIDTH[1]/315:raise ArithmeticError('R842 true meridian moment lost transversality.')
    x0,Q0=build.profile.read(build.radius_at(e))[:2]
    th,kap=meridian.original(build,e-meridian.START)
    v=(e[:-1,None]+e[1:,None])/2+np.diff(e)[:,None]*q/2
    theta,_=meridian.original(build,v.ravel()-meridian.START)
    theta=theta.reshape(v.shape)
    fields=shapes(v-CENTRE)
    d=t*fields[...,0]+c*fields[...,1]
    inc=np.stack((-2*np.sin(theta+d/2)*np.sin(d/2),2*np.cos(theta+d/2)*np.sin(d/2)),-1)
    drift=np.r_[np.zeros((1,2)),np.cumsum(np.einsum('eqc,q,e->ec',inc,w,np.diff(e)/2),axis=0)]
    error=drift[-1].copy()
    # Two hard material neighborhoods are exact inputs; preserve the quadrature defect separately.
    drift[(e<=CENTRE-DISTS[1]-WIDTH[1])|(e>=CENTRE+DISTS[1]+WIDTH[1])]=0.
    dn=shapes(e-CENTRE)@np.array([t,c]);new=th+dn
    return dict(e=e,x=x0+drift[:,0],Q=Q0+drift[:,1],x0=x0,Q0=Q0,
                theta=new,theta0=th,kap=kap,a=c,t=t,moment=moment(c),slope=slope,
                raw_end_error=error,order=order)


def ring_geometry(ring,s):
    p=ring.length;s=np.asarray(s)
    z=s/p;_,kind,_=ring.label(z)
    Y,T,N,k,ks=ring.jets(z)
    angle=np.arctan2(T[...,1],T[...,0])
    # Lift the actual signed tangent on each of the four registered arcs.
    base=-np.pi*kind/2
    lift=angle+2*np.pi*np.rint((base-angle)/(2*np.pi))+K*np.floor(z)
    return Y,T,N,k,lift


def constants(ring,s,order):
    q,w=leggauss(order);ds=np.diff(s)
    a=(s[:-1,None]+s[1:,None])/2+ds[:,None]*q/2
    lift=ring_geometry(ring,a.ravel())[-1].reshape(a.shape)
    C=K*ring.length/2-np.sum((lift@w)*ds/2)
    return dict(C=C,minimum_step=float(ds.min()),order=order)


def material_inverse(ring,Q,goal):
    p=ring.length;D=p+K*Q
    cycle=np.floor(goal);target=(goal-cycle)*D
    lo=np.zeros_like(goal);hi=np.full_like(goal,p)
    v=target*p/D
    for _ in range(52):
        Y,T,N,k,A=ring_geometry(ring,v)
        f=v+Q*A-target;h=1+Q*k
        if np.min(h)<=0.:raise ArithmeticError('Nonpositive native parallel ring speed.')
        if np.max(abs(f),initial=0.)<3.e-13:break
        lo=np.where(f<0,v,lo);hi=np.where(f>0,v,hi)
        proposal=v-f/h
        frozen=abs(f)<2.e-14
        v=np.where(frozen,v,np.where((proposal>lo)&(proposal<hi),proposal,(lo+hi)/2))
    Y,T,N,k,A=ring_geometry(ring,v)
    err=float(np.max(abs(v+Q*A-target),initial=0.))
    if err>2.e-11:raise ArithmeticError('Complete physical angle inverse did not close.')
    return v+cycle*p,Y,T,N,A+cycle*K,err
