"""Four material maps on the R474 physical family, fixing its two curved elliptic circles and both exact shoulders."""
import argparse
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

directory=Path(__file__).resolve().parent
for name in ("flat_meridian_registration.py","fdae-fixed-flat-meridian-registration.py"):
    if (directory/name).is_file():break
else:raise FileNotFoundError("flat meridian registration producer")
sp=importlib.util.spec_from_file_location("collarwarp",directory/name)
M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
dd=M.dd; GRIDS=M.GRIDS
class FourChartFamily:
    def __init__(self,A,F,RF,phy,warp):
        self.A,self.F,self.w=A,F,warp;self.flat=[];self.fixed=[]
        cap=F.real.base.cap;width=F.m.rf-cap
        if width<=0:raise ValueError("invalid flat shoulder")
        for ns,na,off in GRIDS:
            grid=RF.P.Grid(F.real.base,F.real.s,phy,ns,na,off);self.flat.append([])
            for j,x,rb,raw,E,G in grid.records:
                if j in (4,1):
                    r=1+F.m.flat*x if j==4 else F.m.rf-F.m.flat*x
                    v=(r-cap)/width;vp=F.m.flat/width*(1 if j==4 else -1)
                    t=np.clip(v,0,1);basis=[warp.b(t,i) for i in range(3)]
                    for b in basis:b[(v<0)|(v>1)]=0.
                elif j in (5,0):
                    v=x if j==5 else 1-x;vp=1. if j==5 else -1.;basis=warp.jets(v)
                else:raise ValueError(("unexpected moving chart",j))
                self.flat[-1].append((j,x,grid.u,E,G,vp,basis))
            self.fixed.append(0.)
    def evaluate(self,coeff,active=None):
        reports=[];dirs=[];values=[];n=self.w.n
        for ix,recs in enumerate(self.flat):
            maximum=self.fixed[ix];K=0.;at=None;supp=99.;offset=0.;rho=99.;D0=0.
            for j,x,u,E,G,vp,(p,dp,ddp) in recs:
                side={4:0,1:1,5:2,0:3}[j]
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
                    full=np.zeros((len(i),4*n));full[:,side*n:(side+1)*n]=local
                    dirs.append(full);values.append(signed[i,h,sg])
            reports.append(dict(peak=maximum,at=at,flat_K=K,flat_support=supp,flat_rho=rho,flat_offset=offset,flat_D=D0,
                                unchanged_curved_peak=self.fixed[ix]))
        return reports,(np.concatenate(dirs),np.concatenate(values)) if dirs else (None,None)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("scripts","native","parent","reference","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--warm",type=Path);p.add_argument("--spans",type=int,default=28)
    p.add_argument("--trust",default=.003,type=float);p.add_argument("--max-slope",default=.0004,type=float)
    p.add_argument("--steps",default=4,type=int);p.add_argument("--cap",default=700,type=int)
    p.add_argument("--threshold",default=.5,type=float)
    o=p.parse_args();sys.path.insert(0,str(o.scripts));A=importlib.import_module("3f95_strong_waist_r410_span_exchange")
    ax=importlib.import_module("2026-12-02-2f975-fixed-r436-curved-axial")
    F=ax.CurvedFamily(o.native,o.reference,o.parent)
    if F.field_id!="5bf100c037dfc49d4d2237efd800dc23fc875fd1cf90c974c682f76ba3df7352" or F.metric_id!=M.REF:raise ValueError(("R474 identity",F.field_id))
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as x:
            if (F.field_id,F.metric_id)!=(str(x["parent"]),str(x["reference"])):raise ValueError("warp parent")
            w=M.Warp(int(x["spans"]));co=x["coeff"].copy()
    else:
        w=M.Warp(o.spans);co=np.zeros((4,w.n))
    w.anchor=1/40
    if co.shape!=(4,w.n):raise ValueError("control shape")
    ph=A.N.Physical(F.real.s);m=FourChartFamily(A,F,ax.RF,ph,w)
    rows,_=m.evaluate(co);old=max(r["peak"] for r in rows)
    o.out.mkdir(exist_ok=True,parents=True)
    M.emit("start",parent=F.field_id,warm=hashlib.sha256(co.tobytes()).hexdigest(),fixed_metric=F.metric_id,peak=old,
           grids=M.GRIDS,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(o).items()})
    # Unanchored p and anchored (v-3/10)p have different derivative matrices.
    loc=np.linspace(0,1,1025)
    slope=w.jets(loc)[1]*.001;cs=w.b(loc,1)*.001
    ws=np.zeros((len(loc)*4,co.size))
    for i,mat in enumerate((cs,cs,slope,slope)):ws[i*len(loc):(i+1)*len(loc),i*w.n:(i+1)*w.n]=mat
    wall=np.c_[np.vstack([ws,-ws]),np.zeros(2*len(ws))];rhs=np.full(len(wall),o.max_slope)
    objective=np.r_[np.zeros(co.size),1.]
    for it in range(1,o.steps+1):
        _,(D,r)=m.evaluate(co,active=o.threshold*old)
        active=set(np.argsort(-r)[:o.cap])
        for ex in range(12):
            ix=np.array(sorted(active));mat=np.c_[D[ix]*1e3,-np.ones(len(ix))]
            lp=linprog(objective,A_ub=np.vstack([mat,wall]),b_ub=np.r_[-r[ix]*1e6,rhs],
                       bounds=[(-o.trust*1000,o.trust*1000)]*co.size+[(0,None)],method="highs")
            if not lp.success:raise ArithmeticError(lp.message)
            pred=r*1e6+D@(lp.x[:-1]*1e3)
            if pred.max()<lp.fun+.0005:break
            active.update(np.argsort(-pred)[:40])
        dz=.001*lp.x[:-1].reshape(co.shape);best=None
        for f in (1.,.5,.25,.1,.04):
            z=co+f*dz
            full=np.pad(z,((0,0),(3,3)));n=full.shape[1];t=w.b.t
            deriv=5*np.diff(full,axis=1)/(t[6:5+n]-t[1:n])[None,:]
            bound=min(1-np.max(abs(deriv[:2])),1-np.max(abs(full[2:]))-(39/40)*np.max(abs(deriv[2:])))
            if bound<.3:continue
            obs,_=m.evaluate(z);hi=max(a['peak'] for a in obs)
            M.emit("trial",step=it,frac=f,target_ppm=lp.fun,priced_all_ppm=pred.max(),selected_rays=len(r),active=len(active),peak=hi)
            if hi<old and (best is None or hi<best[0]):best=(hi,z,obs,bound,f)
        if not best:M.emit("stop",step=it,peak=old);break
        old,co,rows,bound,f=best
        file=o.out/("step-"+str(it)+".npz");tmp=file.with_suffix(".tmp.npz")
        np.savez(tmp,coeff=co,spans=w.spans,parent=F.field_id,reference=F.metric_id,chart_numbers=[4,1,5,0],curved_v_anchor_num=1,curved_v_anchor_den=40,cap_radius=F.real.base.cap)
        os.replace(tmp,file)
        M.emit("accepted",step=it,frac=f,peak=old,rows=rows,derivative_lower=bound,
               coeff=hashlib.sha256(co.tobytes()).hexdigest(),archive=hashlib.sha256(file.read_bytes()).hexdigest())
    M.emit("terminal",peak=old,coeff=hashlib.sha256(co.tobytes()).hexdigest())
if __name__=="__main__":main()
