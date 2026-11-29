"""Reconstruct accepted strong-bridge positions from their exact small signed-step controls."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent
SOURCE="3e980352eee64acb1c9905911fa0e29b431b6353112465d40e2b9e2b7170c1e6"
sp=importlib.util.spec_from_file_location("actual_signed_production",ROOT/"3f95_strong_99958_adaptive_production.py")
prod=importlib.util.module_from_spec(sp)
if hashlib.sha256(Path(sp.origin).read_bytes()).hexdigest()!=SOURCE:
    raise ValueError("This reader requires the exact producer of the logged physical positions")
sp.loader.exec_module(prod)
step=prod.step
canon=prod.canon
legacy=prod.legacy
history=step.history
digest=prod.digest


def log_rows(path):
    by={}
    keep={"physical-backend-branch","true-historical-canonical-four-recovered","actual-current-canonical-parent",
          "exact-certified-predecessor-replayed","new-physical-continuous-geometry","signed-physical-certified-step",
          "continued-joint-result"}
    for line in path.read_text().splitlines():
        i=line.find("{")
        if i<0:
            continue
        try:
            r=json.loads(line[i:])
        except json.JSONDecodeError:
            continue
        tag=r.get("stage")
        if tag in keep:
            by.setdefault(tag,[]).append(r)
    return by


def only(by,key):
    rows=by.get(key,[])
    if len(rows)!=1:
        raise ValueError(("Need one actual production record",key,len(rows)))
    return rows[0]


def manifest(o,ids,chart,physical,parent,offset,levels):
    if digest(physical)!=o.expect:
        raise ArithmeticError(("Final physical file differs from the requested literal",digest(physical),o.expect))
    values=dict(collar=str(o.collar.resolve()),port=str(o.port.resolve()),frozen=str(o.frozen.resolve()),seed=str(o.seed.resolve()),
                core=str(o.core.resolve()),physical=str(physical.resolve()),chart=str(chart.resolve()))
    hashes=dict(zip(values,[*ids[:5],o.expect,digest(chart)]))
    report=dict(files=values,sha256=hashes,initial_parent=parent,canonical_offset=offset,accepted=levels)
    path=o.work/"actual-correlated-gram-inputs.json"
    path.write_text(json.dumps(report,indent=2)+"\n")
    prod.say("verified-actual-Gram-inputs",**report,manifest=str(path),manifest_sha=digest(path))
    return report


def restore(o):
    if len(o.expect)!=64:
        raise ValueError("Require the requested final physical SHA-256")
    o.work.mkdir(parents=True,exist_ok=True)
    by=log_rows(o.receipt)
    ids=[digest(p) for p in (o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)]
    branch=only(by,"physical-backend-branch")
    if branch["identities"]!=ids or branch["same_all_six"]!=(tuple(ids)==prod.HISTORICAL):
        raise ArithmeticError(("The six generated physical sources do not match the logged family",ids))
    historical="true-historical-canonical-four-recovered" in by
    if historical==("actual-current-canonical-parent" in by):
        raise ValueError("Ambiguous actual startup")
    start=only(by,"true-historical-canonical-four-recovered" if historical else "actual-current-canonical-parent")
    parent=start["actual"] if historical else start["position"]
    chart_sha=start["fixed_chart"]
    offset=4 if historical else 0
    if start["frozen"]!=ids[2]:
        raise ValueError("Logged frozen metric mismatch")
    records=by.get("signed-physical-certified-step",[])
    if [r["canonical_level"] for r in records]!=list(range(offset+1,offset+1+len(records))):
        raise ValueError("A logged physical step was omitted, duplicated or changed")
    children=[r["physical"] for r in records]
    if len(set([parent,*children]))!=len(children)+1:
        raise ArithmeticError("Duplicate distinct accepted positions")
    if "continued-joint-result" in by:
        end=only(by,"continued-joint-result")
        if (end["chart_sha"]!=chart_sha or end["starting_physical"]!=parent
            or end["physical_sha"]!=(children[-1] if children else parent)
            or end["history"]!=[{k:v for k,v in r.items() if k!="stage"} for r in records]):
            raise ArithmeticError("The final trajectory and individual signed controls disagree")
    else:
        end=None
    if o.expect not in [parent,*children]:
        raise ValueError("Requested SHA absent from all actual accepted controls")
    count=0 if o.expect==parent else children.index(o.expect)+1
    records=records[:count]
    proofs={(r["actual"],r["receipt"]) for r in by.get("new-physical-continuous-geometry",[])
            if r["remaining"]==0 and r["checked_axis"]==[0,1]}
    if any((r["physical"],r["receipt"]) not in proofs or r["fixed_chart"]!=chart_sha or r["frozen"]!=ids[2] for r in records):
        raise ValueError("Missing actual whole-geometry receipt for a step")
    if o.live is not None:
        entry=json.loads((o.live/"actual-entry.json").read_text())
        result=json.loads((o.live/"continued-joint-result.json").read_text())
        if (entry["parentSHA"]!=parent or entry["chartSHA"]!=chart_sha or entry["frozen"]!=ids[2]
            or end is None or result["physical_sha"]!=o.expect or result["history"]!=end["history"]):
            raise ArithmeticError("The live physical work and logged receipt differ")
        chart,physical=Path(entry["chart"]),Path(result["physical"])
        if digest(chart)!=chart_sha or digest(Path(entry["parent"]))!=parent:
            raise ArithmeticError("The live input or chart is no longer the logged literal")
        return manifest(o,ids,chart,physical,parent,offset,len(records))
    # Rebuild the input chart and observation origin exactly as in the original
    # producer. A historical trajectory keeps D based at d1 even after the four
    # predecessor updates; changing that origin changes floating-point directions.
    if historical:
        if tuple(ids)!=prod.HISTORICAL:
            raise ValueError("Historical recovery requires all six original source archives")
        files=(o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)
        base,chart=canon.mod("3f95_strong_99958_resume_joint").recover(files,o.work/"accepted-d1a2")
        F=legacy.Field(o,base,chart)
        D=legacy.Observer(F)
        four=history.read_receipt(o.receipt)[:4]
        if len(four)!=4:
            raise ValueError("Four historical coefficient packets are missing")
        W,physical=history.recover(F,D,base,four,o.work,parent)
    else:
        physical=prod.nested(o.overlay,o.work)
        chart=o.work/"actual-identity-chart.npz"
        with chart.open("xb") as f:
            np.savez_compressed(f,C=np.zeros((11,13)),cap=.72,L=1.23,spans=12,modes=6,
                                physicalSHA=digest(physical),frozenSHA=ids[2],sourceSHA=SOURCE)
        F=legacy.Field(o,physical,chart)
        D=prod.independent_observer(F)
        W=F.W.copy()
    if digest(physical)!=parent or digest(chart)!=chart_sha:
        raise ArithmeticError("The exact starting position or material chart could not be reproduced")
    trials=step.PhysicalTrials(F,o) if records else None
    for r in records:
        q=legacy.components(D.V,D.U)
        old,_=D.scores(q)
        base=max(old)
        local,_=D.basis(q,base)
        values,rows=trials.prepare(W)
        if not np.allclose(values,r["fixed_witnesses_before"],rtol=0.,atol=1e-12):
            raise ArithmeticError(("The signed witness basis was not reproduced",r["canonical_level"]))
        dirs=np.concatenate((local,trials.scalar.directions(rows,values,base)))
        coef=history.coefficients(r["compact_mixing"],len(dirs))
        W=W+float(r["alpha"])*np.tensordot(coef,dirs,axes=1)
        path=o.work/f"signed-replay-{r['canonical_level']}.npz"
        history.save_exact(F,path,W,digest(physical),SOURCE)
        if digest(path)!=r["physical"]:
            raise ArithmeticError(("The replay changed a physical field",r["canonical_level"],digest(path),r["physical"]))
        dv,du=D.delta(W-F.W)
        D.V,D.U=D.V0+dv,D.U0+du
        peaks,_=D.scores(legacy.components(D.V,D.U))
        if np.max(abs(np.array(peaks)-r["peaks"]))>3e-13:
            raise ArithmeticError(("The full observer no longer matches the stored child",r["canonical_level"],peaks))
        prod.say("replayed-signed-physical-control",level=r["canonical_level"],physical=digest(path),parent=digest(physical),peaks=peaks)
        physical=path
    return manifest(o,ids,chart,physical,parent,offset,len(records))


def main(o):
    if o.mode=="inputs":
        return restore(o)
    def dispatched(actual):
        for name in ("receipt","expect","live","radial_degree","energy_angles","energy_modes","marker_angles",
                     "momenta","mark_limit","minimum_violation"):
            setattr(actual,name,getattr(o,name))
        return restore(actual)
    before=canon.main
    canon.main=dispatched
    try:
        return canon.production(o)
    finally:
        canon.main=before


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("inputs")
    for k in ("collar","port","frozen","seed","core","overlay","work"):
        a.add_argument(k,type=Path)
    b=sub.add_parser("production")
    b.add_argument("work",type=Path)
    b.add_argument("--legacy-source",type=Path,required=True)
    b.add_argument("--frame-source",type=Path,required=True)
    b.set_defaults(continuation_steps=0)
    for q in (a,b):
        q.add_argument("--receipt",type=Path,required=True)
        q.add_argument("--expect",required=True)
        q.add_argument("--live",type=Path)
        q.add_argument("--radial-degree",type=int,default=4)
        q.add_argument("--energy-angles",type=int,default=379)
        q.add_argument("--energy-modes",type=int,nargs="+",default=list(step.shape.DEFAULT_MODES))
        q.add_argument("--marker-angles",type=int,default=91)
        q.add_argument("--momenta",type=float,nargs="+",default=[0.,.22,-.22])
        q.add_argument("--mark-limit",type=int,default=4)
        q.add_argument("--minimum-violation",type=float,default=7.5e-7)
    main(p.parse_args())
