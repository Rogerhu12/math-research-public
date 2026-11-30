"""Apply full clamped frame integration to a registered 96-span physical torus and remeasure its position."""
import argparse
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parent))
import importlib
core=importlib.import_module("3f95_short_toroidal_frame_integration")
N=core.load("3f95_short_toroidal_native_atoms")
peak=core.load("3f95_short_toroidal_peak_stress")
parents=core.load("3f95_short_full_metric_parents")
B,D=N.B,N.design


def parent(o):
    rr=json.loads((o.spectral_work/"actual-torus-spectral-96.json").read_text())
    r369=dict(target="a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275",
              reference="ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd",
              spectral="8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76",
              spectral_coefficient="e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b")
    specs=[s for s in (*parents.CASES.values(),r369) if s["target"]==rr["target"]]
    if not rr["all_five_geometry_and_decrease"]:
        raise ValueError("The starting position did not pass its five physical comparisons")
    if specs:
        spec=specs[0]
        if [rr[k] for k in ("target_packet","child","child_coefficient")]!=[spec[k] for k in ("reference","spectral","spectral_coefficient")]:
            raise ValueError("Registered ancestor does not match its complete reference and position")
    elif not o.allow_independent_target:
        raise ValueError("Independent immutable metric requires explicit selection")
    matched=[p for p in (o.spectral_work/"spectral-96").glob("step-*.npz") if N.sha(p)==rr["child"]]
    if len(matched)!=1:raise ValueError("Missing actual 96 coefficients")
    with np.load(matched[0],allow_pickle=False) as q:
        x,shape=q["x"].copy(),q["shape"].copy()
        if tuple(q["space"])!=N.SPACE or str(q["target_sha"])!=rr["target"] or D.arrsha(x)!=rr["child_coefficient"]:
            raise ValueError("Position archive differs from its report")
    metric=o.base_work/"complete-frozen-metric.npz"
    if N.sha(metric)!=rr["target_packet"]:raise ValueError("Frozen metric archive mismatch")
    with np.load(metric,allow_pickle=False) as q:
        info=json.loads(str(q["definition"]));ref=q["x"].copy();refshape=q["shape"].copy()
        space=tuple(map(int,q["space"]));selected=str(q["selected_design_field"])
    source=B.torus.inc.IncomingCuts(o.manifest,o.data)
    if source.original.payload_sha!=B.DONOR:raise ValueError("Different physical donor")
    opt=SimpleNamespace(kind="pairs",decay=info["rate"],threshold=info["threshold"],reach=.115)
    donor=source.at(B.TRUE_CUT,0)
    port=B.Modal(donor,opt,shape,{})
    frozen=B.Frozen(B.Modal(donor,opt,refshape,{}),space,ref,selected,o.out)
    if (frozen.identity,frozen.packet["sha"])!=(rr["target"],rr["target_packet"]):
        raise ValueError("The complete immutable analytic metric did not reproduce")
    return SimpleNamespace(port=port,frozen=frozen,x=x,shape=shape,registered=bool(specs)),rr


def field(p,t,u):
    model=D.Field(p.port,p.port.d,t,u,*N.SPACE)
    z=[y.reshape(len(t),len(u),3) for y in model.jets(p.x,N.K)]
    p.port.modal_cache.clear()
    return z


def meshes(o,p,rr):
    t,_,u=B.torus.grid(139,631,p.port,True)
    lines=(o.spectral_work/"spectral-96"/"accepted.jsonl").read_text().splitlines()
    final=next(json.loads(s) for s in reversed(lines) if json.loads(s)["field_sha"]==rr["child"])
    rings={.045906474820143886,.16101438848920863}
    rings.update(row["at"][0] for row in rr["comparison"]["independent_full_circle"][:2])
    rings.update([final["common"]["peak"][0],final["training"]["peak"][0]])
    dense_n=rr["comparison"]["dense_matched_circles"][2]["angular"]
    return [("parent_training",*N.coefficient_grid((48,27))),("child_training",*N.coefficient_grid(N.SPACE)),
        ("original_common",*B.common_grid(p.port)),("independent_full_circle",t,u),
        ("dense_matched_circles",np.array(sorted(rings)),2*np.pi*np.arange(dense_n)/(3*dense_n)),
        ("offset_dense_inlet",np.unique(np.r_[0.,1.,np.linspace(0.,.225,122),(.533+np.arange(97))/97]),
         np.unique(np.r_[0.,np.pi/3,(np.arange(233)+.417)*np.pi/(3*233)])),
        ("staggered_circumference",np.unique(np.r_[0.,1.,(np.arange(145)+.283)/145]),
         2*np.pi*(np.arange(337)+.371)/337)]


def measure(p,sets,directions):
    factors=(.125,.25,.5,.75,1.,1.25)
    opts=[("parent",0.)]+[(name,f) for name in directions for f in factors]
    all_rows={k:[] for k in opts}
    for name,tt,uu in sets:
        rows={k:dict(peak=0.,at=None,K=0.,W=float("inf"),violation=0.) for k in opts}
        for i in range(0,len(tt),64):
            t=tt[i:i+64];g=p.frozen(t);p.frozen.port.modal_cache.clear()
            for j in range(0,len(uu),120):
                u=uu[j:j+120];base=dict(zip(N.K,field(p,t,u)))
                delta={k:peak.X.eval_delta(c,p.port.length,t,u) for k,c in directions.items()}
                for k in opts:
                    tag,f=k
                    h=base if tag=="parent" else {ab:base[ab]+f*delta[tag][ab] for ab in N.K}
                    z=B.torus.observe_field(p.port,N.JetView(t,u,h),None,g,.115)
                    row=rows[k]
                    if z["gram"]>row["peak"]:row.update(peak=float(z["gram"]),at=list(z["peak"]))
                    row["W"]=min(row["W"],float(z["support"]))
                    row["K"]=max(row["K"],float(z["k"]))
                    row["violation"]=max(row["violation"],float(max(z["geometry_violations"].values())))
        for k in opts:all_rows[k].append(rows[k])
        B.emit("actual_frame_projection_grid",name=name,radial=len(tt),angular=len(uu),
               values=[[tag,f,r["peak"],r["K"],r["W"],r["violation"]] for (tag,f),r in rows.items()])
    return all_rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","base-work","spectral-work","out"):ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--iterations",type=int,default=96)
    ap.add_argument("--allow-independent-target",action="store_true",help="Accept a fresh locally authenticated 96 field on its own newly frozen metric")
    o=ap.parse_args();o.out.mkdir(parents=True,exist_ok=False)
    p,rr=parent(o)
    leaf=SimpleNamespace(A=peak.A,D=peak.D,X=SimpleNamespace(field=field,eval_delta=peak.X.eval_delta))
    t,u,jac=core.full.system(leaf,p,(175,278),128,2)
    sp=core.upper(jac.v/np.sqrt(jac.e)[:,:,None],jac.u/np.sqrt(jac.g)[:,:,None])
    weight=1+5*(sp.max(axis=1)/sp.max())**3
    projector=core.FrameProjection(jac,weight)
    directions={};history=[]
    for method in ("alternating","reflected"):
        c,row=core.iterate(projector,o.iterations,method)
        row["actual_derivative_check"]=core.full.original_tangent_check(leaf,p,t,u,jac,c)
        if np.max(abs(c))>0:directions[method]=c
        history.append(row)
        B.emit("actual_full_position_frame_iterations",parent=rr["child"],metric=rr["target"],**row)
    sets=meshes(o,p,rr);observed=measure(p,sets,directions);base=observed["parent",0.]
    for (name,_,_),row in zip(sets[:5],base):
        if abs(row["peak"]-rr["comparison"][name][2]["gram"])>2e-12 or row["violation"]>0:
            raise ArithmeticError(("Registered physical observer did not reproduce",name,row))
    valid=[k for k,rows in observed.items() if k[0]!="parent" and all(a["peak"]<b["peak"]*(1-3e-10)
                and a["violation"]==0 for a,b in zip(rows,base))]
    winner=min(valid,key=lambda k:max(r["peak"] for r in observed[k])) if valid else ("parent",0.)
    out=None
    if valid:
        tag,a=winner;c=a*directions[tag]
        out=D.save_field(o.out,"integrated-position",c=c,space=[176,92],target_sha=rr["target"],
                parent_sha=rr["child"],parent_coefficient=rr["child_coefficient"],coefficient=D.arrsha(c),
                reference_sha=rr["target_packet"],formula="registered96+clamped176x92-position")
        out=out["sha"]
    rec=dict(source=N.sha(Path(__file__)),core=N.sha(Path(core.__file__)),donor=B.DONOR,parent=rr["child"],
             parent_coeff=rr["child_coefficient"],metric=rr["target"],reference=rr["target_packet"],
             historical_metric=p.registered,history=history,observations=[dict(method=k[0],factor=k[1],seven=v) for k,v in observed.items()],
             grids=[s[0] for s in sets],selected=list(winner),field=out,strict_seven=bool(valid))
    path=o.out/"physical-probe.json";path.write_bytes(B.canonical(rec)+b"\n")
    B.emit("actual_full_position_frame_probe",parent=rr["child"],metric=rr["target"],winner=winner,field=out,historical_metric=p.registered,
           base=base,final=observed[winner],strict_seven=bool(valid),receipt=N.sha(path))


if __name__=="__main__":main()
