"""Use the actual endpoint shape operator to modify both outer mixed traces at fixed material radius."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicHermiteSpline

import bvp
import march


class Controlled(bvp.Problem):
    def bc(self,a,b,p):
        out=super().bc(a,b,p)
        out[-2*(self.n-1):]-=self.offsets.ravel()
        return out

    def principal(self,sol):
        worst=0.;where=None
        u=2*np.pi*np.arange(451)/451
        S=self.four.matrices(u)[0]
        for side in (0,1):
            for p in np.linspace(0,self.a.extent,157):
                _,_,K,_,_=self.values(side,p)
                b,h=self.angular_shape(np.split(sol.sol(p),2)[side],S,side,p)
                L=(K+b*b)/h
                cap=(abs(L+h)+np.hypot(L-h,2*b))/2
                if cap.max()>worst:worst=float(cap.max());where=[side,float(p),int(np.argmax(cap))]
        return worst,where

    def direction(self,sol,cap):
        F=self.four;rows=[]
        for side in (0,1):
            p=self.a.extent;f,fs,K,sp,h0=self.values(side,p)
            b,h=self.angular_shape(np.split(sol.sol(p),2)[side],F.S,side,p)
            L=(K+b*b)/h
            eig=(L+h+np.hypot(L-h,2*b))/2
            lo=K/eig;top=np.minimum(eig,cap);bottom=K/top
            scale=np.where(eig>cap,(top-bottom)/np.maximum(eig-lo,1e-12),1.)
            newh=bottom+scale*(h-lo);newb=scale*b
            val=f*f*((newb-b)+(2*side-1)*self.a.eta*(newh**2-h**2)/2)
            rows.append((F.P@val)[1:])
        return np.stack(rows)


def main():
    c=argparse.ArgumentParser(description=__doc__)
    for k in ("reference","warm","out"):c.add_argument(k,type=Path)
    c.add_argument("--target",choices=march.REFERENCES,required=True);c.add_argument("--amplitude",type=float,required=True)
    c.add_argument("--modes",type=int,default=13);c.add_argument("--metric",type=int,default=2560)
    c.add_argument("--hol",type=int,default=144);c.add_argument("--angular",type=int,default=1008)
    c.add_argument("--radial",type=int,default=360);c.add_argument("--held",type=int,default=1511);c.add_argument("--offset",type=float,default=.4317)
    c.add_argument("--tol",type=float,default=1.5e-6);c.add_argument("--maxnodes",type=int,default=1009)
    c.add_argument("--cap",type=float,default=2.56);c.add_argument("--cycles",type=int,default=8)
    c.add_argument("--sin6",type=float,default=.012);c.add_argument("--cos6",type=float,default=0.)
    a=c.parse_args();a.rms=True;a.eta=1.;a.extent=.9;a.center_order=4
    a.out.mkdir(parents=True,exist_ok=True)
    fam=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    ident,archive=march.REFERENCES[a.target]
    if fam.metric_id!=ident or march.sha(a.reference)!=archive:raise ValueError("foreign fixed metric")
    P=Controlled(fam,a);P.amp=a.amplitude;P.offsets=np.zeros((2,P.n-1))
    for path in a.warm.glob("state-*.npz"):
        with np.load(path,allow_pickle=False) as z:
            if float(z["A"])==P.amp and str(z["metric"])==ident and int(z["modes"])==a.modes and bool(z["rms"]):
                x=z["x"];y=z["y"];par=z["par"];break
    else:raise ValueError("exact amplitude warm state missing")
    info=dict(target=a.target,metric=ident,source=march.sha(Path(__file__)),warm=march.sha(path),trials=[],positions=[])
    def save():
        z=a.out/"receipt.tmp";z.write_text(json.dumps(info,allow_nan=False)+"\n");z.replace(a.out/"receipt.json")
    def field(p,y,param):return P.rhs(p,y)
    def jac(p,y,param):return P.jac(p,y),np.zeros((len(y),1,len(p)))
    def run(grid,state,param):
        with np.errstate(over="raise",invalid="raise",divide="raise"):
            return solve_bvp(field,P.bc,grid,state,p=param,fun_jac=jac,tol=a.tol,max_nodes=a.maxnodes,bc_tol=2e-9)
    last=run(x,y,par)
    if not last.success:raise ValueError("initial tilted mixed field did not converge")
    peak,site=P.principal(last);P.positions(last,P.amp,0,info);save()
    for i in range(1,a.cycles+1):
        direction=P.direction(last,a.cap)
        if np.max(abs(direction))<1e-9:break
        old=P.offsets.copy();found=False
        for factor in (1.,.5,.25,1.6):
            P.offsets=old+factor*direction
            try:
                sol=run(last.x,last.y,last.p)
                new,where=P.principal(sol) if sol.success else (None,None)
                row=dict(cycle=i,step=factor,status=int(sol.status),peak=new,where=where)
            except (ArithmeticError,ValueError) as err:
                row=dict(cycle=i,step=factor,status="failed",reason=str(err));new=None
            info["trials"].append(row);print(json.dumps(row),flush=True);save()
            if new is None or new>=peak-1e-6:continue
            last=sol;peak,site=new,where;found=True
            P.positions(last,P.amp,i,info)
            state=a.out/f"accepted-{i}.npz"
            np.savez_compressed(state,x=last.x,y=last.y,dy=last.yp,par=last.p,offset=P.offsets,metric=ident,A=P.amp)
            info["accepted_index"]=i;save()
            break
        if not found:P.offsets=old;break
    print(json.dumps(dict(A=P.amp,accepted=info.get("accepted_index",0),model_peak=peak,site=site)),flush=True)


if __name__=="__main__":main()
