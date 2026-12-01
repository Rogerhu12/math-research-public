"""Joint material/time fit of a clamped, co-rotating Cartesian return wall.

The time spline belongs to actual positions. A sampled intermediate phase has
the exact two linear maps (evaluation and cotangent pullback) to all controls.
Its full spatial normal matrix retains all Fourier, Cartesian and mixed Gram
couplings. The global solver applies the true weighted sum over every phase.
"""
import argparse
import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cholesky_banded,cho_solve_banded
from scipy.sparse.linalg import LinearOperator,cg


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


D=load('3f95_strong_waist_constrained_return_direct')
H,K,Q,W,C,R,S=D.H,D.K,D.Q,D.W,D.C,D.R,D.S


def tbasis(n,h):
    knots=np.r_[np.zeros(3),np.linspace(0,1,n-2),np.ones(3)]
    return BSpline(knots,np.eye(n),3)(np.asarray(h)/(np.pi/3))


class Axes:
    def __init__(self,ns,modes):
        self.ns,self.modes=ns,modes
    change=R.Family.change


class Geometry:
    def __init__(self,parent,kind,ns,modes,nt,times,griddef):
        self.parent=parent;self.kind=kind;self.ns=ns;self.modes=modes;self.nt=nt
        self.axes=Axes(ns,modes)
        self.shape=(nt,(ns-1)*(2*modes+1),3)
        self.blocks=[];self.N=np.prod(self.shape)
        for t in times:
            arc=W.Through(parent,t) if kind=='outer' else K.Arc(parent,t)
            h=t*np.pi/3
            row=tbasis(nt,h)
            self.blocks.append((h,arc,row,[D.grid(arc,n,k,a,b,ns,modes) for n,k,a,b in griddef]))

    def local(self,c,h,row):
        return self.axes.change(np.einsum('t,tic->ic',row,c),-h)

    def score(self,c):
        return np.max([D.scores(self.local(c,h,row),gg) for h,arc,row,gg in self.blocks],axis=0)

    def matrices(self,c,peak,reg):
        r=[];rhs=np.zeros(self.shape)
        for h,arc,row,gg in self.blocks:
            local=self.local(c,h,row)
            op=H.Operator(arc.length,self.ns,self.modes,reg)
            for s,u,g in gg:
                _,(z,n,flat,kk,axes,spec,metric)=g.values(local,True)
                f=g.f.reshape(len(s),len(u))[:,0]
                # The adjoint of the ambient R_h action maps tangents into
                # the fixed azimuthal chart before forming the coupled Gram.
                rot=R.rotation(h)
                v=(z[1]@rot).reshape(len(s),len(u),3)
                w=(z[2]@rot).reshape(v.shape)
                op.add(s,u-h,f,v,w,flat.reshape(v.shape),(.05+(spec/peak)**4).reshape(v.shape[:2]))
            rhs+=row[:,None,None]*op.rhs.reshape(1,-1,3)
            r.append((row,op))
        return r,rhs

    def real_product(self,c,d,peak,reg):
        ans=np.zeros(self.shape)
        for h,arc,row,gg in self.blocks:
            local=self.local(c,h,row);ray=self.local(d,h,row)
            part=np.zeros_like(local)
            for s,u,g in gg:
                _,(z,n,flat,kk,axes,spec,metric)=g.values(local,True)
                _,ds,du,dss,dsu,duu=g.A
                w=.05+(spec/peak)**4;V,U=z[1:3]
                dv,dw=ds@ray,du@ray
                a=2*np.sum(V*dv,axis=1)*w
                b=np.sqrt(2)*np.sum(U*dv+V*dw,axis=1)*w/g.f
                d0=2*np.sum(U*dw,axis=1)*w/g.f**2
                part+=ds.T@(2*a[:,None]*V+(np.sqrt(2)*b/g.f)[:,None]*U)
                part+=du.T@((np.sqrt(2)*b/g.f)[:,None]*V+(2*d0/g.f**2)[:,None]*U)
                part+=reg*(dss.T@(dss@ray)+2*dsu.T@((dsu@ray)/g.f[:,None]**2)+duu.T@((duu@ray)/g.f[:,None]**4))
            ans+=row[:,None,None]*self.axes.change(part,h)[None]
        return ans


def direct(geometry,c,peak,reg,iterations,check):
    matrices,rhs=geometry.matrices(c,peak,reg)
    shape=geometry.shape;n=int(np.prod(shape))
    # A single spatial band per actual time, plus one band per temporal
    # control for preconditioning. No station-by-coefficient cross-time array.
    diag=np.stack([sum(row[k]**2*op.ab[0] for row,op in matrices) for k in range(shape[0])])
    # Parent has a real curvature/metric mismatch. This regularizer acts on
    # increments, and does not change the fixed material g.
    ridge=2e-12*np.maximum(diag,1e-12)
    def raw(v):
        v=np.asarray(v).reshape(shape[0],-1);out=np.zeros_like(v)
        for b,op in matrices:
            out+=b[:,None]*op.mv(b@v)[None,:]
        return out
    if check:
        probe=np.sin(np.arange(n)*.705+.12).reshape(shape)
        exact=geometry.real_product(c,probe,peak,reg)
        err=np.linalg.norm(raw(probe).ravel()-exact.ravel())/np.linalg.norm(exact)
        D.report('complete-time-normal-operator-check',variables=n,relative=float(err))
        if err>2e-10:raise ArithmeticError(('all-time angular/Catesian adjoint',err))
    factors=[]
    for k in range(shape[0]):
        band=sum(b[k]**2*op.ab for b,op in matrices)
        band[0]+=ridge[k]
        a=1/np.sqrt(band[0])
        for j in range(len(band)):band[j,:len(a)-j]*=a[j:]*a[:len(a)-j]
        factors.append((a,cholesky_banded(band,lower=True,check_finite=False)))
    def mv(v):return (raw(v)+ridge*v.reshape(shape[0],-1)).ravel()
    def pre(v):
        q=v.reshape(shape[0],-1)
        return np.stack([a*cho_solve_banded((ch,True),a*b,check_finite=False) for b,(a,ch) in zip(q,factors)]).ravel()
    A=LinearOperator((n,n),matvec=mv,dtype=float);P=LinearOperator((n,n),matvec=pre,dtype=float)
    count=[0]
    def iteration(x):count[0]+=1
    x,flag=cg(A,rhs.ravel(),M=P,rtol=3e-8,atol=0,maxiter=iterations,callback=iteration)
    rel=np.linalg.norm(mv(x)-rhs.ravel())/max(1e-30,np.linalg.norm(rhs))
    D.report('complete-time-normal-solve',variables=n,iterations=count[0],info=int(flag),
             relative=float(rel),spatial_bands=len(matrices),temporal_preconditioners=len(factors))
    return x.reshape(shape),pre


def contact_directions(geometry,c,raw,pre,current,kcap,cone,cap):
    allrows=[[],[],[]];allvals=[[],[],[]]
    for h,arc,b,gg in geometry.blocks:
        local=geometry.local(c,h,b)
        for _,_,g in gg:
            for group,(grad,z) in enumerate(Q.contacts(g,local,2)):
                for val,physical in zip(z,grad):
                    allrows[group].append(b[:,None,None]*geometry.axes.change(physical,h)[None])
                    allvals[group].append(val)
    rows=[];vals=[];flags=[]
    # Keep finite sets from each signed spectrum; all actual grid entries are
    # still measured in the nonlinear acceptance below.
    for group,(G,vv) in enumerate(zip(allrows,allvals)):
        if not vv:continue
        scale=(current[0],.045,.055)[group]
        offset=(0.,2.59-kcap,-cone)[group]
        take=np.argsort(vv)[-min((48,32,32)[group],len(vv)):]
        for i in take:
            rows.append(G[i].ravel()/scale);vals.append((vv[i]+offset)/scale);flags.append(float(group==0))
    constraints=[]
    if geometry.kind=='outer':
        for h,arc,b,_ in [geometry.blocks[0],geometry.blocks[-1]]:
            q=np.einsum('i,uj->uij',W.bspline(arc.length,geometry.ns)(arc.length/2),
                         W.fvectors(2*np.pi*np.arange(6)/6,geometry.modes)[0]).reshape(6,-1)
            constraints.append((h,b,q))
            for site in q:
                for axis in np.eye(3):
                    p=geometry.axes.change(site[:,None]*axis,h)
                    jac=(b[:,None,None]*p[None]/cap).ravel()
                    for sign in (-1.,1.):
                        rows.append(sign*jac);vals.append(sign*np.dot(jac,c.ravel())-1/np.sqrt(3));flags.append(0.)
    rows=np.asarray(rows);val=np.asarray(vals);flag=np.asarray(flags)
    basis=np.vstack([raw.ravel(),*[pre(q) for q in rows]])
    pred=rows@basis.T;scale=np.maximum(1e-20,np.max(abs(pred),axis=0))
    pred/=scale;basis/=scale[:,None]
    out=[('coupled-CG',raw)]
    for trust in (2.,10.):
        n=basis.shape[0]
        a=np.vstack((np.c_[pred,-pred,-flag],np.r_[np.ones(2*n),0]))
        res=D.linprog(np.r_[np.zeros(2*n),1.],A_ub=a,b_ub=np.r_[-val,trust],
                     bounds=[(0,None)]*(2*n+1),method='highs')
        if res.success:
            out.append(('multiphase-contact-'+str(trust),((res.x[:n]-res.x[n:2*n])@basis).reshape(c.shape)))
    return out,constraints


class Family(D.Family):
    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if (str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id
                    or str(z['source'])!=C.sha(__file__) or str(z['spatial'])!=C.sha(H.__file__)):
                raise ValueError('different spacetime field')
            self.kind=str(z['kind']);self.ns=int(z['spans']);self.modes=int(z['modes']);self.co=z['c']
        self.arc=W.Through(parent,0.) if self.kind=='outer' else K.Arc(parent,0.)
        self.spl=W.bspline(self.arc.length,self.ns)
        self.identity=dict(parent=parent.identity,physical_parent=parent.physical,
                           archive=C.sha(path),source=C.sha(__file__),spatial=C.sha(H.__file__),
                           g=parent.original.metric_id,kind=self.kind,
                           time='clamped cubic B-spline in rigidly corotating Cartesian controls')
        self.physical=S.identity(self.identity)
    def time(self,h):return np.einsum('t,tic->ic',tbasis(len(self.co),h),self.co)
    @lru_cache(maxsize=64)
    def at(self,h):return R.Family.change(self,self.time(h),-h)


def solve(parent,out,kind,ns,m,nt,steps,its,reg):
    # The midpoint shifted phases are part of fitting from the first solve.
    # An additional phase grid including both endpoints is scored independently.
    phases=np.unique(np.r_[np.linspace(0,1,2*nt-1),(np.arange(nt-1)+.37)/(nt-1)])
    geom=Geometry(parent,kind,ns,m,nt,phases,[(35,47,.21,.37)])
    until=Geometry(parent,kind,ns,m,nt,np.linspace(0,1,2*nt+2),[(39,53,.64,.72)])
    mat=W.material(*W.witnesses(parent));cap=max(1e-10,(mat-.1851)/2)
    c=np.zeros(geom.shape)
    initial=np.maximum(geom.score(c),until.score(c))
    kcap=max(2.703,initial[1]+2e-6);cone=max(1e-8,initial[2]+2e-7)
    current=initial.copy()
    D.report('complete-time-band-start',parent=parent.physical,kind=kind,initial=initial.tolist(),
             fit_phases=phases.tolist(),other_phases=len(until.blocks),basis=geom.shape)
    for step in range(steps):
        raw,pre=direct(geom,c,current[0],reg,its,step==0)
        rays,anchors=contact_directions(geom,c,raw,pre,current,kcap,cone,cap)
        best=None
        for name,d in rays:
            for alpha in (1.,.5,.18,.06,.02,.006,.002):
                q=c+alpha*d
                if any(np.max(np.linalg.norm(site@geom.local(q,h,b),axis=1))>cap for h,b,site in anchors):continue
                a=np.maximum(geom.score(q),until.score(q))
                if a[0]>=current[0]*(1-1e-7) or a[1]>kcap or a[2]>cone:continue
                if best is None or a[0]<best[0][0]:best=(a,q,alpha,name)
        if best is None:
            D.report('complete-time-band-no-accepted-ray',step=step+1)
            break
        current,c,alpha,name=best
        D.report('complete-time-band-accepted',step=step+1,alpha=alpha,direction=name,observed=current.tolist())
    np.savez_compressed(out,c=c,parent=parent.physical,g=parent.original.metric_id,kind=kind,spans=ns,modes=m,
                        source=C.sha(__file__),spatial=C.sha(H.__file__))
    return Family(parent,out)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('exterior','opening','donor','out'):p.add_argument(k,type=Path)
    p.add_argument('--kind',choices=('outer','center'),default='outer')
    p.add_argument('--after',type=Path);p.add_argument('--lateral',type=float,default=0.)
    p.add_argument('--profile',type=int,default=1);p.add_argument('--turn',type=float,default=.65)
    p.add_argument('--spans',type=int,default=18);p.add_argument('--modes',type=int,default=6)
    p.add_argument('--time-controls',type=int,default=5);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--cg',type=int,default=110);p.add_argument('--reg',type=float,default=2e-7)
    o=p.parse_args()
    base=D.N.load_family(o.exterior,o.opening,o.donor,o.profile,o.turn,o.lateral,True)
    if o.after:base=D.Family(base,o.after)
    f=solve(base,o.out,o.kind,o.spans,o.modes,o.time_controls,o.steps,o.cg,o.reg)
    D.report('complete-time-band-terminal',physical=f.physical,identity=f.identity,archive=C.sha(o.out),
             material=W.material(*W.witnesses(f)),seams=C.H.H.checks(f))
    C.complete(f,97,191,29)
