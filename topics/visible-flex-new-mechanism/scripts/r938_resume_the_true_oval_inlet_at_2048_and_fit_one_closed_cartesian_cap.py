"""Recover the two official inlets and add only the next fixed-material refinement.

The 512/1024 run finished both negative PDE solves and stopped at its
interlevel test, before any cap fit. Retain both archives exactly. Check the
identical gates at 1024/2048, then perform the original two cap fits for the
first time. Every Jacobian request and each finished numerical stage is saved.
"""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.optimize import least_squares

import r938_a_genuine_oval_outlet_and_one_closed_cartesian_cap_on_a_shared_signed_metric as core


def recover(directory, expected):
    summary_path = directory / "summary.json"
    if core.identity(summary_path) != expected["summary"]:
        raise ValueError("Wrong signed-inlet parent summary")
    doc = json.loads(summary_path.read_bytes())
    if (doc["source"]["sha256"] != expected["source_sha256"]
            or doc["input"]["sha256"] != expected["config_sha256"]
            or doc["status"] != "partial" or doc["fits"] or doc["fixed"]
            or "numerical inlet gate" not in doc["error"]
            or len(doc["negative"]) != 2):
        raise ValueError("Parent state is not the genuine pre-fit stopping point")
    fields = []
    for level, entry in enumerate(doc["negative"]):
        path = directory / entry["checkpoint"]["name"]
        if core.identity(path) != expected["fields"][level] or entry["checkpoint"] != expected["fields"][level]:
            raise ValueError("The stored physical field identity differs")
        with np.load(path, allow_pickle=False) as data:
            field = {key: data[key] for key in data.files}
        size = entry["size"]
        if (field["xyz"].shape != (size, 3, 3)
                or not np.array_equal(field["x"], 2*np.pi*np.arange(size)/size)
                or not np.array_equal(field["profile"], core.negative_profile(core.T0+core.DELTA))):
            raise ValueError("Restored physical material grid, profile or jets differ")
        fields.append(field)
    return doc, fields


def compare(a, b):
    stride = len(b["x"]) // len(a["x"])
    if stride != 2 or not np.array_equal(a["x"], b["x"][::stride]):
        raise ValueError("The two fixed inputs do not share registered labels")
    def maxima(ac, bc):
        return np.max(core.norm(bc[::stride]-ac), axis=0).tolist()
    return dict(raw_xyz_velocity_acceleration=maxima(a["xyz"], b["xyz"]),
                finite_xyz_velocity_acceleration=maxima(a["finite_outlet"], b["finite_outlet"]),
                source_frame_angular_Xu_Xtu_Xuu=maxima(
                    a["coordinate_true_outlet_traces"].swapaxes(0, 1),
                    b["coordinate_true_outlet_traces"].swapaxes(0, 1)),
                max_L_m_n_on_common_normal_angles=float(np.max(
                    np.abs(b["ell_m_n"][::stride]-a["ell_m_n"]))))


def fit(material, field, cfg, out, report, save):
    model = core.Cartesian(material, field, radial=cfg["radial_basis"], high=cfg["largest_harmonic"])
    c = np.zeros(model.N)
    c[model.k:] = np.asarray(cfg["initial_material_controls"])
    lower = np.r_[np.full(model.k, -1.25), np.full(len(core.CENTERS), -1.5)]
    for i, settings in enumerate(cfg["fit_levels"]):
        ns, nu, evaluations = settings
        s = material.grid(ns, np.r_[model.qknots, model.lift])
        s = s[(s > 1e-8) & (s < material.end-.002)]
        table = model.table(s, 2*np.pi*np.arange(nu)/nu)
        problem = core.Fit(table)
        initial = float(np.linalg.norm(problem.both(c)[0]))
        row = dict(level=i, settings=settings, initial_norm=initial, status="fitting", jacobian_requests=0)
        report["fits"].append(row)
        save()

        def jacobian(x):
            residual, jac = problem.both(x)
            row["jacobian_requests"] += 1
            row["last_requested_norm"] = float(np.linalg.norm(residual))
            row["last_requested_state"] = core.saved(out/f"fit-{i}-last-jacobian.npz", controls=x)
            save()
            return jac

        start = c.copy()
        sol = least_squares(lambda x: problem.both(x)[0], c, jac=jacobian, bounds=(lower, -lower),
                            x_scale="jac", method="trf", max_nfev=evaluations)
        c = sol.x
        row.update(status="finished", end_norm=float(np.linalg.norm(sol.fun)), nfev=int(sol.nfev),
                   optimizer_status=int(sol.status), physical_change=float(core.norm(c-start)),
                   frozen_material=c[model.k:].tolist(),
                   checkpoint=core.saved(out/f"fit-{i}.npz", controls=c))
        save()

    report["frozen"] = core.saved(out/"one-signed-material-and-cap.npz", controls=c, centers=core.CENTERS,
                                  widths=core.WIDTHS, spline_knots=model.spl.t,
                                  negative_sha=report["new_negative"]["checkpoint"]["sha256"])
    save()
    certificate = core.exact_reference(c[model.k:])
    report["frozen_reference_certificate"] = certificate
    save()
    for i, (ns, nu) in enumerate(cfg["validation"]):
        s = material.grid(ns, np.r_[model.qknots, model.lift])
        u = 2*np.pi*np.arange(nu)/nu
        rec = core.finite_record(model, c, s, u, field, out, f"complete-closed-map-{i}", certificate)
        report["fixed"].append(rec)
        save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("config", "parent", "out"):
        parser.add_argument("--"+option, type=Path, required=True)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_bytes())
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter_ns()
    result = dict(status="entered", source=core.identity(Path(__file__)), input=core.identity(args.config),
                  old_PDE_levels_repeated=0, old_fit_levels_repeated=0, new_PDE_calls=0,
                  fits=[], fixed=[], whole_family_proved=False, global_normal_tube_certified=False)

    def save():
        result["elapsed_ns"] = time.perf_counter_ns()-start
        tmp = out/"summary.tmp"
        tmp.write_text(json.dumps(result, allow_nan=False)+"\n")
        tmp.replace(out/"summary.json")

    save()
    try:
        old, (coarse, fine) = recover(args.parent, cfg["parent"])
        original = json.loads((Path(core.__file__).parent.parent/cfg["original_configuration"]).read_bytes())
        if (old["input"]["sha256"] != core.identity(Path(core.__file__).parent.parent/
                                                    cfg["original_configuration"])["sha256"]
                or original["negative"] != [[512,48],[1024,96]]
                or cfg["new_negative"] != [2048,192]
                or original["constants"] != [core.T0,core.DELTA,core.TURN,core.B,
                                            core.RS,core.DSOFT,core.HALF,core.ELLIPSE]):
            raise ValueError("Wrong canonical old fit or next exactly doubled negative level")
        prior = compare(coarse, fine)
        if prior["raw_xyz_velocity_acceleration"] != old["fixed_negative_comparison"]:
            raise ValueError("Original inlet comparison was not recovered exactly")
        result.update(parent=cfg["parent"], restored_negative=old["negative"],
                      recovered_old_interlevel=prior, old_levels=[[512,48],[1024,96]])
        save()
        result["new_PDE_calls"] = 1
        save()
        field, diag = core.boundary(*cfg["new_negative"])
        diag["checkpoint"] = core.saved(out/"true-negative-2048.npz", **field)
        result["new_negative"] = diag
        save()
        held = compare(fine, field)
        result["new_interlevel"] = held
        result["inlet_gate"] = dict(relative_entry_tolerance=1e-6, shared_X_T_Tt_tolerance=1e-5,
                                    highest_Gram_pass=bool(max(diag["negative_position_EFG"])<=1e-6),
                                    common_field_pass=bool(max(held["raw_xyz_velocity_acceleration"])<=1e-5))
        save()
        if not all(result["inlet_gate"][k] for k in ("highest_Gram_pass", "common_field_pass")):
            raise ArithmeticError("Next fixed-material refinement still fails the original inlet gates")
        fit(core.Meridian(), field, original, out, result, save)
        result["status"] = "completed the first closed-cap fit and two frozen validations"
        save()
    except Exception as exc:
        result.update(status="partial", error=repr(exc), traceback=traceback.format_exc())
        save()
        raise


if __name__ == "__main__":
    main()
