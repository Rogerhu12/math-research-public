"""True two-coordinate-material updates on the same thick closed image and frozen g."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve

HERE=Path(__file__).parent
spec=importlib.util.spec_from_file_location('seed',HERE/'3f95_strong_double_enneper_seed.py')
seed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)


def actual(s,v):
    r,z,p,b=seed.coefficients(s,seed.UPPER)
    rr,R,R2=r
    zz,Z,Z2=z
    pp,P,P2=p
    bb,B,B2=b
    c,C=np.cos(3*v),np.cos(6*v)
    h,H=np.sin(3*v),np.sin(6*v)
    e0=R*R+Z*Z+P*P+B*B/2
    g0=rr*rr+25*pp*pp+4.5*bb*bb
    E6=-2*R*P+B*B/2
    E3=2*Z*B
    G6=10*rr*pp-4.5*bb*bb
    F6=5*pp*R+rr*P-1.5*bb*B
    F3=-3*bb*Z
    E=e0+E3*c+E6*C
    F=F3*h+F6*H
    G=g0+G6*C
    es=2*(R*R2+Z*Z2+P*P2)+B*B2+2*(Z2*B+Z*B2)*c+(-2*(R2*P+R*P2)+B*B2)*C
    gs=2*rr*R+50*pp*P+9*bb*B+(10*(R*pp+rr*P)-9*bb*B)*C
    fs=-3*(B*Z+bb*Z2)*h+(6*P*R+5*pp*R2+rr*P2-1.5*(B*B+bb*B2))*H
    eu=-3*E3*h-6*E6*H
    fu=3*F3*c+6*F6*C
    gu=-6*G6*H
    return ((E,F,G),(es,fs,gs),(eu,fu,gu))


def make_basis(s,u,n,m):
    knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    coeff=np.eye(n+5)[:,3:-3]
    sp=BSpline(knots,coeff,5,extrapolate=False)
    x=(s-seed.R)/seed.L
    R=sp(np.clip(x,0,1))
    V=sp(np.clip(x,0,1),nu=1)/seed.L
    def table(angular,du):
        outer=lambda r,g:np.einsum('ti,uj->tuij',r,g).reshape(len(s)*len(u),-1)
        return [outer(R,angular),outer(V,angular),outer(R,du)]
    k=np.arange(m+1)*3
    M=u[:,None]*k
    return table(np.cos(M),-k*np.sin(M)),table(np.sin(M[:,1:]),k[1:]*np.cos(M[:,1:]))


class Grid:
    def __init__(self,nr,nu,n,m,shift=0):
        a=(np.arange(nr)+shift)/(nr-1+2*shift)
        s=seed.R+seed.L*a
        u=(np.arange(nu)+shift)*np.pi/(3*nu)
        self.s,self.u=[q.ravel() for q in np.meshgrid(s,u,indexing='ij')]
        tar=seed.target(self.s)
        self.e,self.g=tar[:,0],tar[:,2]
        self.A,self.B=make_basis(s,u,n,m)
        self.k=self.A[0].shape[1]
        self.dim=self.k+self.B[0].shape[1]

    def coords(self,x):
        f,fs,fu=[q@x[:self.k] for q in self.A]
        h,hs,hu=[q@x[self.k:] for q in self.B]
        return self.s+f,self.u+h,1+fs,hs,fu,1+hu

    def run(self,x,jac=False):
        a,b,i,j,k,l=self.coords(x)
        if min(a)<seed.R-1e-13 or max(a)>seed.R+seed.L+1e-13:
            return None,None
        I,Is,Iu=actual(np.clip(a,seed.R,seed.R+seed.L),b)
        E,F,G=I
        e,g=self.e,self.g
        gg=np.sqrt(e*g)
        def pull(M):
            A,B,C=M
            return (A*i*i+2*B*i*j+C*j*j,A*i*k+B*(i*l+j*k)+C*j*l,A*k*k+2*B*k*l+C*l*l)
        p,f,q=pull(I)
        res=np.array([p/e-1,f/gg,q/g-1])
        if not jac: return res,None
        ae,af,ag=pull(Is)
        be,bf,bg=pull(Iu)
        GsA,GsB=E*i+F*j,F*i+G*j
        GuA,GuB=E*k+F*l,F*k+G*l
        def combine(t,a0,a1,a2):
            return t[0]*a0[:,None]+t[1]*a1[:,None]+t[2]*a2[:,None]
        zero=np.zeros_like(e)
        jac=np.array([np.concatenate([combine(self.A,ae/e,2*GsA/e,zero),combine(self.B,be/e,2*GsB/e,zero)],axis=1),
                      np.concatenate([combine(self.A,af/gg,GuA/gg,GsA/gg),combine(self.B,bf/gg,GuB/gg,GsB/gg)],axis=1),
                      np.concatenate([combine(self.A,ag/g,zero,2*GuA/g),combine(self.B,bg/g,zero,2*GuB/g)],axis=1)])
        return res,jac


def measured(res):
    x,y,z=res
    return (np.abs(x+z)+np.hypot(x-z,2*y))/2


def certify(x,n,m):
    """Cellwise interval bound for the perturbation Jacobian, evaluated from
    exact dyadic controls by the separate interval consumer before any claim."""
    from scipy.interpolate import BSpline
    knots=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    # A cheap continuous sufficient screen by B-spline convex hull, deliberately
    # conservative. n used by this driver is a power of 2.
    assert n>0 and n&(n-1)==0
    k=(n-1)*(m+1)
    A=np.pad(x[:k].reshape(n-1,m+1),((3,3),(0,0)))
    B=np.pad(x[k:].reshape(n-1,m),((3,3),(0,0)))
    DA=5*np.diff(A,axis=0)/(knots[6:-1]-knots[1:-6])[:,None]/seed.L
    DB=5*np.diff(B,axis=0)/(knots[6:-1]-knots[1:-6])[:,None]/seed.L
    K=np.arange(1,m+1)*3
    D=[np.sum(abs(DA),axis=1).max(),np.sum(abs(A[:,1:])*K,axis=1).max(),
       np.sum(abs(DB),axis=1).max(),np.sum(abs(B)*K,axis=1).max()]
    return float(np.linalg.norm(D))


def fit(n,m,nr,nu,trials,work,old=None):
    T=Grid(nr,nu,n,m)
    G=Grid(nr+8,nu+3,n,m,.37)
    H=Grid(211,63,n,m,.21)
    if old is None: x=np.zeros(T.dim)
    else:
        pn,pm,px=old
        oldG=Grid(n+11,m*2+3,pn,pm,.38)
        newG=Grid(n+11,m*2+3,n,m,.38)
        oa,ob,*_=oldG.coords(px)
        x=np.r_[np.linalg.lstsq(newG.A[0],oa-oldG.s,rcond=1e-13)[0],
                np.linalg.lstsq(newG.B[0],ob-oldG.u,rcond=1e-13)[0]]
        e=np.max(abs(np.array(T.run(x)[0])))
        print(json.dumps(dict(stage=n,initial_from=pn,maximum_component=e)),flush=True)
    history=[]
    for it in range(trials):
        q,J=T.run(x,True)
        peaks=measured(q)
        on=[peaks.max(),measured(G.run(x)[0]).max(),measured(H.run(x)[0]).max()]
        weights=(.015+(peaks/peaks.max())**(2+min(7,it)))[None,:,None]
        Q=q*np.array([1,2**.5,1])[:,None]
        JJ=J*np.array([1,2**.5,1])[:,None,None]
        W=(JJ*weights).reshape(-1,T.dim)
        N=W.T@JJ.reshape(-1,T.dim)
        rhs=-(W.T@Q.ravel())
        D=np.sqrt(np.diag(N)+1e-15)
        H0=N/D[:,None]/D[None,:]
        dx=cho_solve(cho_factor(H0+np.eye(T.dim)*5e-6),rhs/D)/D
        candidates=[]
        for scale in [1.,.75,.5,.3,.18,.1,.055,.025,.012]:
            y=x+scale*dx
            gate=certify(y,n,m)
            if gate>=.98: continue
            val=[g.run(y)[0] for g in [T,G,H]]
            if any(v is None for v in val):continue
            scores=[float(measured(v).max()) for v in val]
            if max(scores)<max(on)-2e-10 and scores[2]<on[2]:
                candidates.append((max(scores),y,scale,scores,gate))
        if not candidates:break
        _,x,a,scores,gate=min(candidates,key=lambda o:o[0])
        item=dict(n=n,m=m,iteration=it,before=on,after=scores,alpha=a,continuous_jacobian_proxy=gate)
        print(json.dumps(item),flush=True)
        history.append(item)
    work.mkdir(parents=True,exist_ok=True)
    target=work/f'angle-radial-{n}-{m}.npz'
    np.savez(target,n=n,m=m,x=x)
    scores=[float(measured(g.run(x)[0]).max()) for g in [T,G,H]]
    print(json.dumps(dict(terminal=n,physical_chart=hashlib.sha256(target.read_bytes()).hexdigest(),scores=scores,
               accepted=len(history),path=str(target),continuous_jacobian_proxy=certify(x,n,m))),flush=True)
    return n,m,x


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('work',type=Path)
    parser.add_argument('--only',type=int,default=0)
    o=parser.parse_args()
    state=None
    for n,m,nr,nu,it in [(8,3,73,26,8),(16,5,93,32,10),(32,6,117,35,10)]:
        if o.only and n>o.only: break
        state=fit(n,m,nr,nu,it,o.work,state)
