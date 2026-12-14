"""Finite full-width shoulder conclusions for the original physical sources and returned terminal indices."""
import argparse
from pathlib import Path
import observe_continuous_material_dwells as dwell

core=dwell.core
table=core.parent.density.summaries.table
SIDE_FIELDS=("requested_phases","returned_phases","angles","native_width","material_width","developed_width",
             "central_length","radial_cells_per_angle","complete_cells","unresolved_cells","certified_gram_cells",
             "certified_curvature_cells_at_fixed_radius","fixed_comparison_radius","minimum_gram_determinant_lower","minimum_initial_determinant_lower",
             "initial_shoulder_error","failures","finite_extrema","native_constraints_returned_phases",
             "native_audit_station_and_angle_counts","native_constraint_extrema","native_constraint_errors")
SCOPE=("all_angle_all_phase_exit_horizontal_lower","all_phase_four_central_physical_dwell_lower",
       "all_phase_central_physical_covariance_lower","true_global_native_CK_exists_verified",
       "whole_surface_metric_through_arbitrary_refinement_verified","width_scope","fixed_radius_scope","error","requested_phases")

def shoulder(value):
    if not isinstance(value,dict):
        return value
    out=dwell.select(value,SCOPE)
    for key in ("outer","inner"):
        if key in value:
            group=value[key]
            out[key]=dwell.select(group,SIDE_FIELDS) if isinstance(group,dict) else group
    return out

def retention(value):
    if not isinstance(value,dict):
        return value
    fields=("minimum_actual_step_surplus_ratio","minimum_actual_twelve_step_surplus",
            "maximum_half_previous_surplus_minus_next","minimum_actual_final_surplus_over_initial",
            "minimum_actual_final_surplus")
    answer={}
    for side in ("outer","inner"):
        if side not in value:
            continue
        group=value[side]
        if isinstance(group,dict):
            item=dwell.select(group,("requested_phases","returned_phases","fully_protected_material_labels",
                                     "examined_material_labels","original_failures"))
            if "extrema" in group:
                item["extrema"]=dwell.select(group["extrema"],fields)
            answer[side]=item
        else:
            answer[side]=group
    return answer


def documents(value,note):
    records,files=dwell.documents(value,note)
    root=Path(value["command"][-1])
    terminal=value.get("terminal",False)
    stages=sorted(root.glob("stage-*-return.json"))
    selected=stages if terminal else stages[-1:]
    rows={};returns={}
    for path in selected:
        source=core.read(path,{"independent_complete_matching_width","independent_endpoint_domain"})
        if "independent_endpoint_domain" in source:
            returns[path.name]=retention(source["independent_endpoint_domain"])
        if "independent_complete_matching_width" in source:
            rows[path.name]=shoulder(source["independent_complete_matching_width"])
    if returns:
        records["true_four_corner_surplus_by_stage"]=table(returns)
    if rows:
        records["complete_transverse_polynomial_by_stage"]=table(rows)
    fixed={};frozen={}
    if terminal:
        for path in sorted(root.rglob("fixed-field-refinement.json")):
            for row in core.read(path,{"evaluations"}).get("evaluations",[]):
                for label,entry in (("fixed",row),("physical_rediscretization",row.get("original_complete_rediscretization"))):
                    if isinstance(entry,dict) and "positive_endpoint_domain" in entry:
                        key=f"{path.relative_to(root)} {row['level']} {label}"
                        frozen[key]=retention(entry["positive_endpoint_domain"])
                    if isinstance(entry,dict) and "independent_complete_matching_width" in entry:
                        key=f"{path.relative_to(root)} {row['level']} {label}"
                        fixed[key]=shoulder(entry["independent_complete_matching_width"])
    if frozen:
        records["true_four_corner_surplus_by_frozen_field"]=table(frozen)
    if fixed:
        records["complete_transverse_polynomial_by_frozen_field"]=table(fixed)
    outputs={}
    for path in sorted(root.rglob("prescribed-exit-shoulders-terminal.json")):
        uri=core.ident(path,root)
        source=core.read(path,set(SCOPE)|{"outer","inner"})
        outputs[uri["path"]]=dict(original=uri,actual=shoulder(source))
    if outputs:
        records["prescribed_physical_exit_terminal"]=outputs
    end={}
    for path in sorted(root.rglob("positive-endpoint-terminal.json")):
        datum=core.read(path,{"outer","inner","error"})
        end[path.relative_to(root).as_posix()]=retention(datum)
    if end:
        records["true_four_corner_surplus_by_terminal"]=table(end)
    completed={}
    for path in sorted(root.rglob("closed-geometry-index.json")):
        v=core.read(path,{"phase_count","completed_phases","all_phase_measurements_returned","complete_requested_meshes","errors"})
        if "errors" in v and isinstance(v["errors"],list):
            errors=v["errors"];v["original_error_count"]=len(errors)
            v["errors"]=errors[:1]
        completed[path.relative_to(root).as_posix()]=v
    if completed:
        records["terminal_true_phase_counts"]=table(completed)
    return records,files

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=core.parent.density.macro.original.runner
    core.parent.receipt.install(runner,core.parent.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))


# Common driver formulas retain their caller-supplied dependencies.
def shared_physical(SHAPE, pick, v):
    if not isinstance(v,dict):
        return v
    return {k:dict(**pick(t,("requested_phases","returned_phases","original_failures")),
                   extrema=pick(t.get("extrema",{}),SHAPE)) for k,t in v.items()
            if k in ("inner","outer") and isinstance(t,dict)}


def shared_reduce_three(deepcopy, pick, data):
    if not isinstance(data,dict):
        return {}
    if "error" in data:
        return {"error":deepcopy(data["error"])}
    out={}
    for side,y in data.items():
        if not isinstance(y,dict):
            continue
        a=pick(y,("requested_phases","returned_phases","angles","evaluated_dwell_longitudes",
                  "zero_width","positive_but_three_distinct_labels_unrepresentable","initial_error"))
        a["errors"]=y.get("errors",[])
        a["worst"]={}
        for key,row in y.get("worst",{}).items():
            a["worst"][key]=pick(row,("value","waypoint","phase","psi","upper_to_lower_arclength",
                                 "initial_qq","initial_lq","actual_qq","actual_lq","represented_actual_operator",
                                 "actual_world_direction_derivative_squared","dwell_start","dwell_length"))
        out[side]=a
    return out


def shared_repo_headlines(COMPACT, original_durable, records):
    compact=original_durable(records)
    chosen={k:compact[k] for k in COMPACT if k in compact}
    for k,v in compact.items():
        if "mesh" in k or k in ("terminal_supplements","summary","complete_returned_terminal_meshes"):
            chosen[k]=v
    return chosen


def shared_straight_three(deepcopy, pick, data):
    if not isinstance(data,dict):
        return {}
    if "error" in data:
        return {"error":deepcopy(data["error"])}
    out={}
    for side,y in data.items():
        if not isinstance(y,dict):
            continue
        a=pick(y,("requested_phases","returned_phases","angles","evaluated_dwell_longitudes",
                  "zero_width","positive_but_three_distinct_labels_unrepresentable","initial_error"))
        a["errors"]=y.get("errors",[])
        a["worst"]={}
        for key,row in y.get("worst",{}).items():
            a["worst"][key]=pick(row,("value","waypoint","phase","psi","upper_to_lower_arclength",
                                 "initial_qq","initial_lq","actual_qq","actual_lq","represented_actual_operator",
                                 "actual_world_direction_derivative_squared","dwell_start","dwell_length"))
        out[side]=a
    return out
