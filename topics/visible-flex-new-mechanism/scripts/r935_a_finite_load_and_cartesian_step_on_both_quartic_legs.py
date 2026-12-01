"""One genuine dilation of the whole spatial load curve and the Cartesian corrections of both labeled legs."""
import numpy as np
from scipy.linalg import solve
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical


def dilate(poly,u):
    return [q*u**j for j,q in enumerate(poly)]


def rates(poly,t):
    return sum(j*t**j*q for j,q in enumerate(poly) if j)


def system(ch,p,ts,cfg,ix):
    C,B,R=ch;end=value(p,1.);ax,dD,r,JR=anchor(C,B,R,end,cfg,True)
    ep=rates(p,1.);nd=1+2*len(ix);H=np.zeros((nd,nd));rhs=np.zeros(nd)
    if len(r):
        J=np.column_stack((JR@ep,JR[:,ix],np.zeros((len(r),len(ix)))))
        H+=J.T@J;rhs-=J.T@r
    dD0=dD@ep;tau=.1*ax['D']
    for t in ts:
        q=value(p,t);v=rates(p,t);w=t**3
        for K in (C,B):
            _,r,J,dt=physical(K,q,tau,cfg,True)
            A=np.column_stack((J@v+.1*dt*dD0,w*J[:,ix]+.1*dt[:,None]*dD[None,ix],w*(1-t)*J[:,ix]))
            H+=A.T@A;rhs-=A.T@r
    return H,rhs


def increment(systems,dim,ix,cfg):
    H=sum(s[0] for s in systems);rhs=sum(s[1] for s in systems)
    sc=np.maximum(np.sqrt(np.maximum(0.,np.diag(H))),.06)
    M=H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(sc))
    q=solve(M,rhs/sc,assume_a='pos')/sc
    q*=min(1.,cfg['load_trust']/max(abs(q[0]),1.e-14),cfg['trust']/max(np.max(abs(q[1:])),1.e-14))
    steps=np.zeros((2,dim));steps[:,ix]=q[1:].reshape(2,-1)
    return q[0],steps
