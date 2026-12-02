"""Re-register only the two flat collars by C2, monotone maps exactly fixing the certified R471 circle."""
import argparse
import importlib
import json
import hashlib
import os
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

GRIDS=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
       (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]
REF="53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d"

def dd(x,y):return np.einsum("...i,...i->...",x,y)
def emit(stage,**extra):print(json.dumps(dict(stage=stage,**extra),default=float),flush=True)

class Warp:
    def __init__(self,spans):
        self.spans=spans
        k=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        n=len(k)-6
        self.b=BSpline(k,np.eye(n)[:,3:-3],5)
        self.n=n-6;self.anchor=.3
    def jets(self,v):
        x=np.clip(v,0,1)
        b,d,a=[self.b(x,i) for i in range(3)]
        f=(x-self.anchor)[:,None]
        z=[f*b,b+f*d,2*d+f*a]
        for row in z:row[(v<0)|(v>1),:]=0.
        return z
    def bound(self,c):
        # |p'| <= max_i 5 |c_{i+1}-c_i|/(t_{i+6}-t_{i+1}); then
        # |[(v-3/10)p]'| <= max|c| + .7 max|p'|, by convex hull.
        full=np.pad(c,((0,0),(3,3)))
        t=self.b.t; k=5;n=full.shape[1]
        derivative=k*np.diff(full,axis=1)/(t[k+1:k+n]-t[1:n])[None,:]
        return 1-float(np.max(abs(full)))-.7*float(np.max(abs(derivative)))

class Family:
    def __init__(self,A,F,s,phy,c,warp):
        self.A,self.F,self.w=A,F,warp;self.flat=[];self.fixed=[]
        for ns,na,off in GRIDS:
            grid=A.Grid(F,s,phy,ns,na,off);unch=0.;self.flat.append([])
            for j,x,rb,raw,E,G in grid.records:
                if j in (4,1):
                    r=1+F.m.flat*x if j==4 else F.m.rf-F.m.flat*x
                    v=(r-1.02)/.1
                    vp=F.m.flat/.1*(1 if j==4 else -1)
                    self.flat[-1].append((j,x,grid.u,E,G,vp,warp.jets(v)))
                else:
                    Y=np.stack([raw[...,k,:]+np.einsum("rk,ukd->rud",rb[a]@c,grid.harm[b],optimize=True)
                             for k,(a,b) in enumerate(A.W.JET)],axis=-2)
                    signed,*_=A.evaluate(Y,E,G);unch=max(unch,float(signed.max()))
            self.fixed.append(unch)
        self.extra=False
    def evaluate(self,coeff,active=None):
        reports=[];dirs=[];values=[];n=self.w.n
        for ix,recs in enumerate(self.flat):
            maximum=self.fixed[ix];K=0.;at=None;supp=99.;offset=0.;rho=99.;D0=0.
            for j,x,u,E,G,vp,(p,dp,ddp) in recs:
                side=0 if j==4 else 1
                z=coeff[side];xp=x+(p@z)/vp;dv=1+dp@z;ddv=(ddp@z)*vp
                field=self.F._jets(j,xp,u,0.,self.F.field,False)
                pos,V,U,A,B,C=np.moveaxis(field,-2,0)
                Y=np.stack([pos,V*dv[:,None,None],U,A*dv[:,None,None]**2+V*ddv[:,None,None],
                            B*dv[:,None,None],C],axis=-2)
                signed,theta,k,s,o,rad=self.A.evaluate(Y,E,G)
                im=np.unravel_index(signed.argmax(),signed.shape)
                if signed[im]>maximum:maximum=float(signed[im]);at=[j,float(x[im[0]]),float(u[im[1]]),int(im[2])]
                K=max(K,float(k.max()));supp=min(supp,float(s.min()));rho=min(rho,float(rad.min()));offset=max(offset,float(o.max()))
                D0=max(D0,float(2*np.linalg.norm(pos,axis=-1).max()))
                if active is None:continue
                er,fr,gr=2*dd(V,A),dd(A,U)+dd(V,B),2*dd(U,B)
                ee,ff=dd(V,V),dd(V,U)
                for sg in (0,1):
                    i,h=np.nonzero(signed[...,sg]>=active)
                    if not len(i):continue
                    t=theta[i,h]+sg*np.pi/2
                    a=np.cos(t)/np.sqrt(E[i,0]);b=np.sin(t)/np.sqrt(G[i,0])
                    j0=(a*a*dv[i]**2*er[i,h]+2*a*b*dv[i]*fr[i,h]+b*b*gr[i,h])/vp
                    j1=2*a*a*dv[i]*ee[i,h]+2*a*b*ff[i,h]
                    local=(1-2*sg)*(j0[:,None]*p[i]+j1[:,None]*dp[i])
                    full=np.zeros((len(i),2*n));full[:,side*n:(side+1)*n]=local
                    dirs.append(full);values.append(signed[i,h,sg])
            reports.append(dict(peak=maximum,at=at,flat_K=K,flat_support=supp,flat_rho=rho,flat_offset=offset,flat_D=D0,
                                unchanged_curved_peak=self.fixed[ix]))
        return reports,(np.concatenate(dirs),np.concatenate(values)) if dirs else (None,None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("scripts","parent","reference","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--allow-parent",required=True);p.add_argument("--spans",type=int,default=16)
    p.add_argument("--trust",type=float,default=.0018);p.add_argument("--steps",type=int,default=5)
    p.add_argument("--threshold",type=float,default=.60)
    opt=p.parse_args();sys.path.insert(0,str(opt.scripts));A=importlib.import_module("3f95_strong_waist_r410_span_exchange")
    F=A.W.Waist(opt.parent,opt.reference)
    if (F.field_id,F.metric_id)!=(opt.allow_parent,REF):raise ValueError("field or metric mismatch")
    with np.load(opt.parent) as raw:sp=int(raw['spans']);deg=len(raw['ks'])
    s=A.N.Eq.space(A.N.A,F.m,sp,np.arange(1,deg+1),3);phy=A.N.Physical(s);native=A.unpack(phy,A.N.Eq.load(opt.parent,s))
    w=Warp(opt.spans);model=Family(A,F,s,phy,native,w)
    co=np.zeros((2,w.n));opt.out.mkdir(parents=True,exist_ok=True)
    rows,_=model.evaluate(co);old=max(r["peak"] for r in rows)
    emit("start",actual_fixed_metric=F.metric_id,physical_parent=F.field_id,rows=rows,maximum=old,native_warp_unknowns=co.size,grids=GRIDS,
         material=float(A.Witness.compute(opt.parent)["decimal_lower_down"]),settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(opt).items()})
    for step in range(1,opt.steps+1):
        _,(D,r)=model.evaluate(co,active=old*opt.threshold)
        if D is None:break
        # Units are millimaterial-coordinate for controls and ppm for the epigraph.
        M=np.c_[D*1e3,-np.ones(len(r))]
        res=linprog(np.r_[np.zeros(co.size),1],A_ub=M,b_ub=-r*1e6,
                    bounds=[(-opt.trust*1e3,opt.trust*1e3)]*co.size+[(max(model.fixed)*1e6,None)],method="highs")
        if not res.success:raise ArithmeticError(res.message)
        dz=.001*res.x[:-1].reshape(co.shape);best=None
        for scale in (1.,.5,.2,.07,.025,.008):
            new=co+scale*dz;lower=w.bound(new)
            if lower<=.3:continue
            obs,_=model.evaluate(new);high=max(r["peak"] for r in obs)
            emit("trial",step=step,scale=scale,modeled_peak_ppm=res.fun,actual_maximum=high,
                 derivative_lower=lower,flat_K=max(r["flat_K"] for r in obs))
            if high<old and (best is None or high<best[0]):best=(high,new,obs,lower,scale)
        if best is None:emit("stop",step=step,maximum=old);break
        old,co,rows,lower,scale=best;file=opt.out/("step-"+str(step)+".npz");tmp=file.with_suffix(".tmp.npz")
        np.savez(tmp,coeff=co,spans=w.spans,parent=F.field_id,reference=F.metric_id,chart_numbers=[4,1],r_anchor_num=21,r_anchor_den=20)
        os.replace(tmp,file)
        emit("accepted",step=step,scale=scale,maximum=old,rows=rows,derivative_lower=lower,
             coefficient_sha=hashlib.sha256(co.tobytes()).hexdigest(),archive=hashlib.sha256(file.read_bytes()).hexdigest())
    emit("terminal",maximum=old,coefficient_sha=hashlib.sha256(co.tobytes()).hexdigest())
if __name__=="__main__":main()
