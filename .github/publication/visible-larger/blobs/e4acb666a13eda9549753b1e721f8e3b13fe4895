"""Expose continuous physical dwell length, whole-length covariance and same-position derivatives alongside the complete published physical conclusions."""
import argparse
from pathlib import Path
import observe_polynomial_core_and_full_torus as core

FIELDS=("minimum_physical_anchor_dwell","minimum_unscaled_covariance_around_returned_mean",
        "minimum_true_dwell_covariance_bound","minimum_covariance_minus_same_angle_bound",
        "minimum_unscaled_four_anchor_moment_singular","maximum_terminal_first_angular_moment_residual",
        "maximum_terminal_second_angular_moment_residual","maximum_physical_length_quadrature_error",
        "maximum_physical_vector_quadrature_error","maximum_covariance_quadrature_disagreement",
        "maximum_same_position_JVP_real_secant_gap","maximum_same_position_transpose_contraction_gap",
        "maximum_true_transverse_curvature","minimum_actual_positive_speed","actual_endpoint_error")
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
        records["continuous_physical_dwell_length_by_stage"]=core.parent.density.summaries.table(stages)
    for name,existing in records.get("true_positive_endpoint_terminal_results",{}).items():
        extra=core.read(root/name,{"genuine_positive_arclength_measure","original_corner_mass_fraction","protected_after_free_fraction","conditional_minima","conditional_scope"})
        existing["necessary_conclusions"].update(extra)
    for name,row in records.get("continuous_macro_lip_bounds",{}).items():
        row.update(core.read(root/name,{"exact_transverse_curvature_bound_for_central_continuous_primitive","conditional_continuous_length_covariance_lower","full_cauchy_cone_over_all_phases_verified"}))
    return records,files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=core.parent.density.macro.original.runner
    core.parent.receipt.install(runner,core.parent.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
