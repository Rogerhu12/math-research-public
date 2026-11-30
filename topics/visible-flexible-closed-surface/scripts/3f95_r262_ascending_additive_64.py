"""Add true 64-span compact position displacements to the actual retained 32-span crown."""
import argparse
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np


HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ascending_quadratic",HERE/"3f95_r262_ascending_quadratic_continue.py")
quad=importlib.util.module_from_spec(spec)
spec.loader.exec_module(quad)
nested,fixed,source=quad.nested,quad.fixed,quad.source
compact=fixed.load("3f95_r262_ascending_local_support")
curvature=fixed.load("3f95_r262_ascending_curvature_exchange")
SPACE=(64,16)


def retained_origin(report,initial,meta):
    x,row=quad.read_successor(report,initial,meta)
    path=report.parent/row["path"]
    if not path.is_file() or quad.digest(path)!=row["field"]:
        raise ValueError("The actual complete 32-span parent is missing")
    return x,row,path


def save_increment(path,x,meta,origin):
    with path.open("xb") as f:
        np.savez_compressed(f,x=x,space=list(SPACE),target_sha=nested.TARGET,
            source=meta["source"],design=list(meta["design"]),cut=meta["cut"],
            modal=json.dumps(meta["modal"],sort_keys=True),additive_base_field=origin["field"],
            additive_base_coefficient=origin["coefficient"])


def candidate_directions(models,jets,observations,windows):
    spans,modes=SPACE
    channels=3*modes+2
    rows=np.unique(np.concatenate([compact.support_rows(fixed,spans,a,b) for a,b in windows]))
    left,right=windows[0]
    for m in models:
        compact.check_radial_zeros(m,rows,left,right,windows[1:])
    peak=max(q["gram"] for q in observations)
    scales=[peak/q["gram"] for q in observations]
    for limit in (6,modes):
        count=3*limit+2
        active=(channels*rows[:,None]+np.arange(count)).ravel()
        local=[]
        for model,j in zip(models,jets,strict=True):
            r,a=model["ops"]
            local.append(dict(model,ops=([v[:,rows] for v in r],[v[:,:,:count] for v in a]),original_jets=j))
        # Only true supported columns are constructed. The tensor products and
        # all nonlinear jets used to build the residual retain the full base.
        packs=[nested.actual_sites(m,j) for m,j in zip(local,jets,strict=True)]
        raw=np.concatenate([v*s for (v,_),s in zip(packs,scales,strict=True)])
        jac=np.concatenate([v*s for (_,v),s in zip(packs,scales,strict=True)])
        del packs
        base=SimpleNamespace(physical=lambda m,_:m["original_jets"])
        choices,_=curvature.directions(base,local,np.zeros(len(active)),observations,raw,jac,True)
        choices.extend([("spectral",fixed.exchange(raw,jac,peak)),("rms22",fixed.propose(raw,jac,peak,22))])
        for name,d in choices:
            if d is None:continue
            delta=np.zeros((spans-1)*channels)
            delta[active]=d
            yield f"overlay-{limit}-{name}",delta


def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    quad.check_fixture()
    _,meta,models,initial=quad.inspect_source(o.manifest,o.warm,True)
    parent_x,origin,path=retained_origin(o.report,initial,meta)
    length=meta["design"][3]
    quad.set_space(models,(32,16),length)
    original_jets=[fixed.physical(m,parent_x) for m in models]
    original_observations=[fixed.observation(m,j) for m,j in zip(models,original_jets,strict=True)]
    if any(q["violation"] or abs(q["gram"]-p["gram"])>3e-12
           for q,p in zip(original_observations,origin["observations"],strict=True)):
        raise ValueError("The physical 32-span base disagrees with its four complete observers")
    for model,j in zip(models,original_jets,strict=True):
        model["base"]=j
    quad.set_space(models,SPACE,length)
    x=np.zeros((SPACE[0]-1)*(3*SPACE[1]+2))
    original_digests=[[source.digest(v) for v in j] for j in original_jets]
    for model,original in zip(models,original_jets,strict=True):
        if not all(np.array_equal(v,w) for v,w in zip(fixed.physical(model,x),original,strict=True)):
            raise ArithmeticError("The full base six jets changed on opening the new position group")
    i=0
    parent=origin["field"]
    history=[]
    for step in range(1,o.steps+1):
        jets=[fixed.physical(m,x) for m in models]
        obs=[fixed.observation(m,j) for m,j in zip(models,jets,strict=True)]
        windows,coverage=compact.interior_supports(fixed,models,jets,obs,SPACE[0])
        source.emit("actual_additive_crown_windows",step=step,base=origin["field"],parent=parent,
                    windows=[[str(a),str(b)] for a,b in windows],**coverage)
        if not windows:break
        choices=[]
        for name,direction in candidate_directions(models,jets,obs,windows):
            candidate=quad.trial_on_direction(models,x,jets,obs,direction)
            if candidate is not None:choices.append((*candidate,name))
        if not choices:break
        _,alpha,x,obs,name=min(choices,key=lambda a:a[0])
        archive=o.out/f"actual-additive64-{step:03d}.npz"
        save_increment(archive,x,meta,origin)
        row=dict(parent=parent,field=quad.digest(archive),coefficient=source.digest(x),target=nested.TARGET,
                 strategy=name,line=alpha,observations=obs,space=list(SPACE),step=step,path=archive.name)
        source.emit("actual_additive_crown_accepted",**row)
        history.append(row);parent=row["field"];i=step
    record=dict(base=origin["field"],base_coefficient=origin["coefficient"],base_path=str(path.resolve()),
                initial_8=initial,base_observations=original_observations,base_six_jet_sha=original_digests,
                target=nested.TARGET,history=history,accepted=i,source=quad.digest(Path(__file__)))
    dest=o.out/"additive-receipt.json"
    dest.write_text(json.dumps(record,allow_nan=False,separators=(",",":"))+"\n")
    source.emit("actual_additive_crown_terminal",base=origin["field"],steps=i,field=parent,receipt=quad.digest(dest))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","warm","report","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--steps",type=int,default=12)
    args=p.parse_args()
    if args.steps<1:p.error("At least one physical trial is required")
    run(args)
