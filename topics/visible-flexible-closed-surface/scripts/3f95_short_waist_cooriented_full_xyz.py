"""Unrestricted world XYZ on the cooriented 13b7 waist, with the original R395 target."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsmr


def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=importlib.util.module_from_spec(spec);spec.loader.exec_module(out);return out


J=mod('3f95_short_waist_complete_metric_jets')
C=mod('3f95_strong_waist_cooriented_full_seed')
A=J.A
def sha(c):return hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest()


def material(s,c,parent):
    u=np.arange(6)*np.pi/3
    co=s.bs(.5)@c.reshape(s.nr,-1)
    pts=[]
    for h in (0.,np.pi/3):
        angle=A.J.fs(u-h,s.ks,0)
        cs,sn=np.cos(h),np.sin(h)
        rot=np.array([[cs,sn,0],[-sn,cs,0],[0,0,1.]])
        pts.append(parent.six(0,[0.],u,h)[0][0]+angle@co.reshape(s.nu,3)@rot)
    X,Y=pts
    def rms(z):return np.sqrt(np.mean(np.sum((z-z.mean(axis=0))**2,axis=-1)))
    bound=max(abs(rms(X[list(keys)])-rms(Y[list(keys)])) for keys in itertools.combinations(range(6),3))
    # Proper Kabsch on centered poses; any orientation reversal is excluded by two stationary complete radius-one rings.
    X=X-X.mean(axis=0);Y=Y-Y.mean(axis=0);l,w,r=np.linalg.svd(X.T@Y/6)
    proper=np.sqrt(max(0.,np.mean(np.sum(X*X+Y*Y,axis=-1))-2*(w[0]+w[1]+np.linalg.det(l@r)*w[2])))
    return max(bound,min(2.,proper))


class Grid(A.Grid):
    def __init__(self,S,parent,ns,nu,off,geometry=False):
        self.S=S;self.B=[];self.init=[];self.labels=[];self.block=[]
        self.u=(np.arange(nu)+off)*2*np.pi/nu
        E=[];G=[]
        for j in (5,0,1,4):
            if j in (1,4):
                n=max(10,ns//3);f=(np.arange(n)+off)/n*S.core/parent.flat
                t=f if j==1 else 1-f
            else:
                t=(np.arange(ns)+off)/ns
                if geometry:
                    v=np.array([0.,.025,.045,.075,.105,.15,.209,.21,.212,.706,.76,.806,.85,.906,1.])
                    t=np.unique(np.r_[t,v if j==5 else 1-v])
            field=parent.six(j,t,self.u)
            self.init.append([z.reshape(-1,3) for z in field])
            e,g=parent.target(j,t);E.extend(np.repeat(e,nu));G.extend(np.repeat(g,nu))
            rr=S.factors(j,t);ub=[csr_matrix(A.J.fs(self.u,S.ks,b)) for b in range(3)]
            self.B.append([(rr[a],ub[b]) for a,b in J.JET])
            tv,uv=np.meshgrid(t,self.u,indexing='ij')
            self.labels+=list(zip(np.full(tv.size,j,dtype=int).tolist(),tv.ravel().tolist(),uv.ravel().tolist()))
            self.block.append((j,t))
        self.B=[A.tensor.Maps(x) for x in zip(*self.B,strict=True)]
        self.init=[np.concatenate(v) for v in zip(*self.init,strict=True)]
        self.l=1/np.sqrt(E);self.m=1/np.sqrt(G);self.b=np.zeros_like(self.l)

    def tube(self,c):
        P,V,U=[a+b@c for a,b in zip(self.init[:3],self.B[:3],strict=True)]
        N=np.cross(U,V);N/=np.linalg.norm(N,axis=-1)[:,None]
        r=np.linalg.norm(P[:,:2],axis=-1);a=.8625
        nxy=np.sum(P[:,:2]*N[:,:2],axis=-1)
        support=np.sum(P*N,axis=-1)-a*nxy/r
        cross=P[:,0]*N[:,1]-P[:,1]*N[:,0]
        return dict(support=float(support.min()),offset=float(np.max(a*cross**2/(r-.370)**3)),rho=float(r.min()))


def run(o):
    parent=C.Outer();reference=J.Waist()
    s=J.Eq.space(A,parent,o.spans,np.arange(1,o.degree+1),3)
    # Only the coordinate q(t) of the original R395 arc enters this tensor, also on the new parent.
    def factors(j,t):
        t=np.asarray(t)
        if j==5:x=s.arc.length(j,t)-s.arc.edges[5]+s.core
        elif j==0:x=s.arc.length(j,t)+s.L/2
        elif j==4:x=parent.flat*t-(parent.ri-1)
        elif j==1:x=s.L-s.core+parent.flat*t
        else:return [csr_matrix((len(t),s.nr)) for _ in range(3)]
        _,_,_,_,rt,zt,_,_,rtt,ztt,_,_=reference._data(j,t)
        speed=np.hypot(rt,zt);sp=(rt*rtt+zt*ztt)/speed
        active=(x>=0)&(x<=s.L);q=np.clip(x/s.L,0,1)
        b,b1,b2=[s.bs(q,k) for k in range(3)]
        return [csr_matrix(active[:,None]*z) for z in (b,b1*(speed/s.L)[:,None],
                               b2*(speed/s.L)[:,None]**2+b1*(sp/s.L)[:,None])]
    s.factors=factors
    grids=[Grid(s,parent,o.rad+dr,o.angles+du,off,k==2) for k,(dr,du,off) in enumerate(((0,0,.27),(9,18,.71),(17,31,.14)))]
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as f:
            if str(f['physical_parent'])!='13b7ec9a' or f['target'].item()!='R395-original-angular-mean':
                raise ValueError('different fixed family')
        c=J.Eq.load(o.warm,s)
    else:c=np.zeros((s.nr*s.nu,3))
    def obs(c):return [g.evaluate(c) for g in grids]
    def saved():np.savez(o.out,c=c,ks=s.ks,spans=s.spans,equator_multiplicity=3,eps=parent.eps,roots=parent.bs,
                         physical_parent='13b7ec9a',target='R395-original-angular-mean')
    o.out.parent.mkdir(parents=True,exist_ok=True)
    starts=obs(c);print(json.dumps(dict(stage='start',grids=starts,material=material(s,c,parent),tube=grids[-1].tube(c))),flush=True)
    accepted=0
    for step in range(o.steps):
        old=obs(c);score=max(a['peak'] for a in old)
        tr=grids[step%2];row,res,v,u,peak=tr.evaluate(c,True)
        best=None;denied={};ray=[]
        for weight,reg,iterations in ((22,.018,240),(100,.065,280),(6,.17,240),(160,.55,280)):
            op,sw,scale=tr.operator(v,u,1+weight*(peak/row['peak'])**4,reg)
            sol=lsmr(op,np.r_[-(sw[:,None]*res).ravel(),np.zeros(c.size)],atol=3e-9,btol=3e-9,maxiter=iterations)
            dc=sol[0].reshape(c.shape)*scale[:,None];trial=obs(c+dc)
            ray.append([sol[1],sol[2],float(sol[3]),max(v['peak'] for v in trial),max(v['K'] for v in trial)])
            for alpha in (1.,.6,.34,.18,.09,.04,.02,.01,.005):
                y=c+alpha*dc;rows=trial if alpha==1 else obs(y);pk=max(r['peak'] for r in rows)
                reason=None
                if pk>=score or any(r['peak']>=before['peak'] for r,before in zip(rows,old)):reason='gram'
                elif max(r['K'] for r in rows)>=1/.370:reason='curvature'
                elif max(r['rmax'] for r in rows)>=1.84999:reason='diameter'
                else:
                    tube=grids[-1].tube(y);delta=material(s,y,parent)
                    if tube['support']<=.370 or tube['offset']>=2 or tube['rho']<=.370:reason='normal'
                    elif delta<=.185:reason='material'
                if reason:
                    denied[reason]=denied.get(reason,0)+1;continue
                if best is None or pk<best[0]:best=pk,y,rows,tube,delta,alpha
            if best:break
        if not best:
            print(json.dumps(dict(stage='no_new_field',rays=ray,denied=denied)),flush=True);break
        pk,c,rows,tube,delta,alpha=best;accepted+=1;saved()
        print(json.dumps(dict(stage='accepted',n=accepted,field=sha(c),alpha=alpha,grids=rows,tube=tube,material=delta,rays=ray)),flush=True)
    saved()
    print(json.dumps(dict(stage='final',physical_parent='13b7ec9a',field=sha(c),target='R395-original-angular-mean',
                          accepted=accepted,grids=obs(c),tube=grids[-1].tube(c),material=material(s,c,parent))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--spans',type=int,default=16);p.add_argument('--degree',type=int,default=13)
    p.add_argument('--rad',type=int,default=33);p.add_argument('--angles',type=int,default=74)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--warm',type=Path);p.add_argument('--out',type=Path,required=True)
    run(p.parse_args())
