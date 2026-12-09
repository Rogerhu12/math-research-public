"""Take the stored six-step physical state and restore its independent focal contacts."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import bmat,csr_matrix,eye
import r940_reduce_the_entire_three_entry_metric_on_the_corrected_chiral_cap_by_trace_preserving_physical_fields as j


def propose(v,C,ev,A,limit,trust):
    n=C.shape[1]
    scale=np.maximum(.025,np.maximum(np.max(abs(C),axis=0),np.max(abs(A),axis=0)))
    M=bmat([[csr_matrix(C/scale),None,csr_matrix(-np.ones((len(v),1)))],
            [csr_matrix(A/scale),None,None],
            [eye(n),-eye(n),None],[-eye(n),-eye(n),None],
            [None,csr_matrix(np.ones((1,n))),None]],format="csr")
    rhs=np.r_[-v,limit-ev,np.zeros(2*n),trust]
    result=linprog(np.r_[np.zeros(n),np.full(n,5e-5),1.],A_ub=M,b_ub=rhs,
                   bounds=[(-.12,.12)]*n+[(0,.12)]*n+[(-.004,None)],method="highs")
    return result.x[:n]/scale if result.success else None


def subset_metric(grid,z):
    v,D,price=grid.metric(z,True)
    ids=j.ids_for(v,grid.shape,220)
    return np.concatenate([x[i] for x,i in zip(v,ids)]),np.vstack([a[i] for a,i in zip(D,ids)]),price


def run(cfg,indir,out):
    fi=next(Path(indir).rglob("trace-preserved-registered-physical-world.npz"));data=np.load(fi)
    z=data["trace_preserving_world"].copy()
    world=j.installed.Installed(j.chart.PairedWorld(data["base_coefficients"],data["correction"],cfg),
                                float(data["strength"]),data["width"])
    directions=j.Directions(cfg)
    training=j.make_metric(cfg,data,cfg["working"],directions,world,.581)
    guard=j.make_metric(cfg,data,cfg["validation"],directions,world,.617)
    geo=j.make_geo(cfg,world,directions,.927)
    cc=dict(cfg);cc["geometry"]=cfg["independent_repair"]
    check=j.make_geo(cc,world,directions,.4127)
    before=[geo.geosummary(z,cfg),check.geosummary(z,cfg)]
    if abs(before[0]["r_kappa"]-1.013344037123501)>2e-8:
        raise ArithmeticError(("failure address bank did not reproduce",before[0]))
    init=guard.metric(z)[2]
    hot=[np.empty(0,dtype=int),np.empty(0,dtype=int)]
    hs=[]
    for it in range(cfg["max_repair"]):
        ms=[subset_metric(G,z) for G in (training,guard)]
        ev=np.concatenate([t[0] for t in ms]);A=np.vstack([t[1] for t in ms])
        tables=[];loads=[];vals=[]
        for n,g in enumerate((geo,check)):
            raw=g.geo(z,cfg)
            hot[n]=np.unique(np.r_[hot[n],*j.ids_for(raw,g.shape,135)])
            sub,mat=g.geo(z,cfg,hot[n])
            tables.append(raw);loads.append(mat.reshape(-1,len(z)));vals.append(sub.ravel())
        cost=max(x.max() for x in tables)
        if cost<-.001:break
        ok=False
        for trust in (.75,.24,.075,.02):
            dz=propose(np.concatenate(vals),np.vstack(loads),ev,A,cfg["metric_ceiling"],trust)
            if dz is None:continue
            for a in range(10):
                trial=z+2.**(-a)*dz
                raw=[g.geo(trial,cfg) for g in (geo,check)]
                v=max(x.max() for x in raw)
                for n,t in enumerate(raw):
                    hot[n]=np.unique(np.r_[hot[n],t.argmax(axis=1)])
                if v>cost-max(2e-7,1e-5*abs(cost)):continue
                val=guard.metric(trial)[2]
                if val["peak"]>cfg["metric_ceiling"]:continue
                hs.append([it,trust,2.**(-a),float(cost),float(v),val["peak"]])
                z=trial;ok=True;break
            if ok:break
        if not ok:break
    ending=[g.geosummary(z,cfg) for g in (geo,check)]
    grow=guard.metric(z)[2]
    feet=np.unique(np.vstack([geo.q[hot[0]],check.q[hot[1]]]),axis=0)
    del geo,check,guard,training
    cc["geometry"]=[167,367];third=j.make_geo(cc,world,directions,1.173)
    last=third.geosummary(z,cfg)
    raw=third.geo(z,cfg);extra=np.unique(np.r_[*j.ids_for(raw,third.shape,140)])
    feet=np.unique(np.vstack([feet,third.q[extra]]),axis=0)
    report={"parent_sha":hashlib.sha256(fi.read_bytes()).hexdigest(),"new_steps":len(hs),
            "parent_geometry":before,"repair_geometry":ending,"independent_after":last,"metric_before":init,
            "metric_after":grow,"actual_hot_feet":len(feet),"history":hs}
    save=dict(data);save["trace_preserving_world"]=z;save["physical_hot_feet"]=feet
    np.savez_compressed(out/"repaired-trace-preserved-chiral-world.npz",**save)
    (out/"actual-double-grid-repair.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="history"}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    run(cfg,sys.argv[2],out)
