"""Restore both signed curvature bounds on a real closed return at multiple physical times.

The added positions use a single temporal cubic and one quintic meridian spline across
both shoulders and their common equator. Local knot insertion supplies curvature freedom
at the actual narrow shoulder. The minimax problem uses both principal curvatures, a
hard bound on the paired metric, and finite material end-point guards.
"""
import argparse
from copy import copy
from hashlib import sha256
import mmap
from functools import lru_cache
from importlib import import_module
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog

T = import_module('3f95_strong_waist_tensor_return_steps')
J = import_module('3f95_strong_waist_joint_time_return')
D = T.D


def breakpoints(arc):
    half = arc.half
    flat = half.flat_s(np.linspace(half.rb, 1.12, 8))
    wall = half.outer_s(np.r_[0., .035, .07, .12, .18, .25, .35, .46, .58, .7, .81, .91, 1.])
    half_points = np.unique(np.r_[0., flat[:-1], wall[:-1]])
    return np.r_[half_points, arc.length/2, arc.length-half_points[::-1]]


def basis(points):
    if not (points[0] == 0 and np.all(np.diff(points)>0)):
        raise ValueError('ordered meridian breakpoints')
    return BSpline(np.r_[np.zeros(5),points,np.full(5,points[-1])],
                   np.eye(len(points)+4)[:,3:-3],5)


def make_grid(arc,spl,mode,nang,offset,cache=None):
    knots=np.unique(spl.t)
    # Include every meridian breakpoint, the independent narrow-curvature
    # witness of the previous field, and two interior stations per span.
    extra = np.asarray(arc.half.flat_s([1.12-.12*.13160714285714287,1.12-.12*.13425]))
    near = np.asarray(arc.half.outer_s([.045,.06017857142857143,.08425,.19642857142857142]))
    extra=np.r_[extra,near,arc.length-extra,arc.length-near]
    x=np.unique(np.r_[knots,extra,knots[:-1]+offset*np.diff(knots),
                      knots[:-1]+(.48+.45*offset)*np.diff(knots)])
    u=2*np.pi*(np.arange(nang)+offset)/nang
    g=D.Q.Grid.__new__(D.Q.Grid)
    g.nr,g.nu=len(x),len(u)
    r=[spl(x,i) for i in range(3)]
    ang=D.W.fvectors(u,mode)
    g.A=[T.Tensor(r[a],ang[b]) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    shape=(6,len(x)*len(u),3)
    if cache is None:
        g.base=arc.baseline(x,u).reshape(shape)
    else:
        receipt=cache.with_suffix('.sha256')
        if not cache.exists() or not receipt.exists():
            temp=cache.with_suffix('.part.npy')
            raw=np.lib.format.open_memmap(temp,'w+',dtype=np.float64,shape=shape)
            for first in range(0,len(x),8):
                end=min(first+8,len(x))
                raw[:,first*len(u):end*len(u)]=arc.baseline(x[first:end],u).reshape(6,-1,3)
            raw.flush();del raw
            digest=file_hash(temp)
            temp.replace(cache)
            receipt.write_text(digest)
        if file_hash(cache)!=receipt.read_text():
            raise ArithmeticError('changed physical sample cache')
        g.base=np.load(cache,mmap_mode='r',allow_pickle=False)
        if g.base.shape!=shape or g.base.dtype!=np.float64:
            raise ArithmeticError('sample layout')
    g.f=np.repeat(arc.fv(x),len(u))
    g.k=np.arange(1,mode+1)
    g.kg=np.repeat(arc.Kg(x),len(u))
    g.sign=np.repeat(arc.orientation(x),len(u))
    return g


def file_hash(path):
    h=sha256()
    with path.open('rb') as stream:
        for b in iter(lambda:stream.read(1<<18),b''):
            h.update(b)
    return h.hexdigest()


def release(g):
    if isinstance(g.base,np.memmap) and hasattr(g.base._mmap,'madvise'):
        g.base._mmap.madvise(mmap.MADV_DONTNEED)


class Repair:
    def __init__(self,parent,mode,nt,phases,folder):
        self.parent=parent
        self.arc=D.W.Through(parent,0.)
        self.points=breakpoints(self.arc)
        self.spl=basis(self.points)
        self.ns=len(self.points)-1
        self.modes=mode
        self.nt=nt
        self.shape=(nt,(self.ns-1)*(2*mode+1),3)
        self.blocks=[]
        phases=np.unique(np.r_[np.linspace(0,1,phases),(np.arange(nt-1)+.37)/(nt-1)])
        folder.mkdir(exist_ok=True)
        key=sha256((D.C.sha(__file__)+parent.physical+str((nt,mode))+
                    phases.tobytes().hex()).encode()).hexdigest()[:24]
        for i,t in enumerate(phases):
            # Through.baseline passes t explicitly to both physical halves.
            # Its meridian, branch registration and target depend only on
            # the fixed reference and the initial true position.
            arc=copy(self.arc);arc.t=t
            h=float(t*np.pi/3)
            g=make_grid(arc,self.spl,mode,89+(i%3)*8,.17+.22*(i%4),folder/f'{key}-{i:02d}.npy')
            self.blocks.append((h,J.tbasis(nt,h),g))
        self.anchor=np.einsum('i,uj->uij',self.spl(self.arc.length/2),
            D.W.fvectors(np.arange(6)*np.pi/3,mode)[0]).reshape(6,-1)
        poses=D.W.witnesses(parent)
        # The six observed equator points move under the new position term.
        # The eight inner flat witnesses are outside its support.
        if parent.rb<=1.01:
            raise ValueError('additional marked points require explicit motion')
        self.poses=poses
        self.parent_material=D.W.material(*poses)
        self.trans=self.make_inverse()

    change=D.R.Family.change

    def local(self,c,h,b):
        return self.change(np.einsum('t,tic->ic',b,c),-h)

    def nonlinear(self,c):
        scored=[]
        for h,b,g in self.blocks:
            report=g.values(self.local(c,h,b))
            release(g)
            scored.append([report['gram'],report['curvature'],report['positive_K_cone_debt']])
        return np.max(scored,axis=0)

    def material(self,c):
        new=[p.copy() for p in self.poses]
        for i,(h,b,_) in enumerate((self.blocks[0],self.blocks[-1])):
            new[i][:6]+=self.anchor@self.local(c,h,b)
        return D.W.material(*new)

    def make_inverse(self):
        # This is a positive Riesz metric for pricing, not an approximation
        # used in any acceptance measurement. The exact spatial Jacobians are
        # applied again to every direction before the nonlinear trials.
        absc,w=np.polynomial.legendre.leggauss(6)
        seg=np.diff(self.points)
        s=(self.points[:-1,None]+seg[:,None]*(1+absc)/2).ravel()
        wt=(seg[:,None]*w/2).ravel()
        parts=[(self.spl(s,j).T*wt)@self.spl(s,j) for j in range(3)]
        k=np.r_[0,np.arange(1,self.modes+1),np.arange(1,self.modes+1)]
        l=.045
        factors=[cho_factor(((1+l*l*p*p)**2*parts[0]
                    +2*l*l*(1+l*l*p*p)*parts[1]+l**4*parts[2])
                    *(1 if p==0 else .5),check_finite=False) for p in k]
        time=np.stack([b for _,b,_ in self.blocks])
        ft=cho_factor(time.T@time/len(time),check_finite=False)
        def apply(rows):
            n=len(rows)
            z=rows.reshape(n,self.nt,self.ns-1,len(k),3)
            z=cho_solve(ft,z.swapaxes(0,1).reshape(self.nt,-1),
                        check_finite=False).reshape(self.nt,n,self.ns-1,len(k),3).swapaxes(0,1)
            out=np.empty_like(z)
            for j,fac in enumerate(factors):
                q=z[:,:,:,j].transpose(2,0,1,3)
                a=cho_solve(fac,q.reshape(self.ns-1,-1),check_finite=False).reshape(q.shape)
                out[:,:,:,j]=a.transpose(1,2,0,3)
            return out.reshape(n,-1)
        return apply

    def contacts(self,c,ceiling):
        groups=[[],[],[]]
        for h,b,g in self.blocks:
            here=self.local(c,h,b)
            for k,(grad,values) in enumerate(D.Q.contacts(g,here,3)):
                if not len(values):
                    continue
                for i in np.argsort(values)[-min(3,len(values)):]:
                    groups[k].append((values[i],h,b,grad[i].copy()))
            release(g)
        rows=[];bias=[];soft=[]
        for group,observations in enumerate(groups):
            scale=(ceiling,.065,.045)[group]
            shift=(-ceiling,2.59-2.68,0.)[group]
            for v,h,b,local in observations:
                row=(b[:,None,None]*self.change(local,h)[None]/scale).ravel()
                rows.append(row);bias.append((v+shift)/scale);soft.append(group!=0)
        # Bound only the actual additional motions required for a material
        # witness. Full nonlinear material is evaluated separately.
        cap=max(1e-8,(self.parent_material-.1851)/2)
        for h,b,_ in (self.blocks[0],self.blocks[-1]):
            for mark in self.anchor:
                for axis in np.eye(3):
                    direction=self.change(mark[:,None]*axis,h)
                    row=(b[:,None,None]*direction[None]/cap).ravel()
                    for sign in (-1,1):
                        rows.append(sign*row);bias.append(sign*row@c.ravel()-1/np.sqrt(3))
                        soft.append(False)
        return np.array(rows),np.array(bias),np.asarray(soft,dtype=float)


def directions(study,rows,bias,soft):
    bank=np.empty_like(rows)
    for i in range(0,len(rows),8):
        bank[i:i+8]=study.trans(rows[i:i+8])
    contact=rows@bank.T
    scale=np.maximum(1e-23,np.max(np.abs(contact),axis=0))
    bank/=scale[:,None]
    contact/=scale
    n=len(bank)
    mat=np.vstack((np.c_[contact,-contact,-soft],np.r_[np.ones(2*n),0.]))
    for radius in (4.,24.,120.):
        res=linprog(np.r_[np.zeros(2*n),1.],A_ub=mat,b_ub=np.r_[-bias,radius],
                    bounds=[(0,None)]*(2*n)+[(None,None)],method='highs')
        if not res.success:
            continue
        weights=res.x[:n]-res.x[n:2*n]
        d=weights@bank
        err=np.max(abs(rows@d-contact@weights))
        if err>2e-8*(1+np.max(abs(rows@d))):
            raise ArithmeticError('full row-to-position check')
        yield radius,d.reshape(study.shape)


def merit(observation):
    return max((observation[1]-2.68)/.065,observation[2]/.045)


class Family:
    change=D.R.Family.change
    six=D.Q.Band.six

    def __init__(self,parent,path):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.arc=D.W.Through(parent,0.);self.kind='outer'
        with np.load(path,allow_pickle=False) as a:
            if str(a['source'])!=D.C.sha(__file__) or str(a['parent'])!=parent.physical or str(a['g'])!=self.original.metric_id:
                raise ValueError('different repaired field, parent or metric')
            self.co=a['c'];self.points=a['points'];self.modes=int(a['modes'])
        self.ns=len(self.points)-1;self.spl=basis(self.points)
        if self.co.shape[1:]!=((self.ns-1)*(2*self.modes+1),3) or self.points[-1]!=self.arc.length:
            raise ValueError('inconsistent basis')
        self.identity=dict(parent_id=parent.physical,g=self.original.metric_id,source=D.C.sha(__file__),
                           archive=D.C.sha(path),parent=parent.identity)
        self.physical=D.S.identity(self.identity)

    @lru_cache(maxsize=64)
    def at(self,h):
        return self.change(np.einsum('t,tic->ic',J.tbasis(len(self.co),h),self.co),-h)


def fit(parent,out,modes,nt,phases,steps,folder):
    g=Repair(parent,modes,nt,phases,folder)
    c=np.zeros(g.shape)
    old=g.nonlinear(c)
    ceiling=old[0]*1.16
    D.report('joint-curvature-repair-start',parent=parent.physical,metric=parent.original.metric_id,
             shape=g.shape,initial=old.tolist(),material=g.parent_material,
             volume_of_samples=sum(k.f.size for _,_,k in g.blocks),gram_ceiling=ceiling,
             times=[h for h,_,_ in g.blocks],spans=len(g.points)-1)
    for step in range(steps):
        rows,bias,soft=g.contacts(c,ceiling)
        best=None
        for radius,ray in directions(g,rows,bias,soft):
            for alpha in (1.,.5,.2,.08,.03,.01,.003):
                trial=c+alpha*ray
                material=g.material(trial)
                if material<.1851:
                    continue
                actual=g.nonlinear(trial)
                if actual[0]>ceiling or merit(actual)>=merit(old)-1e-7:
                    continue
                if best is None or merit(actual)<merit(best[0]):
                    best=actual,trial,material,radius,alpha
                break
        if best is None:
            D.report('joint-curvature-repair-stop',step=step+1,current=old.tolist())
            break
        old,c,material,radius,alpha=best
        np.savez_compressed(out,c=c,points=g.points,modes=modes,g=parent.original.metric_id,
                           source=D.C.sha(__file__),parent=parent.physical)
        D.report('joint-curvature-repair-accepted',step=step+1,measured=old.tolist(),material=material,
                 radius=radius,alpha=alpha,archive=D.C.sha(out),constraint_rows=len(rows))
    return Family(parent,out) if out.exists() else None


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('field','exterior','out'):
        p.add_argument(name,type=Path)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-cache',type=Path,required=True)
    p.add_argument('--previous',type=Path,nargs='*',default=[])
    p.add_argument('--fit',nargs=4,type=int,default=[8,6,13,5])
    p.add_argument('--grid',nargs=3,type=int,default=[91,153,23])
    o=p.parse_args()
    if o.out.exists():raise ValueError('output already exists')
    base=T.B.Family(o.field,o.exterior,cache=o.cache)
    for file in o.previous:
        base=D.Family(base,file)
    new=fit(base,o.out,*o.fit,o.grid_cache)
    if new is not None:
        D.report('joint-repair-physical',parent=base.physical,physical=new.physical,
                 metric=new.original.metric_id,archive=D.C.sha(o.out))
        D.C.complete(new,*o.grid)
