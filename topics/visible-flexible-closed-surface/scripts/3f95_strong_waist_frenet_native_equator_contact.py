"""Fit the moving R446 wall in native material coordinates while preserving its whole equatorial material trace."""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


F=load('3f95_strong_waist_frenet_marked_cauchy_positions')
N=load('3f95_strong_waist_native_two_end_contact')
B=N.B
reflect=np.array([1.,1.,-1.])


class Arc:
    def __init__(self,f,b):
        self.f=f
        self.target=f.original
        self.rb=f.rb
        self.fb=F.C.R.WaistMetric()
        r=np.linspace(self.rb,1.12,1537)
        v=np.unique(np.r_[np.linspace(0,1,6145),.045])
        rate,circ,_,kf=self.fb.parts(r)
        ls=cumulative_simpson(rate,x=r,initial=0.)
        gram,_,kw=f.original.geometry(5,v,np.array([.081]))
        rs=ls[-1]+cumulative_simpson(np.sqrt(gram[:,0,0,0]),x=v,initial=0.)
        self.ls=ls;self.rs=rs;self.length=float(rs[-1]);self.mid=float(ls[-1])
        self.flat_s=PchipInterpolator(r,ls);self.outer_s=PchipInterpolator(v,rs)
        self.flat_r=PchipInterpolator(ls,r);self.outer_v=PchipInterpolator(rs,v)
        self.s=np.r_[ls,rs[1:]]
        self.fv=PchipInterpolator(self.s,np.r_[circ,np.sqrt(gram[1:,0,1,1])])
        self.Kg=PchipInterpolator(self.s,np.r_[kf,kw[1:,0]])
        self.t=b
        self.upper=True
        self.branches=[]
        pos=self.Kg(self.s)>1e-10
        ranges=np.flatnonzero(np.diff(np.r_[False,pos,False].astype(int))).reshape(-1,2)
        for i,j in ranges:
            x=self.s[i:j]
            sample=x[np.linspace(0,len(x)-1,7).astype(int)]
            z=self.eval_s(sample,2*np.pi*np.arange(39)/39,True,0.)
            _,V,U,A,Bb,D=z
            nor=np.cross(V,U);nor/=np.linalg.norm(nor,axis=-1)[...,None]
            curvature=np.sum(nor*D,axis=-1)/np.sum(U*U,axis=-1)
            # The first retained positive component touches the exact incoming collar.
            orient=curvature[0] if i==0 else curvature
            self.branches.append((x[0],x[-1],1. if np.median(orient)>0 else -1.))
    def orientation(self,s):
        dist=np.stack([np.maximum(np.maximum(a-s,s-b),0.) for a,b,_ in self.branches])
        return np.array([c for _,_,c in self.branches])[dist.argmin(axis=0)]
    def eval_s(self,s,u,top,t):
        out=np.empty((6,len(s),len(u),3));h=t*np.pi/3
        for flat,mask in ((True,s<=self.mid),(False,s>self.mid)):
            if not mask.any():continue
            if flat:
                r=self.flat_r(np.clip(s[mask],0.,self.mid))
                j=1 if top else 4
                x=(1.12-r)/.12 if top else (r-1)/.12
            else:
                v=self.outer_v(np.clip(s[mask],self.mid,self.length))
                j=0 if top else 5;x=1-v if top else v
            x=np.clip(x,0.,1.)
            truth=self.f.six(j,x,u,h)
            g,ga,_=self.target.geometry(j,x,np.array([.41]))
            e=g[:,0,0,0]
            out[:,mask]=F.C.H.S.apply_radial(truth,(-1 if top else 1)/np.sqrt(e),-ga[:,0,0,0]/e)
        return out if top else out*reflect
    def baseline(self,s,u):
        return self.eval_s(s,u,self.upper,self.t)
    def scalar(self,j,x):
        if j in (0,5):
            v=1-x if j==0 else x
            return self.outer_s(np.clip(v,0,1)),np.ones(len(x),dtype=bool)
        r=1.12-.12*x if j==1 else 1+.12*x
        mask=r>self.rb
        return self.flat_s(np.clip(r,self.rb,1.12)),mask


def fields(args,parent):
    def solve(t):
        arc=Arc(parent,t)
        def grid(n,k,shift,side):
            arc.upper=side
            s=arc.length*np.unique(np.r_[0.,1.,arc.mid/arc.length,(np.arange(n)+shift)/n])
            u=2*np.pi*(np.arange(k)+shift)/k
            return B.Grid(arc,s,u,args.spans,args.modes)
        fit=[grid(34,73,.313,True),grid(45,97,.745,False),grid(57,119,.481,True)]
        C=np.zeros((fit[0].A[0].shape[1],3))
        def score(c):
            out=[g.values(c) for g in fit]
            return np.array([max(q['gram'] for q in out),max(0,max(q['curvature'] for q in out)-2.57),
                             max(q['positive_K_cone_debt'] for q in out)])
        initial=score(C);current=initial.copy()
        print(json.dumps(dict(stage='original-equator-R446-initial',t=t,score=current.tolist(),branches=arc.branches,
                              parent=parent.physical,metric=parent.original.metric_id)),flush=True)
        for it in range(args.steps):
            floors=np.maximum(current,[1e-4,.01,.005])
            ray,pred=N.pricing(fit,C,current,12+it%3*3)
            dirs=[ray]+[fit[0].direction(C,w) for w in (.025,.08,.24,.72)]
            tried=[]
            for i,delta in enumerate(dirs):
                for alpha in (1.,.55,.28,.14,.07,.035,.016,.006):
                    ct=C+alpha*delta;cs=score(ct)
                    tried.append((np.max(cs/floors),cs,ct,i,alpha))
            both=[q for q in tried if np.all(q[1]<=current+1e-10) and q[0]<max(current/floors)-1e-9]
            if both:
                _,current,C,i,alpha=min(both,key=lambda q:q[0]);stage='joint-three-guard'
            else:
                orient=[q for q in tried if q[1][2]<current[2]-2e-6 and
                        q[1][0]<=1.025*initial[0] and q[1][1]<=max(.02,initial[1])]
                if not orient:break
                _,current,C,i,alpha=min(orient,key=lambda q:q[1][2]);stage='curvature-branch-restoration'
            print(json.dumps(dict(stage=stage,iteration=it+1,t=t,ray=i,alpha=alpha,score=current.tolist())),flush=True)
        verify=grid(85,191,.823,False).values(C)
        print(json.dumps(dict(stage='original-equator-R446-fourth-grid',t=t,independent=verify)),flush=True)
        return C
    coeff=np.stack([solve(i/(args.phases-1)) for i in range(args.phases)])
    np.savez_compressed(args.output,coeff=coeff,spans=args.spans,modes=args.modes,source=F.C.sha(__file__),
                        parent=parent.physical,metric=parent.original.metric_id)


class Family:
    def __init__(self,base,archive):
        self.base=F.load_family(base)
        with np.load(archive,allow_pickle=False) as f:
            if str(f['source'])!=F.C.sha(__file__) or str(f['parent'])!=self.base.physical or str(f['metric'])!=self.base.original.metric_id:
                raise ValueError('different Frenet field, fixed metric or equatorial wall source')
            self.coeff=f['coeff'];self.spans=int(f['spans']);self.modes=int(f['modes'])
        from scipy.interpolate import BSpline
        self.arc=Arc(self.base,0.)
        L=self.arc.length
        knots=np.r_[np.zeros(5),np.linspace(0,L,self.spans+1),np.full(5,L)]
        self.spl=BSpline(knots,np.eye(self.spans+5)[:,3:-3],5)
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.bs,self.width=self.m.flat,self.m.rf,self.m.bs,self.m.width
        self.identity=dict(parent=self.base.physical,metric=self.original.metric_id,source=F.C.sha(__file__),
                           archive=F.C.sha(archive),geometry='entire original equator, original moving inner returns and marked Frenet branch')
        self.physical=F.C.H.S.identity(self.identity)
    @lru_cache(maxsize=64)
    def time(self,h):
        t=h/(np.pi/3);nodes=np.linspace(0,1,len(self.coeff))
        if np.min(abs(nodes-t))<2e-14:return self.coeff[np.argmin(abs(nodes-t))]
        from math import comb
        w=np.array([(-1)**i*comb(len(nodes)-1,i) for i in range(len(nodes))])/(t-nodes)
        return np.tensordot(w/w.sum(),self.coeff,axes=1)
    def six(self,j,x,u,h=0.):
        z=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return z
        x=np.asarray(x);u=np.asarray(u);s,mask=self.arc.scalar(j,x)
        if not mask.any():return z
        time=self.time(float(h)).reshape(self.spans-1,2*self.modes+1,3)
        k=np.arange(1,self.modes+1)
        f=[np.column_stack((np.full(len(u),float(d==0)),np.cos(u[:,None]*k+d*np.pi/2)*k**d,
                            np.sin(u[:,None]*k+d*np.pi/2)*k**d)) for d in range(3)]
        src=[np.einsum('ri,iuc->ruc',self.spl(s[mask],i),np.einsum('uk,ikc->iuc',f[d],time))
             for i,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        g,ga,_=self.original.geometry(j,x[mask],np.array([.117]))
        e=np.sqrt(g[:,0,0,0])*(-1 if j<3 else 1)
        delta=F.C.H.S.apply_radial(np.stack(src),e,e*ga[:,0,0,0])
        z[:,mask]+=delta if j<3 else delta*reflect
        return z


def load_family(collar,wall):
    return Family(collar,wall)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('collar',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--spans',type=int,default=18);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--phases',type=int,default=3);p.add_argument('--steps',type=int,default=9)
    a=p.parse_args();parent=F.load_family(a.collar)
    fields(a,parent);f=Family(a.collar,a.output)
    whole=F.C.H.phase_score(f,49,121,11)
    print(json.dumps(dict(stage='complete-R446-moving-original-equator',field=f.physical,identity=f.identity,
                          observations=whole,joins=F.C.H.H.checks(f))),flush=True)
