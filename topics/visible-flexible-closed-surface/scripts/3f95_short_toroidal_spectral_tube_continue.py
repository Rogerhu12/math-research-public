"""Repeat genuine spectral-tube position integration from a verified accumulated clamped tensor."""
import argparse
import json
import sys
from pathlib import Path
import importlib
from types import SimpleNamespace
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
M=importlib.import_module("3f95_short_toroidal_spectral_tube_integration")
P=M.probe;G=M.core
base_field=P.field


def physical(p,t,u):
    native=base_field(p,t,u)
    correction=P.peak.X.eval_delta(p.increment,p.port.length,t,u)
    return [v+correction[key] for key,v in zip(P.N.K,native,strict=True)]


def selected_archive(o,p,rr):
    archive=o.prior/"integrated-position.npz";report=o.prior/"physical-probe.json"
    prev=json.loads(report.read_bytes());raw=P.N.sha(archive)
    if not prev["strict_seven"] or prev["field"]!=raw or prev["metric"]!=rr["target"]:
        raise ValueError("Different selected physical frame update")
    with np.load(archive,allow_pickle=False) as z:
        c=z["c"].copy()
        if tuple(z["space"])!=(176,92) or str(z["coefficient"])!=P.D.arrsha(c) or c.shape!=(175,278):
            raise ValueError("The accumulated tensor changed")
        if [str(z[k]) for k in ("parent_sha","parent_coefficient","target_sha","reference_sha")]!=[rr[k] for k in ("child","child_coefficient","target","target_packet")]:
            raise ValueError("Different fixed physical ancestor or metric")
    key=prev["selected"]
    old=next(r["seven"] for r in prev["observations"] if [r["method"],r["factor"]]==key)
    return raw,c,old


def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    p,rr=P.parent(o);prev,p.increment,last=selected_archive(o,p,rr)
    P.field=physical
    leaf=SimpleNamespace(A=P.peak.A,D=P.peak.D,X=SimpleNamespace(field=physical,eval_delta=P.peak.X.eval_delta))
    sets=P.meshes(o,p,rr);initial=prev
    for level in range(1,o.levels+1):
        stage=o.out/("level-%02d"%level);stage.mkdir()
        t,u,j=G.full.system(leaf,p,(175,278),o.angles,2)
        v,u0=j.v/np.sqrt(j.e)[:,:,None],j.u/np.sqrt(j.g)[:,:,None]
        sp=G.upper(v,u0);projector=G.FrameProjection(j,1+5*(sp.max(axis=1)/sp.max())**3)
        proposals={};history=[]
        for mode in ("alternating","reflected"):
            c,data=M.iterate(projector,o.iterations,mode)
            data["independent_tangents"]=G.full.original_tangent_check(leaf,p,t,u,j,c)
            if np.max(abs(c))>0:proposals[mode]=c
            history.append(data)
        observations=P.measure(p,sets,proposals);before=observations["parent",0.]
        if any(abs(a["peak"]-b["peak"])>3e-12 or a["violation"] for a,b in zip(last,before,strict=True)):
            raise ArithmeticError("Physical correction failed to reproduce all seven true parent grids")
        ranked=sorted((max(z["peak"] for z in rows),k) for k,rows in observations.items() if k[0]!="parent"
            and all(a["peak"]<b["peak"]*(1-3e-10) and a["violation"]==0 for a,b in zip(rows,before,strict=True)))
        saved=p.increment
        accepted=None
        for _,(tag,f) in ranked:
            p.increment=saved+f*proposals[tag]
            actual=P.measure(p,sets,{})["parent",0.]
            if all(a["peak"]<b["peak"]*(1-3e-10) and a["violation"]==0 for a,b in zip(actual,before,strict=True)):
                accepted=(tag,f,actual);break
        if accepted is None:
            p.increment=saved
            P.B.emit("actual_spectral_tube_stopped",level=level,parent=prev,origin=initial,metric=rr["target"],
                     initial=before,directions=history)
            break
        tag,f,rows=accepted
        field=P.D.save_field(stage,"integrated-position",c=p.increment,space=[176,92],target_sha=rr["target"],
             parent_sha=rr["child"],parent_coefficient=rr["child_coefficient"],coefficient=P.D.arrsha(p.increment),
             reference_sha=rr["target_packet"],previous_update_sha=prev,formula="registered96+clamped176x92-position")
        observations[tag,f]=rows
        report=dict(source=P.N.sha(Path(__file__)),core=P.N.sha(Path(M.__file__)),parent=rr["child"],parent_coeff=rr["child_coefficient"],
             previous=prev,metric=rr["target"],reference=rr["target_packet"],history=history,grids=[s[0] for s in sets],
             selected=[tag,f],field=field["sha"],strict_seven=True,observations=[
                 dict(method=k[0],factor=k[1],seven=v) for k,v in observations.items()])
        outfile=stage/"physical-probe.json";outfile.write_bytes(P.B.canonical(report)+b"\n")
        P.B.emit("actual_spectral_tube_successor",level=level,previous=prev,field=field["sha"],origin=initial,
                 coefficient=P.D.arrsha(p.increment),target=rr["target"],before=[a["peak"] for a in before],
                 after=[r["peak"] for r in rows],K=max(z["K"] for z in rows),W=min(z["W"] for z in rows),receipt=P.N.sha(outfile))
        prev,last=field["sha"],rows


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","base-work","spectral-work","prior","out"):ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--iterations",type=int,default=128);ap.add_argument("--angles",type=int,default=173)
    ap.add_argument("--levels",type=int,default=4);ap.add_argument("--allow-independent-target",action="store_true")
    run(ap.parse_args())
