"""Include both genuinely missed material spans and remove the active numerical 8.61 wall."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def module(n):
    f=Path(__file__).with_name(n+".py")
    sp=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


guard=module("3f95_r262_ascending_released_curvature_repair")
fixed,quad,tail=guard.fixed,guard.quad,guard.tail
PARENT="6f55204efd2861dcb7c51451180789177c45dda4a1f7b9f5c47c788a83e0be23"
COEF="9ecc7722bec424c75a835a8b8d9ca70854a5078a461754ca2515ebd766aacea7"
MISSED=(55,56)
GUARD=8.64


def exchange(family,meta,base_x,physical_probes):
    l,h=MISSED[0]/64,(MISSED[-1]+1)/64
    t=np.unique(np.r_[np.linspace(l,h,85),np.linspace(.8725,.8745,31),physical_probes,
                      np.linspace(.7368,.7405,21),.8734899475524476])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(1024)+.5)*np.pi/(3*1024),
                     np.linspace(.468,.508,81),.488366201695793])
    return guard.physical_grid(family,meta,base_x,t,u)


def run(o):
    path=o.work/"guarded-result.json";doc=json.loads(path.read_bytes());rows=doc["history"];origin=rows[-1]
    if (doc["base"]!=guard.BASE or origin["field"]!=PARENT or origin["coefficient"]!=COEF or
        doc["new_steps"]!=0 or doc["replayed_guarded_steps"]!=44 or len(rows)!=45):
        raise ValueError("The exact complete 6f55 parent was not restored without any further optimization")
    (o.work/"original-6f55-replay.json").write_bytes(path.read_bytes())
    src,family=guard.source,fixed.family(o.manifest,None)
    x,_=guard.load_row(o.work,origin);bp=Path(doc["base_path"])
    if quad.digest(bp)!=guard.BASE:raise ValueError("Changed fixed 32-span base")
    with np.load(bp,allow_pickle=False) as z:base_x=z["x"].copy()
    _,meta,models,_=quad.inspect_source(o.manifest,o.warm,True)
    if src.digest(base_x)!="3d2731f7418ef866c1a3429dcd56e4c3b8da7c49bea1af7037ab2f997a865587":raise ValueError("Wrong 32-span control coefficients")
    L=meta["design"][3];quad.set_space(models,(32,16),L)
    for m in models:m["base"]=fixed.physical(m,base_x)
    quad.set_space(models,guard.SPACE,L);models+=tail.exterior_models(models)
    hist=models+[guard.latitude_grid(family,meta,base_x,rows[:13])]
    before=guard.observed(hist,x);old9=origin["observations"]+origin["tail_observations"]+[origin["dense_latitudes"]]
    if max(abs(v["gram"]-b["gram"]) for v,b in zip(before,old9,strict=True))>1e-13:raise ArithmeticError("Nine real parent grids changed")
    extra=exchange(family,meta,base_x,doc["parent_peak_proposals"]["radial_proposals"])
    models=hist+[extra];before+=guard.observed([extra],x)
    base_guard=guard.grid(family,meta,base_x)
    # Include the three actual previously unpaid R379 cells and their neighboring angles.
    gt=np.unique(np.r_[base_guard["t"],np.arange(16216,16252.5,.5)/16384])
    gu=np.unique(np.r_[base_guard["u"],np.arange(1248,1345,4)*np.pi/(3*8192),np.linspace(.154,.178,49)])
    dense_guard=guard.physical_grid(family,meta,base_x,gt,gu)
    del base_guard
    guard.CAP=GUARD
    true_g=fixed.observation(dense_guard,fixed.physical(dense_guard,x))
    if true_g["violation"] or true_g["K"]>=8.69:raise ArithmeticError(("Actual parent disagrees with its paid physical geometry",true_g))
    absmod=module("3f95_r262_ascending_absolute_peak");sites=module("3f95_r262_ascending_material_hotspots")
    low=module("3f95_r262_ascending_guarded_latitude_cone");opt=module("3f95_r262_ascending_material_cone")
    repaired,_=guard.load_row(o.work,rows[0])
    released=json.loads((o.released/"additive-receipt.json").read_bytes())
    full,_=guard.load_row(o.released,released["history"][-1]);relief=repaired-full
    src.emit("actual_exchanged_ten_grid_origin",field=PARENT,coefficient=COEF,target=origin["target"],base=guard.BASE,
             peaks=absmod.peaks(before).tolist(),independent=before[-1],guard=true_g,new_training_reserve=GUARD,
             physical_continuous_budget=8.69,extra_shape=[len(extra["t"]),len(extra["u"])],
             guard_shape=[len(gt),len(gu)])
    sparse_solver=module("3f95_r262_ascending_sparse_physical") if o.sparse_physical else None
    fresh_guard=GUARD
    active=origin;recorded=[]
    if o.recipe is not None:
        if not o.recipe_sha or quad.digest(o.recipe)!=o.recipe_sha:raise ValueError("Different selected exchange controls")
        saved=json.loads(o.recipe.read_bytes())
        if (saved["scheme"]!="ascending-ten-grid-exchange-v1" or saved["base"]!=guard.BASE or
            saved["parent"]!=PARENT or saved["coefficient"]!=COEF or saved["target"]!=origin["target"]
            or saved["guard"]!=GUARD or saved["source_spans"]!=list(MISSED)):
            raise ValueError("The complete physical chart or curve budget changed")
        recorded=saved["controls"]
    for i in range(len(recorded)+o.steps):
        jets=[fixed.physical(m,x) for m in models];gj=fixed.physical(dense_guard,x)
        given=recorded[i] if i<len(recorded) else None
        choices=[]
        if given is None and o.sparse_physical:
            if i==len(recorded):
                src.emit("two_signed_sparse_physical_fixture",**sparse_solver.fixture())
                if o.fine_frame or o.paid_root_receipt:
                    from types import SimpleNamespace
                    calc=module("3f95_r262_ascending_31b_projected_curvature")
                    if active["field"]!=calc.FIELD:raise ValueError("The refined guard needs the exact 31b3 increment")
                    result=o.work/"31b3-five-curvature-roots.json"
                    if o.paid_root_receipt:
                        result=o.paid_root_receipt
                        if quad.digest(result)!="2c6e203170faab978ad7328c1bc68752dbbb5bbec9836b05ba8ba0cbf51d6ad7":
                            raise ValueError("Different original whole-curvature proof")
                    else:
                        calc.main(SimpleNamespace(original=o.original_proof,log=o.original_log,
                                  field=o.work/active["path"],base=bp,manifest=o.manifest,frame=o.fine_frame,
                                  out=result,depth=16))
                    finer=json.loads(result.read_bytes())
                    if o.paid_root_receipt:
                        if (finer["field"]!=active["field"] or finer["coefficient"]!=active["coefficient"] or
                            finer["base"]!=quad.digest(bp) or finer["target"]!=active["target"] or
                            not finer["original_whole_paid"] or finer["coverage"]!={"paid":626,"open":0,"over-budget":0}):
                            raise ValueError("The paid parent and its curvature guard differ")
                    witness=list(finer["root_lower"].values())
                    if witness:
                        ts=np.array([float.fromhex(z[1]) for z in witness])
                        us=np.array([(2*z[2]+1)*np.pi/(6*finer["nu"]) for z in witness])
                        ngt=np.unique(np.r_[gt,np.clip((ts[:,None]+np.arange(-3,4)/16384).ravel(),0.,1.)])
                        ngu=np.unique(np.r_[gu,np.clip((us[:,None]+np.arange(-3,4)*np.pi/(3*finer["nu"])).ravel(),0.,np.pi/3)])
                        dense_guard=guard.physical_grid(family,meta,base_x,ngt,ngu)
                        gj=fixed.physical(dense_guard,x)
                    if o.paid_root_receipt:
                        fresh_guard=8.66
                        guard.CAP=fresh_guard
                        actual_guard=fixed.observation(dense_guard,gj)
                        if actual_guard["violation"] or not GUARD<actual_guard["K"]<fresh_guard:
                            raise ArithmeticError(("Restored physical curvature witness differs",actual_guard))
                    src.emit("true_31b3_guard_with_projected_witnesses",training_cap=fresh_guard,physical_budget=8.69,proof=quad.digest(result),signed=witness,
                             full=guard.fixed.observation(dense_guard,gj),all_five_roots=finer["coverage"])
            for label,d,report in sparse_solver.model_directions(fixed,tail.curvature,opt,models,jets,before,dense_guard,gj,fresh_guard):
                src.emit("actual_full_physical_LSMR_direction",field=active["field"],method=label,**report)
                if d is None:continue
                trial=guard.guarded_trial(models,x,jets,before,dense_guard,gj,d,refine_wall=True,absolute=absmod,policy="union")
                if trial:choices.append((*trial,label))
        else:
            windows,_=tail.compact.interior_supports(fixed,hist[:8],jets[:8],before[:8],guard.SPACE[0],end=1)
            rms=list(tail.candidate_directions(hist[:8],jets[:8],before[:8],windows,selected="overlay-16-rms22"))
            if len(rms)!=1:raise ArithmeticError("Missing actual physical RMS direction")
            top=float(absmod.peaks(before).max())
            extras,audit=sites.directions(fixed,models,jets,before,limit=14,common_peak=top)
            src.emit("actual_exchanged_ray_columns",field=active["field"],sites=audit)
            if given is not None:
                label=given["choice"]
                if (given["parent"]!=active["field"] or given["step"]!=45+i or label not in ("exchange10-affine","exchange10-tangent")):
                    raise ValueError("The ten-grid physical ancestry changed")
                d,_=low.options((fixed,tail.curvature,opt),models,jets,absmod.normalization(before),dense_guard,gj,
                                GUARD,rms[0][1],guard.controls(),relief,recorded=given,anchored=label.endswith("-tangent"),extra_seeds=extras)
                trial=guard.guarded_trial(models,x,jets,before,dense_guard,gj,d,absolute=absmod,policy="union",only_line=given["line"])
                if trial is None:raise ArithmeticError("The actual ten-grid replay failed its former nonlinear gates")
                choices.append((*trial,label))
            else:
                for tangent in (False,True):
                    label="exchange10-"+("tangent" if tangent else "affine")
                    d,record=low.options((fixed,tail.curvature,opt),models,jets,absmod.normalization(before),dense_guard,gj,
                                         GUARD,rms[0][1],guard.controls(),relief,anchored=tangent,extra_seeds=extras)
                    src.emit("actual_exchanged_cone_columns",field=active["field"],method=label,**record)
                    if d is None:continue
                    trial=guard.guarded_trial(models,x,jets,before,dense_guard,gj,d,refine_wall=True,absolute=absmod,policy="union")
                    if trial:choices.append((*trial,label))
        if not choices:break
        _,alpha,x,new,gg,label=min(choices,key=lambda c:c[0])
        num=45+i;name=f"genuine-exchanged-{num:03d}.npz"
        tail.save_increment(o.work/name,x,meta,dict(field=guard.BASE,coefficient=src.digest(base_x)),True)
        field=quad.digest(o.work/name)
        row=dict(step=num,field=field,coefficient=src.digest(x),path=name,parent=active["field"],choice=label,line=alpha,
                 observations=new[:4],tail_observations=new[4:8],dense_latitudes=new[8],exchange_latitudes=new[9],
                 guard=gg,base=guard.BASE,target=origin["target"],support_end="1")
        src.emit("actual_exchanged_true_field",before=absmod.peaks(before).tolist(),after=absmod.peaks(new).tolist(),**row)
        if given is not None and (row["field"],row["coefficient"])!=(given["field"],given["coefficient"]):
            raise ArithmeticError("Saved ten-grid coordinates regained a different actual position")
        rows.append(row);active=row;before=new
    doc.update(history=rows,replayed_exchanged=len(recorded),new_steps=len(rows)-45-len(recorded),
               accepted=len(rows)-1,exchanged_start=PARENT,exchanged_comparison_step=44+len(recorded),
               prescribed_curvature_cap=fresh_guard,continuous_curvature_budget=8.69)
    path.write_text(json.dumps(doc,allow_nan=False,separators=(",",":"))+"\n")
    src.emit("actual_exchanged_terminal",field=active["field"],coefficient=active["coefficient"],
             steps=doc["new_steps"],receipt=quad.digest(path))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("manifest","warm","work","released"):p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--steps",default=12,type=int)
    p.add_argument("--sparse-physical",action="store_true",help="Use all 3150 clamped XYZ coefficients on fresh steps")
    p.add_argument("--recipe",type=Path);p.add_argument("--recipe-sha")
    for name in ("original-proof","original-log","fine-frame"):p.add_argument("--"+name,type=Path)
    p.add_argument("--paid-root-receipt",type=Path,help="Reuse the directed whole-curvature closure of the exact 31b3 parent. Fresh steps use 8.66 and the same 8.69 scientific budget.")
    o=p.parse_args()
    if o.paid_root_receipt and (not o.sparse_physical or o.fine_frame or not o.recipe):raise ValueError("Select one exact parent method")
    if not 0<=o.steps<=20 or (not o.steps and o.recipe is None):raise ValueError("Unexpected number of physical iterations")
    run(o)
