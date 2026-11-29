"""Run115 finite physical conclusions. One complete natural receipt precedes repository publication."""
import argparse
from copy import deepcopy
from pathlib import Path
import observe_prescribed_exit_shoulders as inherited

core=inherited.core
receipt=core.parent.receipt
original_durable=receipt.durable_measurements

SHAPE=("minimum_true_endpoint_dwell_retained_ratio","maximum_actual_each_end_dwell_deduction",
       "maximum_sampled_arc_out_of_plane_height","maximum_true_arc_curvature_analytic_upper",
       "minimum_physical_lift_scale","maximum_old_clock_physical_inverse_residual",
       "minimum_physical_anchor_dwell","minimum_unscaled_covariance_around_returned_mean",
       "maximum_same_position_JVP_real_secant_gap","maximum_same_position_transpose_contraction_gap")
COMPACT=("summary","runner_output_inventory","finite_stage_conclusions","measured_stage_values",
    "frozen_macro_lip_fields_measured_values","frozen_macro_lip_fields","finite_terminal_conclusions",
    "returned_mesh_identities","four_piece_physical_torus","terminal_true_phase_counts",
    "R881_shared_finite_model_statements","nonplanar_turn_stage_headlines","nonplanar_turn_final_family_headlines")


def pick(d,keys):
    return {k:d[k] for k in keys if isinstance(d,dict) and k in d}


def physical(v):
    if not isinstance(v,dict):
        return v
    return {k:dict(**pick(t,("requested_phases","returned_phases","original_failures")),
                   extrema=pick(t.get("extrema",{}),SHAPE)) for k,t in v.items()
            if k in ("inner","outer") and isinstance(t,dict)}


def repo_headlines(records):
    compact=original_durable(records)
    chosen={k:compact[k] for k in COMPACT if k in compact}
    for k,v in compact.items():
        if "mesh" in k or k in ("terminal_supplements","summary","complete_returned_terminal_meshes"):
            chosen[k]=v
    return chosen


def documents(value,note):
    records,files=inherited.documents(value,note)
    root=Path(value["command"][-1])
    stage_rows={}
    details={}
    for path in sorted(root.glob("stage-*-return.json")):
        parts=core.read(path,{"actual","history","independent_endpoint_domain","stage","status","error"})
        history=parts.get("history") or {}
        actual=parts.get("actual") or {}
        response=history.get("physical_shape_response") or {}
        locations=actual.get("central_nonplanar_gram_addresses") or {}
        item=pick(parts,("stage","status","error"))
        item.update(pick(response,("accepted_steps","completed_iterations","original_word_change_by_lip")))
        for name,loc in locations.items():
            item[name]=pick(loc,("phase","material_x","psi","upper_to_lower_arclength","segment_kind",
                 "turn_or_dwell_index","signed_physical_gram_change_ll_lq_qq","signed_relative_eigenvalues","error"))
        stage_rows[path.name]=item
        details[path.name]={"training":response,"validation":locations,
                "moments":physical(parts.get("independent_endpoint_domain")),
                "training_worst":[pick(a,("piece","maximum_true_initial_operator","maximum_mixed_difference",
                    "maximum_angular_difference","physical_l","material_psi","alpha")) for a in history.get("lips",[])]}
    if stage_rows:
        records["nonplanar_turn_stage_headlines"]=inherited.table(stage_rows)
    if value.get("terminal"):
        if details:
            records["nonplanar_turn_stage_response"]=inherited.table(details)
        frozen={}
        for path in sorted(root.rglob("fixed-field-refinement.json")):
            for row in core.read(path,{"evaluations"}).get("evaluations",[]):
                for label,entry in (("fixed",row),("original physical rediscretization",row.get("original_complete_rediscretization"))):
                    if isinstance(entry,dict):
                        key=f"{path.relative_to(root)} {row['level']} {label}"
                        frozen[key]=dict(addresses=entry.get("central_nonplanar_gram_addresses"),
                            moments=physical(entry.get("positive_endpoint_domain")))
        if frozen:records["nonplanar_turn_frozen_response"]=inherited.table(frozen)
        ends={}
        for path in sorted(root.rglob("positive-endpoint-terminal.json")):
            ends[path.relative_to(root).as_posix()]=physical(core.read(path,{"inner","outer","error"}))
        if ends:records["nonplanar_turn_final_family_headlines"]=inherited.table(ends)
    else:
        records=repo_headlines(records)
        if details:
            last=max(details)
            records["current_actual_nonplanar_response"]={last:details[last]}
    return records,files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=core.parent.density.macro.original.runner
    # The inherited reducer replaces its private sheet fields with labels.
    # Give it a fresh nested observation on every publication of a cached stage.
    macro=core.parent.density.macro
    cached_piece=macro.piece_stage
    def independent_piece(name,sha):
        return deepcopy(cached_piece(name,sha))
    macro.piece_stage=independent_piece
    receipt.durable_measurements=repo_headlines
    receipt.install(runner,core.parent.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
