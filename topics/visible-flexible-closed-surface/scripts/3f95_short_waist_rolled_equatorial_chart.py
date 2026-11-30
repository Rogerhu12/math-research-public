"""Nonlinear inverse material coordinates on the two outer hemispheres of one genuine rolled waist."""
import argparse
import gc
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator,lsmr

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

P=module('3f95_short_waist_rolled_peak_exchange');D=P.D
dot=lambda p,q:np.sum(p*q,axis=-1)

def reference(parent,j,t):
    shape=t.shape
    r,z,b,c,vr,vz,vb,vc,ar,az,ab,ac=parent._data(j,t.ravel())
    es=parent.m.eps**2
    e=vr*vr+vz*vz+.5*es*(10*vb*vb+vc*vc);et=2*(vr*ar+vz*az)+es*(10*vb*ab+vc*ac)
    g=r*r+.5*es*(64*b*b+9*c*c);gt=2*r*vr+es*(64*b*vb+9*c*vc)
    return [q.reshape(shape) for q in (e,g,et,gt)]

class Chart:
    def __init__(self,n,m,cut):
        self.n=n;self.m=m;self.cut=cut;self.k=np.arange(1,m+1)
        self.knots=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
        self.bs=BSpline(self.knots,np.eye(len(self.knots)-6),5,extrapolate=False)
        self.shape=(2,n-1,1+2*m,2)
    def basis(self,j,t,u,h):
        origin=0 if j==0 else self.cut
        span=1-self.cut
        q=(t-origin)/span
        assert np.all((q>=-1e-12)&(q<=1+1e-12))
        r=[self.bs(np.clip(q,0,1),d)[:,3:-3]/span**d for d in (0,1)]
        a=[D.X.A.J.fs(u-h,self.k,d) for d in (0,1)]
        return r,a
    def derivative_bound(self,c):
        out=0.
        for v in c:
            controls=np.pad(v,((3,3),(0,0),(0,0)))
            dknots=self.knots[6:-1]-self.knots[1:-6]
            ds=5*np.diff(controls,axis=0)/dknots[:,None,None]/(1-self.cut)
            order=np.r_[0,self.k,self.k]
            ds=np.max(np.sum(abs(ds),axis=1),axis=0)
            du=np.max(np.sum(abs(controls)*order[None,:,None],axis=1),axis=0)
            out=max(out,float(np.max(ds+du)))
        return out

class Block:
    def __init__(self,chart,j,t,u,h,native,parent):
        self.j=j;self.t=t;self.u=u;self.r,self.a=chart.basis(j,t,u,h)
        self.parent=parent;V,U=native
        self.e=dot(V,V);self.f=dot(V,U);self.g=dot(U,U)
    def maps(self,co):
        r,rt=self.r;a,au=self.a
        return [np.stack([R@v@A.T for v in co.transpose(2,0,1)],axis=-1) for R,A in ((r,a),(rt,a),(r,au))]
    def back(self,y):
        r,rt=self.r;a,au=self.a
        return np.stack([sum(R.T@z[...,k]@A for R,A,z in ((r,a,y[0]),(rt,a,y[1]),(r,au,y[2]))) for k in range(2)],axis=-1)
    def state(self,co,derivative=False):
        displacement,dt,du=self.maps(co)
        a,b=1+dt[...,0],du[...,0];c,d=dt[...,1],1+du[...,1]
        det=a*d-b*c;assert np.min(det)>.1
        i00,i01,i10,i11=d/det,-b/det,-c/det,a/det
        E=self.e*i00*i00+2*self.f*i00*i10+self.g*i10*i10
        F=self.e*i00*i01+self.f*(i00*i11+i01*i10)+self.g*i10*i11
        G=self.e*i01*i01+2*self.f*i01*i11+self.g*i11*i11
        e,g,et,gt=reference(self.parent,self.j,self.t[:,None]+displacement[...,0])
        eg=np.sqrt(2/(e*g));r=np.stack((E/e-1,eg*F,G/g-1),axis=-1)
        if not derivative:return r
        cov=np.zeros((*r.shape,3,2));cov[...,0,0]=np.stack((-E*et/e**2,-.5*r[...,1]*(et/e+gt/g),-G*gt/g**2),axis=-1)
        for z,(h,k) in enumerate(((E,F),(F,G))):
            for j,(p,q) in enumerate(((i00,i01),(i10,i11)),1):
                cov[...,j,z]=np.stack((-2*h*p/e,-eg*(k*p+h*q),-2*k*q/g),axis=-1)
        return r,cov

def peak(R):
    e,f,g=R[...,0],R[...,1],R[...,2]
    return (abs(e+g)+np.hypot(e-g,np.sqrt(2)*f))/2

class Mesh:
    def __init__(self,s,c,chart,n,nu,off,h):
        grid=D.Grid(s,n,nu,off,h);self.blocks=[];self.fixed=0.;top=0.
        obs=grid.evaluate(c);t0=0
        V=grid.init[1]+grid.B[1]@c;U=grid.init[2]+grid.B[2]@c
        nu=len(grid.u)
        for j,t in grid.block:
            ids=slice(t0,t0+len(t)*nu);t0+=len(t)*nu
            v=V[ids].reshape(len(t),nu,3);u=U[ids].reshape(len(t),nu,3)
            a=v*grid.l[ids].reshape(len(t),nu,1)
            b=u*grid.m[ids].reshape(len(t),nu,1)+v*grid.b[ids].reshape(len(t),nu,1)
            residual=np.stack((dot(a,a)-1,np.sqrt(2)*dot(a,b),dot(b,b)-1),axis=-1)
            mask=1-t>=chart.cut if j==0 else t>=chart.cut if j==5 else np.zeros(len(t),bool)
            if np.any(~mask):self.fixed=max(self.fixed,peak(residual[~mask]).max())
            if mask.any():
                b=Block(chart,j,t[mask],grid.u,h,(v[mask],u[mask]),s.ref)
                self.blocks.append(b)
                raw=b.state(np.zeros(chart.shape)[len(self.blocks)-1])
                assert np.max(abs(raw-residual[mask]))<8e-12
                top=max(top,float(peak(raw).max()))
        assert abs(max(top,self.fixed)-obs['peak'])<8e-12
        gc.collect()
    def error(self,co):return max(self.fixed,*[np.max(peak(b.state(c))) for b,c in zip(self.blocks,co)])

def proposal(mesh,co,weight):
    terms=[b.state(c,True) for b,c in zip(mesh.blocks,co)]
    rt=[r for r,_ in terms];w=[np.sqrt(1+weight*(peak(r)/mesh.error(co))**4) for r in rt]
    terms=[J*v[...,None,None,None] for (_,J),v in zip(terms,w)]
    sizes=[r.size for r in rt];reg=.05
    def mv(x):
        z=x.reshape(co.shape);ys=[]
        for b,c,g in zip(mesh.blocks,z,terms):
            vals=np.stack(b.maps(c),axis=-2)
            ys.append(np.einsum('trijk,trjk->tri',g,vals).ravel())
        return np.concatenate(ys+[reg*x])
    def rmv(y):
        ys=np.split(y[:sum(sizes)],np.cumsum(sizes)[:-1]);out=[]
        for b,g,z in zip(mesh.blocks,terms,ys):
            x=np.einsum('trijk,tri->trjk',g,z.reshape(g.shape[:3]))
            out.append(b.back(np.moveaxis(x,-2,0)))
        return np.stack(out).ravel()+reg*y[sum(sizes):]
    op=LinearOperator((sum(sizes)+co.size,co.size),dtype=float,matvec=mv,rmatvec=rmv)
    rng=np.random.default_rng(424);dx=rng.normal(size=co.size);y=rng.normal(size=op.shape[0]);d=op@dx
    assert abs(d@y-dx@op.rmatvec(y))<1e-9*(1+abs(d@y))
    h=1e-7/max(1,abs(dx).max())
    vals=lambda a:np.concatenate([(b.state(c+a*dd)*v[...,None]).ravel() for b,c,dd,v in zip(mesh.blocks,co,dx.reshape(co.shape),w)])
    error=np.max(abs((vals(h)-vals(-h))/(2*h)-d[:sum(sizes)]))/max(1,np.max(abs(d)))
    assert error<4e-7,error
    sol=lsmr(op,np.r_[-np.concatenate([(r*v[...,None]).ravel() for r,v in zip(rt,w)]),np.zeros(co.size)],atol=1e-9,btol=1e-9,maxiter=200)
    return sol[0].reshape(co.shape),float(error),sol[1:4]

def main(o):
    parent=D.module('3f95_strong_waist_complete_rolled_shoulder').Outer(o.seed)
    with np.load(o.field) as f:
        co=f['c'];assert D.X.sha(co)==o.expected and str(f['target'])==D.TARGET
        s=D.Bands(parent,int(f['spans']),len(f['ks']))
    chart=Chart(o.spans,o.modes,o.cut);c=np.zeros(chart.shape)
    if o.warm:
        with np.load(o.warm) as f:
            old=f['map']
            assert str(f['field'])==o.expected and f['cut']==o.cut and str(f['target'])==D.TARGET
            if old.shape==c.shape:
                c=old
            else:
                prev=Chart(old.shape[1]+1,(old.shape[2]-1)//2,o.cut)
                assert chart.n%prev.n==0 and chart.m>=prev.m
                cols=np.r_[0,np.arange(1,prev.m+1),chart.m+np.arange(1,prev.m+1)]
                for j,block in enumerate(old):
                    spline=BSpline(prev.knots,np.pad(block,((3,3),(0,0),(0,0))),5)
                    for knot,count in zip(*np.unique(chart.knots,return_counts=True)):
                        insert=count-int(np.sum(prev.knots==knot))
                        if insert:spline=spline.insert_knot(knot,insert)
                    assert np.array_equal(spline.t,chart.knots)
                    c[j][:,cols,:]=spline.c[3:-3]
                print('nested_chart',prev.n,prev.m,'to',chart.n,chart.m,flush=True)
    grids=[Mesh(s,co,chart,o.rad+dr,o.angles+da,off,h*np.pi/3) for dr,da,off,h in ((0,0,.317,0),(9,17,.627,1),(14,25,.415,.36),(21,31,.733,.83))]
    errors=lambda cc:[m.error(cc) for m in grids]
    cp=module('3f95_short_waist_rolled_chart_contacts') if o.contacts else None
    green=cp.Green(chart) if cp else None
    before=errors(c);print('start',o.expected,before,'fixed',[m.fixed for m in grids],flush=True)
    for step in range(o.steps):
        best=cp.propose(chart,green,grids,c) if cp else None
        for weight in (() if cp else (15.,120.)):
            dc,fd,ls=proposal(grids[step%3],c,weight)
            for a in (1.,.7,.4,.2,.1,.05,.025,.01):
                q=c+a*dc;bound=chart.derivative_bound(q)
                if bound>=.8:continue
                cost=errors(q)
                if all(x<y for x,y in zip(cost,before)) and (best is None or max(cost)<best[0]):
                    best=max(cost),q,cost,dict(alpha=a,weight=weight,derivative_bound=bound,fd=fd,lsmr=[int(ls[0]),int(ls[1]),float(ls[2])])
        if best is None:print('no improving full-map ray',flush=True);break
        _,c,before,info=best
        np.savez(o.out,map=c,cut=o.cut,field=o.expected,target=D.TARGET)
        print('accepted',step+1,hashlib.sha256(c.tobytes()).hexdigest(),before,info,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','out'):p.add_argument(name,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--rad',type=int,default=43);p.add_argument('--angles',type=int,default=71)
    p.add_argument('--spans',type=int,default=14);p.add_argument('--modes',type=int,default=9);p.add_argument('--cut',type=float,default=.35);p.add_argument('--steps',type=int,default=4);p.add_argument('--warm',type=Path);p.add_argument('--contacts',action='store_true')
    main(p.parse_args())
