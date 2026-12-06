"""One new wider-support, higher-angular terminal material model.

The input is the two complete, already retained fourth-material layouts of the
true terminal cap-corrected body.  Every original point and reference tensor is
kept.  No old geometry or old finite model is evaluated.  The fresh basis is
different from the four-stage parent's basis, so the two families remain
separate and are composed in order only after an actual pullback succeeds.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_solve_new_complete_material_spectra_from_all_retained_layouts_of_later_physical_spindle_inputs as model


def main():
    p=argparse.ArgumentParser()
    for name in ("config","input","out"):
        p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args()
    cfg=json.loads(a.config.read_text())
    a.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    manifest=json.loads((a.input/"input-manifest.json").read_text())
    for row in manifest:
        actual=model.record(a.input/row["name"])
        if actual["bytes"]!=row["bytes"] or actual["sha256"]!=row["sha256"]:
            raise ArithmeticError("A retained input changed: "+row["name"])
    parent_path=a.input/cfg["parent_material_family"]
    parent_record=model.record(parent_path)
    if parent_record["sha256"]!=cfg["parent_material_family_sha256"]:
        raise ArithmeticError("The complete four-stage parent differs")
    with np.load(parent_path,allow_pickle=False) as z:
        parent_times=z["times"].copy()
        parent_coeff=z["coeff"].copy()
        parent_knots=z["knots"].copy()
        parent_angular=int(z["angular"])
    times=np.asarray(cfg["physical_times"],dtype=float)
    if not np.array_equal(parent_times,times):
        raise ArithmeticError("The parent and actual physical clocks differ")
    if parent_coeff.shape[0]!=len(times) or parent_coeff.shape[1]!=4:
        raise ArithmeticError("All four parent material stages are required")
    if np.any(parent_coeff[0]):
        raise ArithmeticError("The carried parent changes the fixed initial metric")
    index=int(cfg["time_index"])
    basis=cfg["new_material_basis"]
    knots=np.asarray(basis["knots"],float)
    angular=int(basis["angular"])
    entry=float(basis["entry_bound"])
    if not (knots[0]<parent_knots[0] and knots[-1]>parent_knots[-1] and angular>parent_angular):
        raise ArithmeticError("This input must use genuinely broader support and a different angular basis")
    layer=mat.Layer(knots,angular,entry)
    chunks=[];reads=[]
    for spec in cfg["retained_actual_fields"]:
        path=a.input/spec["name"]
        with np.load(path,allow_pickle=False) as z:
            data={k:z[k].copy() for k in ("x","u","W","G","reference_G")}
            saved_time=float(z["time"]) if "time" in z else None
        n=len(data["x"])
        if n==0 or data["W"].shape!=(6,n,3) or len(data["u"])!=n:
            raise ArithmeticError("An entire true retained six-jet layout is required")
        if saved_time is not None and saved_time!=float(times[index]):
            raise ArithmeticError("The saved material field has a different actual time")
        reconstructed=mat.gram(data["W"])
        difference=float(np.max(abs(reconstructed-data["G"])))
        if difference>5e-11:
            raise ArithmeticError("The retained Gram disagrees with its six-jet")
        old_hard=(data["x"]<=float(parent_knots[0]))|(data["x"]>=float(parent_knots[-1]))
        now_live=(data["x"]>knots[0])&(data["x"]<knots[-1])
        extended=old_hard&now_live
        reads.append(dict(layout=int(spec["layout"]),points=n,retained=model.record(path),
            metric=mat.metric(data["reference_G"],reconstructed),
            saved_gram_reconstruction_error=difference,
            old_hard_points_newly_inside_support=int(extended.sum()),
            expanded_support_metric=None if not np.any(extended) else
                mat.metric(data["reference_G"][extended],reconstructed[extended])))
        chunks.append((data,int(spec["layout"])))
    x=np.concatenate([d["x"] for d,k in chunks])
    u=np.concatenate([d["u"] for d,k in chunks])
    W=np.concatenate([d["W"] for d,k in chunks],axis=1)
    G0=np.concatenate([d["reference_G"] for d,k in chunks])
    labels=np.concatenate([np.full(len(d["x"]),k,dtype=np.int64) for d,k in chunks])
    H,E,L,F=model.derivatives(W,G0,x,u,layer)
    before=float(np.max(abs(np.linalg.eigvalsh(H))))
    if abs(before-float(cfg["expected_retained_peak"]))>2e-8:
        raise ArithmeticError("This is not the declared terminal four-stage physical input")
    result,co=model.finite_cone_model(H,E,L,F,layer,cfg["solver_settings"],
        cfg["numeric_gate"],a.out,index,x,u,G0,labels)
    result.update(time=float(times[index]),layouts=reads,
        complete_selected_layouts=True,parent_material_family=parent_record,
        new_support=[float(knots[0]),float(knots[-1])],
        original_support=[float(parent_knots[0]),float(parent_knots[-1])],
        original_angular=parent_angular,new_angular=angular)
    coefficients=np.zeros((len(times),1,layer.size,2))
    if co is not None:
        coefficients[index,0]=co
    family=a.out/"proposed-new-reference-nine-time-material-family.npz"
    np.savez_compressed(family,times=times,knots=knots,angular=angular,
        entry_bound=entry,coeff=coefficients,
        parent_material_family_sha256=cfg["parent_material_family_sha256"],
        parent_material_family_file=cfg["parent_material_family"],
        physical_definition=cfg["physical_definition"],
        fixed_reference_definition=cfg["fixed_reference_definition"],
        actual_trial_completed=False,
        composition_order="full true physical movie after all four old material stages after this independent new layer")
    spec=dict(parent=parent_record,new_stage=model.record(family),
        physical_definition=cfg["physical_definition"],
        fixed_reference_definition=cfg["fixed_reference_definition"],
        bases_are_different=True,coefficients_must_not_be_concatenated=True,
        actual_nonlinear_step_accepted=False,
        actual_trial_required="Use the complete physical source and MaterialMovie(MaterialMovie(bare,parent),new_stage). Retain every new source six-jet, and check both complete material layouts before acceptance.")
    (a.out/"ordered-material-family-definition.json").write_text(json.dumps(spec,indent=2)+"\n")
    counts=dict(retained_actual_fields=len(chunks),retained_complete_layouts=len(chunks),
        retained_actual_points=len(x),new_complete_models=1,
        new_actual_world_evaluations=0,new_actual_physical_points=0,
        new_material_inversions=0,new_geometry_fits=0,new_pdes=0,
        previous_complete_models_repeated=0,actual_nonlinear_steps_accepted=0)
    summary=dict(status="complete",scope=cfg["scope"],models=[result],counts=counts,
        scientific_wall_ns=time.perf_counter_ns()-start,
        source_definition=cfg["physical_definition"],
        fixed_reference_definition=cfg["fixed_reference_definition"],
        files=[model.record(path) for path in sorted(a.out.iterdir()) if path.name!="summary.json"])
    (a.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2,allow_nan=False)+"\n")
    print("NEW_WIDER_TERMINAL_MATERIAL_MODEL",json.dumps(result,default=mat.scalar,allow_nan=False),flush=True)
    print("NEW_WIDER_TERMINAL_MATERIAL_COMPLETE",json.dumps(dict(counts=counts,
        scientific_wall_ns=summary["scientific_wall_ns"],
        proposed_family=model.record(family),summary=model.record(a.out/"summary.json")),
        default=mat.scalar,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
