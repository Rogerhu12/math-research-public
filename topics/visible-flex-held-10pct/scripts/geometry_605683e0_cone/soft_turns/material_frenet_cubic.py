"""Locate the real Frenet margin at the SciPy cubic RMS abscissae of saved protected-shoulder returns."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate._bvp import create_spline

import material_complement
import turn_profile
from audit import source_port
from exact_protected_inlet import adapter
from protected_profile import ProtectedTurns
from solve import digest, model, setup, write


def check(source,packet,output,profile=ProtectedTurns,port_source=None,core_builder=None):
    meta=json.loads((packet/"summary.json").read_text())
    if not meta.get("material_complement_gauge") or meta["raw_sha256"]!=digest(packet/"state.npz"):
        raise ValueError("Different material gauge or raw complete solver state")
    turn_profile.Turns=profile
    _,cls=setup(source)
    full_port=(source_port if port_source is None else port_source)(meta)
    obj=model(cls,full_port,meta["requested_q"],meta["modes"],meta["fixed"],meta["reference_peak"],meta["turn_caps"])
    lam,level,control=meta["protection_homotopy"],meta["true_inlet_lift"],meta["turn_caps"]
    attach=adapter(lam,level,control,material_complement.material_complement) if core_builder is None else core_builder(lam,level,control)
    attach(obj)
    with np.load(packet/"state.npz",allow_pickle=False) as z:
        x,y,p=z["x"],z["y"],z["p"]
    obj.initial(p);f=obj.flow(p[0]);yp=obj.fun(x,y,p)
    spline=create_spline(y,yp,x,np.diff(x))
    fractions=[0.,.5*(1-np.sqrt(3/7)),.5,.5*(1+np.sqrt(3/7)),1.]
    slices=[("node",x)]+[("cubic_"+str(k),x[:-1]+np.diff(x)*v) for k,v in enumerate(fractions[1:-1],1)]
    res=dict(accepted=meta["solver_success"],rms=meta["rms"],bc=meta["normalized_bc"],
             source=meta["raw_sha256"],nodes=len(x),homotopy=meta["protection_homotopy"],lift=meta["true_inlet_lift"],
             peak=meta["peak"],native_modes=obj.M,values=[])
    for N in (obj.nt,768):
        _,B1,B2=f.basis(N)
        bounds=np.r_[0.,f.actual_turns.pieces[1:,0],f.end]
        worst=[None]*(len(bounds)-1)
        for role,xx in slices:
            for i in range(0,len(xx),12):
                t=xx[i:i+12];s,ds=obj.chart(t,p[0]);g=f.geo(s,N);Y=spline(t)
                d=g["p1"]+obj.q*f.values(Y,B1);dd=g["p2"]+obj.q*f.values(Y,B2)
                ar=np.linalg.norm(d,axis=2);T=d/ar[:,:,None]
                k=np.linalg.norm(dd-(dd*T).sum(axis=2)[:,:,None]*T,axis=2)/ar**2
                radius,rate,_=f.profile(s);margin=1-(rate[:,None]/(radius[:,None]*k))**2
                for n,ss in enumerate(s):
                    h=min(len(worst)-1,int(np.searchsorted(bounds,ss,side="right")-1));a=int(np.argmin(margin[n]))
                    value=float(margin[n,a])
                    if worst[h] is None or value<worst[h]["margin"]:
                        worst[h]=dict(margin=value,fraction=role,s=float(ss),x=float(t[n]),r=float(radius[n]),
                            radial_rate=float(rate[n]),k=float(k[n,a]),angle=float(g["theta"][n,a]),angular_index=a,
                            segment=h,measured_speed=float(ar[n,a]))
        res["values"].append(dict(angles=N,segments=worst,minimum=min((v for v in worst if v is not None),key=lambda v:v["margin"])))
    write(output,res)
    print(json.dumps(dict(cubic_domain=dict(accepted=res["accepted"],rms=res["rms"],lam=res["homotopy"],
          state=res["source"],by_angular_grid=[r["minimum"] for r in res["values"]],
          segment_minima=[None if p is None else p["margin"] for p in res["values"][1]["segments"]]))),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument("--source",type=Path,required=True)
    p.add_argument("--packet",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    fields=sorted(z.parent for z in o.packet.rglob("summary.json") if (z.parent/"state.npz").is_file())
    if not fields:raise ValueError("Terminal field archive contains no complete state")
    rows=[(path,json.loads((path/"summary.json").read_text())) for path in fields]
    parents=[p for p,row in rows if row["solver_success"]];fails=[p for p,row in rows if not row["solver_success"]]
    chosen=[parents[-1]]+fails[-1:]
    import subprocess,sys
    for path in chosen:
        subprocess.run([sys.executable,"-u","-c","from material_frenet_cubic import check; from pathlib import Path; import sys; check(*map(Path,sys.argv[1:]))",o.source,path,o.out/(path.name+".json")],
                       cwd=Path(__file__).resolve().parent,check=True)

if __name__=="__main__":main()
