"""Physical axial repair of both curved R436 latitudes with the two exact flat caps retained."""
from copy import copy
import argparse
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

L=importlib.import_module('2026-12-02-2f975-fixed-localized-minimax')
A=L.A
RF=importlib.import_module('3f95_strong_waist_rich_revolution_family')
MAT=importlib.import_module('3f95_strong_waist_rich_revolution_material')

class CurvedFamily:
    def __init__(self,native,ref,overlay):
        self.real=RF.Family(native,ref,overlay)
        self.original=self.real.original;self.m=self.original.m
        self.field=self.real.c;self.field_id=self.real.physical;self.metric_id=self.original.metric_id
    def _data(self,j,x):return self.original._data(j,x)
    def _jets(self,j,x,u,h,unused,marks):return self.real.jets(j,x,u,h)

def overlay_space(f):
    s=copy(f.real.s);d=f.real.base.cap-1.02
    s.m=copy(s.m);s.m.ri+=d;s.core-=d;s.L-=2*d
    return s
EZ=np.array([0.,0.,1.])
def sv(xs):
    return np.stack(xs,axis=-1)
def ray(B,p,q):
    return B[...,0]*p*p+2*B[...,1]*p*q+B[...,2]*q*q
def mineig(B):
    return (B[...,0]+B[...,2])/2-np.hypot((B[...,0]-B[...,2])/2,B[...,1])
def emit(stage,**d):
    print(json.dumps(dict(stage=stage,**d),allow_nan=False),flush=True)

def chart(F,s,j,x,nt):
    q=A.qpos(s,j,x)
    U=np.pi/3*np.arange(nt+1)/nt
    Y=F._jets(j,x,U,0.,F.field,False)
    _,V,W,VV,VW,WW=np.moveaxis(Y,-2,0)
    n=-np.cross(V,W)
    area=np.linalg.norm(n,axis=-1)
    m=-np.cross(EZ,W)
    # Positive diagonal change of tangent frame, frozen for the affine LMI.
    e=A.dd(V,V);g=A.dd(W,W)
    den=sv((e,np.sqrt(e*g),g))*area[...,None]
    B=sv((A.dd(n,VV),A.dd(n,VW),A.dd(n,WW)))/den
    B1=sv((A.dd(m,VV),A.dd(m,VW),A.dd(m,WW)))/den
    B2=np.zeros_like(B);B2[...,0]=n[...,2]/den[...,0]
    data=F._data(j,x)
    vx=np.hypot(data[4],data[5])
    acceleration=(data[4]*data[8]+data[5]*data[9])/vx
    rows=s.bs(q,1)*vx[:,None]/s.L
    rr=s.bs(q,2)*(vx[:,None]/s.L)**2+s.bs(q,1)*acceleration[:,None]/s.L
    P=sv((A.dd(V[...,:2],V[...,:2]),A.dd(V[...,:2],W[...,:2]),A.dd(W[...,:2],W[...,:2])))
    cap=P*np.abs(n[...,2,None])/den
    return B,B1,B2,rows,rr,q,cap

def system(F,s,j,vs,nt):
    w=5 if j==4 else 0
    x=vs if w==5 else 1-vs
    return chart(F,s,w,x,nt)[:6]

def solve_ring(F,s,j,vs,nt,margin,sign):
    B,B1,B2,R,T,q=system(F,s,j,vs,nt)
    lo=max(0.,q.min()-.037);hi=min(1.,q.max()+.037)
    knots=s.bs.t
    active=(knots[3:3+s.nr]>=lo-1e-15)&(knots[9:9+s.nr]<=hi+1e-15)
    idx=np.flatnonzero(active)
    if len(idx)<3:raise ValueError('too little native support')
    R,T=R[:,idx],T[:,idx]
    walls=[]
    for w in ((4,5) if j==4 else (1,0)):
        xs=np.linspace(0.,1.,501)
        qq=A.qpos(s,w,xs)
        keep=(qq>lo)&(qq<hi)
        if not keep.any():continue
        b,d,h,dr,dd,_,cap=chart(F,s,w,xs[keep],96)
        walls.append((b,d,h,dr[:,idx],dd[:,idx],2.64*cap))
    # Scale native z coefficients in mm. On the entire affected interval put
    # a sampled curvature budget on the axial displacement and minimize slope.
    qc=np.linspace(lo,hi,max(80,int(4096*(hi-lo))+1))
    H=s.bs(qc,1)[:,idx]*(.001/s.L)
    K=s.bs(qc,2)[:,idx]*(.001/s.L**2)
    constraints=[np.column_stack([H,-np.ones(len(H))]),np.column_stack([-H,-np.ones(len(H))]),
                 np.column_stack([K,np.zeros(len(K))]),np.column_stack([-K,np.zeros(len(K))])]
    lim=[np.zeros(len(H)),np.zeros(len(H)),np.full(len(K),2.32),np.full(len(K),2.32)]
    cost=np.r_[np.zeros(len(idx)),1.]
    # M(t) is affine at every theta. Each violated minimum-eigenvector gives
    # an exact separating half-space for the finite family of 2x2 LMIs.
    def cuts(i,k,p,z):
        bb=ray(B[i,k],p,z);d=ray(B1[i,k],p,z);dd=ray(B2[i,k],p,z)
        co=.001*(d[:,None]*R[i]+dd[:,None]*T[i])
        constraints.append(np.column_stack([-sign*co,np.zeros(len(i))]))
        lim.append(sign*bb-margin)
    all_i,all_k=np.indices(B.shape[:2])
    for phi in (0.,np.pi/4,np.pi/2,3*np.pi/4):
        pick=(all_k%8==0)
        cuts(all_i[pick],all_k[pick],np.cos(phi),np.sin(phi))
    for count in range(48):
        lp=linprog(cost,A_ub=np.vstack(constraints),b_ub=np.concatenate(lim),
                   bounds=[(-30,30)]*len(idx)+[(0,.45)],method='highs',options={'threads':1})
        if not lp.success:return None
        z=.001*lp.x[:-1]
        new=sign*(B+B1*(R@z)[:,None,None]+B2*(T@z)[:,None,None])
        lam=mineig(new)
        bad=False
        for ba,d1,d2,rr,tt,cap in walls:
            now=ba+d1*(rr@z)[:,None,None]+d2*(tt@z)[:,None,None]
            for sg in (-1,1):
                P=cap-sg*now;mv=mineig(P)
                if mv.min()>=-2e-7:continue
                bad=True
                ii,kk=np.unravel_index(np.argsort(mv.ravel())[:24],mv.shape)
                mask=mv[ii,kk]<-2e-7;ii,kk=ii[mask],kk[mask]
                phi=np.arctan2(2*P[ii,kk,1],P[ii,kk,0]-P[ii,kk,2])/2+np.pi/2
                co,si=np.cos(phi),np.sin(phi)
                d=ray(d1[ii,kk],co,si);dd=ray(d2[ii,kk],co,si)
                x=.001*(d[:,None]*rr[ii]+dd[:,None]*tt[ii])
                constraints.append(np.column_stack((sg*x,np.zeros(len(ii)))))
                lim.append(ray(cap[ii,kk]-sg*ba[ii,kk],co,si))
        if lam.min()>=margin-1e-7 and not bad:
            out=np.zeros(s.nr);out[idx]=z
            return out,dict(chart=(5 if j==4 else 0),sign=sign,min_normalized_II=float(lam.min()),
                    before_signed_min=float(mineig(sign*B).min()),speed=float(lp.fun),
                    support=[float(lo),float(hi)],controls=len(idx),lmi_passes=count+1)
        if lam.min()>=margin-1e-7:continue
        ij=np.argsort(lam.ravel())[:64];i,k=np.unravel_index(ij,lam.shape)
        mask=lam[i,k]<margin-1e-7;i,k=i[mask],k[mask]
        phi=np.arctan2(2*new[i,k,1],new[i,k,0]-new[i,k,2])/2+np.pi/2
        cuts(i,k,np.cos(phi),np.sin(phi))
    return None

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('native',type=Path);p.add_argument('parent',type=Path);p.add_argument('reference',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--range',nargs=2,type=float,default=[.023,.027]);p.add_argument('--rings',type=int,default=9)
    p.add_argument('--margin',type=float,default=.002);p.add_argument('--angles',type=int,default=192)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    F=CurvedFamily(a.native,a.reference,a.parent)
    if F.metric_id!='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d':raise ValueError('fixed reference')
    if hashlib.sha256(a.parent.read_bytes()).hexdigest()!='b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8':raise ValueError('requires original R436 child')
    s=overlay_space(F);phy=A.N.Physical(F.real.s)
    c=A.unpack(phy,np.load(a.parent)['c'])
    if np.max(abs(s.bs(.5)))<=0:raise ValueError('foreign overlay')
    vs=np.linspace(*a.range,a.rings);choices=[]
    for j in (4,1):
        trials=[]
        for sign in (-1,1):
            ans=solve_ring(F,s,j,vs,a.angles,a.margin,sign)
            emit('axis-collar-choice',chart=(5 if j==4 else 0),sign=sign,metrics=None if ans is None else ans[1])
            if ans is not None:trials.append(ans)
        if not trials:raise RuntimeError(('no compatible sign within curvature/slope budgets',j))
        choices.append(trials)
    grids=[RF.P.Grid(F.real.base,F.real.s,phy,r,k,h) for r,k,h in
           [(256,103,0.),(256,106,.5),(268,109,.217),(521,129,.7291),(601,143,.3511),(757,157,.417)]]
    emit('axial-start',parent=F.field_id,reference=F.metric_id,rows=[g.score(c)[0] for g in grids])
    best=None
    for l in choices[0]:
        for r in choices[1]:
            y=c.copy();y[:,0]+=l[0]+r[0]
            rows=[g.score(y)[0] for g in grids]
            if any(v['K']>=2.700 or v['rho']<=.4 or v['D']>=3.70 or v['support']<=.370 or v['offset']>=1.8 for v in rows):
                emit('axial-reject-geometry',signs=[l[1]['sign'],r[1]['sign']],rows=rows);continue
            peak=max(x['peak'] for x in rows)
            if best is None or peak<best[0]:best=peak,y,[l[1],r[1]],rows
    if best is None:raise RuntimeError('all sign pairs failed actual geometry')
    peak,y,chosen,rows=best;path=a.out/'field.npz'
    with np.load(a.parent,allow_pickle=False) as raw:packet={k:raw[k] for k in raw.files}
    packet['c']=phy.pack(y);np.savez(path,**packet)
    new=CurvedFamily(a.native,a.reference,path);checks=[]
    for j,record in zip((4,1),chosen,strict=True):
        B,*_=system(new,s,j,np.linspace(*a.range,max(3,2*a.rings+1)),2*a.angles+1)
        checks.append(float(mineig(record['sign']*B).min()))
    if min(checks)<=0:raise RuntimeError(('new independent collar grid indefinite',checks))
    material=float(MAT.Triangle(a.native).lower(phy.pack(y),F.real.s))
    if material<=.1852:raise RuntimeError('material')
    emit('axial-accepted',peak=peak,rows=rows,material=material,chosen=chosen,independent_min=checks,
         new_field=new.field_id,coefficient=hashlib.sha256(phy.pack(y).tobytes()).hexdigest(),archive=hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':main()
