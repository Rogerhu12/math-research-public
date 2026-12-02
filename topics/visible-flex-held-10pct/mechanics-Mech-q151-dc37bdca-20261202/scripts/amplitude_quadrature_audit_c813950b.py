"""Audit positive integration orders on verified, immutable q151 shell checkpoints.

Example: python amplitude_quadrature_audit_c813950b.py --receipt fixed.json
    --states /tmp/coefficients --index 3 --cache /tmp/q151 --out audit.json
Add --soft-mode to compare the G4 softest critical-tangent direction under G6.
No optimization, line search, parameter fit or coefficient transfer is performed.
"""
import argparse
import json
import os
import subprocess
from pathlib import Path

import numpy as np

from amplitude_collect import floor_value
from amplitude_free_spline import FreeShell
from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_tangent import _block_reference, native_hessian_many
from amplitude_readback import _metrics, readback_many
from amplitude_stability import lowest_mode
from run_amplitude import sha, write


SCRIPT = Path(__file__).resolve().parent
ENERGY_FORCE = ("U_J", "Um_J", "Ub_J", "radial_force_N", "torque_Nmm")
PEAKS = tuple(label + suffix for label in ("mid", "outer", "inner")
              for suffix in ("_min_pct", "_max_pct", "_peak_pct", "_vm_MPa"))
DUAL_TOL = 2e-5


def combine_peak(a, b, key):
    return min(a, b) if key.endswith("_min_pct") else max(a, b)


def common_peak_values(model, states, fixed_plan):
    """One zero-weight sweep, reused identically for both positive rules."""
    maxima = [{} for _ in states]
    for side in (1, -1):
        for chart in ("shoulder", "cap"):
            q, u = fixed_plan.peak_search(chart, side)
            rows = max(1, 4096 // len(u))
            for i in range(0, len(q), rows):
                natural, mats = model.evaluation_design(chart, side, q[i:i+rows], u)
                natural = natural.reshape(-1, 6, 3)
                for x, dest in zip(states, maxima):
                    current = natural + np.stack([(mat @ x).reshape(-1, 3) for mat in mats], axis=1)
                    result, _ = _metrics(natural, current, None, model.h_mm)
                    for key in PEAKS:
                        dest[key] = combine_peak(result[key], dest.get(key, result[key]), key)
    return maxima


def directional_tangents(model, states, directions, plan):
    """Compute v.T H v directly by streaming the complex-step constitutive derivative."""
    values = np.zeros(len(states))
    for side in (1, -1):
        for chart in ("shoulder", "cap"):
            q, wq, u, wu = plan.integration(chart, side)
            rows = max(1, 2048 // len(u))
            for i in range(0, len(q), rows):
                natural, mats = model.evaluation_design(chart, side, q[i:i+rows], u)
                natural = natural.reshape(-1, 6, 3)
                weights = np.multiply.outer(wq[i:i+rows], wu).ravel()
                ref = _block_reference(natural, weights, model)
                for j, (x, v) in enumerate(zip(states, directions)):
                    y = natural[:, 1:] + np.stack([(m @ x).reshape(-1, 3) for m in mats[1:]], axis=1)
                    dy = np.stack([(m @ v).reshape(-1, 3) for m in mats[1:]], axis=1)
                    df = FreeShell._point(ref, y + 1.e-25j*dy)[1].imag / 1.e-25
                    values[j] += np.einsum("nij,nij->", dy, df)
    return values


def comparison(a, b, relative_gate, zero_floor):
    a, b = float(a), float(b)
    delta = abs(a-b)
    if not np.isfinite([a, b, delta]).all():
        raise ArithmeticError("Non-finite quadrature observable")
    near_zero = abs(b) <= zero_floor
    relative = None if near_zero else delta / abs(b)
    return dict(g4=a, g6=b, absolute_difference=delta, relative_difference=relative,
                relative_gate=relative_gate, near_zero_floor=zero_floor,
                status=("absolute_only_near_zero" if near_zero else
                        "pass" if relative <= relative_gate else "fail"))


def critical_rows(model, control, result):
    if control["kind"] == "fixed":
        return model.constraints, "fixed_section"
    if control["active_zero"] and result["radial_force_N"] > result["radial_force_tolerance_N"]:
        return model.constraints, "strict_active_endpoint"
    phase = np.deg2rad(2*control["alpha_deg"])
    perp = np.array([-np.sin(phase), np.cos(phase)])
    return np.vstack((model.G, perp @ model.A)), "ray_or_weak_endpoint"


def audit_many(model, states, controls, *, cache, config, energy_reference_J, tolerance=DUAL_TOL,
               angular_only=False, soft_mode=False):
    if config != dict(angular_rule="cell_gauss", angular_cells=64, angular_order=4,
                      radial_common_n=48, peak_n_angle=512):
        raise ValueError("The G4 baseline must be the fixed production 64-cell, N48, 512-angle rule.")
    config6 = dict(config, angular_order=6)
    order6 = 4 if angular_only else 6
    plan4 = NativeQuadrature(model.geometry, 4, 256, config)
    plan6 = NativeQuadrature(model.geometry, order6, 384, config6)
    # Positive-rule extrema are kept separate from the common fixed search. In
    # particular a G6 radial node cannot move the shared 512-angle peak grid.
    raw4, g4 = readback_many(model, states, cache, order=4, n_angle=256, controls=controls,
                             return_gradients=True, peak_search=False, quadrature_config=config, tolerance=tolerance)
    raw6, g6 = readback_many(model, states, cache, order=order6, n_angle=384, controls=controls,
                             return_gradients=True, peak_search=False, quadrature_config=config6, tolerance=tolerance)
    fixed_peaks = common_peak_values(model, states, plan4)
    report = []
    from amplitude_orientation import EqualitySystem
    free = EqualitySystem(model, model.G)
    for i, (x, control, four, six, fixed) in enumerate(zip(states, controls, raw4, raw6, fixed_peaks)):
        diffs = {}
        scale = dict(h_mm=model.h_mm, C0_mm=model.C0)
        positive = {k:[four[k],six[k]] for k in PEAKS}
        envelope = {k:[combine_peak(fixed[k], value, k) for value in positive[k]] for k in PEAKS}
        for k in ("peak_pct", "vm_MPa"):
            envelope["face_"+k] = [max(a,b) for a,b in zip(envelope["inner_"+k],envelope["outer_"+k])]
        for k, (a,b) in dict(envelope, **{k:[four[k],six[k]] for k in ENERGY_FORCE}).items():
            unit_key = "dU_dC_N" if k == "radial_force_N" else k
            gate = .01 if k in ("U_J","torque_Nmm") else .02
            diffs[k] = comparison(a, b, gate, floor_value(unit_key, scale, energy_reference_J))
        normal = (model.q0 + model.A @ x)
        theta = np.deg2rad(2*control["alpha_deg"])
        gauge_inf = float(np.max(np.abs(model.G @ x)))
        s_mm = float(np.array([-np.sin(theta),np.cos(theta)]) @ normal)
        frame = model.polar_frame_record(x)
        dual_key = "projected_gradient_dual_norm" if control["kind"]=="fixed" else "orientation_kkt_dual_residual"
        stationarity = []
        tangent_spaces = []
        for result in (four,six):
            fields = {k:result[k] for k in ("projected_gradient_dual_norm","gauge_only_dual_residual",
                      "dU_dqx_N","dU_dqy_N","radial_force_N","torque_Nmm","control_C_mm","control_S_mm",
                      "orientation_kkt_dual_residual","orientation_kkt_pass","ray_feasible",
                      "radial_force_tolerance_N","complementarity_pass","min_area_ratio") if k in result}
            fields["passes_controlled_stationarity"] = bool(result[dual_key] <= tolerance and
                result.get("orientation_kkt_pass",True) and result["min_area_ratio"]>1e-8 and frame["frame_proper"] and
                gauge_inf<=1e-10 and abs(s_mm)<=1e-10)
            stationarity.append(fields)
            tangent_spaces.append(critical_rows(model,control,result)[1])
        failed = [k for k,v in diffs.items() if v["status"]=="fail"]
        near = [k for k,v in diffs.items() if v["status"]=="absolute_only_near_zero"]
        report.append(dict(control=control, fixed_peak_grid=fixed,
            integration_points_only_peaks_g4_g6=positive, comparisons=diffs,
            stationarity_g4_g6=stationarity, gradient_rule_difference_gauge_only_dual=free.residual(g6[i]-g4[i])[0],
            controlled_stationarity_tolerance=tolerance, critical_space_g4_g6=tangent_spaces,
            gauge_residual_max_mm=gauge_inf, S_mm=s_mm, polar_frame=frame,
            failed_relative_observables=failed, near_zero_observables_requiring_absolute_interpretation=near,
            all_regular_observables_and_stationarity_pass=(not failed and all(r["passes_controlled_stationarity"]
                for r in stationarity)), all_observables_have_passing_relative_differences=(not failed and not near)))
    if soft_mode:
        h4 = native_hessian_many(model,states,cache=cache,order=4,n_angle=256,quadrature_config=config)
        modes = []; norms = []
        for i, (matrix, control) in enumerate(zip(h4,controls)):
            rows, scope = critical_rows(model,control,raw4[i])
            lam, v = lowest_mode(matrix,rows,model.reference_hessian)
            norm = float(v @ (model.reference_hessian @ v))
            if not np.isfinite(norm) or norm<=0:
                raise ArithmeticError("Nonpositive reference norm of the softest direction")
            rq4 = float(v @ (matrix @ v) / norm)
            modes.append(v); norms.append(norm)
            report[i]["soft_direction"] = dict(g4_lowest=lam, g4_rayleigh=rq4,
                constraint_residual_inf=float(np.max(np.abs(rows@v))), critical_space=scope,
                reference_norm_squared=norm)
        del h4
        vals = directional_tangents(model,states,modes,plan6)
        for rec, val, norm in zip(report,vals,norms):
            d = rec["soft_direction"]
            d["g6_rayleigh_on_g4_direction"] = float(val/norm)
            d["comparison"] = comparison(d["g4_rayleigh"],val/norm,.02,64*np.finfo(float).eps)
            d["critical_space_agrees"] = rec["critical_space_g4_g6"][0] == rec["critical_space_g4_g6"][1]
            d["positive_on_both_rules"] = bool(min(d["g4_rayleigh"],val/norm)>0)
            d["scope"] = "One G4 mode tested at the same coefficients; G6 full inertia untested."
    return dict(g4=plan4.metadata(), g6=plan6.metadata(),
                fixed_peak_grid_sha256=plan4.metadata()["peak_rule_sha256"],
                fixed_peak_rule="G4 radial nodes plus source/common knots and cap search rings, 512 uniform angles",
                soft_direction_requested=soft_mode, records=report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cache","receipt","states","out"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--index", type=int, nargs="+", required=True, help="Zero-based receipt record indices")
    parser.add_argument("--angular-only", action="store_true", help="Keep radial Gauss order at four in both runs")
    parser.add_argument("--soft-mode", action="store_true")
    args = parser.parse_args()
    receipt = json.loads(args.receipt.read_text())
    mesh, cfg = receipt["mesh"], receipt["parameters"]
    if mesh.get("frame")!="polar_caps" or mesh.get("family_order")!=24:
        raise ValueError("Audit expects a formal polar-caps F24 checkpoint")
    if len(set(args.index))!=len(args.index) or any(i<0 or i>=len(receipt["records"]) for i in args.index):
        raise ValueError("Invalid or repeated receipt record index")
    for name, expected in receipt["input_sha256"].items():
        if sha(args.cache/name)!=expected:
            raise ValueError("Natural geometry input hash differs: "+name)
    model = FreeShell(args.cache,receipt["size"],receipt["h_mm"],mesh["n_meridian"],mesh["n_angular"],
            **{k:mesh[k] for k in ("quad","split_source","radial_refine","source_stride","family_order",
                                   "frame","gauge_n_angle","control_n_angle") if k in mesh})
    states, controls, ids = [], [], []
    for i in args.index:
        r = receipt["records"][i]
        state = r["state"]
        path = args.states / state["file"]
        if sha(path)!=state["sha256"] or r["basis_signature"]!=model.basis_signature or r["control_signature"]!=model.control_signature:
            raise ValueError("State, coordinate basis or control definition does not match the receipt")
        x = np.load(path,allow_pickle=False)
        if x.shape!=(model.n,) or not np.isfinite(x).all() or state["coefficients"]!=model.n:
            raise ValueError("Invalid checkpoint coefficients")
        ctrl = {"kind":"fixed" if receipt["branch"]=="fixed" else "orientation","alpha_deg":float(r["alpha_deg"])}
        if ctrl["kind"]=="orientation":
            ctrl["active_zero"] = r["active_zero"]
        theta = np.deg2rad(2*ctrl["alpha_deg"])
        c = float(np.array([np.cos(theta),np.sin(theta)]) @ (model.q0+model.A@x))
        if abs(c-r["C_mm"])>1e-10 or (ctrl["kind"]=="fixed" and abs(c-r["fraction"]*model.C0)>1e-10):
            raise ArithmeticError("Restored checkpoint violates its recorded amplitude")
        states.append(x); controls.append(ctrl)
        ids.append(dict(index=i,file=state["file"],sha256=state["sha256"],fraction=r["fraction"],C_mm=c,
                        production_converged=r.get("converged"),native_result_state_sha256=r.get("native_readback",{}).get("state_sha256")))
    ref_file = SCRIPT.parent/"results"/"engineering_summary.json"
    ref = json.loads(ref_file.read_text())["fine"]["models"]["q151"]["bending_max_J"]
    result = audit_many(model,states,controls,cache=args.cache,config=cfg["native_quadrature"],
                        energy_reference_J=ref,tolerance=cfg.get("stationarity_tolerance",DUAL_TOL),
                        angular_only=args.angular_only,soft_mode=args.soft_mode)
    for row, identity in zip(result["records"],ids):
        row["checkpoint"] = identity
        archived = receipt["records"][identity["index"]].get("native_readback") or {}
        if archived:
            if archived.get("state_sha256")!=identity["sha256"]:
                raise ValueError("Archived native observables refer to a different state")
            if archived.get("native_quadrature_identity")!=result["g4"]["integration_sha256"]:
                raise ValueError("Archived native integration rule differs from the G4 baseline")
            if archived.get("native_peak_grid_identity")!=result["fixed_peak_grid_sha256"]:
                raise ValueError("Archived peak grid differs from the fixed common search")
            row["g4_replay_minus_archived"] = {
                k:row["comparisons"][k]["g4"]-archived[k] for k in row["comparisons"] if k in archived}
    source = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git","-C",str(SCRIPT),"rev-parse","HEAD"],text=True).strip()
    names = (Path(__file__).name, "amplitude_free_spline.py", "amplitude_native_quadrature.py",
             "amplitude_readback.py","amplitude_native_tangent.py","amplitude_stability.py","amplitude_orientation.py",
             "amplitude_collect.py","koiter.py","q151_geometry.py")
    result.update(schema=1,run_id=os.environ.get("GITHUB_RUN_ID","local"),source=source,
        scripts_sha256={n:sha(SCRIPT/n) for n in names}, source_receipt=args.receipt.name,
        source_receipt_sha256=sha(args.receipt),source_run=receipt["run_id"],source_commit=receipt["source_commit"],
        input_sha256=receipt["input_sha256"],energy_reference_sha256=sha(ref_file),
        mesh=mesh,size=receipt["size"],h_mm=receipt["h_mm"],basis_signature=model.basis_signature,
        control_signature=model.control_signature,branch=receipt["branch"],direction=receipt.get("continuation_direction"),
        units={"length":"mm","energy":"J","force":"N","torque":"N mm","strain":"percent",
               "von_Mises":"MPa","dual":"sqrt(N mm)"})
    write(args.out,result)


if __name__ == "__main__":
    main()

