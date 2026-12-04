"""Select a runtime that restores the already accepted material coordinates exactly.

Only native geometry, its serialization layout and explicit coordinate maps are
examined. There are no natural tensor integrations or equilibrium solves here.
Every existing array identity remains mandatory. A selected runtime is used for
the complete calling process, not merely for passing a preliminary check.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_signed(base, name, checksum):
    path = Path(base) / name
    if sha(path) != checksum:
        raise ValueError("Changed signed runtime input " + name)
    return json.loads(path.read_bytes())


def args_for(argv):
    parser = argparse.ArgumentParser(add_help=False)
    for name in ("cache", "grid-dir", "out", "plan"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--plan-sha", required=True)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--runtime-probe", action="store_true")
    parser.add_argument("--layout", choices=("fresh", "reloaded"), default="fresh")
    a, _ = parser.parse_known_args(argv)
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    if sha(a.plan) != a.plan_sha:
        raise ValueError("Changed runtime caller parameters")
    return a


def probe(a):
    # This import happens only after the child process has selected its CPU
    # dispatch. The parent launcher imports no numerical library.
    import io
    import contextlib
    import time
    import numpy as np
    import amplitude_actual_canonical_F5_first_point_4f20805d as first
    from free_shell_4f20805d import grid_cache
    from q151_ritz import Grid

    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + 300.
    record = dict(schema="q151-exact-native-runtime-observation-v1",
        parameter_sha256=a.plan_sha, helper_sha256=sha(__file__),
        layout=a.layout, environment={k: os.environ.get(k) for k in
            ("OPENBLAS_CORETYPE", "NPY_DISABLE_CPU_FEATURES")},
        numpy=np.__version__, source_geometry_traversals=0,
        natural_tensor_integrations=0, equilibrium_solves=0, exact_frame_restored=False)
    try:
        features = np._core._multiarray_umath.__cpu_features__
        record["cpu_features"] = {k: bool(v) for k, v in features.items()}
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            np.show_runtime()
        record["numpy_runtime"] = stream.getvalue()
        p = json.loads(a.plan.read_bytes())
        plan = read_signed(a.base, p["first_point_plan"], p["first_point_plan_sha256"])
        spec = plan["explicit_native_frame"]
        frozen = read_signed(a.base, spec["path"], spec["sha256"])
        cache = grid_cache(a.cache, a.grid_dir)
        grid = Grid(cache, 48, 128, ss=2)
        actual = {k: first.radial.digest(getattr(grid, k))
                  for k in frozen["native_grid_payload_sha256"]}
        record["native_grid_sha256"] = actual
        record["native_grid_matches"] = {k: actual[k] == v
            for k, v in frozen["native_grid_payload_sha256"].items()}
        first.require(all(record["native_grid_matches"].values()),
                      "Runtime did not reproduce all thirteen accepted native grid arrays")
        del grid
        if a.layout == "fresh":
            (cache / "ritzgrid6_48_128_0.05000_2.npz").unlink()
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            gp, docs, chart, _, proof = first.qualified_geometry(a, plan, Path(temporary))
            original = first.geom.load_signed(a.base, gp["original_pilot_plan"],
                                               gp["original_pilot_plan_sha256"])
            anchor = first.geom.load_signed(a.base, original["original_anchor_plan"],
                                             original["original_anchor_plan_sha256"])
            _, _, _, retained, replay = first.explicit_frame.restore_hierarchy(
                a, anchor, docs, spec)
            model, chart_proof, _ = first.full.build(retained, saved=chart)
            first.require(model is not None and chart_proof["identified"],
                          "The exact accepted full material chart did not restore")
            producer = p["first_point"]
            run, attempt, case, _, _ = producer["producer"].split("/")
            folder = a.base / "results" / "runs" / run / f"extension-{attempt}-{case}"
            mf = read_signed(folder, "run.json", producer["manifest_sha256"])
            name = "canonical_natural_components.json"
            components = read_signed(folder / "output", name, mf["outputs"][name]["sha256"])
            identity = components["identity"]
            native = [first.radial.digest(v) for v in model.basis.extra]
            gauge = first.radial.digest(model.gauge)
            first.require(native == identity["canonical_extras_sha256"] and
                          gauge == identity["gauge_sha256"],
                          "The runtime did not restore the natural tensor's complete coordinate frame")
            record.update(exact_frame_restored=True, native_canonical_extra_sha256=native,
                gauge_sha256=gauge, geometry_receipt_sha256=proof["receipt_sha256"],
                physical_component_contract=components["contract"],
                chart_sha256=chart_proof["chart_sha256"],
                triangular_rows_sha256=replay["triangular_rows_sha256"])
    except Exception as exc:
        record.update(exception=type(exc).__name__, reason=str(exc))
    target = a.out / "native_runtime_probe.json"
    target.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    return 0 if record["exact_frame_restored"] else 2


def ensure_runtime(entry):
    """Re-exec this same signed entry only after exact coordinate restoration."""
    if "--help" in sys.argv or "-h" in sys.argv:
        return
    a = args_for(sys.argv[1:])
    p = json.loads(a.plan.read_bytes())
    if p["operators"].get(Path(__file__).name) != sha(__file__):
        raise ValueError("The exact runtime helper must be signed")
    identity = dict(parameter_sha256=a.plan_sha, entry_sha256=sha(entry),
                    helper_sha256=sha(__file__))
    if os.environ.get("Q151_EXACT_RUNTIME_CHILD") == "1":
        proof = a.out / "native_runtime_selection.json"
        selected = json.loads(proof.read_bytes())
        if any(selected[k] != v for k, v in identity.items()):
            raise ValueError("Different selected runtime request")
        item = a.out / selected["probe_file"]
        if sha(item) != selected["probe_sha256"] or not json.loads(item.read_bytes())["exact_frame_restored"]:
            raise ValueError("The selected exact frame was not observed")
        if any(os.environ.get(k) != v for k, v in selected["environment"].items()):
            raise ValueError("Different numerical dispatch after exact frame selection")
        return
    a.out.mkdir(parents=True, exist_ok=True)
    folder = a.out / "native_runtime"
    folder.mkdir(exist_ok=True)
    base_env = os.environ.copy()
    # Dispatch candidates alter floating-point implementation only. They do not
    # change geometry, material, trial space, controls or acceptance thresholds.
    flags = set()
    cpuinfo = Path('/proc/cpuinfo')
    if cpuinfo.is_file():
        entries = [line.split(':', 1)[1].split() for line in cpuinfo.read_text().splitlines()
                   if line.startswith('flags') and ':' in line]
        if entries:
            flags = set.intersection(*map(set, entries))
    cores = [None]
    if {'avx512f', 'avx512cd', 'avx512bw', 'avx512dq', 'avx512vl'} <= flags:
        cores.append('SKYLAKEX')
        if 'avx512_bf16' in flags:
            cores.append('COOPERLAKE')
    if {'avx2', 'fma'} <= flags:
        cores.append('HASWELL')
    if 'avx' in flags:
        cores.append('SANDYBRIDGE')
    if 'sse4_2' in flags:
        cores.append('NEHALEM')
    disable512 = ('AVX512_SPR,AVX512_ICL,AVX512_CLX,AVX512_CNL,AVX512_SKX,'
                  'AVX512_KNL,AVX512_KNM,AVX512F')
    candidates = [(core, disabled) for disabled in (None, disable512, disable512+',AVX2,FMA3')
                  for core in cores]
    attempts = []
    features = None
    for mode, (core, disable) in enumerate(candidates):
        if core == "HASWELL" and features is not None and not features.get("AVX2", False):
            continue
        env = base_env.copy()
        for key, value in (("OPENBLAS_CORETYPE", core), ("NPY_DISABLE_CPU_FEATURES", disable)):
            if value is None:
                env.pop(key, None)
            else:
                env[key] = value
        for layout in ("fresh", "reloaded"):
            trial = folder / f"mode_{mode:02d}_{layout}"
            grid = a.grid_dir / f"exact_runtime_{mode:02d}_{layout}"
            trial.mkdir(parents=True, exist_ok=True)
            command = [sys.executable, str(Path(__file__).resolve()), "--runtime-probe",
                "--cache", str(a.cache), "--grid-dir", str(grid), "--out", str(trial),
                "--plan", str(a.plan), "--plan-sha", a.plan_sha,
                "--base", str(a.base), "--layout", layout]
            result = subprocess.run(command, env=env, capture_output=True, text=True)
            doc_path = trial / "native_runtime_probe.json"
            observation = json.loads(doc_path.read_bytes()) if doc_path.exists() else {}
            if observation.get("cpu_features"):
                features = observation["cpu_features"]
            row = dict(mode=mode, layout=layout, returncode=result.returncode,
                environment={k: env.get(k) for k in ("OPENBLAS_CORETYPE", "NPY_DISABLE_CPU_FEATURES")},
                exact_frame_restored=observation.get("exact_frame_restored", False),
                probe_file=str(doc_path.relative_to(a.out)) if doc_path.exists() else None,
                probe_sha256=sha(doc_path) if doc_path.exists() else None,
                stderr_tail=result.stderr[-2000:])
            attempts.append(row)
            (a.out / "native_runtime_attempts.json").write_text(json.dumps(
                dict(**identity, attempts=attempts), indent=2, sort_keys=True) + "\n")
            if result.returncode == 0 and row["exact_frame_restored"]:
                selected = dict(**identity, **row, grid_directory=str(grid),
                    accepted_source_integrals_repeated=0, accepted_equilibria_repeated=0)
                (a.out / "native_runtime_selection.json").write_text(
                    json.dumps(selected, indent=2, sort_keys=True) + "\n")
                if layout == "fresh":
                    (grid / "ritzgrid6_48_128_0.05000_2.npz").unlink()
                argv = sys.argv[1:].copy()
                argv[argv.index("--grid-dir") + 1] = str(grid)
                env["Q151_EXACT_RUNTIME_CHILD"] = "1"
                os.execvpe(sys.executable, [sys.executable, str(Path(entry).resolve()), *argv], env)
            # Array values cannot be repaired by a serialization layout. Do not
            # regenerate the identical failed thirteen-array check twice.
            if observation.get("native_grid_matches") and not all(observation["native_grid_matches"].values()):
                break
    failure = dict(status="failed", reason="No tested runtime restored the exact accepted native frame",
                   **identity, equilibrium_solves=0, natural_tensor_integrations=0)
    (a.out / "incomplete.json").write_text(json.dumps(failure, indent=2) + "\n")
    raise RuntimeError(failure["reason"])


if __name__ == "__main__":
    args = args_for(sys.argv[1:])
    if not args.runtime_probe:
        raise SystemExit("This helper is called by the signed history entry")
    raise SystemExit(probe(args))
