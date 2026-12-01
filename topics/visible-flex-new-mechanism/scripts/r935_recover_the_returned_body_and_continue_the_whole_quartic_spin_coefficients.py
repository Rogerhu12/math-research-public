"""Fit transfer seeds and continue every first-load and higher radial spin coefficient."""
import numpy as np
from scipy.linalg import solve
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe,anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value


def choose_step(A,b,ridge,trust):
    sc=np.maximum(np.sqrt(np.maximum(0.,np.diag(A))),.015)
    q=solve(A/sc[:,None]/sc[None,:]+ridge**2*np.eye(len(b)),b/sc,assume_a='pos')/sc
    return q*min(1.,trust/max(1.e-15,float(np.max(abs(q)))))


def fit(C,mid,load,target,cfg):
    q=mid.copy();q[0]+=load;r0=C.source_fit(q,target);err=r0;steps=[]
    for _ in range(cfg['transfer_iterations']):
        r,J=C.source_fit(q,target,True)
        dq=choose_step(J.T@J,-J.T@r,cfg['transfer_ridge'],cfg['transfer_trust'])
        for a in (1.,.5,.2,.065):
            tst=q+a*dq;v=C.source_fit(tst,target)
            if v<err-1e-12:q,err=tst,v;steps.append([a,v]);break
        else:break
    return q,dict(initial_fit_error=r0,final_fit_error=err,steps=steps)


def transfer(C,mid,raw,p,cfg):
    targets=[.10,.52,1.]
    q=[];records=[]
    for t in targets:
        o=value(p,t);v,r=fit(C,mid,o[0],raw.six(o),cfg)
        q.append(v-mid);records.append(r)
    # Compare a first-kernel seed with a fitted first-load seed on the true measured path.
    e0=np.zeros_like(mid);e0[0]=p[1][0];T=np.array(targets)
    M=np.column_stack((T,T*T,T*T*T))
    full=np.linalg.solve(M,np.array(q))
    S=np.column_stack((T[-2:]**2,T[-2:]**3))
    rest=np.linalg.solve(S,np.array(q[-2:])-T[-2:,None]*e0)
    return [[mid.copy(),*full],[mid.copy(),e0,*rest]],records


def reduced_system(ch,poly,ts,cfg,ix):
    C,B,R=ch;d=len(ix);A=np.zeros((3*d,3*d));b=np.zeros(3*d)
    C.linear=True;B.linear=True
    def add(r,J):
        nonlocal A,b
        A+=J.T@J;b-=J.T@r
    try:
        end=value(poly,1.);info,dD,r,J=anchor(C,B,R,end,cfg,True);dD=C.compress(dD)[ix]
        if len(r):
            J=C.compress(J)[:,ix];add(r,np.tile(J,(1,3)))
        for t in ts:
            q=value(poly,t)
            for side in (C,B):
                _,r,J,dt=physical(side,q,.1*info['D'],cfg,True)
                J=side.compress(J)[:,ix]
                # All three free time coefficients also move the first endpoint at t=1.
                JT=np.column_stack([t**(k+1)*J+.1*dt[:,None]*dD for k in range(3)])
                add(r,JT)
        return A,b
    finally:C.linear=False;B.linear=False


def observed(ch,poly,ts,cfg):
    return observe(ch,poly,ts,cfg)


def polar_target(C,mid):
    y=C.six(mid)
    g=y[:,1:3]@y[:,1:3].swapaxes(1,2)
    C.L=np.linalg.inv(np.linalg.cholesky(g))
    return g
