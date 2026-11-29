"""Solve the short circular window on a fresh runner using the full original BVP."""
import argparse
from collections import deque
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temp.replace(path)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--save", type=Path, required=True)
    parser.add_argument("--case", choices=("r107", "r111"), default="r107")
    parser.add_argument("--prepared-bootstrap", action="store_true",
                        help="Use the complete bootstrap from an earlier step of this same job")
    args = parser.parse_args()
    tall = args.case == "r111"
    halfwidth = .36 if tall else .58
    geometry = {"halfwidth": halfwidth, "phase_end": .70 if tall else .61,
                "held_width": .010 if tall else .54, "target_curvature": .5,
                "transition": .3}
    if tall:
        geometry.update(full_column_length=.568, diameter_budget=2.82)
    repo, work, save = (path.resolve() for path in (args.repo, args.work, args.save))
    if any(path == repo or repo in path.parents for path in (work, save)):
        raise ValueError("Keep generated fields outside the checkout")
    save.mkdir(parents=True, exist_ok=False)
    topic = repo / "topics/visible-flex-held-10pct"
    scripts = topic / "scripts"
    design = scripts / "resume_20261128/design"
    tail = scripts / "resume_20261128/tail"
    env = {k: v for k, v in os.environ.items()
           if not any(word in k.upper() for word in ("TOKEN", "SECRET", "PASSWORD"))}
    env["OPENBLAS_NUM_THREADS"] = env["OMP_NUM_THREADS"] = env["MKL_NUM_THREADS"] = "2"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONUNBUFFERED"] = "1"
    state = {"source_commit": subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"],
                                                      text=True).strip(),
             "case": args.case, "geometry": geometry,
             "equation": "original portable R53 material, six-ramp profile",
             "accepted_prefixes": [], "attempts": [], "closed_surface_verified": False}

    def emit(event, **details):
        print(json.dumps({"event": event, **details}, allow_nan=False), flush=True)

    def save_state(phase):
        state["phase"] = phase
        write(save / "receipt.json", state)
        emit("phase", phase=phase)

    def run(label, script, *options):
        command = [sys.executable, "-u", str(script), *map(str, options)]
        emit("start", label=label, command=command)
        path = save / (label + "-tail.txt")
        log = work.parent / (work.name + "-" + label + ".log")
        with log.open("xb") as stream:
            result = subprocess.run(command, cwd=repo, env=env, stdout=stream, stderr=subprocess.STDOUT)
        with log.open("rb") as stream:
            stream.seek(max(0, log.stat().st_size - 4096))
            path.write_bytes(stream.read())
        emit("return", label=label, returncode=result.returncode, log_sha256=digest(log))
        if result.returncode:
            print(path.read_text(errors="replace"), flush=True)
            raise RuntimeError(f"{label} returned {result.returncode}; see its actual log")
        return command

    save_state("restore original chart, ports and native sources")
    if args.prepared_bootstrap:
        bootstrap = read(work / "recovery-setup.json")
        for name, expected in bootstrap["generated"].items():
            if digest(work / name) != expected:
                raise ValueError(f"Changed same-job bootstrap output: {name}")
        state["bootstrap_sha256"] = digest(work / "recovery-setup.json")
        save_state("same-job source, chart, baseline port and native setup returned")
    else:
        run("bootstrap", scripts / "resume_20261126/tail_recovery_setup.py",
            "--repo", repo, "--work", work)
    seed = read(scripts / "geometry_f9f458c8_short_endpoint_seed.json")
    coeff = seed["seed_normal_support_coefficients"]
    if len(coeff) != 48 or coeff[0] != .012 or not all(math.isfinite(x) for x in coeff):
        raise ValueError("Expected the 48 physical support coefficients of the accepted .256 field")
    profile = read(topic / "notes/2026-11-28-design-single-gentle-linear-root-observed.json")[
        "actual_linear_seed_profile"]["parameters"]
    profile["delta"] = seed["seed_frozen_delta"]
    profile_file = work / "short-window-profile.json"
    write(profile_file, profile)
    source = work / "multistage-source"
    bridge = work / "runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py"
    chart = work / "inputs/reference/chart.json"
    sys.path.insert(0, str(scripts / "resume_20261126"))
    from material_design_continue import original_finite_checks
    from material_design_secant_predictor import accepted_original

    def port_for(modes):
        cfg = read(work / "m24-tail-settings.json")
        cfg["modes"] = modes
        while cfg["quadrature"] <= 4 * modes * cfg["spacing"]:
            cfg["quadrature"] *= 2
        config_path = work / f"tail-M{modes}.json"
        write(config_path, cfg)
        directory = work / f"short-port-M{modes}"
        run(f"port-M{modes}", design / "export_bounded_point_cache_port.py",
            "--source-topic", work / "shared-source", "--config", config_path,
            "--baseline-port", work / "m24-linear-port.json", "--outdir", directory)
        return config_path, directory / "linear-port.json"

    def attempt(modes, target, port, raw, controls):
        ordinal = len(state["attempts"])
        name = f"prefix-{ordinal:03d}-M{modes}-L{target:.10g}"
        out = work / name
        core_file = work / (name + "-core.json")
        write(core_file, dict(homotopy=target, halfwidth=halfwidth, transition=.3,
                              target_curvature=.5, curvature_blend=1,
                              quadrature_order=12, integration_cells=64, transition_cells=24))
        options = ["--base-driver", design / ("prefix_resource_driver_v5.py" if raw else
                                              "prefix_resource_driver_v4.py"),
                   "--rhs-block", 8, "--source-topic", source, "--short-bridge", bridge,
                   "--profile", profile_file, "--chart", chart, "--port", port,
                   "--core-module", scripts / "resume_m3/material_support_factory.py",
                   "--core-config", core_file, "--amplitude", .012, "--warp-reference", .012,
                   "--modes", modes, "--angular", 32 * modes, "--audit-angular", 16 * (3*modes+1),
                   "--nodes", 401, "--max-nodes", 6000, "--tol", "2e-7",
                   "--bc-tol", "1e-7", "--physical-bc-tol", "2e-9", "--outdir", out]
        options += ["--raw-restart", raw] if raw else ["--control-record", controls]
        row = {"target": target, "modes": modes, "stage": name, "accepted": False,
               "initializer": str(raw or controls), "initializer_sha256": digest(raw or controls)}
        state["attempts"].append(row)
        save_state("running " + name)
        run(name, design.parent / "prefix_block_qr_driver_v3.py", *options)
        run_file = out / "run.json"
        rec = read(run_file)
        raw_info = rec.get("raw_return", {})
        row.update(run_sha256=digest(run_file), error=rec.get("error"), solver_success=rec["solver_success"],
                   nodes=raw_info.get("nodes"), rms=raw_info.get("rms"),
                   metric=rec.get("prefix_audit", {}).get("metric_l1"))
        if rec.get("error") and not str(rec["error"]).startswith("FloatingPointError("):
            write(save / "receipt.json", state)
            raise RuntimeError(str(rec["error"]) + "\n" + rec.get("traceback", ""))
        returned = out / raw_info["file"] if raw_info.get("file") else None
        gates = original_finite_checks(rec)
        row["physical_bc_max"] = rec.get("prefix_audit", {}).get("physical_bc_max")
        metric = row["metric"]
        passed_bvp = bool(gates.get("solver_and_boundary_pass"))
        accepted = passed_bvp and isinstance(metric, (int, float)) and 0 <= metric <= 1.e-6
        if accepted:
            actual, arrays = accepted_original(run_file, repo)
            del arrays
            if actual["core_settings"] != read(core_file):
                raise ValueError("The accepted homotopy or material window changed")
            row["accepted"] = True
            row["field_sha256"] = digest(returned)
            state["accepted_prefixes"].append(dict(row))
        if returned:
            dest = save / ("accepted" if accepted else "last-unaccepted")
            dest.mkdir(exist_ok=True)
            paths = [run_file, returned, core_file, profile_file, chart, port, controls]
            if accepted:
                paths.append(out / "physical.npz")
            manifest = {}
            for path in paths:
                shutil.copyfile(path, dest / path.name)
                manifest[path.name] = digest(path)
            write(dest / "field-manifest.json", {"accepted": accepted, "stage": name,
                  "files": manifest, "source_commit": state["source_commit"]})
        emit("prefix_result", **row)
        save_state("returned " + name)
        return row, run_file, returned, passed_bvp

    # Only this new short window is varied. A direct endpoint is tried first.
    # The same field space is retained between accepted stages. At a higher
    # M the angular resolution is changed through the actual worker's full port.
    for modes in (48, 64):
        baseline, port = port_for(modes)
        low_file = topic / "notes/2026-11-28-design-single-gentle-lambda002-m16-actual.json"
        low_coeff = read(low_file)["raw_return"]["legacy_input_controls"] + [0.] * 32
        name = "tall-column" if tall else "short-window"
        warm_file = topic / f"notes/2026-11-29-f9f458c8-math-{name}-warm-seed.json"
        warm = None
        if warm_file.is_file():
            data = read(warm_file)
            if tall:
                if (data["halfwidth_binary64"] != halfwidth or data["accepted_prefix"] is not False
                        or data["source_run_sha256"] != seed["source_run_sha256"]
                        or data["seed_delta"] != profile["delta"]):
                    raise ValueError("New-window initial parameters do not match the declared parent")
                warm = data
            else:
                warm = data["studies"][-1]
        warm_lambda = warm["new_lambda"] if warm else (.002 if tall else .256)
        warm_coeff = warm["normal_support_coefficients"][1:] if warm else (low_coeff if tall else coeff[1:])
        if len(warm_coeff) != 47 or len(low_coeff) != 47 or not .002 <= warm_lambda < 1.:
            raise ValueError("The low-lambda and short-window physical guesses changed dimensions")
        targets = deque([1.])
        direct = True
        anchor = 0.
        raw = None
        while targets:
            target = targets.popleft()
            controls = work / f"unaccepted-controls-M{modes}-attempt{len(state['attempts']):03d}.json"
            values = list(coeff[1:])
            if not direct and target <= .002:
                values = list(low_coeff)
            elif not direct and target == warm_lambda:
                values = list(warm_coeff)
            elif not direct and target < warm_lambda:
                weight = max(0., (target - .002) / (warm_lambda - .002))
                values = [a + weight * (b - a) for a, b in zip(low_coeff, warm_coeff)]
            write(controls, {"full_actual_controls": values + [0.] * (modes - 48),
                             "role": "unaccepted physical controls; a supplied complete raw field takes precedence",
                             "old_lambda002_seed": digest(low_file),
                             "short_window_core_seed": digest(warm_file) if warm else None})
            row, run_file, returned, passed_bvp = attempt(modes, target, port, raw, controls)
            if row["accepted"]:
                anchor, raw = target, returned
                if target == 1.:
                    save_state("full lambda-one linear-port prefix accepted; attaching genuine nonlinear DN")
                    shutil.copyfile(baseline, save / "accepted" / "tail-settings.json")
                    dn = work / "short-window-actual-dn"
                    run("lambda-one-actual-dn", tail / "continue_original_actual_dn_integral_memory_qr.py",
                        "--repo", repo, "--work", work, "--source-run", run_file,
                        "--tail-config", baseline, "--outdir", dn, "--streamed-rhs-block", 8)
                    summary = read(dn / "summary.json")
                    state["dn"] = {"status": summary["status"], "sha256": digest(dn / "summary.json"),
                                   "result": summary.get("result")}
                    shutil.copyfile(dn / "summary.json", save / "actual-dn-summary.json")
                    for key in ("run", "full_height_binding", "full_height_packet"):
                        value = (summary.get("result") or {}).get(key)
                        if isinstance(value, dict):
                            value = value.get("path")
                        if value and Path(value).is_file():
                            path = Path(value)
                            shutil.copyfile(path, save / ("dn-" + key + path.suffix))
                            if key == "run":
                                final = read(path)
                                for field in (path.parent / final["raw_return"]["file"], path.parent / "physical.npz"):
                                    shutil.copyfile(field, save / ("dn-" + field.name))
                    if summary.get("status") != "original_finite_true_dn_gates_passed" or summary["result"].get("accepted") is not True:
                        raise RuntimeError("The original nonlinear DN gate did not accept this field")
                    save_state("accepted nonlinear DN; solving the first fixed-metric refinement")
                    own = work / "short-window-fixed-01"
                    run("first-fixed-metric", design.parent / "analytic/run_qr_anchor_fixed_actual.py",
                        "run", "--repo", repo, "--origin-repo", repo, "--work", work,
                        "--coupling-summary", dn / "summary.json", "--outdir", own,
                        "--tol", "1e-7", "--radial-refine", 2, "--resource-mode", "complete-jacobian",
                        "--inherit-owned-session")
                    fixed_file = own / "fixed-actual/run.json"
                    fixed = read(fixed_file)
                    fixed_dir = save / "first-fixed-metric"
                    fixed_dir.mkdir()
                    for path in (fixed_file, own / "actual-process.json", own / "summary.json"):
                        if path.is_file():
                            shutil.copyfile(path, fixed_dir / path.name)
                    for path in (fixed_file.parent / "physical.npz",
                                 fixed_file.parent / fixed.get("raw_return", {}).get("file", "absent")):
                        if path.is_file():
                            shutil.copyfile(path, fixed_dir / path.name)
                    state["first_fixed_metric"] = {"run_sha256": digest(fixed_file),
                        "process_sha256": digest(own / "actual-process.json"),
                        "status": fixed.get("status"), "accepted": fixed.get("accepted"),
                        "gates": fixed.get("gates")}
                    save_state("first fixed-metric solver returned; see its original gates")
                    return
            elif passed_bvp and row["metric"] is not None and row["metric"] > 1.e-6:
                emit("finite_metric_requires_higher_resolution", modes=modes, metric=row["metric"])
                break
            elif direct:
                stops = ([.002, .032, .128, .256, .512, .75, 1.]
                         if tall and warm is None else sorted({warm_lambda, .512, .75, 1.}))
                targets = deque(stops)
            else:
                delta = (target - anchor) / 2.
                if delta < 1.e-5:
                    emit("continuation_step_limit", modes=modes, target=target, accepted_anchor=anchor)
                    break
                targets.appendleft(target)
                targets.appendleft(anchor + delta)
            direct = False
    save_state("finite target unresolved at supported native mode levels")
    raise RuntimeError("The short-window prefix has no accepted lambda-one field in this run")


if __name__ == "__main__":
    main()
