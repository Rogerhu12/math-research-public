"""C3 spatial phases and five independent time columns, with a constrained joint-peak fit."""
import argparse
from copy import copy
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

C=importlib.import_module('2026-12-02-2f975-fixed-c3-two-angular-phases')
L=importlib.import_module('2026-12-02-2f975-fixed-localized-minimax')
T,G,D,A,S=C.T,C.G,C.D,C.A,C.S

def weights(h):
    return np.array((1.,np.cos(3*h),np.sin(3*h),np.cos(6*h),np.sin(6*h)))

def harmonics(phy,u,k):
    return C.Modes(phy,0.).angular(u,k)[:,:2*phy.n-1]

def mix(c,h):
    return np.einsum('t,trm->rm',weights(h),c)

class Family:
    def __init__(self,base,n,k,c):
        self.base=base;self.original=base.original;self.m=base.m
        self.s,self.phy,self.ix=T.space(base,n,k);self.c=c;self.metric_id=base.metric_id
        if c.shape!=(5,int(self.ix.sum()),2*self.phy.n-1):raise ValueError('five C3 time fibers required')
        self.physical=S.key(dict(parent=base.physical,metric=base.metric_id,source=S.sha(__file__),
            controls=hashlib.sha256(c.tobytes()).hexdigest(),spans=n,degree=k))
    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.array(x,float));u=np.atleast_1d(np.array(u,float))
        y=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return y
        rb=T.radial(self.s,self.ix,self.base,j,x);c=mix(self.c,h)
        for i,(a,b) in enumerate(A.W.JET):
            y[i]+=np.einsum('ri,ik,ukd->rud',rb[a],c,harmonics(self.phy,u-h,b),optimize=True)@T.rot(h)
        return y
    def metric(self,j,x,u):return self.base.metric(j,x,u)

def load(native,rf,over,path):
    with np.load(path,allow_pickle=False) as z:
        f=Family(S.Family(native,rf,over,float(z['k'])),int(z['spans']),int(z['degree']),z['c'])
        if f.physical!=str(z['physical']) or f.metric_id!=str(z['metric']):raise ValueError('foreign time tensor')
    return f

def install(grid,c):
    grid.records=[(j,t,rb,np.stack([base[...,i,:]+np.einsum('rk,ukd->rud',rbc@c,grid.harm[b],optimize=True)
            for i,(rbc,b) in enumerate([(rb[a],b) for a,b in A.W.JET])],axis=-2),E,gg)
            for j,t,rb,base,E,gg in grid.records]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','previous','out'):p.add_argument(n,type=Path)
    p.add_argument('--steps',type=int,default=4);p.add_argument('--damping',type=float,default=4e-7)
    p.add_argument('--restart',action='store_true');a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    old=(load if a.restart else C.load)(a.native,a.reference,a.overlay,a.previous)
    base=old.base;s,phy,ix=old.s,old.phy,old.ix;n=2*phy.n-1
    c=old.c.copy() if a.restart else np.stack(np.split(old.c,2,axis=1)+[np.zeros((int(ix.sum()),n)) for i in range(3)])
    zero=np.zeros_like(c[0])
    specs=[(256,103,0.,0.,False),(256,106,.5,0.,False),(268,109,.217,0.,False),
      (521,129,.7291,0.,False),(601,143,.3511,0.,False),(757,157,.417,0.,False),
      (257,108,.411,np.pi/9,True),(287,107,.333,np.pi/6,True),(311,119,.283,np.pi/3,True),
      (369,127,.619,np.pi/14,True),(411,137,.517,0.,True),(313,113,.862,5*np.pi/18,True),
      (383,131,.118,np.pi/18,True),(339,121,.781,2*np.pi/9,True)]
    grids=[];hs=[s0[3] for s0 in specs]
    for sp in specs:
        g=T.grid(base,s,phy,ix,*sp)
        g.harm=[harmonics(phy,g.u,k) for k in range(3)];install(g,mix(c,sp[3]));grids.append(g)
    phase=[0.,np.pi/9,np.pi/6,np.pi/3,np.pi/18,2*np.pi/9]
    guards=[C.band(base,s,phy,ix,h,9,119) for h in phase]
    holds=[C.band(base,s,phy,ix,h,17,227) for h in phase]
    for group in (guards,holds):
        for b,h in zip(group,phase):
            b.blocks=[(rb,[az[:,:n] for az in hh],base0) for rb,hh,base0 in b.blocks]
    def low(y):return min(v for b,h in zip(holds,phase,strict=True) for v in b.data(mix(y,h)))
    def metrics(y):return [g.score(mix(y,h))[0] for g,h in zip(grids,hs,strict=True)]
    rows=metrics(0*c);initial=low(c)
    emit=lambda st,**kw:print(json.dumps(dict(stage=st,**kw)),flush=True)
    emit('start',parent=old.physical,metric=base.metric_id,controls=c.size,peak=max(r['peak'] for r in rows),low=initial,specs=specs)
    for step in range(1,a.steps+1):
        peak=max(r['peak'] for r in rows)
        directions=[]
        for order in range(5):
            subset=[]
            for i in (0,6,7,8,9,11,12,13):
                wt=weights(hs[i])[order]
                if abs(wt)<1e-10:continue
                g=copy(grids[i]);g.harm=[y*wt for y in g.harm]
                subset.append(g)
            op=D.System(subset,zero,4.,a.damping)
            d,info=op.solve_banded();del op
            # Distinct inner/outer changes on either side of the equator.
            nr=len(d)
            for side in (slice(0,nr//2),slice(nr//2,None)):
                for window in (np.ones(nr),np.linspace(0.,1.,nr) if side.start==0 else np.linspace(1.,0.,nr)):
                    x=np.zeros_like(c);x[order,side]=d[side]*window[side,None]
                    norm=np.max(abs(x))
                    if norm>1e-16:directions.append(x*(1e-4/norm))
        pool=np.array(directions)
        pp=[np.einsum('t,dtrm->drm',weights(h),pool) for h in hs]
        cuts=[];rhs=[];ng=len(pool)
        for g,dirs in zip(grids,pp,strict=True):
            v,cs=L.contacts(g,zero,dirs,peak)
            if cs:
                vals=np.array([q[0] for q in cs]);jac=np.stack([q[1] for q in cs])
                cuts.append(np.column_stack((jac,-np.ones(len(vals)))));rhs.append(-vals)
            gap,J=G.curvature_constraints([g],zero,2.6995)
            if len(gap):
                dd=J@dirs.reshape(ng,-1).T
                cuts.append(np.column_stack((-dd,np.zeros(len(gap)))));rhs.append(gap)
        floor=min(.00020,.88*low(c))
        for g,h in zip(guards,phase,strict=True):
            _,vals,J=g.data(mix(c,h),True)
            dd=J@np.einsum('t,dtrm->drm',weights(h),pool).reshape(ng,-1).T
            cuts.append(np.column_stack((-dd,np.zeros(len(vals)))));rhs.append(vals-floor)
        AA=np.concatenate(cuts);bb=np.concatenate(rhs);best=None
        for trust in (.25,.7,1.8,4.):
            res=linprog(np.r_[np.zeros(ng),1.],A_ub=AA,b_ub=bb,bounds=[(-trust,trust)]*ng+[(0,None)],
                 method='highs',options={'threads':1})
            if not res.success:continue
            d=np.einsum('i,itrm->trm',res.x[:-1],pool)
            for alpha in (1.,.6,.3,.14,.06,.025,.01,.004):
                dc=d*alpha;lo=low(c+dc)
                if lo<floor:continue
                rr=[]
                for g,h in zip(grids,hs,strict=True):
                    row=g.score(mix(dc,h))[0]
                    if row['peak']>=peak or row['K']>=2.7 or row['support']<=.370 or row['offset']>=1.8 or row['rho']<=.4 or row['D']>=3.70:break
                    rr.append(row)
                if len(rr)!=len(grids):continue
                val=max(x['peak'] for x in rr)
                if best is None or val<best[0]:best=val,dc,rr,lo,alpha,trust,res.fun
                break
        if best is None:emit('stop',step=step,peak=peak,low=low(c));break
        peak,dc,rows,lo,alpha,trust,pred=best;c+=dc
        for g,h in zip(grids,hs,strict=True):install(g,mix(dc,h))
        f=Family(base,s.spans,phy.n-1,c)
        path=a.out/f'step-{step}.npz';tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,c=c,spans=s.spans,degree=phy.n-1,k=base.k,metric=f.metric_id,physical=f.physical);tmp.replace(path)
        emit('accepted',step=step,peak=peak,low=lo,archive=S.sha(path),physical=f.physical,
            amplitudes=np.max(abs(c),axis=(1,2)).tolist(),directions=ng,rows=rows,alpha=alpha,trust=trust,pred=pred)
if __name__=='__main__':main()
