"""Nested C2 quintic equatorial knots for the actual thick waist and its literal coefficients."""
import numpy as np
from scipy.interpolate import BSpline

def knots(spans,mult):
    if spans<2 or spans%2 or mult not in (1,3):raise ValueError('even waist spans and an ordinary or C2 equator required')
    return np.sort(np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5),np.full(mult-1,.5)])

def space(A,model,spans,modes,mult):
    s=A.Space(model,spans,modes);s.equator_mult=mult
    if mult==1:return s
    t=knots(spans,mult);s.bs=BSpline(t,np.eye(len(t)-6)[:,3:-3],5);s.nr=s.bs.c.shape[1]
    a=s.bs(.5);s.Q=np.stack([np.outer(a,A.J.fs(np.array([u]),s.ks,0)[0]).ravel() for u in (0.,np.pi/3)])
    s.P0=s.Q.T@np.linalg.inv(s.Q@s.Q.T)
    return s

def load(path,s):
    f=np.load(path);modes=f['ks'];span=int(f['spans']);old_n=len(modes);new_n=len(s.ks)
    if not np.array_equal(f['roots'],s.m.bs) or float(f['eps'])!=s.m.eps:raise ValueError('foreign waist')
    mult=int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1
    old=knots(span,mult);new=s.bs.t
    if span>s.spans or s.spans%span or not np.array_equal(modes,s.ks[:old_n]):raise ValueError('non-nested waist')
    values=f['c'].reshape(len(old)-12,1+2*old_n,3)
    b=BSpline(old,np.pad(values,((3,3),(0,0),(0,0))),5)
    for x,n in zip(*np.unique(new,return_counts=True)):
        needed=n-np.count_nonzero(old==x)
        if needed<0:raise ValueError('cannot remove a physical knot')
        if needed:b=b.insert_knot(x,int(needed))
    if not np.array_equal(b.t,new):raise ValueError('different physical knot sequences')
    z=np.zeros((s.nr,s.nu,3));i=np.r_[0,np.arange(old_n)+1,1+new_n+np.arange(old_n)]
    z[:,i,:]=b.c[3:-3]
    return z.reshape(-1,3)
