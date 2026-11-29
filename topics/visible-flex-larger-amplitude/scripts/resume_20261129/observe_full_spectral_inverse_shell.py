"""Public Run79 finite conclusions for full angular Gauss and three nonlinear endpoint constraints."""
import argparse
import ast
from functools import lru_cache
from pathlib import Path

import observe_r828_conformal_inverse_shell as inverse
import finite_conclusion_tables as summaries

full = inverse.full
original_inverse_return = inverse.inverse_return
RESTORATION = "actual nonlinear endpoint restoration residual="


def safe_inverse_return(name, identity):
    # An unreturned final inverse field has no endpoint windows to measure.
    try:
        return original_inverse_return(name, identity)
    except AttributeError:
        data = full.shells.selected_fields(Path(name), {"final_inverse"})
        if data.get("final_inverse") is None:
            return {}
        raise


def residuals(record):
    if not isinstance(record, dict):
        return None
    values = record.get("end")
    if isinstance(values, list) and len(values) == 3 and all(map(full.finite, values)):
        return dict(zip(("rho_end_minus_one", "even_angle", "odd_angle_minus_goal"), values))
    return None


def failure_residual(message):
    if not isinstance(message, str) or not message.startswith(RESTORATION):
        return None
    try:
        return residuals(ast.literal_eval(message[len(RESTORATION):]))
    except (ValueError, SyntaxError):
        return None


def entry_stat(message):
    if isinstance(message, str) and message.startswith(RESTORATION):
        return {"message":"actual nonlinear endpoint restoration exceeded its prescribed tolerance",
                "signed_endpoint_residuals":failure_residual(message)}
    return {}


@lru_cache(maxsize=64)
def spectral_stage(pathname, whole_sha):
    raw = full.shells.selected_fields(Path(pathname), {"history","physical_feedback","error"})
    rows = raw.get("history") or []
    totals = {"returned_knot_fits":len(rows)}
    last = {}
    peak = {}
    largest_signed = {}
    differential = {'iteration_count':0,'rank_below_three_count':0}
    minimum_singular = [None, None, None]
    failed = 0
    first_failed = None
    for row in rows:
        if not isinstance(row, dict):
            continue
        last = inverse.finite_fields(row, ("knot","continuation","full_source_radial_nodes",
            "complete_angular_nodes","gauss_degree","analytic_last_columns",
            "maximum_angular_coefficient_sum_bound","maximum_G","maximum_Gphi",
            "maximum_Gmean","maximum_Gcomplement","maximum_intrinsic_shape_curvature"))
        for key in ("maximum_angular_coefficient_sum_bound","maximum_G","maximum_Gphi",
                    "maximum_Gmean","maximum_Gcomplement","maximum_intrinsic_shape_curvature"):
            if key in last and (key not in peak or last[key]>peak[key]["value"]):
                peak[key] = {"value":last[key],"knot":row.get("knot")}
        for key, val in (residuals(row.get("calibrated")) or {}).items():
            if key not in largest_signed or abs(val)>abs(largest_signed[key]["value"]):
                largest_signed[key] = {"value":val,"knot":row.get("knot")}
        for step in row.get("constraint_differentials") or []:
            rank = step.get("control_rank")
            singular = step.get("control_singular_values")
            tangent = step.get("maximum_tangent_residual")
            if (not isinstance(rank,int) or not isinstance(singular,list) or
                    len(singular)!=3 or not all(map(full.finite,singular)) or not full.finite(tangent)):
                continue
            differential["iteration_count"] += 1
            differential["rank_below_three_count"] += int(rank<3)
            location = {"knot":row.get("knot"),"iteration":step.get("iteration"),
                        "control_rank":rank,"control_singular_values":singular,
                        "maximum_tangent_residual":tangent}
            smallest = differential.get("minimum_control_rank")
            if smallest is None or rank<smallest["control_rank"]:
                differential["minimum_control_rank"] = location
            worst = differential.get("largest_tangent_residual")
            if worst is None or tangent>worst["maximum_tangent_residual"]:
                differential["largest_tangent_residual"] = location
            for i,value in enumerate(singular):
                if minimum_singular[i] is None or value<minimum_singular[i]["value"]:
                    minimum_singular[i] = {"value":value,"knot":row.get("knot"),
                                           "iteration":step.get("iteration")}
        for trial in row.get("restoration_failures") or []:
            failed += 1
            if first_failed is None and isinstance(trial,dict):
                first_failed = {"knot":row.get("knot"),"iteration":trial.get("iteration"),
                                "trial":trial.get("trial"),**entry_stat(trial.get("error"))}
    totals.update(last_returned_knot=last, maximum_over_returned_knots=peak,
                  largest_absolute_signed_final_constraint_at_returned_knots=largest_signed,
                  failed_nonlinear_search_trials=failed)
    if differential["iteration_count"]:
        differential["minima_of_the_three_ordered_control_singular_values"] = minimum_singular
    totals["observed_five_control_endpoint_differentials"] = differential
    if last:
        totals["angular_coefficient_sum_scope"] = ("Floating-point evaluation of the full angular Fourier "
            "coefficient sum on each original source radial row. No directed rounding or radial-cell "
            "enclosure is applied. The actual Cartesian metric is independently measured on the frozen shell.")
    if first_failed is not None:
        totals["first_failed_search_trial"] = first_failed
    fb = raw.get("physical_feedback") or {}
    tested = fb.get("candidates") or []
    errors = [c for c in tested if isinstance(c,dict) and c.get("error")]
    totals["physical_candidates_returned"] = len(tested)
    totals["physical_candidates_failed"] = len(errors)
    if errors:
        totals["first_failed_physical_candidate"] = entry_stat(errors[0].get("error"))
    for e in raw.get("error") or []:
        if isinstance(e,dict) and isinstance(e.get("message"),str) and e["message"].startswith(RESTORATION):
            totals["first_endpoint_restoration_stage_error"] = {
                **{k:e[k] for k in ("where","knot","type") if k in e},**entry_stat(e["message"])}
            break
    return totals


def documents(value, note):
    records, docs = inverse.documents(value, note)
    root = Path(value["command"][-1])
    for name, row in records.get("finite_stage_conclusions", {}).items():
        row["complete_spectral_gauss_and_nonlinear_endpoints"] = spectral_stage(
            str(root/name),row["original_report_sha256"])
        error = row.get("failure",{})
        if isinstance(error.get("first_line"),str) and error["first_line"].startswith(RESTORATION):
            error["first_line"] = "actual nonlinear endpoint restoration exceeded its prescribed tolerance"
    summaries.compact_stage_and_refinement(records)
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--setup-conclusion", required=True)
    args = parser.parse_args()
    inverse.inverse_return = safe_inverse_return
    full.runner.scientific_documents = documents
    full.runner.publish = full.identities.publish
    raise SystemExit(full.runner.supervise(args.request, args.setup_conclusion))
