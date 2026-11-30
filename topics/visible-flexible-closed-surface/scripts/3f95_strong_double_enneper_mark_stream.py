"""Low-memory physical-material fit. All acceptance uses untouched true observer grids."""
from pathlib import Path
import importlib.util
import hashlib
import argparse
import json
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog

def load(name):
    path=Path(__file__).with_name(name+'.py')
    sp=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod

M=load('3f95_strong_double_enneper_mark')
seed=M.seed


class Piece(M.Grid):
    def __init__(self,s,u,n,m):
        self.s,self.u=[q.ravel() for q in np.meshgrid(s,u,indexing='ij')]
        tar=seed.target(s)
        self.e,self.g=[np.repeat(tar[:,i],len(u)) for i in (0,2)]
        self.A,self.B=M.make_basis(s,u,n,m)
        self.k=self.A[0].shape[1]
        self.dim=self.k+self.B[0].shape[1]


def grids(n,m,definition):
    nr,nu,o=definition
    aa=(np.arange(nr)+o)/(nr-1+2*o)
    s=seed.R+aa*seed.L
    u=(np.arange(nu)+o)*np.pi/(3*nu)
    for i in range(0,nr,8):
        yield Piece(s[i:i+8],u,n,m)


def score(n,m,x,defs):
    res=[]
    for definition in defs:
        hi=0.
        for p in grids(n,m,definition):
            q,j=p.run(x)
            if q is None: return [np.inf]*len(defs)
            hi=max(hi,float(np.max(M.measured(q))))
        res.append(hi)
    return res


def prolong(old,n,m):
    with np.load(old,allow_pickle=False) as d:
        n0,m0,x=int(d['n']),int(d['m']),d['x']
    assert n%n0==0 and m>=m0
    knots=np.r_[np.zeros(5),np.linspace(0,1,n0+1),np.ones(5)]
    k=(n0-1)*(m0+1)
    new=[]
    for C in [x[:k].reshape(n0-1,m0+1),x[k:].reshape(n0-1,m0)]:
        sp=BSpline(knots,np.pad(C,((3,3),(0,0))),5)
        for j in range(1,n):
            if j%(n//n0): sp=sp.insert_knot(j/n)
        new.append(np.pad(sp.c[3:-3],((0,0),(0,m-m0))).ravel())
    return np.concatenate(new)


def search(old,out,n,m,steps):
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    x=prolong(old,n,m)
    defs=[(93,32,0.),(101,35,.37),(211,63,.21)]
    score0=score(n,m,x,defs)
    print(json.dumps(dict(initial=n,parent_sha=hashlib.sha256(Path(old).read_bytes()).hexdigest(),score=score0)),flush=True)
    for j in range(steps):
        points=[]
        NN=np.zeros((len(x),len(x)))
        RR=np.zeros(len(x))
        for i,definition in enumerate(defs[:2]):
            for g in grids(n,m,definition):
                q,J=g.run(x,True)
                pk=M.measured(q)
                w=(.005+(pk/max(score0))**(4+j))
                for comp,f in [(0,1.),(1,2.),(2,1.)]:
                    T=J[comp,:,:]
                    NN+=T.T@((w*f)[:,None]*T)
                    RR-=T.T@(w*f*q[comp])
                a,b,c=q
                angle=.5*np.arctan2(2*b,a-c)
                for sign in (-1,1):
                    t=angle if sign>0 else angle+np.pi/2
                    rc=sign*np.cos(t)**2
                    rs=sign*np.sin(t)**2
                    rf=2*sign*np.cos(t)*np.sin(t)
                    value=rc*a+rf*b+rs*c
                    ind=np.argsort(value)[-4:]
                    G=rc[ind,None]*J[0,ind]+rf[ind,None]*J[1,ind]+rs[ind,None]*J[2,ind]
                    points.extend(zip(value[ind],G))
        d=np.sqrt(np.diag(NN)+1e-15)
        factor=cho_factor(NN/d[:,None]/d[None,:]+np.eye(len(x))*5e-6)
        dr=cho_solve(factor,RR/d)/d
        points=sorted(points,key=lambda t:t[0],reverse=True)[:120]
        y=np.array([p[0] for p in points])
        G=np.array([p[1] for p in points])
        # H-Riesz directions from actual signed points, alongside the quadratic step.
        Z=cho_solve(factor,(G/d).T).T/d
        scale=np.linalg.norm(Z,axis=1)
        Z=Z/np.maximum(scale[:,None],1e-20)*max(np.linalg.norm(dr),.005)
        A=G@Z.T
        p=linprog(np.r_[np.zeros(2*len(points)),1.],A_ub=np.vstack([
            np.column_stack([A,-A,-np.ones(len(A))]),
            np.r_[np.ones(2*len(points)),0][None,:]]),b_ub=np.r_[-y,1.6],
            bounds=[(0,None)]*(2*len(points))+[(None,None)],method='highs')
        dirs=[('ls',dr)]
        if p.success:
            dirs.append(('peak',(p.x[:len(y)]-p.x[len(y):-1])@Z))
        best=None
        for name,dx in dirs:
            for alpha in (1.,.65,.35,.18,.075,.025,.008):
                trial=x+alpha*dx
                if M.certify(trial,n,m)>=.98:continue
                sc=score(n,m,trial,defs)
                if max(sc)<max(score0)-1e-9 and sc[-1]<score0[-1] and (best is None or max(sc)<max(best[1])):
                    best=(trial,sc,name,alpha)
        if best is None:break
        x,scores,name,alpha=best
        fn=out/f'material-{n}-{m}-step{j+1}.npz'
        np.savez(fn,n=n,m=m,x=x)
        print(json.dumps(dict(accepted=j+1,stage=n,direction=name,alpha=alpha,before=score0,after=scores,
                   bound=M.certify(x,n,m),file=str(fn),sha=hashlib.sha256(fn.read_bytes()).hexdigest())),flush=True)
        score0=scores
    print(json.dumps(dict(terminal=n,scores=score0)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('parent',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--spans',type=int,default=16)
    p.add_argument('--modes',type=int,default=5)
    p.add_argument('--steps',type=int,default=9)
    a=p.parse_args()
    search(a.parent,a.out,a.spans,a.modes,a.steps)
