"""Evaluate the genuinely new wider terminal layer on its complete physical parent.

The four old material stages retain their original basis.  A fifth layer uses
a different basis and is composed at the input.  No coefficient concatenation,
old model solve, or old complete physical grid evaluation is used.
"""
import argparse,importlib,json,time
from pathlib import Path
import numpy as np
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_apply_the_two_qualified_new_reference_material_layers_to_only_new_true_points_of_the_frozen_complete_spindle as actual


def compose_complete_movie(bare,parent_family,new_family=None):
    movie=actual.MaterialMovie(bare,parent_family)
    return movie if new_family is None else actual.MaterialMovie(movie,new_family)


def main():
    parser=argparse.ArgumentParser()
    for key in ("config","movie-config","input","models","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    cfg=json.loads(args.config.read_text());movie_cfg=json.loads(args.movie_config.read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    counts=dict(world_instances_constructed=0,new_complete_models=0,
        old_complete_models_repeated=0,old_physical_grid_evaluations=0,new_pdes=0,
        actual_trial_layouts=0,accepted_actual_layers=0)
    report=json.loads((args.models/"summary.json").read_text())
    by_index={int(row["index"]):row for row in report["models"]}
    index=int(cfg["time_index"]);model=by_index[index]
    if not(model["accepted_for_actual_trial"] and model["status"]=="Solved"
           and model["numeric_gate"]<=cfg["numeric_gate"]):
        raise ArithmeticError("The unchanged complete original solved gate is required")
    if model["points"]!=cfg["expected_complete_points"] or not model["complete_selected_layouts"]:
        raise ArithmeticError("Both entire original layouts are required")
    with np.load(args.models/"proposed-new-reference-nine-time-material-family.npz",allow_pickle=False) as z:
        times=z["times"].copy();knots=z["knots"].copy()
        angular=int(z["angular"]);entry=float(z["entry_bound"]);proposed=z["coeff"].copy()
    if np.any(proposed[0]) or proposed.shape[1]!=1:
        raise ArithmeticError("The independent new family must leave the initial reference fixed")
    parent_path=args.input/cfg["parent_material_family"]
    parent_record=actual.record(parent_path)
    if parent_record["sha256"]!=cfg["parent_material_family_sha256"]:
        raise ArithmeticError("The complete original four-stage family changed")
    with np.load(parent_path,allow_pickle=False) as z:
        if not np.array_equal(times,z["times"]) or z["coeff"].shape[1]!=4 or np.any(z["coeff"][0]):
            raise ArithmeticError("All four stages and the exact physical clock are required")
        if int(z["angular"])>=angular or not(z["knots"][0]>knots[0] and z["knots"][-1]<knots[-1]):
            raise ArithmeticError("This trial is for the declared genuinely different wider basis")
    stem="new-initial-material-model-"+str(index)
    with np.load(args.models/(stem+"-base.npz"),allow_pickle=False) as z:
        x=z["x"].copy();u=z["u"].copy();W=z["W"].copy()
        G=z["reference_G"].copy();layout=z["layout"].copy()
    with np.load(args.models/(stem+"-solution.npz"),allow_pickle=False) as z:
        direction=z["material"].copy()
    if not np.array_equal(direction,proposed[index,0]):
        raise ArithmeticError("The actual direction differs from the complete original solution")
    if len(x)!=cfg["expected_complete_points"] or sorted(np.unique(layout).tolist())!=cfg["complete_layouts"]:
        raise ArithmeticError("A complete original layout was lost")
    if abs(mat.metric(G,mat.gram(W))["gram"]-model["base_peak"])>5e-11:
        raise ArithmeticError("The original physical baseline differs")
    t=float(times[index])
    if t<movie_cfg["new_initial"]["first_positive_time"]:
        raise ArithmeticError("The retained positive-time input assumption fails")
    restore_start=time.perf_counter_ns()
    module=importlib.import_module(Path(movie_cfg["source_script"]).stem)
    movie=compose_complete_movie(module.Movie(movie_cfg,args.input),parent_path)
    restore_ns=time.perf_counter_ns()-restore_start
    counts["world_instances_constructed"]=1
    retained=actual.RetainedPoints(actual.Frozen(movie,t),index,args.out,counts,
        cfg["frozen_physical_definition"],x,u,W,cfg["physical_batch"])
    layer=mat.Layer(knots,angular,entry)
    accepted=np.zeros_like(proposed);history=[]
    for trial,alpha in enumerate(cfg["amplitudes"]):
        alpha=float(alpha)
        if not(0<alpha<=1):raise ValueError("The original coefficient box must remain valid")
        layer.c[:]=alpha*direction;certificate=layer.certificate()
        predicted_drop=max(0.,model["base_peak"]-model["complete_linearized_peak"])
        target=model["base_peak"]-max(cfg["minimum_improvement"],
            cfg["sufficient_fraction"]*alpha*predicted_drop)
        reads=[];rejected=False
        for atlas in cfg["complete_layouts"]:
            ids=np.flatnonzero(layout==atlas)
            F=actual.pullback(retained,layer,x[ids],u[ids])
            value,I,N,II,K=actual.trial_report(F,G[ids])
            path=args.out/("actual-material-pullback-"+str(index)+"-"+str(trial)+"-"+str(atlas)+".npz")
            np.savez_compressed(path,x=x[ids],u=u[ids],W=mat.pack(F),G=I,N=N,II=II,K=K,
                reference_G=G[ids],source_x=F["q"],source_u=F["a"],
                material_J=F["J"],material_H=F["H"],time=t,
                definition=cfg["frozen_physical_definition"],
                reference_definition=cfg["fixed_reference_definition"])
            value.update(layout=int(atlas),trial=trial,alpha=alpha,retained=actual.record(path))
            reads.append(value);counts["actual_trial_layouts"]+=1
            print("WIDER_TERMINAL_ACTUAL_LAYOUT",json.dumps(dict(index=index,time=t,**value),
                default=mat.scalar,allow_nan=False),flush=True)
            if value["metric"]["gram"]>target:
                rejected=True
                break
        ok=not rejected and len(reads)==len(cfg["complete_layouts"])
        result=dict(index=index,time=t,trial=trial,alpha=alpha,required_peak=float(target),
            baseline_peak=model["base_peak"],complete_linearized_peak=model["complete_linearized_peak"],
            actual_complete_peak=max(row["metric"]["gram"] for row in reads),
            all_layouts_completed=len(reads)==len(cfg["complete_layouts"]),
            accepted=ok,actual_box_certificate=certificate,layouts=reads)
        history.append(result)
        (args.out/"trial-history.json").write_text(json.dumps(history,indent=2,default=mat.scalar)+"\n")
        print("WIDER_TERMINAL_ACTUAL_TRIAL",json.dumps(result,default=mat.scalar,allow_nan=False),flush=True)
        if ok:
            accepted[index,0]=layer.c;counts["accepted_actual_layers"]+=1
            break
    family=args.out/"accepted-independent-fifth-material-family.npz"
    np.savez_compressed(family,times=times,knots=knots,angular=angular,entry_bound=entry,
        coeff=accepted,parent_material_family_sha256=parent_record["sha256"],
        frozen_physical_definition=cfg["frozen_physical_definition"],
        fixed_reference_definition=cfg["fixed_reference_definition"],
        actual_trial_completed=True,actual_layer_accepted=bool(counts["accepted_actual_layers"]))
    ordered=dict(bare_movie_configuration=cfg["movie_config"],
        bare_movie_configuration_git_blob=cfg["movie_config_git_blob"],
        parent_family=parent_record,new_family=actual.record(family),
        bases_are_different=True,coefficient_concatenation_valid=False,
        composition_order="MaterialMovie(MaterialMovie(bare, complete_four_stage_parent), independent_fifth_family)",
        all_time_material_definition="The exact inherited nine physical times and quintic interpolation in each separate family. The new layer is zero at indices0 through7 and fixed at its actual accepted coefficient at index8.",
        initial_reference_unchanged=True,
        all_original_complete_layouts_passed=bool(counts["accepted_actual_layers"]),
        continuum_metric_certified=False)
    (args.out/"ordered-accepted-material-definition.json").write_text(json.dumps(ordered,indent=2)+"\n")
    state=dict(status="complete",counts=counts,models=[dict(index=index,time=t,attempts=history,
        accepted=bool(counts["accepted_actual_layers"]))],world_restore_ns=restore_ns,
        scientific_wall_ns=time.perf_counter_ns()-start,scope=cfg["scope"],
        frozen_physical_definition=cfg["frozen_physical_definition"],
        fixed_reference_definition=cfg["fixed_reference_definition"],
        files=[actual.record(path) for path in sorted(args.out.iterdir()) if path.name!="summary.json"])
    (args.out/"summary.json").write_text(json.dumps(state,indent=2,default=mat.scalar,allow_nan=False)+"\n")
    print("WIDER_TERMINAL_ACTUAL_COMPLETE",json.dumps(dict(status="complete",counts=counts,
        world_restore_ns=restore_ns,scientific_wall_ns=state["scientific_wall_ns"],
        accepted_family=actual.record(family),summary=actual.record(args.out/"summary.json")),
        default=mat.scalar,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
