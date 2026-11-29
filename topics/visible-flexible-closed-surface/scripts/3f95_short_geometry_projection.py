#!/usr/bin/env python3
"""Sampled hard geometry inequalities for a banded bridge Gauss--Newton step."""
import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded


KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
LIMITS=dict(norm=1.873,mixed=3.754,support=.14,curvature=8.78,area=.14)


def product(a,b):
    return np.einsum('...j,...j->...',a,b)


def times(s,v):
    return s[...,None]*v


def unit(p):
    return p/np.maximum(np.linalg.norm(p,axis=-1),1e-300)[...,None]


def axial(p):
    z=p[...,2]
    t=np.maximum(np.abs(z)-.78,0.)
    q=np.minimum(t,.02)
    W=p.copy()
    W[...,2]=np.sign(z)*(q*q/.04+np.maximum(t-.02,0.))
    return W,q/.02


def geometry_rows(xyz,dirs,limits):
    """Each signed value is constrained above. Return its jet covectors."""
    P,V,U,A,B,D,n,area=xyz
    R=np.linalg.norm(P,axis=-1)
    yield 'norm',R,limits['norm'],{0:unit(P)}
    rho=np.linalg.norm(P[...,:2],axis=-1)
    M=np.hypot(2.194+rho,.233+abs(P[...,2]))
    dM=np.empty_like(P)
    dM[...,:2]=times((2.194+rho)/M,unit(P[...,:2]))
    dM[...,2]=(.233+abs(P[...,2]))/M*np.sign(P[...,2])
    yield 'mixed',M,limits['mixed'],{0:dM}
    W,az=axial(P)
    # Outward is -n; the upper inequality below uses minus that support.
    proj=product(W,n)
    Q=(W-times(proj,n))/area[...,None]
    dw=n.copy()
    dw[...,2]*=az
    yield 'negative_support',proj,-limits['support'],{0:dw,1:np.cross(U,Q),2:np.cross(Q,V)}
    yield 'negative_area',-area,-limits['area'],{1:-np.cross(U,n),2:-np.cross(n,V)}
    for j,(y,z,speed,acc,speed2,k) in enumerate(dirs):
        if np.any(speed2<=0):
            raise ValueError('Degenerate principal direction')
        Q=(acc-times(product(n,acc),n))/area[...,None]
        # At a simple eigenvalue the directional Rayleigh quotient is stationary.
        # At a repeated one the two chosen directions are first-order cuts.
        factor=np.sign(k)/speed2
        jk={1:times(factor,np.cross(U,Q)-times(2*k*y,speed)),
            2:times(factor,np.cross(Q,V)-times(2*k*z,speed)),
            3:times(factor*y*y,n),4:times(factor*2*y*z,n),5:times(factor*z*z,n)}
        yield 'abs_k'+str(j),abs(k),limits['curvature'],jk


def prepare(band,models,x,limits=None):
    limits=dict(LIMITS if limits is None else limits)
    prepared=[]
    for model in models:
        xyz,_,_,_,dirs=band.arrays(model,x,np.ones((model.shape[0],2)))
        if not np.all(np.isfinite(xyz[-1])) or np.min(xyz[-1])<=0:
            raise ValueError('A sampled bridge chart is singular')
        fields=list(geometry_rows(xyz,dirs,limits))
        if any(not np.isfinite(value).all() or any(not np.isfinite(v).all() for v in cov.values())
               for _,value,_,cov in fields):
            raise ValueError('Nonfinite geometric value or derivative')
        prepared.append((model,fields))
    if not prepared:
        raise ValueError('At least one sampled chart is required')
    return prepared


def direction_jets(model,dx):
    jets=[]
    for key in KEYS:
        R,Q=model.factors[key]
        z=R@dx.reshape(R.shape[1],Q.shape[2])
        jets.append(np.einsum('tk,uck->tuc',z,Q,optimize=True))
    return jets


def sites(v,top):
    """Keep the actual worst value and spread additional cuts over grid cells."""
    out=[]
    for flat in np.argsort(v,axis=None,kind='stable')[::-1]:
        i,j=map(int,np.unravel_index(flat,v.shape))
        if all(abs(i-a)>1 or abs(j-b)>1 for a,b in out):
            out.append((i,j))
            if len(out)>=top:
                break
    return out


def cuts(prepared,dx0,top):
    A=[];b=[];keys=[];seen=set()
    if top<1:
        raise ValueError('Use at least one current and predicted point per type')
    for grid,(model,fields) in enumerate(prepared):
        jets=direction_jets(model,dx0)
        nr,ch=model.factors[0,0][0].shape[1],model.factors[0,0][1].shape[2]
        for name,val,limit,cov in fields:
            dv=sum(product(der,jets[k]) for k,der in cov.items())
            for i,j in sites(val,top)+sites(val+dv,top):
                token=(name,float(model.t[i]),float(model.u[j]))
                if token in seen:
                    continue
                seen.add(token)
                row=np.zeros((nr,ch))
                for k,der in cov.items():
                    radial,angular=model.factors[KEYS[k]]
                    row+=radial[i,:,None]*(der[i,j]@angular[j])[None,:]
                A.append(row.ravel())
                b.append(limit-val[i,j])
                keys.append((grid,*token))
    return np.asarray(A),np.asarray(b),keys


def dual_coordinate(C,rhs,tol,max_sweeps):
    dual=np.zeros(len(rhs))
    slack=rhs.copy()
    if np.max(slack,initial=0.)<=tol:
        return dual,0,0.
    diag=C.diagonal()
    for sweep in range(1,max_sweeps+1):
        for j in range(len(dual)):
            nxt=max(0.,dual[j]+slack[j]/diag[j])
            dv=nxt-dual[j]
            if dv:
                dual[j]=nxt
                slack-=C[:,j]*dv
        # An exact solve on the present dual support speeds nearly parallel cuts.
        if sweep in (8,32,128,512):
            active=np.flatnonzero(dual>tol)
            if len(active):
                ca=C[np.ix_(active,active)]
                z=np.linalg.lstsq(ca,rhs[active],rcond=2e-13)[0]
                trial=np.zeros_like(dual)
                trial[active]=np.maximum(z,0.)
                old=.5*dual@(C@dual)-rhs@dual
                new=.5*trial@(C@trial)-rhs@trial
                if new<=old:
                    dual=trial
                    slack=rhs-C@dual
        if sweep%16==0:
            slack=rhs-C@dual
        kkt=float(np.max(np.abs(np.maximum(0,dual+slack/diag)-dual),initial=0.))
        if kkt<=tol:
            return dual,sweep,kkt
    return dual,max_sweeps,kkt


def linear_projection(chol,sc,grad,A,b,y0=None,tol=2e-9,max_sweeps=1200):
    """Project with dx=sc*y, using the supplied Cholesky of the damped scaled H."""
    solve=lambda r:cho_solve_banded((chol,True),r,check_finite=False)
    if y0 is None:
        y0=solve(-sc*grad)
    As=A*sc[None,:]
    rhs=As@y0-b
    movable=np.any(As!=0,axis=1)
    if np.any((~movable)&(rhs>tol)):
        raise ValueError('A fixed end jet already violates a sampled geometry limit')
    if not np.any(movable) or np.max(rhs,initial=0.)<=0:
        return sc*y0,dict(optimized=True,sweeps=0,linear_max_violation=float(np.max(rhs,initial=0.)),
                          dual_kkt=0.,active_dual=0)
    As0=As[movable]
    Z=solve(As0.T)
    gram=As0@Z
    gram=(gram+gram.T)*.5
    if not np.all(np.isfinite(gram)) or np.any(gram.diagonal()<=0):
        raise ArithmeticError('A nonzero constraint has nonpositive dual diagonal')
    norm=np.sqrt(gram.diagonal())
    C=gram/norm[:,None]/norm[None,:]
    scaled_rhs=rhs[movable]/norm
    lam,sweeps,kkt=dual_coordinate(C,scaled_rhs,tol,max_sweeps)
    true_lam=lam/norm
    y=y0-Z@true_lam
    dx=sc*y
    violation=float(np.max(A@dx-b,initial=0.))
    return dx,dict(optimized=bool(kkt<=tol and violation<=2e-7),sweeps=sweeps,
                   linear_max_violation=violation,dual_kkt=kkt,
                   active_dual=int(np.count_nonzero(lam>tol)))


def project(H,sc,grad,prepared,top=3,tol=2e-9,max_sweeps=1200):
    """H is the already diagonally scaled, damped lower band as used by solveh_banded."""
    chol=cholesky_banded(H,lower=True,check_finite=False)
    y0=cho_solve_banded((chol,True),-sc*grad,check_finite=False)
    A,b,keys=cuts(prepared,sc*y0,top)
    dx,report=linear_projection(chol,sc,grad,A,b,y0,tol,max_sweeps)
    report.update(cuts=len(keys),starting_max_violation=float(np.max(-b,initial=0.)),
                  unprojected_max_violation=float(np.max(A@(sc*y0)-b,initial=0.)))
    return dx,report


def maxima(prepared):
    return {name:max(float(np.max(table[k][1])) for _,table in prepared)
            for k,(name,_,_,_) in enumerate(prepared[0][1])}


def sample_feasible(observation,limits=None):
    """Run on each nonlinear trial observer. A QP alone checks only its tangent model."""
    L=LIMITS if limits is None else limits
    return bool(observation['norm']<=L['norm'] and observation['mixed']<=L['mixed']
                and observation['support']>=L['support'] and observation['k']<=L['curvature']
                and observation['area']>=L['area'])


def self_test():
    import importlib.util
    from pathlib import Path
    mod=Path(__file__).with_name("3f95_short_banded_bridge.py")
    spec=importlib.util.spec_from_file_location("frozen_bridge_fixture",mod)
    band=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(band)

    class Point:
        shape=(1,1)
        def __init__(self,s):
            self.s=s
        def jets(self,x,keys):
            return [self.s[KEYS.index(k)].reshape(1,3) for k in keys]

    def evaluate(s):
        xyz,_,_,_,dirs=band.arrays(Point(s),None,np.ones((1,2)))
        return list(geometry_rows(xyz,dirs,LIMITS))

    generator=np.random.default_rng(349350)
    errors=np.zeros(6)
    for height in (.59,.789,1.42,-.787,-1.51):
        data=np.array([[.74,.37,height],[.62,-.74,.5],[.21,.81,-.32],
                       [.49,-.13,.62],[-.26,.64,.38],[.52,.21,-.48]])
        rows=evaluate(data)
        for _ in range(10):
            direction=generator.normal(size=data.shape)
            def values(h):
                return np.array([v.item() for _,v,_,_ in evaluate(data+h*direction)])
            h=2e-5
            fd=(4*(values(h/2)-values(-h/2))/h-(values(h)-values(-h))/(2*h))/3
            exact=np.array([sum(np.dot(v[0,0],direction[k]) for k,v in cov.items())
                            for _,_,_,cov in rows])
            errors=np.maximum(errors,abs(fd-exact))
    H=np.array([[4.,1.,0.],[1.,3.,.5],[0.,.5,2.]])
    A=np.array([[1.,.2,0.],[0.,1.,-.2],[-1.,0.,0.],[0.,0.,1.],[1.,.2,0.]])
    truth=np.array([.2,-.1,.3])
    lm=np.array([.7,.4,0.,0.,0.])
    b=A@truth+np.array([0.,0.,.6,.4,.1])
    gradient=-H@truth-A.T@lm
    # Nonunit sc checks the covariance of the physical right-hand sides.
    sc=np.array([.72,1.49,.87])
    Bs=H*sc[:,None]*sc[None,:]
    compact=np.zeros((2,3))
    compact[0]=np.diag(Bs)
    compact[1,:2]=np.diag(Bs,-1)
    chol=cholesky_banded(compact,lower=True)
    got,report=linear_projection(chol,sc,gradient,A,b,tol=1e-13)
    err=float(np.max(abs(got-truth)))
    stationarity=float(np.max(abs(H@got+gradient+A.T@lm)))
    complementarity=float(np.max(abs(lm*(A@got-b))))
    if not report['optimized'] or err>1e-10 or np.max(errors)>2e-7 or stationarity>1e-10:
        raise ArithmeticError((errors.tolist(),err,stationarity,report))
    return dict(gradient_errors=errors.tolist(),projected_direction_error=err,
                known_primal_dual_stationarity=stationarity,complementarity=complementarity,
                projection=report)


if __name__=='__main__':
    import json
    print(json.dumps(self_test(),allow_nan=False))
