"""A genuinely new early material model after the first accepted true map, using both entire returned layouts."""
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
        parent=z["coeff"].copy();parent_times=z["times"].copy()
    times=np.asarray(cfg["physical_times"],dtype=float)
    index=int(cfg["time_index"]);arrays=[];field_records=[];worst_gram=0.
    assert np.array_equal(parent_times,times)
    with np.load(args.input/cfg["first_material_family"],allow_pickle=False) as z:
        assert np.array_equal(z["times"],times)
        assert np.array_equal(parent[index,0],z["coeff"][index,0])
        assert np.array_equal(z["knots"],knots) and int(z["angular"])==angular
    assert not np.any(parent[index,1:]),"The retained early parent has unexpected additional active layers"
    for spec in cfg["retained_actual_fields"]:
        with np.load(args.input/spec["name"],allow_pickle=False) as z:
            data={key:z[key].copy() for key in ("x","u","W","G","reference_G")}
            assert float(z["time"])==float(times[index])
        assert len(data["x"])==spec["points"]
        assert len(data["u"])==len(data["x"]) and data["W"].shape[1]==len(data["x"])
        error=float(np.max(abs(mat.gram(data["W"])-data["G"])))
        if error>5e-11:raise ArithmeticError("The retained true first material field differs from its actual Gram")
        worst_gram=max(worst_gram,error)
        arrays.append((data,int(spec["layout"])))
        field_records.append(dict(name=spec["name"],layout=int(spec["layout"]),points=len(data["x"]),
            saved_gram_reconstruction_error=error))
    x=np.concatenate([a["x"] for a,k in arrays]);u=np.concatenate([a["u"] for a,k in arrays])
    W=np.concatenate([a["W"] for a,k in arrays],axis=1)
    G0=np.concatenate([a["reference_G"] for a,k in arrays])
    labels=np.concatenate([np.full(len(a["x"]),k,dtype=int) for a,k in arrays])
    assert len(x)==cfg["expected_points"]
    gram_error=worst_gram
    layer=mat.Layer(knots,angular,entry)
    H,E,L,F=model.derivatives(W,G0,x,u,layer)
    index=int(cfg["time_index"])
    result,co=model.finite_cone_model(H,E,L,F,layer,cfg["solver_settings"],cfg["numeric_gate"],
        args.out,index,x,u,G0,labels)
    result.update(time=float(times[index]),retained_layout_indices=[k for a,k in arrays],
        retained_actual_fields=field_records,complete_selected_layouts=True,
        saved_gram_reconstruction_error=gram_error)
    coefficients=np.zeros((len(times),1,layer.size,2))
    if co is not None:coefficients[index,0]=co
    family=args.out/"proposed-new-reference-nine-time-material-family.npz"
    np.savez_compressed(family,times=times,knots=knots,angular=angular,entry_bound=entry,coeff=coefficients,
        source_definition=cfg["physical_definition"],fixed_reference_definition=cfg["new_initial_definition"],
        actual_trial_completed=False)
    np.savez_compressed(args.out/"retained-early-layout-selection.npz",layout=labels,
        original_layout_sizes=np.asarray([len(a["x"]) for a,k in arrays]),
        retained_layouts=np.asarray([k for a,k in arrays]))
    counts=dict(retained_actual_fields=len(arrays),retained_complete_layouts=len(arrays),
        retained_actual_points=len(x),new_complete_models=1,new_actual_world_evaluations=0,
        new_actual_physical_points=0,new_material_inversions=0,new_geometry_fits=0,new_pdes=0,
        previous_complete_models_repeated=0)
    summary=dict(status="complete",scope=cfg["scope"],models=[result],counts=counts,
        scientific_wall_ns=time.perf_counter_ns()-start,
        source_definition=cfg["physical_definition"],fixed_reference_definition=cfg["new_initial_definition"],
        files=[model.record(path) for path in sorted(args.out.iterdir()) if path.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(summary,default=mat.scalar,indent=2)+"\n")
    print("NEW_EARLY_POST_PULLBACK_MATERIAL_MODEL",json.dumps(result,default=mat.scalar),flush=True)
    print("NEW_EARLY_POST_PULLBACK_MATERIAL_FINISHED",json.dumps(dict(counts=counts,
        scientific_wall_ns=summary["scientific_wall_ns"],summary=model.record(args.out/"summary.json"),
        proposed_family=model.record(family)),default=mat.scalar),flush=True)


if __name__=="__main__":main()
