"""R449 subbranch attached to a fitted R420 exterior, with one free Cartesian band across the equator."""
import argparse
import importlib.util
import itertools
import json
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S=load('3f95_strong_waist_positive_collar_full_positions')
E=load('3f95_strong_waist_four_frenet_marked_positions')
P,C,O=S.P,S.C,S.O
C.__file__=__file__
full_state=P.state
C.W.MovingCollar=lambda t:full_state(.75+.25*float(t))
O.F=P


class Parent(S.PreservedExterior):
    def __init__(self,shoulder,exterior):
        super().__init__(shoulder)
        self.e=E.load_family(exterior)
        self.background.base=SimpleNamespace(six=self.e.exterior)
        self.identity.update(exterior=self.e.identity,collar_parameter=['7/40','1/5'],
                             assembled_source=C.sha(__file__))
        self.physical=C.H.S.identity(self.identity)


class Through:
    def __init__(self,parent,t):
        self.half=O.Arc(parent,t);self.t=t;self.length=2*self.half.length
    def fold(self,s):
        return np.minimum(s,self.length-s)
    def fv(self,s):
        return self.half.fv(self.fold(s))
    def Kg(self,s):
        return self.half.Kg(self.fold(s))
    def orientation(self,s):
        return self.half.orientation(self.fold(s))
    def baseline(self,s,u):
        z=np.empty((6,len(s),len(u),3))
        for top in (True,False):
            live=s<=self.half.length if top else s>self.half.length
            if not np.any(live):continue
            zs=self.half.eval_s(self.fold(s[live]),u,top,self.t)
            if not top:
                zs=zs*O.reflect
                zs[[1,4]]*=-1
            z[:,live]=zs
        return z


def fvectors(u,k):
    freq=np.arange(1,k+1)
    return [np.column_stack((np.full(len(u),float(j==0)),
                             np.cos(u[:,None]*freq+j*np.pi/2)*freq**j,
                             np.sin(u[:,None]*freq+j*np.pi/2)*freq**j)) for j in range(3)]


def bspline(length,count):
    knots=np.r_[np.zeros(5),np.linspace(0,length,count+1),np.full(5,length)]
    return BSpline(knots,np.eye(count+5)[:,3:-3],5)


def witnesses(parent):
    u=np.arange(6)*np.pi/3;side=np.arange(4)*np.pi/2
    both=[]
    for h in (0.,np.pi/3):
        X=parent.six(0,[0.],u,h)[0][0]
        points=[X]
        for j in (1,4):
            xx=(parent.rf-1.01)/parent.flat if j==1 else (1.01-1)/parent.flat
            points.append(parent.six(j,[xx],side,h)[0][0])
        both.append(np.vstack(points))
    return both


def material(X,Y):
    def radius(A):
        return np.sqrt(np.mean(np.sum((A-A.mean(axis=0))**2,axis=1)))
    bound=max(abs(radius(X[list(c)])-radius(Y[list(c)])) for c in itertools.combinations(range(6),3))
    for equator in (.55,.72,.85,.96,1.):
        w=np.r_[np.repeat(equator/6,6),np.repeat((1-equator)/8,8)]
        a=X-w@X;b=Y-w@Y
        d=w@np.sum(a*a+b*b,axis=1)-2*np.sum(np.linalg.svd(a.T@(w[:,None]*b),compute_uv=False))
        bound=max(bound,np.sqrt(max(0.,d)))
    return float(bound)


def fit(parent,filename,n,m,nphase,steps):
    poses=witnesses(parent);initial_mat=material(*poses)
    # Any fit of either end preserves the indicated certified-order finite witness
    # up to its actual maximum endpoint movement. The observations use physical floats.
    cap=max(.00005,(initial_mat-.1855)/2)
    data=[]
    for itime,t in enumerate(np.linspace(0,1,nphase)):
        arc=Through(parent,t);L=arc.length
        def grid(nr,nu,dr,ang):
            s=np.unique(np.r_[L*(np.arange(nr)+dr)/nr,L/2,0.,L,arc.half.mid,L-arc.half.mid])
            return O.B.Grid(arc,s,2*np.pi*(np.arange(nu)+ang)/nu,n,m)
        grids=[grid(55,74,.23,.351),grid(63,89,.72,.624),grid(72,97,.452,.891)]
        coeff=np.zeros((grids[0].A[0].shape[1],3))
        material_rows=np.einsum('i,uj->uij',bspline(L,n)(L/2),fvectors(np.arange(6)*np.pi/3,m)[0]).reshape(6,-1)
        def scores(d):
            z=[g.values(d) for g in grids]
            return np.array([max(v['gram'] for v in z),max(0,max(v['curvature'] for v in z)-2.679),
                             max(v['positive_K_cone_debt'] for v in z)])
        start=current=scores(coeff)
        print(json.dumps(dict(stage='R449-cross-equator-start',phase=t,current=current.tolist(),root=parent.physical,witness=initial_mat,cap=cap)),flush=True)
        for it in range(steps):
            rays=[O.N.pricing(grids,coeff,current,12)[0]]
            rays.extend(grids[0].direction(coeff,w) for w in (.01,.065,.27))
            trials=[]
            for j,d in enumerate(rays):
                for alpha in (1.,.5,.21,.085,.035,.015,.006):
                    v=coeff+alpha*d
                    if itime in (0,nphase-1) and np.max(np.linalg.norm(material_rows@v,axis=1))>cap:continue
                    obs=scores(v)
                    if obs[0]>max(start[0]*1.025,current[0]) or obs[1]>max(.035,current[1]):continue
                    if obs[2]>current[2]+1e-8:continue
                    merit=np.max(obs/np.maximum(current,[1e-4,.012,.01]))
                    joint=np.all(obs<=current+1e-9)
                    if joint or obs[2]<current[2]-2e-5:trials.append((not joint,merit,obs.sum(),v,obs,j,alpha))
            if not trials:break
            chosen=min(trials,key=lambda z:z[:3]);_,_,_,coeff,obs,j,alpha=chosen
            if np.max(abs(current-obs))<1e-9:break
            current=obs
            print(json.dumps(dict(stage='R449-cross-equator-accepted',phase=t,iteration=it+1,scores=obs.tolist(),ray=j,alpha=alpha,
                                  coefficient_sha=E.P.X.sha(coeff))),flush=True)
        independent=grid(91,137,.683,.443).values(coeff)
        print(json.dumps(dict(stage='R449-cross-equator-independent',phase=t,independent=independent)),flush=True)
        data.append(coeff)
    arr=np.stack(data)
    np.savez_compressed(filename,c=arr,modes=m,spans=n,parent=parent.physical,g=parent.original.metric_id,source=C.sha(__file__))


class Family:
    def __init__(self,shoulder,exterior,overlay):
        self.base=Parent(shoulder,exterior)
        with np.load(overlay,allow_pickle=False) as z:
            if str(z['parent'])!=self.base.physical or str(z['g'])!=self.base.original.metric_id or str(z['source'])!=C.sha(__file__):
                raise ValueError('different complete R449 family or target')
            self.co=z['c'];self.ns=int(z['spans']);self.modes=int(z['modes'])
        self.arc=Through(self.base,0.);self.spl=bspline(self.arc.length,self.ns)
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.identity=dict(parent=self.base.identity,archive=C.sha(overlay),source=C.sha(__file__),g=self.original.metric_id)
        self.physical=C.H.S.identity(self.identity)
    @lru_cache(maxsize=64)
    def at(self,h):
        t=h/(np.pi/3);xs=np.linspace(0,1,len(self.co));i=np.argmin(abs(xs-t))
        if xs[i]==t:return self.co[i]
        from math import comb
        w=np.array([(-1)**i*comb(len(xs)-1,i) for i in range(len(xs))])/(t-xs)
        return np.tensordot(w/w.sum(),self.co,axes=1)
    def six(self,j,x,u,h=0.):
        z=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return z
        xx=np.asarray(x);u=np.asarray(u);s,mask=self.arc.half.scalar(j,xx)
        if not np.any(mask):return z
        s=s[mask] if j<3 else self.arc.length-s[mask]
        co=self.at(float(h)).reshape(self.ns-1,2*self.modes+1,3)
        fu=fvectors(u,self.modes)
        src=np.stack([np.einsum('ri,iuc->ruc',self.spl(s,i),np.einsum('uk,ikc->iuc',fu[k],co))
                       for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        g,ga,_=self.original.geometry(j,xx[mask],np.array([.117]))
        ds=-np.sqrt(g[:,0,0,0])
        z[:,mask]+=C.H.S.apply_radial(src,ds,ds*ga[:,0,0,0])
        return z


def load_family(shoulder,exterior,overlay):
    return Family(shoulder,exterior,overlay)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dir',type=Path);p.add_argument('exterior',type=Path)
    p.add_argument('--end',type=float,default=1.026);p.add_argument('--steps',type=int,default=10)
    o=p.parse_args();src=C.produce(o.dir,72,304,48,o.end,4);parent=Parent(src,o.exterior);C.observe(parent,97,241,9)
    C.complete(parent,53,117,9);out=o.dir/'full-equator.npz';fit(parent,out,26,10,3,o.steps)
    f=load_family(src,o.exterior,out)
    print(json.dumps(dict(stage='R449-through-both-complete-outer-walls',physical=f.physical,identity=f.identity,
                         material=material(*witnesses(f)),joins=C.H.H.checks(f),score=C.H.phase_score(f,67,151,15))),flush=True)
