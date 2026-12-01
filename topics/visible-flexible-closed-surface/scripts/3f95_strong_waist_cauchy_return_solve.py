"""Solve the two complete exterior return bands against the unchanged b11c metric."""
import argparse
from functools import lru_cache
from importlib import import_module
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.sparse import csr_matrix,kron,hstack,vstack
from scipy.sparse.linalg import spsolve

R=import_module('3f95_strong_waist_reflected_cauchy_return')
E,W,P=R.E,R.W,R.P


def azimuth(u,m,d):
    k=np.arange(1,m+1)
    t=np.outer(u,k)+d*np.pi/2
    return np.column_stack((np.full(len(u),float(d==0)),np.cos(t)*k**d,np.sin(t)*k**d))


class Design:
    def __init__(self,spans,m,left,edge):
        self.left,self.edge,self.m=left,edge,m
        knots=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        self.bs=BSpline(knots,np.eye(spans+5)[:,3:-3],5)
        self.ndof=(spans-1)*(2*m+1)
    def matrices(self,v,u,side):
        length=self.edge-self.left
        sign=-1 if side==0 else 1
        t=(v-self.left)/length
        a=[csr_matrix(self.bs(t,i)*(sign/length)**i) for i in range(3)]
        b=[csr_matrix(azimuth(u,self.m,i)) for i in range(3)]
        return [kron(a[i],b[j],format='csr') for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


class Grid:
    def __init__(self,body,side,h,design,nx,nu,dr,du):
        self.d=design
        t=np.unique(np.r_[0.,1.,(np.arange(nx)+dr)/nx,np.linspace(0,1,len(design.bs.t)-10)])
        v=design.left+(design.edge-design.left)*t
        x=1-v if side==0 else v
        u=2*np.pi*(np.arange(nu)+du)/nu
        self.A=design.matrices(v,u,side)
        self.z=body.six(side,x,u,float(h)).reshape(6,-1,3)
        self.g=body.original.geometry(side,x,u)[0].reshape(-1,2,2)
        if np.max(abs(self.g[:,0,1]))>2e-14:raise ValueError('the outer wall requires the actual diagonal target')
        self.e,self.f=self.g[:,0,0],self.g[:,1,1]
    def value(self,c,full=False):
        z=self.z+np.stack([a@c for a in self.A])
        p,V,U,A,B,D=z
        I=np.stack((V,U),axis=1); I=I@I.swapaxes(1,2)
        e=I[:,0,0]/self.e-1; f=I[:,0,1]/np.sqrt(self.e*self.f);g=I[:,1,1]/self.f-1
        sig=(abs(e+g)+np.hypot(e-g,2*f))/2
        n=np.cross(V,U); area=np.linalg.norm(n,axis=1)
        n/=area[:,None]
        second=np.stack([(n*y).sum(axis=1) for y in (A,B,B,D)],axis=-1).reshape(-1,2,2)
        iv=np.linalg.inv(np.linalg.cholesky(I))
        k=np.linalg.eigvalsh(iv@second@iv.swapaxes(1,2))
        value=np.array((sig.max(),abs(k).max()))
        if full:return value,(sig,V,U,np.r_[e,np.sqrt(2)*f,g])
        return value
    def normal(self,c,peak,reg):
        _,(sig,V,U,err)=self.value(c,True)
        weight=.08+(sig/peak)**2
        v,u=self.A[1:3]
        def rows(ax,bx):
            return hstack([v.multiply(ax[:,i,None])+u.multiply(bx[:,i,None]) for i in range(3)],format='csr')
        zero=np.zeros_like(U)
        J=vstack([rows(2*V/self.e[:,None],zero),rows(U,V).multiply((np.sqrt(2)/np.sqrt(self.e*self.f))[:,None]),
                  rows(zero,2*U/self.f[:,None])],format='csr')
        weighted=J.multiply(np.tile(weight,3)[:,None]).tocsr()
        t=[op.multiply(s[:,None]) for op,s in zip(self.A[3:],(1/self.e,np.sqrt(2)/np.sqrt(self.e*self.f),1/self.f))]
        bend=sum((a.T@a for a in t))
        from scipy.sparse import block_diag,eye
        H=J.T@weighted+reg*block_diag([bend]*3,format='csr')
        H=H+eye(H.shape[0],format='csr')*(1e-10*H.diagonal().max())
        rhs=-weighted.T@err
        direction=spsolve(H.tocsc(),rhs)
        residual=np.linalg.norm(H@direction-rhs)/max(1e-30,np.linalg.norm(rhs))
        if residual>2e-7:raise ArithmeticError(('coupled physical normal residual',residual))
        return direction.reshape(3,-1).T,float(residual)


class Family:
    def __init__(self,parent,path):
        self.parent=parent
        self.base=parent.base
        for k in ('original','m','rb','rf','width','flat','bs','gamma','v','k','times'):
            setattr(self,k,getattr(parent,k))
        with np.load(path,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id or str(z['source'])!=P.C.D.C.sha(__file__):
                raise ValueError('different closed parent, metric or source')
            self.end,self.full=float(z['left']),float(z['edge'])
            ns,m=int(z['spans']),int(z['m'])
            self.design=Design(ns,m,self.end,self.full)
            time=z['time'];coeff=z['c']
        if coeff.shape!=(2,len(time),self.design.ndof,3) or m<1:raise ValueError('invalid position correction')
        # Transform literal Cartesian coefficient fields to a common rotating basis.
        self.splines={}
        for n,j in enumerate((0,5)):
            rows=[self.phase_c(c,h) for c,h in zip(coeff[n],time)]
            self.splines[j]=CubicSpline(time,np.stack(rows))
        self.identity=dict(parent=parent.identity,archive=P.C.D.C.sha(path),source=P.C.D.C.sha(__file__),
                           metric=self.original.metric_id)
        self.physical=P.C.D.S.identity(self.identity)
    def phase_c(self,c,h):
        m=self.design.m
        a=W.rotate(c.reshape(-1,2*m+1,3),-h)
        v,w=a[:,1:m+1].copy(),a[:,m+1:].copy()
        cs=np.cos(h*np.arange(1,m+1))[None,:,None];sn=np.sin(h*np.arange(1,m+1))[None,:,None]
        a[:,1:m+1]=cs*v+sn*w
        a[:,m+1:]=cs*w-sn*v
        return a.reshape(-1,3)
    @lru_cache(maxsize=24)
    def coeff(self,j,h):
        return self.phase_c(self.splines[j](h),-h)
    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        z=self.parent.six(j,x,u,h)
        if j not in (0,5):return z
        v=1-x if j==0 else x; ids=(v>self.end)&(v<self.full)
        if ids.any():
            design=self.design.matrices(v[ids],u,j)
            z[:,ids]+=np.stack([(a@self.coeff(j,float(h))).reshape(sum(ids),len(u),3) for a in design])
        return z


def solve(parent,o):
    design=Design(o.spans,o.modes,o.left,o.edge)
    time=np.linspace(0.,np.pi/3,o.times)
    allc=[]
    for j in (0,5):
        phase=[]
        for h in time:
            fit=Grid(parent,j,h,design,o.radial,o.angles,.31,.718)
            alt=Grid(parent,j,h,design,o.radial+7,o.angles+9,.682,.203)
            c=np.zeros((design.ndof,3));old=np.maximum(fit.value(c),alt.value(c));start=old.tolist()
            steps=[]
            for step in range(o.steps):
                direction,residual=fit.normal(c,old[0],o.reg)
                best=None
                for alpha in (1.,.55,.25,.10,.04,.015):
                    cc=c+alpha*direction
                    q=np.maximum(fit.value(cc),alt.value(cc))
                    if (q[0]<old[0]*(1-1e-6) and q[1]<=max(o.kcap,old[1]+1e-8)
                        and (best is None or q[0]<best[0][0])):best=q,cc,alpha
                if best is None:break
                old,c,alpha=best;steps.append([float(alpha),*old.tolist(),residual])
            phase.append(c)
            print(json.dumps(dict(side=j,h=h,parent=parent.physical,start=start,steps=steps,terminal=old.tolist())),flush=True)
        allc.append(phase)
    np.savez_compressed(o.output,c=np.asarray(allc),time=time,parent=parent.physical,g=parent.original.metric_id,
                        spans=o.spans,m=o.modes,left=o.left,edge=o.edge,source=P.C.D.C.sha(__file__))
    f=Family(parent,o.output)
    print(json.dumps(dict(physical=f.physical,archive=P.C.D.C.sha(o.output),observation=E.whole(f,o.grid))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('type',choices=('explicit','reaction'))
    p.add_argument('output',type=Path);p.add_argument('inputs',type=Path,nargs='+')
    p.add_argument('--left',type=float,default=.25);p.add_argument('--edge',type=float,default=.91)
    p.add_argument('--return-type',choices=('short','reflected'),default='reflected')
    p.add_argument('--spans',type=int,default=14);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--radial',type=int,default=32);p.add_argument('--angles',type=int,default=45)
    p.add_argument('--times',type=int,default=5);p.add_argument('--steps',type=int,default=6)
    p.add_argument('--grid',nargs=3,type=int,default=(27,61,13));p.add_argument('--reg',type=float,default=1.e-7)
    p.add_argument('--kcap',type=float,default=2.70)
    o=p.parse_args()
    f=R.build(o.type,o.inputs)
    if o.return_type=='reflected':f=R.ReflectedReturn(f,o.left,o.edge)
    solve(f,o)
