"""One new complete material model from two already retained full early layouts."""
import argparse,json,time
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_solve_new_complete_material_spectra_from_all_retained_layouts_of_later_physical_spindle_inputs as model


def main():
    p=argparse.ArgumentParser()
    for name in ("config","input","out"):p.add_argument("--"+name,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_text());args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    for row in json.loads((args.input/"input-manifest.json").read_text()):
        actual=model.record(args.input/row["name"])
        assert actual["bytes"]==row["bytes"] and actual["sha256"]==row["sha256"]
    with np.load(args.input/cfg["material_basis_file"],allow_pickle=False) as z:
        knots=z["knots"].copy();angular=int(z["angular"]);entry=float(z["entry_bound"])
    times=np.asarray(cfg["physical_times"],dtype=float)
    with np.load(args.input/cfg["retained_early_bundle"],allow_pickle=False) as z:
        data={key:z[key].copy() for key in ("x","u","W","G","reference_G","layout_cut")}
    cuts=np.asarray(data["layout_cut"],dtype=int)
    assert cuts.ndim==1 and len(cuts)==4 and cuts[0]==0 and cuts[-1]==len(data["x"])
    assert np.all(np.diff(cuts)>0)
    ids=np.concatenate([np.arange(cuts[k],cuts[k+1]) for k in cfg["retained_layouts"]])
    labels=np.concatenate([np.full(cuts[k+1]-cuts[k],k,dtype=int) for k in cfg["retained_layouts"]])
    x=data["x"][ids];u=data["u"][ids];W=data["W"][:,ids];G0=data["reference_G"][ids]
    gram_error=float(np.max(abs(mat.gram(W)-data["G"][ids])))
    if gram_error>5e-11:raise ArithmeticError("The retained field differs from its saved first form")
    layer=mat.Layer(knots,angular,entry)
    H,E,L,F=model.derivatives(W,G0,x,u,layer)
    index=int(cfg["time_index"])
    result,co=model.finite_cone_model(H,E,L,F,layer,cfg["solver_settings"],cfg["numeric_gate"],
        args.out,index,x,u,G0,labels)
    result.update(time=float(times[index]),retained_layout_indices=cfg["retained_layouts"],
        original_bundle_cuts=cuts.tolist(),complete_selected_layouts=True,
        saved_gram_reconstruction_error=gram_error)
    coefficients=np.zeros((len(times),1,layer.size,2))
    if co is not None:coefficients[index,0]=co
    family=args.out/"proposed-new-reference-nine-time-material-family.npz"
    np.savez_compressed(family,times=times,knots=knots,angular=angular,entry_bound=entry,coeff=coefficients,
        source_definition=cfg["physical_definition"],fixed_reference_definition=cfg["new_initial_definition"],
        actual_trial_completed=False)
    np.savez_compressed(args.out/"retained-early-layout-selection.npz",bundle_indices=ids,layout=labels,
        original_cuts=cuts,retained_layouts=np.asarray(cfg["retained_layouts"]))
    counts=dict(retained_bundles=1,retained_complete_layouts=len(cfg["retained_layouts"]),
        retained_actual_points=len(ids),new_complete_models=1,new_actual_world_evaluations=0,
        new_actual_physical_points=0,new_material_inversions=0,new_geometry_fits=0,new_pdes=0,
        previous_complete_models_repeated=0)
    summary=dict(status="complete",scope=cfg["scope"],models=[result],counts=counts,
        scientific_wall_ns=time.perf_counter_ns()-start,
        source_definition=cfg["physical_definition"],fixed_reference_definition=cfg["new_initial_definition"],
        files=[model.record(path) for path in sorted(args.out.iterdir()) if path.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2)+"\n")
    print("EARLY_COMPLETE_MATERIAL_MODEL",json.dumps(result,default=mat.scalar),flush=True)
    print("EARLY_COMPLETE_MATERIAL_FINISHED",json.dumps(dict(counts=counts,
        scientific_wall_ns=summary["scientific_wall_ns"],summary=model.record(args.out/"summary.json"),
        proposed_family=model.record(family)),default=mat.scalar),flush=True)


if __name__=="__main__":main()
