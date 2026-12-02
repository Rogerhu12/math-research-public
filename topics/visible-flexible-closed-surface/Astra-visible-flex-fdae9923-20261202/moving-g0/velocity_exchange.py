"""Sparse support-plane exchange for the affine, full-metric initial-strain minimax problem."""
import argparse
from pathlib import Path
import hashlib
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from accurate_shell import AccurateShell
from cuff_velocity_traces import Trace
from lifted_velocity import LiftedGrid

def support(g,x):
    r=g.force+g.jvp(x);a,b,d=np.moveaxis(r,-1,0);b=b/np.sqrt(2);av=(a+d)/2
    th=.5*np.arctan2(2*b,a-d);cs=np.cos(th);sn=np.sin(th);sig=np.where(av>=0,1.,-1.)
    cc=np.where(av>=0,cs,-sn);ss=np.where(av>=0,sn,cs)
    return abs(av)+np.hypot((a-d)/2,b),sig,cc,ss

def witness(grids,x,limit):
    group={};peaks=[]
    for gi,g in enumerate(grids):
        norm,sg,co,si=support(g,x);peaks.append(float(norm.max()))
        # Keep distinct physical sectors. Rotation by 2pi/3 is exact for the position, velocity and tensor.
        for iy,y in enumerate(g.y):
            for iu in np.argpartition(norm[iy],-min(len(g.u),24))[-min(len(g.u),24):]:
                slot=(int(y*180),int((g.u[iu]%(2*np.pi/3))*24))
                rec=(float(norm[iy,iu]),gi,iy,int(iu),float(sg[iy,iu]),float(co[iy,iu]),float(si[iy,iu]))
                if slot not in group or rec>group[slot]:group[slot]=rec
    return sorted(group.values(),reverse=True)[:limit],peaks

def sparse_row(g,iy,iu,sign,c,s):
    T=c*g.P[iy,iu]+s*g.Q[iy,iu];dy=2*sign*c*g.beta[iy,iu];du=2*sign*(s*g.gamma[iy,iu]-c*g.beta[iy,iu]*g.alpha[iy,iu])
    q=np.outer(g.B[1][iy],dy*(g.A[0][iu]@T))+np.outer(g.B[0][iy],du*(g.A[1][iu]@T))
    return csr_matrix(q[g.mask][None,:])

def embed(raw,g):
    from collections import Counter
    old=BSpline_7(raw)
    for u,n in (Counter(g.knots)-Counter(old.t)).items():old=old.insert_knot(u,n)
    if not np.array_equal(old.t,g.knots):raise ValueError('non-nested radial space')
    desc=[tuple(k) for k in raw['desc']];cols=[g.desc.index(k) for k in desc]
    x=np.zeros(g.shape[1:]);x[:,cols]=old.c[5:-5];assert np.all(x[~g.mask]==0)
    return x
def BSpline_7(raw):
    from scipy.interpolate import BSpline
    return BSpline(raw['knots'],np.pad(raw['coeff'],((5,5),(0,0))),7)

def run(a):
    shell=AccurateShell(a.source,a.parent,768);raw=np.load(a.initial);tr=Trace(shell,int(raw['trace_order']));widths=tuple(raw['widths'])
    rules=[(53,57,.37,.19),(71,66,.61,.29),(93,81,.43,.71),(137,108,.28,.67),(181,147,.62,.83)]
    grids=[]
    for ny,nu,sy,su in rules:
        tails=np.geomspace(1e-5,.099,18)+(sy-.37)*3e-6;yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.,tails,1-tails]);uu=2*np.pi*(np.arange(nu)+su)/nu
        grids.append(LiftedGrid(shell,yy,uu,a.spans,a.modes,tr,widths))
    train=grids[:4];g=grids[0];x=embed(raw,g);mask=g.mask;n=int(mask.sum())
    freq=np.array([k[0] for k in g.desc]);trust=np.broadcast_to(a.trust/(1+freq[None,:]/9),mask.shape)[mask].copy()
    for step in range(a.steps):
        active,peaks=witness(train,x,a.keep);floor=max(peaks);oldobs=[q.observe(x) for q in grids]
        print('origin',step,'variables',n,'peaks',[q['peak'] for q in oldobs],'c2',[q['C2'] for q in oldobs],flush=True)
        pts=active;at=x.copy();cut=[];rhs=[];chosen=None
        for inner in range(a.rounds):
            for val,k,iy,iu,sg,cc,ss in pts:
                row=sparse_row(train[k],iy,iu,sg,cc,ss)
                const=val-(row@(at-x)[mask])[0];cut.append(row.multiply(trust));rhs.append(-const)
            mat=hstack((vstack(cut),csr_matrix(-np.ones((len(cut),1)))),format='csr')
            fit=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=rhs,bounds=[(-1,1)]*n+[(0.,None)],method='highs',
                        options={'threads':1,'parallel':False})
            if not fit.success:print('LP',fit.message,flush=True);break
            dx=np.zeros_like(x);dx[mask]=trust*fit.x[:-1];at=x+dx;pts,p=witness(train,at,a.add)
            print('exchange',inner+1,len(cut),'restricted_lower',fit.fun,'true',max(p),flush=True)
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                test=x+alpha*dx;ob=[h.observe(test) for h in grids]
                if max(o['peak'] for o in ob[:4])<floor and max(o['C2'] for o in ob)<=a.c2:
                    score=max(o['peak'] for o in ob[:4])
                    if chosen is None or score<chosen[0]:chosen=(score,test,alpha,ob)
                    break
        if chosen is None:print('no accepted candidate',flush=True);break
        floor,x,alpha,ob=chosen
        print('accepted',step+1,alpha,'peak',[r['peak'] for r in ob],'C2',[r['C2'] for r in ob],'sha',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),flush=True)
        np.savez(a.output,coeff=x,knots=g.knots,desc=g.desc,widths=raw['widths'],trace_order=raw['trace_order'],degree=7)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--initial',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--spans',type=int,default=48);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--trust',type=float,default=.0004);p.add_argument('--steps',type=int,default=2);p.add_argument('--rounds',type=int,default=3)
    p.add_argument('--keep',type=int,default=210);p.add_argument('--add',type=int,default=75);p.add_argument('--c2',type=float,default=13.)
    run(p.parse_args())
