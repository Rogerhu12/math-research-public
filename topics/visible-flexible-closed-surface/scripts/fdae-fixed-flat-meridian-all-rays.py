"""Continue a literal monotone material warp with every retained collar site and a global slope trust bound."""
import argparse
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

def load_base():
    directory=Path(__file__).resolve().parent
    for name in ("flat_meridian_registration.py","fdae-fixed-flat-meridian-registration.py"):
        if (directory/name).is_file():
            sp=importlib.util.spec_from_file_location("collarwarp",directory/name)
            module=importlib.util.module_from_spec(sp);sp.loader.exec_module(module)
            return module
    raise FileNotFoundError("flat meridian registration producer")
M=load_base()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("scripts","parent","reference","warm","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--trust",default=.003,type=float);p.add_argument("--max-slope",default=.0004,type=float)
    p.add_argument("--steps",default=6,type=int);p.add_argument("--cap",default=700,type=int)
    o=p.parse_args();sys.path.insert(0,str(o.scripts));A=importlib.import_module("3f95_strong_waist_r410_span_exchange")
    F=A.W.Waist(o.parent,o.reference)
    with np.load(o.warm,allow_pickle=False) as x:
        if (F.field_id,F.metric_id)!=(str(x["parent"]),str(x["reference"])) or F.metric_id!=M.REF:raise ValueError("warp parent/metric")
        w=M.Warp(int(x['spans']));co=x['coeff'].copy()
    with np.load(o.parent) as x:sp=int(x['spans']);deg=len(x['ks'])
    s=A.N.Eq.space(A.N.A,F.m,sp,np.arange(1,deg+1),3);ph=A.N.Physical(s);fixed=A.unpack(ph,A.N.Eq.load(o.parent,s))
    m=M.Family(A,F,s,ph,fixed,w)
    rows,_=m.evaluate(co);old=max(r["peak"] for r in rows)
    o.out.mkdir(exist_ok=True,parents=True)
    M.emit("start",parent=F.field_id,warm=hashlib.sha256(co.tobytes()).hexdigest(),fixed_metric=F.metric_id,peak=old,
           grids=M.GRIDS,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(o).items()})
    # Absolute derivative bounds on the increment, enforced at a 1025-point optimization
    # grid. The actual full-interval diffeomorphism bound is checked separately.
    slope=w.jets(np.linspace(0,1,1025))[1]*.001
    zeros=slope*0
    ws=np.vstack([np.column_stack([slope,zeros]),np.column_stack([zeros,slope])])
    wall=np.c_[np.vstack([ws,-ws]),np.zeros(2*len(ws))];rhs=np.full(len(wall),o.max_slope)
    objective=np.r_[np.zeros(co.size),1.]
    for it in range(1,o.steps+1):
        _,(D,r)=m.evaluate(co,active=-np.inf)
        active=set(np.argsort(-r)[:o.cap])
        for ex in range(12):
            ix=np.array(sorted(active));mat=np.c_[D[ix]*1e3,-np.ones(len(ix))]
            lp=linprog(objective,A_ub=np.vstack([mat,wall]),b_ub=np.r_[-r[ix]*1e6,rhs],
                       bounds=[(-o.trust*1000,o.trust*1000)]*co.size+[(max(m.fixed)*1e6,None)],method="highs")
            if not lp.success:raise ArithmeticError(lp.message)
            pred=r*1e6+D@(lp.x[:-1]*1e3)
            if pred.max()<lp.fun+.0005:break
            active.update(np.argsort(-pred)[:40])
        dz=.001*lp.x[:-1].reshape(co.shape);best=None
        for f in (1.,.5,.25,.1,.04,.012):
            z=co+f*dz;bound=w.bound(z)
            if bound<.3:continue
            obs,_=m.evaluate(z);hi=max(a['peak'] for a in obs)
            M.emit("trial",step=it,frac=f,target_ppm=lp.fun,priced_all_ppm=pred.max(),n_all=len(r),active=len(active),peak=hi)
            if hi<old and (best is None or hi<best[0]):best=(hi,z,obs,bound,f)
        if not best:M.emit("stop",step=it,peak=old);break
        old,co,rows,bound,f=best
        file=o.out/("step-"+str(it)+".npz");tmp=file.with_suffix(".tmp.npz")
        np.savez(tmp,coeff=co,spans=w.spans,parent=F.field_id,reference=F.metric_id,chart_numbers=[4,1],r_anchor_num=21,r_anchor_den=20)
        os.replace(tmp,file)
        M.emit("accepted",step=it,frac=f,peak=old,rows=rows,derivative_lower=bound,
               coeff=hashlib.sha256(co.tobytes()).hexdigest(),archive=hashlib.sha256(file.read_bytes()).hexdigest())
    M.emit("terminal",peak=old,coeff=hashlib.sha256(co.tobytes()).hexdigest())
if __name__=="__main__":main()
