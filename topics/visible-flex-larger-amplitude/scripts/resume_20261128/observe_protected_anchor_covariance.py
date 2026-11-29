"""Expose true final anchor covariance and its physical derivatives alongside the complete published physical conclusions."""
import argparse
from pathlib import Path
import observe_polynomial_core_and_full_torus as core

FIELDS=("minimum_retained_mass_ratio","minimum_absolute_mass_above_quarter",
        "minimum_broadened_mass_before_free_density","minimum_broadened_to_transformed_mass_ratio",
        "minimum_final_free_window_coefficient","minimum_actual_corner_to_prefree_ratio","minimum_after_free_physical_corner",
        "minimum_true_unnormalized_nodal_anchor_mass","minimum_measured_physical_anchor_scatter",
        "minimum_unscaled_covariance_around_returned_mean","minimum_computed_four_anchor_covariance_lower",
        "minimum_eigenvalue_minus_its_same_point_bound","maximum_weight_JVP_real_secant_gap",
        "maximum_full_waypoint_JVP_real_secant_gap","maximum_weight_transpose_contraction_gap",
        "maximum_physical_residual_mass_error","maximum_physical_residual_true_vector_error")
select=core.parent.select


def measured(domain):
    if not isinstance(domain,dict):
        return domain
    result=select(domain,("original_corner_mass_fraction","protected_after_free_fraction","conditional_minima","conditional_scope",
                          "whole_continuous_phase_horizontal_bound","error"))
    for side in ("outer","inner"):
        if side in domain:
            cell=domain[side]
            if isinstance(cell,dict) and isinstance(cell.get("extrema"),dict):
                result[side]={"extrema":select(cell["extrema"],FIELDS),**select(cell,("physical_covariance_phases",
                    "compared_full_density_gradient_phases","independent_derivative_and_covariance_errors"))}
            elif cell is None:
                result[side]=None
    return result


def documents(value,note):
    records,files=core.documents(value,note)
    root=Path(value["command"][-1])
    stages={}
    # The full original stage and fixed-field identities are bound by the parent.
    # Only the actual finite extrema are needed here. The terminal parent already
    # carries those in the original nested request on all completed stages.
    if not value.get("terminal"):
        for path in sorted(root.glob("stage-*-return.json")):
            raw=core.read(path,{"independent_endpoint_domain"})
            if "independent_endpoint_domain" in raw:
                rows=measured(raw["independent_endpoint_domain"])
                if isinstance(rows,dict):
                    rows=select(rows,("outer","inner","error"))
                stages[path.name]=rows
    if stages:
        records["actual_final_anchor_covariance_by_stage"]=core.parent.density.summaries.table(stages)
    for name,existing in records.get("true_positive_endpoint_terminal_results",{}).items():
        extra=core.read(root/name,{"original_corner_mass_fraction","protected_after_free_fraction","conditional_minima","conditional_scope"})
        existing["necessary_conclusions"].update(extra)
    return records,files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=core.parent.density.macro.original.runner
    core.parent.receipt.install(runner,core.parent.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
