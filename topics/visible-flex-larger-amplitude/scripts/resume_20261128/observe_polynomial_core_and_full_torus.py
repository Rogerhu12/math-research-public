"""Full-phase core certificates and independently measured whole-torus geometry for the repaired physical input."""
import argparse
from pathlib import Path
import observe_safe_five_arc_torus as parent

read=parent.density.macro.original.selected_fields
ident=parent.density.macro.original.identities.identity


def documents(value,note):
    measurements,files=parent.documents(value,note)
    root=Path(value["command"][-1]);models={};by_stage={};by_fixed={};by_terminal={}
    def register(value):
        if not isinstance(value,dict):return value
        label=value.get("physical_divisions")
        if label is not None:
            key=str(label)
            if key not in models or models[key]==value:
                models[key]=value
                return dict(shared_physical_divisor=label)
        return value
    for p in sorted(root.glob("stage-*-return.json")):
        data=read(p,{"separate_actual_prefix_and_collars","analytic_bounds"})
        row={}
        for key in ("separate_actual_prefix_and_collars","analytic_bounds"):
            source=data.get(key)
            if isinstance(source,dict) and "finite_polynomial_core" in source:
                row[key]=register(source["finite_polynomial_core"])
        if row:by_stage[p.name]=row
    for p in sorted(root.rglob("fixed-field-refinement.json")):
        data=read(p,{"evaluations"});levels={}
        for entry in data.get("evaluations",[]):
            selections={}
            for name in ("primary","original_complete_rediscretization"):
                rec=entry if name=="primary" else entry.get(name)
                if not isinstance(rec,dict):continue
                for field in ("consistent_prefix_and_stencil","separate_actual_prefix_and_collars"):
                    prefix=rec.get(field)
                    if isinstance(prefix,dict) and "finite_polynomial_core" in prefix:
                        selections[name]=register(prefix["finite_polynomial_core"])
            levels[str(entry["level"])]=selections
        by_fixed[p.relative_to(root).as_posix()]=levels
    for p in sorted(root.rglob("corrected-finite-core-terminal.json")):
        ref=ident(p,root)
        source=read(p,{"physical_divisions","packet_control_bounds","window_control_bounds",
            "profile_float_coefficient_C0_C1_C2_error","raw_unclosed_primitive_C0_C1_C2",
            "periodic_primitive_C0_C1_C2","original_skew_difference_same_longitude_C0_C1_C2",
            "actual_uniform_arclength_derivative_lower","represented_normal_cone_inverse_radius_upper",
            "represented_core_separation_lower","core_reach_lower","all_physical_longitudes_and_phases",
            "full_shell_reach","profile_and_spatial_jets_share_their_endpoint_data","error"})
        by_terminal[ref["path"]]=dict(original=ref,actual=register(source))
    if models:measurements["one_continuous_core_enclosure_per_original_physical_divisor"]=models
    if by_stage:measurements["stage_core_enclosure_bindings"]=by_stage
    if by_fixed:measurements["fixed_core_enclosure_bindings"]=by_fixed
    if by_terminal:measurements["terminal_finite_core_enclosures"]=by_terminal
    return measurements,files


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    a=p.parse_args()
    runner=parent.density.macro.original.runner
    parent.receipt.install(runner,parent.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(a.request,a.setup_conclusion))
