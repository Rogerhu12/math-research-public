"""One complete moving inner wall with free interface data across both former circular cuts.

The native coordinate is original meridian arclength from the upper unmarked
circle r=1.0065 to its lower counterpart through the inner equator. The full
world XYZ correction has zero 2-jet only at those two circles. The four proper
R446 marked neighborhoods and their finite change of chord stay in the parent.
"""
import argparse
import importlib.util
import json
from functools import lru_cache
from math import comb
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


O = load('3f95_strong_waist_frenet_native_equator_contact')
F, N = O.F, O.N
WIDTH = .0065
controls = [[0,1,4,0.14],[0,2,3,0.14],[0,3,0,1],[0,4,0,1],[0,5,2,0.016],[0,6,0,1],[0,7,3,0.006],[0,8,3,0.006],[0,9,0,0.14],[0.5,1,4,0.035],[0.5,2,4,0.016],[0.5,3,0,0.55],[0.5,4,0,1],[0.5,5,4,0.006],[0.5,6,0,0.016],[0.5,7,0,0.55],[0.5,8,0,1],[0.5,9,0,0.55],[1,1,0,1],[1,2,0,1],[1,3,0,1],[1,4,0,0.28],[1,5,0,0.28],[1,6,0,1],[1,7,0,1],[1,8,0,0.55],[1,9,0,1]]


def replay(parent, dest):
    blocks = []
    for t in (0., .5, 1.):
        arc = O.Arc(parent, t)
        grids = []
        for n, k, shift, side in ((34,73,.313,True),(45,97,.745,False),(57,119,.481,True)):
            arc.upper = side
            s = arc.length*np.unique(np.r_[0.,1.,arc.mid/arc.length,(np.arange(n)+shift)/n])
            grids.append(O.B.Grid(arc, s, 2*np.pi*(np.arange(k)+shift)/k, 18, 9))
        c = np.zeros((grids[0].A[0].shape[1],3))
        for phase, it, ray, alpha in controls:
            if t != phase:
                continue
            if ray:
                delta = grids[0].direction(c, (.025,.08,.24,.72)[ray-1])
            else:
                obs = [g.values(c) for g in grids]
                price = np.array([max(q['gram'] for q in obs),
                                  max(0.,max(q['curvature'] for q in obs)-2.57),
                                  max(q['positive_K_cone_debt'] for q in obs)])
                delta = N.pricing(grids,c,price,12+(it-1)%3*3)[0]
            c = c+alpha*delta
        blocks.append(c)
    np.savez_compressed(dest, coeff=np.stack(blocks),spans=18,modes=9,source=F.C.sha(O.__file__),
                        parent=parent.physical,metric=parent.original.metric_id)
    print(json.dumps(dict(stage='literal-outer-control-replay',input=parent.physical,archive=F.C.sha(dest),
                          registered_b47_overlay=F.C.sha(dest)=='efc808b9a542b8222658e36a965f07329df591eca2f72d5e9822b8ef747e8298')),flush=True)


class Inner:
    def __init__(self, f):
        self.f = f
        v = np.unique(np.r_[np.linspace(0.,1.,16385),.045])
        g,_,kg = f.original.geometry(2,v,np.array([.473]))
        ell = WIDTH+cumulative_simpson(np.sqrt(g[:,0,0,0]),x=v,initial=0.)
        self.half = float(ell[-1])
        self.length = 2*self.half
        self.v0 = PchipInterpolator(v,ell)
        self.s0 = PchipInterpolator(ell,v)
        self.rad = PchipInterpolator(ell,np.sqrt(g[:,0,1,1]))
        self.gauss = PchipInterpolator(ell,kg[:,0])

    def coords(self,j,x):
        if j in (2,3):
            q = self.v0(x if j==2 else 1-x)
            return q if j==2 else self.length-q, np.ones(len(x),dtype=bool)
        r = 1.12-.12*x if j==1 else 1+.12*x
        q = np.clip(1+WIDTH-r,0.,WIDTH)
        return q if j==1 else self.length-q, r<=1+WIDTH

    def radius(self,s):
        q = np.minimum(s,self.length-s)
        return np.where(q<WIDTH,1+WIDTH-q,self.rad(np.maximum(WIDTH,q)))

    def eval(self,s,u,h):
        out = np.empty((6,len(s),len(u),3))
        near = np.minimum(s,self.length-s)
        for j,mask in ((1,(s<=self.half)&(near<WIDTH)),(2,(s<=self.half)&(near>=WIDTH)),
                       (3,(s>self.half)&(near>=WIDTH)),(4,(s>self.half)&(near<WIDTH))):
            if not mask.any():
                continue
            if j in (1,4):
                r=1+WIDTH-near[mask]
                x=(1.12-r)/.12 if j==1 else (r-1)/.12
            else:
                v=self.s0(np.clip(near[mask],WIDTH,self.half))
                x=v if j==2 else 1-v
            x=np.clip(x,0.,1.)
            truth=self.f.six(j,x,u,float(h))
            g,ga,_=self.f.original.geometry(j,x,np.array([.241]))
            e=g[:,0,0,0]
            out[:,mask]=F.C.H.S.apply_radial(truth,1/np.sqrt(e),-ga[:,0,0,0]/e)
        return out


def knots(arc, n):
    if n%2 or n<14:
        raise ValueError('an even number of at least 14 primary spans is needed')
    # Two interior knots in the actually released flat collar and two on the
    # formerly overcurved first .045 of each inner return.
    near = np.r_[0., WIDTH/2, WIDTH, arc.v0(.025),arc.v0(.045),
                 np.linspace(arc.v0(.09),arc.half,n//2-4)]
    edges=np.unique(np.r_[near,arc.length-near])
    if len(edges)!=n+1:
        raise ArithmeticError('wrong number of clamped arclength intervals')
    return np.r_[np.zeros(5),edges,np.full(5,arc.length)]


def trig(u,m,d):
    k=np.arange(1,m+1)
    return np.column_stack((np.full(len(u),float(d==0)),np.cos(u[:,None]*k+d*np.pi/2)*k**d,
                            np.sin(u[:,None]*k+d*np.pi/2)*k**d))


def design(s,u,knot,m):
    nr=len(knot)-6
    spline=BSpline(knot,np.eye(nr)[:,3:-3],5)
    radial=[spline(s,i) for i in range(3)]
    angle=[trig(u,m,i) for i in range(3)]
    return [np.einsum('ri,uj->ruij',radial[a],angle[b]).reshape(len(s)*len(u),-1)
            for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


class Grid:
    direction=O.B.Grid.direction

    def __init__(self,arc,knot,t,n,k,offset,m):
        edges=np.unique(knot)
        interior=edges[:-1]+offset*np.diff(edges)
        s=np.unique(np.r_[edges,interior,arc.length*(np.arange(n)+offset)/n])
        self.nr=len(s);self.nu=k
        u=2*np.pi*(np.arange(k)+offset)/k
        self.A=design(s,u,knot,m)
        self.s=s;self.u=u
        self.f=np.repeat(arc.radius(s),k)
        near=np.minimum(s,arc.length-s)
        self.kg=np.repeat(np.where(near>=WIDTH,arc.gauss(np.maximum(near,WIDTH)),0.),k)
        self.sign=np.ones_like(self.kg)
        self.base=arc.eval(s,u,t*np.pi/3).reshape(6,-1,3)
        # Record the phase-zero orientation of any positive meridian component.
        # The complete original six-chart observer independently checks all components.
        pos=(self.kg.reshape(len(s),k)[:,0]>1e-10)
        if pos.any():
            runs=np.flatnonzero(np.diff(np.r_[False,pos,False].astype(int))).reshape(-1,2)
            for a,b in runs:
                p=arc.eval(s[(a+b-1)//2:(a+b-1)//2+1],u,0.)
                orient=np.sum(np.cross(p[1],p[2])*p[5],axis=-1)
                self.sign[a*k:b*k]=1. if np.median(orient)>=0 else -1.

    def values(self,c,full=False):
        z=self.base+np.stack([d@c for d in self.A])
        _,v,u,a,b,d=z
        J=np.stack((v,u),axis=1);I=J@J.swapaxes(1,2)
        n=np.cross(v,u);area=np.linalg.norm(n,axis=1)
        if area.min()<1e-8:
            raise ValueError('lost immersion')
        n/=area[:,None]
        flat=np.stack((I[:,0,0]-1,np.sqrt(2)*I[:,0,1]/self.f,I[:,1,1]/self.f**2-1),axis=1)
        ii=np.stack([np.sum(w*n,axis=1) for w in (a,b,b,d)],axis=1).reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(I))
        ev,Y=np.linalg.eigh(inv@ii@inv.swapaxes(1,2))
        err=(abs(flat[:,0]+flat[:,2])+np.hypot(flat[:,0]-flat[:,2],np.sqrt(2)*flat[:,1]))/2
        record=dict(gram=float(err.max()),curvature=float(abs(ev).max()),min_area=float(area.min()),
                    gram_s=float(self.s[err.argmax()//self.nu]),
                    curvature_s=float(self.s[abs(ev).max(axis=1).argmax()//self.nu]))
        pos=self.kg>1e-10
        signed=np.where(self.sign>0,ev[:,0],-ev[:,1])
        record['cone']=float(np.maximum(0.,self.kg[pos]/2.615-signed[pos]).max()) if pos.any() else 0.
        if full:
            return record,(z,n,flat,ev,inv.swapaxes(1,2)@Y,err,I)
        return record


def score(grids,c):
    r=[g.values(c) for g in grids]
    return np.array([max(z['gram'] for z in r),max(0.,max(z['curvature'] for z in r)-2.58,max(z['cone'] for z in r))])


def peak_direction(grids,c,obs,count):
    rows=[];vals=[]
    weight=np.maximum(obs,[.0005,.007])
    for g in grids:
        _,(z,n,flat,ev,Q,_,I)=g.values(c,True)
        _,v,u,a,b,d=z
        _,ds,du,dss,dsu,duu=g.A
        mat=np.stack((flat[:,0],flat[:,1]/np.sqrt(2),flat[:,1]/np.sqrt(2),flat[:,2]),axis=1).reshape(-1,2,2)
        mu,E=np.linalg.eigh(mat)
        for j,sg in ((0,-1.),(1,1.)):
            val=sg*mu[:,j];i=N.hot(val,g,count)
            a1=E[i,0,j];a2=E[i,1,j]/g.f[i]
            V=a1[:,None]*v[i]+a2[:,None]*u[i]
            A=a1[:,None]*ds[i]+a2[:,None]*du[i]
            rows.append((2*sg/weight[0])*A[:,:,None]*V[:,None,:]);vals.append(val[i]/weight[0])
            val=sg*ev[:,j]-2.58;i=N.hot(val,g,count)
            a1=Q[i,0,j];a2=Q[i,1,j]
            V=a1[:,None]*v[i]+a2[:,None]*u[i]
            U=a1[:,None]**2*a[i]+2*(a1*a2)[:,None]*b[i]+a2[:,None]**2*d[i]
            A=a1[:,None]*ds[i]+a2[:,None]*du[i]
            proj=np.linalg.solve(I[i],np.stack((v[i],u[i]),axis=1)@U[...,None])[...,0]
            B=a1[:,None]**2*dss[i]+2*(a1*a2)[:,None]*dsu[i]+a2[:,None]**2*duu[i]-proj[:,:1]*ds[i]-proj[:,1:]*du[i]
            rows.append((sg/weight[1])*(B[:,:,None]*n[i,None,:]-2*A[:,:,None]*(ev[i,j,None]*V)[:,None,:]))
            vals.append(val[i]/weight[1])
    R=np.concatenate(rows);v0=np.concatenate(vals)
    g=grids[0];_,ds,du,dss,dsu,duu=g.A;f=g.f[:,None]
    h=(ds.T@ds+(du/f).T@(du/f)+dss.T@dss+2*(dsu/f).T@(dsu/f)+(duu/f**2).T@(duu/f**2))/len(f)
    h.flat[::len(h)+1]+=1e-5
    m=len(v0)
    rays=cho_solve(cho_factor(h),R.transpose(1,0,2).reshape(len(h),-1)).reshape(len(h),m,3).transpose(1,0,2)
    A=R.reshape(m,-1)@rays.reshape(m,-1).T
    scale=np.maximum(np.max(abs(A),axis=0),1e-14);A/=scale
    p=linprog(np.r_[np.zeros(2*m),1.],A_ub=np.vstack((np.c_[A,-A,-np.ones(m)],np.r_[np.ones(2*m),0.])),
              b_ub=np.r_[-v0,2.5],bounds=[(0,None)]*(2*m)+[(None,None)],method='highs')
    if not p.success:raise RuntimeError(p.message)
    return np.einsum('i,ijk->jk',(p.x[:m]-p.x[m:2*m])/scale,rays)


def fit(args,base):
    arc=Inner(base);knot=knots(arc,args.spans)
    blocks=[]
    for t in np.linspace(0,1,args.phases):
        gs=[Grid(arc,knot,t,n,k,o,args.modes) for n,k,o in ((44,65,.294),(61,89,.718),(79,107,.481))]
        c=np.zeros((gs[0].A[0].shape[1],3))
        current=score(gs,c)
        start=current.copy()
        print(json.dumps(dict(stage='released-true-inner-initial',phase=float(t),score=start.tolist(),kg=float(gs[0].kg.max()))),flush=True)
        for it in range(args.steps):
            floor=np.maximum(current,[.001,.012])
            dirs=[peak_direction(gs,c,current,8+it%3*2)]+[gs[it%3 if it%3<2 else 0].direction(c,w) for w in (.035,.16,.55)]
            trials=[]
            for j,delta in enumerate(dirs):
                for alpha in (1.,.54,.27,.13,.06,.025,.009):
                    trial=c+alpha*delta
                    p=score(gs,trial)
                    trials.append((np.max(p/floor),p,trial,j,alpha))
            good=[q for q in trials if np.all(q[1]<=current+1e-12) and q[0]<max(current/floor)-1e-9]
            if not good:
                good=[q for q in trials if q[1][0]<current[0]-1e-7 and q[1][1]<max(.01,.99*start[1]) and q[1][1]<=current[1]+.002]
            if not good:break
            _,current,c,j,alpha=min(good,key=lambda q:q[0])
            print(json.dumps(dict(stage='released-inner-true-world-step',phase=float(t),step=it+1,ray=j,alpha=alpha,score=current.tolist())),flush=True)
        del gs
        obs=Grid(arc,knot,t,101,149,.859,args.modes).values(c)
        print(json.dumps(dict(stage='released-inner-fourth-grid',phase=float(t),independent=obs)),flush=True)
        blocks.append(c)
    np.savez_compressed(args.out,coeff=np.stack(blocks),spans=args.spans,modes=args.modes,
                        source=F.C.sha(__file__),base=base.physical,metric=base.original.metric_id)


class Family:
    def __init__(self,base,outer,inner):
        self.base=O.Family(base,outer)
        with np.load(inner,allow_pickle=False) as f:
            if str(f['source'])!=F.C.sha(__file__) or str(f['base'])!=self.base.physical or str(f['metric'])!=self.base.original.metric_id:
                raise ValueError('inner field or fixed metric mismatch')
            self.c=f['coeff'];self.n=int(f['spans']);self.modes=int(f['modes'])
        self.original=self.base.original;self.m=self.base.m;self.rb=self.base.rb
        self.flat,self.rf,self.bs,self.width=self.m.flat,self.m.rf,self.m.bs,self.m.width
        self.arc=Inner(self.base)
        knot=knots(self.arc,self.n);n=len(knot)-6
        self.spl=BSpline(knot,np.eye(n)[:,3:-3],5)
        self.identity=dict(parent=self.base.physical,metric=self.original.metric_id,inner_source=F.C.sha(__file__),
                           archive=F.C.sha(inner),upper_to_lower_full_world=True,protected_rmin=1+WIDTH)
        self.physical=F.C.H.S.identity(self.identity)

    @lru_cache(maxsize=64)
    def time(self,h):
        t=h/(np.pi/3);nodes=np.linspace(0.,1.,len(self.c))
        if np.min(abs(nodes-t))<2e-14:return self.c[np.argmin(abs(nodes-t))]
        w=np.array([(-1)**j*comb(len(nodes)-1,j) for j in range(len(nodes))])/(t-nodes)
        return np.tensordot(w/w.sum(),self.c,axes=1)

    def six(self,j,x,u,h=0.):
        out=self.base.six(j,x,u,h)
        if j not in (1,2,3,4):return out
        x=np.asarray(x);u=np.asarray(u);s,mask=self.arc.coords(j,x)
        if not mask.any():return out
        z=self.time(float(h)).reshape(self.spl.c.shape[1],2*self.modes+1,3)
        src=[np.einsum('ri,iuc->ruc',self.spl(s[mask],a),np.einsum('uk,ikc->iuc',trig(u,self.modes,b),z))
             for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        g,ga,_=self.original.geometry(j,x[mask],np.array([.541]))
        ds=np.sqrt(g[:,0,0,0])
        out[:,mask]+=F.C.H.S.apply_radial(np.stack(src),ds,ds*ga[:,0,0,0])
        return out


def load_family(collar,outer,inner):
    return Family(collar,outer,inner)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('collar',type=Path);p.add_argument('outer',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--replay',action='store_true');p.add_argument('--spans',type=int,default=20)
    p.add_argument('--modes',type=int,default=8);p.add_argument('--phases',type=int,default=3);p.add_argument('--steps',type=int,default=10)
    a=p.parse_args()
    if a.replay:replay(F.load_family(a.collar),a.outer)
    parent=O.Family(a.collar,a.outer)
    fit(a,parent)
    f=Family(a.collar,a.outer,a.out)
    print(json.dumps(dict(stage='complete-R446-released-inner-closed-family',physical=f.physical,identity=f.identity,
                          seals=F.C.H.H.checks(f),samples=F.C.H.phase_score(f,67,137,13))),flush=True)
