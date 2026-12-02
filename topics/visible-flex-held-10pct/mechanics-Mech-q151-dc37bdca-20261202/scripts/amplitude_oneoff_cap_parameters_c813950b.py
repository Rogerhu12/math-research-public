"""Capture a compact, exact rule witness on the original recovery worker.

Only 20 decimal integration parameters and their hashes enter the small receipt.
The three full cap axes remain a binary Actions artifact. No shell state is solved.
"""
import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

RUN = "46938303361"
WORKFLOW_SOURCE = "ebf6a7ad69d49e404cdea196db470dff6f229060"
NATIVE_SOURCE = "3113481806aa69944447f742b4eb166532e0c4b0"
LABEL = "H150-h060-P-F24-L12x16-S32-a30-native-recovery"
TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
PREFIX = "oneoff_native_cap_parameters_c813950b"
RECEIPT_SHA = "f45c3828621e1a494199c69b900b91010a219b87ec0439fb12e062bf8c843065"
RULE_SOURCE_SHA = "bb5fba2d4dcad8f8cac2ca7fc04e98ec798e17a0f8c0c225f0519663823889f5"
INTEGRATION = "f9cf5654020990b729baa993b4361cb30f8b3f51582411dee990b38a00db0477"
PEAK = "87a973e48ea1490a5039b97941ad57996c7284f13710b257a0ee7b7a5df685d3"


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def atomic_json(path, data):
    raw = json.dumps(data, indent=2, allow_nan=False) + "\n"
    if len(raw.encode("utf-8")) >= 100000:
        raise ValueError("Small witness exceeded 100 KB")
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(raw)
    os.replace(temp, path)


def eligible(args):
    e = os.environ
    if (e.get("GITHUB_RUN_ID") != RUN or e.get("GITHUB_SHA") != WORKFLOW_SOURCE or
            e.get("GITHUB_REPOSITORY", "").lower() != "rogerhu12/math-research-public" or
            e.get("GITHUB_JOB") != "recover" or e.get("GITHUB_ACTIONS") != "true" or
            e.get("NATIVE_REF") != NATIVE_SOURCE or e.get("LABEL") != LABEL or
            e.get("CASE") != "H150-h060" or e.get("LEVEL") != "P-F24-L12x16-S32" or
            args.label != LABEL or args.mode != "fixed" or args.stage not in ("progress", "finish") or
            not e.get("RUNNER_TEMP") or not e.get("WORK") or not e.get("NATIVE")):
        return None
    work = (Path(e["RUNNER_TEMP"]) / "q151-recover").resolve()
    native = work / "native" / TASK
    if (Path(e["WORK"]).resolve() != work or Path(e["NATIVE"]).resolve() != native or
            Path(args.out).resolve() != work / "out" or Path(args.states).resolve() != work / "states"):
        return None
    receipt = work / "first" / "first_native.json"
    if not receipt.is_file() or sha(receipt) != RECEIPT_SHA:
        return None
    return work


def same_axes(a, b):
    keys = ("rule", "integration_sha256", "positive_axis_sha256",
            "peak_rule_sha256", "peak_axis_sha256", "positive_angles",
            "peak_angles", "radial_points", "cap_lower_radius_model")
    if any(a[k] != b[k] for k in keys):
        raise ValueError("Original complete grid identity differs")


def capture(work):
    native = work / "native" / TASK
    source = native / "scripts" / "amplitude_native_quadrature.py"
    if sha(source) != RULE_SOURCE_SHA:
        raise ValueError("Frozen quadrature source differs")
    receipt = work / "first" / "first_native.json"
    if sha(receipt) != RECEIPT_SHA:
        raise ValueError("Original receipt differs")
    doc = json.loads(receipt.read_text())
    if str(doc["run_id"]) != RUN or doc["source_commit"] != NATIVE_SOURCE or len(doc["records"]) != 1:
        raise ValueError("Wrong original receipt provenance")
    cfg = doc["parameters"]
    archived = doc["records"][0]["native_readback"]["native_quadrature"]
    if archived["integration_sha256"] != INTEGRATION or archived["peak_rule_sha256"] != PEAK:
        raise ValueError("Unexpected original grid")
    cache = work / "cache"
    for name, expected in doc["input_sha256"].items():
        member = Path(name)
        if member.is_absolute() or ".." in member.parts or sha(cache / member) != expected:
            raise ValueError("Geometry member identity differs")
    sys.path.insert(0, str(native / "scripts"))
    import numpy as np
    import scipy
    from amplitude_native_quadrature import NativeQuadrature, _augment, _gauss
    from amplitude_free_spline import _arc
    from q151_geometry import Q151Geometry
    from q151_ritz import HALF, DC, R
    from scipy.optimize import brentq

    geom = Q151Geometry.from_cache(cache)
    plan = NativeQuadrature(geom, cfg["readback_gauss"], cfg["readback_n_angle"], cfg["native_quadrature"])
    generated = plan.metadata()
    same_axes(generated, archived)
    pole = np.geomspace(1e-9, 1e-5, 17)
    base = np.unique(np.r_[pole, np.linspace(1e-5, geom.R, 65)])
    t = np.unique(np.abs(np.linspace(-1., 1., cfg["native_quadrature"]["radial_common_n"] + 1)))
    distances = HALF * (1. - t)
    extra = [brentq(lambda q: _arc(q) - d, 0., R)
             for d in distances if 1e-12 < d < DC - 1e-12]
    edges = _augment(base, extra)
    roots = edges[~np.isin(edges, base)]
    if len(pole) != 17 or len(roots) != 3:
        raise ValueError("Unexpected compact cap parameter count")
    parameter_values = dict(near_pole_edges=pole.tolist(), common_cap_roots=roots.tolist())
    # Verify the actual portable decimal serialization, not only the in-memory numbers.
    restored = json.loads(json.dumps(parameter_values, allow_nan=False))
    p2 = np.asarray(restored["near_pole_edges"], dtype=float)
    r2 = np.asarray(restored["common_cap_roots"], dtype=float)
    if p2.tobytes() != pole.tobytes() or r2.tobytes() != roots.tobytes():
        raise ValueError("Decimal parameter roundtrip differs")
    edges2 = _augment(np.unique(np.r_[p2, np.linspace(1e-5, geom.R, 65)]), r2)
    q, w = _gauss(edges2, cfg["readback_gauss"])
    peak_q = np.unique(np.r_[q, edges2, p2, np.linspace(1e-5, geom.R, 97)])
    if (q.tobytes() != plan.radial["cap"][0].tobytes() or
            w.tobytes() != plan.radial["cap"][1].tobytes() or
            peak_q.tobytes() != plan.peak_q["cap"].tobytes()):
        raise ValueError("Compact parameters do not reconstruct the original axes")
    plan.radial["cap"] = (q, w)
    plan.peak_q["cap"] = peak_q
    restored_metadata = plan._make_metadata()
    same_axes(restored_metadata, archived)
    artifact = work / "states" / "native-cap-grid-f9cf-c813950b.npz"
    np.savez_compressed(artifact, q=q, w=w, peak_q=peak_q)
    # Read the written artifact once before sealing its hash.
    with np.load(artifact, allow_pickle=False) as check:
        if set(check.files) != {"q", "w", "peak_q"} or any(
                check[k].tobytes() != v.tobytes() for k, v in (("q", q), ("w", w), ("peak_q", peak_q))):
            raise ValueError("Written cap artifact differs")
    result = dict(schema=1, scope="native_cap_rule_parameters", **parameter_values,
                  parameter_count=20, encoding="ordinary JSON decimal float64 values; roundtrip checked",
                  archived_metadata=archived, generated_metadata=generated,
                  decimal_reconstruction_metadata=restored_metadata,
                  capture_run_id=RUN, capture_job="recover", capture_workflow_commit=WORKFLOW_SOURCE,
                  numerical_source_commit=NATIVE_SOURCE, numerical_rule_sha256=RULE_SOURCE_SHA,
                  capture_script_sha256=sha(__file__), source_receipt_sha256=RECEIPT_SHA,
                  source_state_sha256=doc["records"][0]["state"]["sha256"],
                  input_sha256=doc["input_sha256"], python=sys.version.split()[0],
                  numpy=np.__version__, scipy=scipy.__version__,
                  capture_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  artifact=dict(file=artifact.name, sha256=sha(artifact), bytes=artifact.stat().st_size,
                                scope="three original cap axes; Actions artifact only"),
                  full_axis_hashes_pass=True, decimal_roundtrip_pass=True,
                  new_equilibrium_solves=0, shell_state_arrays_read=0,
                  scope_limit="Only this declared G4/N48/512 grid; other rules must be separately verified.")
    atomic_json(work / "out" / (PREFIX + "_parameters.json"), result)


def maybe_capture(args):
    work = eligible(args)
    if work is None:
        return
    area = work / PREFIX
    area.mkdir(exist_ok=True)
    with (area / "lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        marker = area / "started.json"
        if marker.exists():
            return
        status_path = work / "out" / (PREFIX + "_status.json")
        status = dict(run_id=RUN, workflow_source=WORKFLOW_SOURCE, numerical_source=NATIVE_SOURCE,
                      launcher_sha256=sha(__file__), status="started", result=None)
        atomic_json(marker, status)
        atomic_json(status_path, status)
        env = {k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL", "LD_LIBRARY_PATH", "SSL_CERT_FILE") if k in os.environ}
        env.update(PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
                   MKL_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1", MALLOC_ARENA_MAX="1")
        started = time.monotonic()
        timed_out = False
        with (area / "capture.log").open("wb") as log:
            with subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--capture", str(work)],
                                  stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                  cwd=area, env=env, start_new_session=True) as child:
                try:
                    code = child.wait(timeout=120)
                except subprocess.TimeoutExpired:
                    timed_out = True
                    with contextlib.suppress(ProcessLookupError):
                        os.killpg(child.pid, signal.SIGKILL)
                    code = child.wait()
        status.update(returncode=code, timed_out=timed_out,
                      elapsed_s=round(time.monotonic() - started, 3),
                      log_sha256=sha(area / "capture.log"))
        result = work / "out" / (PREFIX + "_parameters.json")
        status["status"] = "completed" if code == 0 and not timed_out and result.is_file() else "failed"
        if status["status"] == "completed":
            status["result"] = dict(file=result.name, sha256=sha(result), bytes=result.stat().st_size)
        atomic_json(status_path, status)
        print(json.dumps(dict(event=PREFIX, status=status["status"], elapsed_s=status["elapsed_s"])), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--capture", type=Path, required=True)
    capture(p.parse_args().capture.resolve())
