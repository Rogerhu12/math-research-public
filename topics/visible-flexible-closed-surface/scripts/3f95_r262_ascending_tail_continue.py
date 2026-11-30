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


def save_increment(path,x,meta,origin,release=False):
    with path.open("xb") as f:
        np.savez_compressed(f,x=x,space=list(SPACE),target_sha=nested.TARGET,
            source=meta["source"],design=list(meta["design"]),cut=meta["cut"],
            modal=json.dumps(meta["modal"],sort_keys=True),additive_base_field=origin["field"],
            additive_base_coefficient=origin["coefficient"],**({"physical_support_end":"1"} if release else {}))


def candidate_directions(models,jets,observations,windows,selected=None,priced=False,material_cone=False,guard_jet_pairs=(),recorded_cone=None):
    spans,modes=SPACE
    channels=3*modes+2
    rows=np.unique(np.concatenate([compact.support_rows(fixed,spans,a,b) for a,b in windows]))
    left,right=windows[0]
    for m in models:
        compact.check_radial_zeros(m,rows,left,right,windows[1:])
    peak=max(q["gram"] for q in observations)
    scales=[peak/q["gram"] for q in observations]
    for limit in (6,modes):
        prefix=f"overlay-{limit}-"
        if selected is not None and not selected.startswith(prefix):continue
        wanted=selected[len(prefix):] if selected else None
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
        choices=[]
        use_cone=(wanted in ("material-cone","material-majorant") or (wanted is None and material_cone))
        if wanted=="priced" or (wanted is None and priced and not use_cone):
            pricing=fixed.load("3f95_r262_ascending_priced_support")
            proposed,exchange=pricing.physical(curvature,local,jets,observations,raw,jac)
            source.emit("actual_priced_signed_support_rows",angular_limit=limit,iterations=exchange)
            choices.append(("priced",proposed))
        if wanted is None and not priced:
            choices,_=curvature.directions(base,local,np.zeros(len(active)),observations,raw,jac,True)
        elif wanted is not None and wanted.startswith("curvature"):
            labels=[f"curvature{v}-{z}" for v in (curvature.RESERVE,8.64) for z in (1.,.25)]
            selected_index=labels.index(wanted)
            solve=curvature.linprog
            calls=[]
            def selected_lp(*args,**kwargs):
                index=len(calls)
                calls.append(index)
                return solve(*args,**kwargs) if index==selected_index else SimpleNamespace(success=False)
            curvature.linprog=selected_lp
            try:
                choices,_=curvature.directions(base,local,np.zeros(len(active)),observations,raw,jac,True)
            finally:
                curvature.linprog=solve
            if len(calls)!=4:raise ArithmeticError("The four registered signed-curvature search directions changed")
        if wanted=="spectral" or (wanted is None and not priced):choices.append(("spectral",fixed.exchange(raw,jac,peak)))
        powers=(8,22,48) if use_cone or (len(models)>4 and priced and wanted is None) else (22,)
        if wanted is not None and wanted.startswith("rms"):
            powers=(int(wanted.removeprefix("rms")),)
        seeds=[]
        for power in powers:
            name=f"rms{power}"
            if wanted is None or wanted==name or use_cone:
                d=fixed.propose(raw,jac,peak,power)
                seeds.append((name,d))
                if wanted is None or wanted==name:choices.append((name,d))
        if use_cone:
            optimizer=fixed.load("3f95_r262_ascending_material_cone")
            methods=("affine","majorant") if wanted is None else (("affine",) if wanted=="material-cone" else ("majorant",))
            shape_pairs=[]
            for guard,guard_jets,reserve in guard_jet_pairs:
                r,a=guard["ops"]
                limited=dict(guard,ops=([v[:,rows] for v in r],[v[:,:,:count] for v in a]))
                shape_pairs.append((limited,guard_jets,reserve))
            for method,proposed,record in optimizer.physical_options(fixed,curvature,local,jets,observations,seeds,rows,spans,methods,shape_pairs,recorded=recorded_cone):
                source.emit("actual_all_material_eigen_exchange",angular_limit=limit,method=method,**record)
                choices.append(("material-cone" if method=="affine" else "material-majorant",proposed))
        for name,d in choices:
            if d is None or (wanted is not None and name!=wanted):continue
            delta=np.zeros((spans-1)*channels)
            delta[active]=d
            yield f"overlay-{limit}-{name}",delta



def exterior_models(models):
    result=[]
    for model in models:
        select=model["t"]>=float(compact.RIGHT)
        if not np.any(select):raise ValueError("An actual observer has no outer radial rows")
        r,a=model["ops"]
        result.append(dict(model,t=model["t"][select],g=model["g"][select],base=[v[select] for v in model["base"]],
                           ops=([v[select] for v in r],a)))
    return result


def controls(path,origin):
    if path is None:return []
    record=json.loads(path.read_bytes())
    if (record.get("scheme")!="actual-additive64-selected-directions-v1" or
        record["target"]!=nested.TARGET or record["base"]!=origin["field"] or
        record["base_coefficient"]!=origin["coefficient"] or not record["rows"]):
        raise ValueError("The actual parent does not match the supplied scalar recipe")
    ancestor=origin["field"]
    for i,row in enumerate(record["rows"],1):
        if (row["step"]!=i or row["parent"]!=ancestor or not 0<float(row["line"])<=1
            or len(row["field"])!=64 or len(row["coefficient"])!=64):
            raise ValueError("The selected physical scalar controls do not form a lineage")
        ancestor=row["field"]
    return record["rows"]


def exact_control_trial(models,x,jets,obs,direction,alpha):
    y=x+alpha*direction
    fresh=[fixed.observation(m,fixed.physical(m,y)) for m in models]
    for model,j,old,new in zip(models,jets,obs,fresh,strict=True):
        dv=quad.delta_jets(model,direction)
        c,b,q=quad.coefficients(model,j,dv)
        predicted=float(fixed.op(c+alpha*(b+alpha*q)).max())
        if (new["violation"] or abs(predicted-new["gram"])>1e-12 or
            new["gram"]>=old["gram"]*(1-quad.GAIN)):
            raise ArithmeticError("A retained scalar trial did not pass its original exact quadratic and nonlinear physical gates")
    return max(q["gram"] for q in fresh),alpha,y,fresh

def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    quad.check_fixture()
    if getattr(o,"material_cone",False):
        source.emit("nonzero_all_material_eigen_exchange_fixture",**fixed.load("3f95_r262_ascending_material_cone").fixture())
    if o.price_rows:source.emit("nonzero_signed_exchange_fixture",**fixed.load("3f95_r262_ascending_priced_support").fixture())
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
    recipe=controls(o.replay_recipe,origin)
    outer=exterior_models(models)
    opened=False
    i=0
    parent=origin["field"]
    history=[]
    for step in range(1,len(recipe)+o.steps+1):
        saved=recipe[step-1] if step<=len(recipe) else None
        if saved:
            release=saved.get("support_end","15/16")=="1"
            if opened and not release:raise ValueError("An earlier physical step has already opened the tail")
        else:
            release=opened or o.release_tail
        if step==len(recipe)+1 and o.expect_parent and (parent,source.digest(x))!=tuple(o.expect_parent):
            raise ValueError("The actually replayed additive field differs from the specified physical predecessor")
        observed_models=models+outer if release else models
        jets=[fixed.physical(m,x) for m in observed_models]
        obs=[fixed.observation(m,j) for m,j in zip(observed_models,jets,strict=True)]
        windows,coverage=compact.interior_supports(fixed,observed_models,jets,obs,SPACE[0],end=1 if release else compact.RIGHT)
        source.emit("actual_additive_crown_windows",step=step,base=origin["field"],parent=parent,
                    windows=[[str(a),str(b)] for a,b in windows],**coverage)
        if not windows:
            if saved:raise ValueError("The recorded physical windows cannot be recovered")
            break
        old_observations=obs
        choices=[]
        for name,direction in candidate_directions(observed_models,jets,obs,windows,saved["strategy"] if saved else None,priced=o.price_rows and saved is None,material_cone=getattr(o,"material_cone",False) and saved is None):
            candidate=(exact_control_trial(observed_models,x,jets,obs,direction,float(saved["line"])) if saved else
                       quad.trial_on_direction(observed_models,x,jets,obs,direction))
            if candidate is not None:choices.append((*candidate,name))
        if not choices:
            if saved:raise ArithmeticError("The selected direction could not be regenerated")
            break
        _,alpha,x,obs,name=min(choices,key=lambda a:a[0])
        archive=o.out/f"actual-additive64-{step:03d}.npz"
        save_increment(archive,x,meta,origin,release)
        row=dict(parent=parent,field=quad.digest(archive),coefficient=source.digest(x),target=nested.TARGET,
                 strategy=name,line=alpha,observations=obs[:4],space=list(SPACE),step=step,path=archive.name)
        if release:
            if not all(q["violation"]==0 for q in obs):
                raise ArithmeticError("Released support failed its actual exterior shape gates")
            row.update(support_end="1",tail_input=old_observations[4:],tail_observations=obs[4:]);opened=True
        if saved and any(row[k]!=saved[k] for k in ("step","parent","strategy","line","field","coefficient")):
            raise ArithmeticError(("The actual scalar-control replay changed the coefficient or archive",step,row["field"],saved["field"]))
        source.emit("actual_additive_crown_accepted",**row)
        history.append(row);parent=row["field"];i=step
    record=dict(base=origin["field"],base_coefficient=origin["coefficient"],base_path=str(path.resolve()),
                initial_8=initial,base_observations=original_observations,base_six_jet_sha=original_digests,
                target=nested.TARGET,history=history,accepted=i,source=quad.digest(Path(__file__)),
                verified_recipe=quad.digest(o.replay_recipe) if o.replay_recipe else None,
                replayed_steps=len(recipe),new_steps=i-len(recipe))
    dest=o.out/"additive-receipt.json"
    dest.write_text(json.dumps(record,allow_nan=False,separators=(",",":"))+"\n")
    control_path=o.out/"selected-directions.json"
    small=dict(scheme="actual-additive64-selected-directions-v1",target=nested.TARGET,
               base=origin["field"],base_coefficient=origin["coefficient"],
               rows=[{k:r[k] for k in ("step","parent","strategy","line","field","coefficient","support_end") if k in r} for r in history])
    control_path.write_text(json.dumps(small,allow_nan=False,separators=(",",":"))+"\n")
    source.emit("actual_additive_crown_terminal",base=origin["field"],steps=i,field=parent,
                receipt=quad.digest(dest),selected_scalar_recipe=quad.digest(control_path))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","warm","report","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--steps",type=int,default=12,help="Additional new physical optimization steps after any exact replay")
    p.add_argument("--price-rows",action="store_true",help="Use row-exchange and weighted least squares for new directions; recorded ancestors retain their selected method")
    p.add_argument("--material-cone",action="store_true",help="Price fresh signed Rayleigh rays on all genuine grids within explicit physical displacement directions")
    p.add_argument("--release-tail",action="store_true",help="Allow new true position increments through t=1 after a protected-parent replay")
    p.add_argument("--replay-recipe",type=Path,help="Small controls with original per-step source and coefficient SHA values")
    p.add_argument("--expect-parent",nargs=2,metavar=("FIELD","COEFFICIENT"),help="Require the literal reconstructed starting group before any new physical step")
    args=p.parse_args()
    if args.steps<0 or (args.steps==0 and not args.replay_recipe):p.error("Specify a selected exact replay or at least one new physical step")
    run(args)
