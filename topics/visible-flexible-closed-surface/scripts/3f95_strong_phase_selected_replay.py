"""Reconstruct the three actually selected phase-node increments from their original job record."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import numpy as np

HERE=Path(os.environ.get("VISIBLE_FRAME_SCRIPTS",Path(__file__).resolve().parent))
spec=importlib.util.spec_from_file_location("node",HERE/"3f95_strong_true_phase_position_jacobians.py")
J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
X,C,T=J.X,J.C,J.T

PARENT="27e2a74b45ac15308d8dfc3d211f82b676a9bdd486d890c06a06a25c8d9b844b"
CODES=("8acf229bd21ff84bd2bd941c4f79993bfff4d434f49c3725bb281b25384e7ab9",
       "0815c25037700011e1cca2e81c20e61ea5a7f36214f3a8947c0cd9a3190a6239",
       "764d3d7d86f6571abbedfd37f7830fd12573c1598b3deddc92899d0be72e9b3c")


def records(path):
    for line in path.read_text().splitlines():
        p=line.find("{")
        if p<0:continue
        try:d=json.loads(line[p:])
        except ValueError:continue
        if isinstance(d,dict):yield d


def read_arrays(order,dirs):
    files={}
    for folder in dirs:
        for path in folder.glob("*.npz"):
            code=T.sha(path)
            if code in order:files[code]=path
    groups=[]
    for code in order:
        if not re.fullmatch("[0-9a-f]{64}",code) or code not in files:raise ValueError(("Missing actual position group",code))
        with np.load(files[code],allow_pickle=False) as z:
            table={}
            for tag in z.files:
                number,parity=tag.split("_")
                k=int(number)
                if k<=0 or k%3 or parity not in ("sin","cos") or (k,parity) in table:raise ValueError("Invalid spacetime mode")
                table[k,parity]=z[tag]
        n,a,xyz=next(iter(table.values())).shape
        if a%2!=1 or xyz!=3 or any(v.shape!=(n,a,3) or not np.all(np.isfinite(v)) for v in table.values()):
            raise ValueError("Incompatible physical coefficients")
        groups.append((n+1,(a-1)//2,table))
    return groups


def actual_groups(o):
    if o.bare_prefix:return [],[]
    doc=None
    for d in records(o.physical_log):
        if d.get("stage")=="actual-f7-exchange-terminal":
            if d["metric"]!=X.METRIC or d["complete_metric"]!=X.COMPLETE:raise ValueError("Different terminal metric")
            doc=d["position_groups"]
        elif d.get("stage")=="actual-phase-resolved-complete-f7-result":
            if d["metric"]!=X.COMPLETE or d["bridge_metric"]!=X.METRIC:raise ValueError("Different recorded initial metric")
            doc=d["physical_groups"]
        elif d.get("stage") in ("actual-integrated-phase-frames-position","actual-clamped-arclength-and-normal-position",
                                 "actual-selected-latitude-phase-position"):
            if d["complete_metric"]!=X.COMPLETE or d["group"]!=d["physical_groups"][-1]:raise ValueError("Inconsistent physical position order")
            doc=d["physical_groups"]
    if not doc or doc[-1]!=o.expect or len(doc)!=len(set(doc)):raise ValueError("Requested position does not match the original terminal")
    return read_arrays(doc,o.directories),doc


def run(o):
    data=T.Actual(None,o.prefix);X.fixed_identity(data,o.prefix)
    groups,prior=J.current_groups(o)
    if len(prior)!=32 or prior[-1]!=PARENT:raise ValueError("The 32-group true parent differs")
    source=list(records(o.phase_log))
    selected=[v for v in source if v.get("stage")=="actual-selected-phase-resolved-position"]
    ended=[v for v in source if v.get("stage")=="actual-phase-resolved-complete-f7-result"]
    if len(selected)!=3 or len(ended)!=1 or ended[0]["physical_groups"]!=prior+list(CODES):
        raise ValueError("The original three-increment terminal record is incomplete")
    if ended[0]["metric"]!=X.COMPLETE or ended[0]["bridge_metric"]!=X.METRIC:raise ValueError("Complete metric mismatch")
    obs=[X.Grid(data,groups,grid) for grid in X.grids(data,True)]
    o.work.mkdir(parents=True,exist_ok=False)
    for step,(sel,dims,expected) in enumerate(zip(selected,((72,24,12),(96,32,18),(128,40,24)),CODES,strict=True),1):
        if sel["metric"]!=X.COMPLETE or sel["physical_groups"]!=prior+[expected] or sel["group"]!=expected or sel["step"]!=step:
            raise ValueError("Different parent, group or materials in original decision")
        candidate=J.solve_phase_nodes(data,groups,*dims,300)
        if sel["kind"]=="phase-node-and-priced-sites":
            candidate,_=J.supported(data,groups,candidate,obs,*dims)
        elif sel["kind"]!="phase-node":raise ValueError("Unsupported original direction")
        scale=float(sel["alpha"])
        if scale not in (.0009765625,.001953125,.00390625,.0078125,.015625,.03125,.0625,.125,.25,.5,.75,1.,1.25,1.5):raise ValueError("Unregistered ray")
        child=C.scale(candidate,scale)
        code=C.save_group(o.work/f"phase-increment-{step}.npz",child)
        if code!=expected:raise ValueError(("The actual regenerated group differs",step,expected,code))
        before=[v.scan(need_rows=False)[0][0] for v in obs]
        for ob in obs:ob.append(child)
        after=[v.scan(need_rows=False)[0][0] for v in obs]
        if (np.max(np.abs(np.array(before)-sel["all_before"]))>2.e-12 or
                np.max(np.abs(np.array(after)-sel["all_after"]))>2.e-12 or not all(a<b-2.e-14 for a,b in zip(after,before,strict=True))):
            raise ArithmeticError("Original four actual observation grids changed")
        groups.append(child);prior.append(code)
        T.emit("reconstructed-selected-phase-node-field",step=step,complete_metric=X.COMPLETE,group=code,after=after)
    T.emit("actual-phase-resolved-complete-f7-result",metric=X.COMPLETE,bridge_metric=X.METRIC,physical_groups=prior)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("prefix","physical-log","phase-log","work"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--directories",type=Path,nargs="+",required=True)
    run(p.parse_args())
