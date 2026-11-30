#!/usr/bin/env python3
"""Replay one authenticated historical torus on the current numerical host and sample F_t.

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Node
24.22.3, the versions from both original jobs. Each host recovers at most one
of the two frozen metrics from the historical design solve. --branch auto
continues whichever one it recovers. --work retains all the true coefficients
and can also point to the original job's RUNNER_TEMP to render from its files.
"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
from types import SimpleNamespace

for thread_var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[thread_var] = "1"
import numpy as np

TOPIC = "topics/visible-flexible-closed-surface"
ORIGINAL = "66b39787205ac2f17f7c48d1939b286f95d42bf0"
HISTORY = "41ece2da3582003af3ae0e95dc9f68c4fe2c63e8"
MESH = "068ed5d2d6d9115d6171cd64f847c46d95da9504"
MANIFEST = "7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e"
DONOR = "5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
PREFIX = "359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0"
CASES = {
    "r372-cartesian": dict(
        target="62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
        science="698e07baa6cf46ed1944ac39b8be601d9503d370",
        workflow="7a50fa88ce03831f32356b53aaf64ae8fe7655c5",
        workflow_path=".github/workflows/3f95-visible-flex-toroidal-marked.yml",
        run=46349906961, job=141620802905,
        parent="f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352",
        parent_coef="5564ed20b06d856577d886676c6c5309ab1ab6515f27c41bced61f04443b2f85",
        field="b33c43c9235996678dcb9ec65edb94814e7c232b6b0075b89bcb52c3a8864b73",
        audit_max=0.0006554309961056359, steps=4, parent_directed_lower=0.0007420007608322831,
        attempted_goal=0.0007333437843596183),
    "37adc-seven-grid": dict(
        target="37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
        science="0bbb386e1531a504fc3a3d0c4a7b2da61d02c514",
        workflow="84a5fbb7c1f5ec058d35bf98940eeac7acd05273",
        workflow_path=".github/workflows/3f95-visible-flex-toroidal-seven-grid.yml",
        run=46341709794, job=141594667036,
        parent="9085d7e73c3d4498965d35737fc2024789a40c23f217941d4a276a2a867598f5",
        parent_coef="cefb5e8ae0b7fbda67df131f05f658e6148228a3219f59cfc054ca8611caf56a",
        field="3cb0f7ee942db69e29468c0e483865adbc06f182f877ca94915b572260e9f982",
        audit_max=0.000686688341113052, steps=6, parent_directed_lower=0.00069687220447,
        attempted_goal=0.0006958538181343053)
}


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def read(path):
    return json.loads(Path(path).read_bytes())


def load(directory, name):
    spec = importlib.util.spec_from_file_location(name, directory / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def source_tree(commit, shared):
    target = shared / ("source-" + commit)
    scripts = target / TOPIC / "scripts"
    shared.mkdir(parents=True, exist_ok=True)
    with (shared / ("source-" + commit + ".lock")).open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if scripts.is_dir():
            return scripts
        repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
        if subprocess.run(["git", "-C", repo, "cat-file", "-e", commit + "^{commit}"],
                          stderr=subprocess.DEVNULL).returncode:
            subprocess.run(["git", "-C", repo, "fetch", "--no-tags", "--depth=1",
                            "--filter=blob:none", "origin", commit], check=True)
        with tempfile.TemporaryDirectory(dir=shared) as tmp:
            extracted = Path(tmp) / "checkout"
            extracted.mkdir()
            with subprocess.Popen(["git", "-C", repo, "archive", commit, TOPIC], stdout=subprocess.PIPE) as git:
                with tarfile.open(fileobj=git.stdout, mode="r|") as tar:
                    tar.extractall(extracted, filter="data")
                if git.wait():
                    raise RuntimeError("git archive failed for " + commit)
            extracted.rename(target)
    return scripts


def common_inputs(scripts, shared):
    manifest = shared / "g07fine" / "manifest.json"
    with (shared / "g07fine.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not manifest.exists():
            with tempfile.TemporaryDirectory(dir=shared) as tmp:
                out = Path(tmp) / "g07fine"
                subprocess.run(["node", scripts / "3f95_short_arc_gentle_donor.cjs",
                                "gentle07", "6144", "960", "128", out], check=True)
                if digest(out / "manifest.json") != MANIFEST or digest(out / "cartesian-harmonics.f64") != DONOR:
                    raise ValueError("Donor regenerated on this host has a different identity")
                out.rename(manifest.parent)
        if digest(manifest) != MANIFEST or digest(manifest.parent / read(manifest)["payload_file"]) != DONOR:
            raise ValueError("Cached donor differs from the original")
    data = shared / "m12-prefix-data.npz.gz"
    with (shared / "m12-prefix.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not data.exists():
            # The deletion commit's first parent still contains the original 3 MB prefix.
            # Fetch through public git so API quota or a private-repository token cannot
            # change the reconstruction. Verify both the Git object and payload digests.
            deletion = "2f72b274f8647dbf6ce236ff2185cbe22153f8e1"
            old_name = TOPIC + "/notes/2026-11-09-db6f-root-flat17-coupled-m12f24-data.npz.gz"
            old_blob = "26ce0426c60ef868c53597a82252e0559c1cc21e"
            repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
            g = ["git", "-C", repo]
            subprocess.run([*g, "fetch", "--no-tags", "--filter=blob:none", "--depth=2",
                            "origin", deletion], check=True)
            obj = subprocess.check_output([*g, "rev-parse", deletion+"^:"+old_name], text=True).strip()
            if obj != old_blob:
                raise ValueError("Deleted historical input path no longer identifies the frozen blob")
            contents = subprocess.check_output([*g, "cat-file", "blob", obj])
            if len(contents) != 3112330 or hashlib.sha256(contents).hexdigest() != PREFIX:
                raise ValueError("Historical material prefix differs")
            data.write_bytes(contents)
        if digest(data) != PREFIX:
            raise ValueError("Different original material prefix")
    return manifest, data


def replay(work, shared, requested):
    original = source_tree(ORIGINAL, shared)
    history = source_tree(HISTORY, shared)
    manifest, data = common_inputs(history, shared)
    material = ["--manifest", manifest, "--data", data]
    base, spectral, native, chart, stress, peak, final = [
        work / ("torus-" + name) for name in ("true", "spectral96", "native-atoms", "chart", "stress", "peak", "seven")
    ]
    def stage(src, script, marker, *args):
        if not marker.is_file():
            subprocess.run([sys.executable, "-u", src / ("3f95_short_toroidal_" + script + ".py"),
                            *map(str, args)], check=True)
        if not marker.is_file():
            raise RuntimeError("Missing selected-stage receipt " + str(marker))
    for var, value in (("ASTRA_FIXED_FRAME_STEPS", "6"), ("ASTRA_FIXED_STRETCH_LINE", "1"),
                       ("ASTRA_FIXED_HOTSPOT_SPECTRUM", "16384")):
        os.environ[var] = value
    base_record = base / "physical-toroidal-solve.json"
    stage(original, "true_solve", base_record, *material, "--out", base, "--kind", "pairs",
          "--tau", ".4", "--first-steps", 14, "--design-steps", 20, "--fixed-steps", 24)
    target = read(base_record)["metric_id"]
    name = next((key for key, case in CASES.items() if case["target"] == target), None)
    if name is None or requested not in ("auto", name):
        raise RuntimeError(f"Historical solve selected metric {target}; requested {requested}")
    case = CASES[name]
    print(f"Verified frozen target {name} {target}", flush=True)
    if name == "r372-cartesian":
        os.environ["ASTRA_TORUS_DIRECTIONAL_GRAM"] = "1"
    else:
        os.environ.pop("ASTRA_TORUS_DIRECTIONAL_GRAM", None)
    science = source_tree(case["science"], shared)
    marker = "complete-stress-continuation.json"
    stage(history, "spectral_96", spectral / "actual-torus-spectral-96.json", *material,
          "--base-work", base, "--kind", "pairs", "--out", spectral,
          "--steps-48", 18, "--steps-96", 26, "--top", 4, "--dense", 4096, "--allow-new-target")
    stage(history, "native_atoms", native / "native-atom-result.json", *material,
          "--kind", "pairs", "--base-work", base, "--spectral-work", spectral, "--out", native,
          "--rounds", 10, "--top", 96, "--allow-rebound-parent")
    stage(history, "chart_continue_ci", chart / "complete-chart-continuation.json", *material,
          "--base-work", base, "--spectral-work", spectral, "--native-work", native,
          "--out", chart, "--allow-new-target", "--third-steps", 10)
    chart_record = read(chart / "complete-chart-continuation.json")
    expected_chart = ("7c7a907bc3642c84e068869517d03c0c87a128c18bc606deb4921ccc88d539d9"
                      if name == "r372-cartesian" else "340edb2d8618b59cbdd093dfd31d189410117f2fa25cb45e04aa38c7147fd32a")
    if chart_record["target"] != target or chart_record["fields"][-1] != expected_chart:
        raise ValueError("Selected chart differs from the actual historical one")
    # The frozen 340e workflow imposed the exact chart tuple in place of the legacy
    # allow-new-ancestry predicate. The input is verified above; the numerical lines
    # and the 'historical' flag written by the original solver are identical here.
    stage(history, "stress_continue_ci", stress / marker, *material, "--from-work", chart, "--out", stress,
          "--levels", 2, "--steps", 12, *(["--allow-new-ancestry"] if name == "37adc-seven-grid" else []))
    start = stress
    controls = ["--sites", 112, "--steps", 16]
    if name == "37adc-seven-grid":
        start = peak
        stage(history, "peak_stress_ci", peak / marker, *material, "--chart-work", chart,
              "--from-stress", stress, "--out", peak, *controls, "--levels", 4)
    if read(start / marker)["fields"][-1] != case["parent"]:
        raise ValueError("Recovered a different physical parent")
    extras = ["--common-inward", "--full-metric-lsmr"] if name == "r372-cartesian" else []
    stage(science, "peak_stress_ci", final / marker, *material, "--chart-work", chart,
          "--from-stress", start, "--out", final, *controls, "--levels", case["steps"],
          "--full-matched-grids", "--marked-energies", "--coupled-strain", *extras,
          "--expected-origin", target, case["parent"], case["parent_coef"])
    audit = load(science, "3f95_short_toroidal_stage_outputs").position(final / marker)
    if (audit["field"], audit["target"], audit["peak"], audit["accepted"]) != (
            case["field"], target, case["audit_max"], case["steps"]):
        raise ValueError(("Selected replay is a different physical field", audit))
    return name, case, manifest, data, chart, final, science, audit

def sample(name, case, manifest, data, chart, final, science, audit, work, shared, output, frames):
    assembly = load(source_tree(MESH, shared), "3f95_r262_ascending_torus_meshes")
    physical = load(science, "3f95_short_toroidal_chart_strain")
    chain = read(final / "complete-stress-continuation.json")
    chain_file = work / "render-chart-ancestors.json"
    chain_file.write_text(json.dumps(chain["ancestors"]))
    load(science, "3f95_short_toroidal_chart_successor").install(physical, chain_file, "chain")
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        state = physical.init(SimpleNamespace(archive=chart / "archive", manifest=manifest, data=data,
                                               kind="pairs", out=Path(tmp)))
    if state.result["selected_field"] != case["field"] or state.frozen.identity != case["target"]:
        raise ValueError("The actual composed physical evaluator has a different selected field or metric")
    # Use only the donor, central closure, arm attachment and registration from
    # the ascending builder. Its ascending bridge and cap are different objects.
    cut = physical.B.TRUE_CUT
    if cut != .7292:
        raise ValueError("Unexpected true pairs-torus material cut")
    body = assembly.Surface.__new__(assembly.Surface)
    body.family = state.source
    body.source = state.port.donor
    body.angular = 3 * np.arange(961)
    arc = SimpleNamespace(LOW=assembly.K, PHASE=assembly.PHASE, PERIOD=2*np.pi/3,
                          NormalCurve=lambda: SimpleNamespace(A=body.source.A))
    body.ports, body.specs = assembly.belt.setup(assembly.arms, arc, None, assembly.K, 0., .350)
    assembly.old.M = 8  # eight exact samples per side of the material root square
    material_s = np.unique(np.r_[.4, .406, .418, np.linspace(.418, cut, 11), cut])
    bridge_t = np.unique(np.r_[np.linspace(0, 1, 21), physical.B.FRACTION])
    receiver_z = np.linspace(state.port.height, 0, 5)
    times = np.linspace(0., 1., frames)
    phases = assembly.PHASE * (1 - times)
    reflected = np.array([1., 1., -1.])
    values = []
    reference_raw = None
    seams = {}
    max_h_drift = 0.
    wire_edges = []
    for frame, eta in enumerate(phases):
        mesh = assembly.old.Mesh()
        u, top, bottom, held, ref_h = assembly.central(mesh, body, eta)
        material_angle = u - eta
        donor = np.array([body.donor(float(s), u, eta) for s in material_s])
        # Every node is evaluated on the true fitted96+native+local+all-Cartesian
        # physical field at its actual material angle, in its rotating frame.
        bridge = assembly.old.cylinder(physical.field(state, bridge_t, material_angle)[0], u)
        free = physical.B.torus.free
        sleeve = np.array([assembly.old.cylinder(
            free.physical_jets(float(height), material_angle, *state.port.shape_parameters)[0, 0], u)
            for height in receiver_z])
        mesh.seam("top_donor", np.asarray(mesh.vertices)[top], donor[0])
        mesh.seam("bottom_donor", np.asarray(mesh.vertices)[bottom], donor[0]*reflected)
        mesh.seam("physical_inlet", donor[-1], bridge[0])
        mesh.seam("pairs_return", bridge[-1], sleeve[0])
        mesh.seam("mirror_equator", sleeve[-1], sleeve[-1]*reflected)
        rows = np.concatenate((donor[1:], bridge[1:], sleeve[1:]))
        equator = mesh.points(rows[-1])
        for sign, start in ((np.ones(3), top), (reflected, bottom)):
            previous = start
            for j, row in enumerate(rows[:-1]):
                current = mesh.points(row*sign)
                mesh.strip(previous, current)
                if frame == 0:
                    # A sparse subset of actual material edges for optional overlays.
                    if j % 5 == 0:
                        wire_edges.extend(zip(current, np.roll(current, -1)))
                    wire_edges.extend(zip(previous[::10], current[::10]))
                previous = current
            mesh.strip(previous, equator)
        vertices = assembly.arms.holding_frame(np.array(mesh.vertices), body.ports[1],
                                                eta, initial=assembly.PHASE)
        drift = float(np.linalg.norm(vertices[held] - ref_h, axis=1).max())
        if drift >= 1e-14:
            raise ArithmeticError("The independent physical held-arm registration moved")
        max_h_drift = max(max_h_drift, drift)
        vertices[held] = ref_h  # same rigid formula, remove only verified roundoff
        raw = np.array(mesh.faces, np.int32)
        if frame == 0:
            reference_raw = raw
            faces = assembly.old.orient(raw.copy(), vertices)
            topology = assembly.topology(faces, len(vertices))
            hold = np.zeros(len(vertices), bool)
            hold[held] = True
            first_held = vertices[hold].copy()
        if not np.array_equal(reference_raw, raw) or not np.array_equal(vertices[hold], first_held):
            raise ValueError("A material index, edge or fixed vertex changed")
        for seam, gap in mesh.seams.items():
            seams[seam] = max(seams.get(seam, 0.), gap)
        values.append(vertices)
        print(f"{name}: {frame+1}/{frames}, eta={eta:.8f}, vertices={len(vertices)}, H={len(held)}",
              flush=True)
    values = np.stack(values)
    output.mkdir(exist_ok=True, parents=True)
    path = output / (name + ".npz")
    np.savez(path, positions=values, faces=faces, hold_mask=hold, times=times,
             eta=phases, wire_edges=np.asarray(wire_edges, dtype=np.int32))
    terminal_audit = read(chain["ancestors"][-1][0])
    provenance = dict(
        **case, source_commits=dict(original=ORIGINAL, numerical_history=HISTORY, assembly=MESH),
        source_paths=[
            "scripts/3f95_short_toroidal_chart_strain.py", "scripts/3f95_short_toroidal_chart_successor.py",
            "scripts/3f95_short_toroidal_peak_stress_ci.py", "scripts/3f95_short_toroidal_return_screen.py",
            "scripts/3f95_r262_toroidal_free_shape_port.py", "scripts/3f95_r262_ascending_torus_meshes.py",
            "scripts/2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py"],
        proof_status_source="HANDOFF.md at " + MESH, material_phase="eta=1.15*(1-t)",
        fixed_patch="Original second R317 physical arm, root ring through its tip. One prescribed held frame.",
        num_frames=len(values), coefficient=audit["coefficient"], final_receipt=audit["terminal_receipt"],
        final_six_grids=audit["sites"], terminal_extra_staggered=terminal_audit.get("final_staggered"),
        archive_parents=chain["fields"], original_reference=chain["reference"], donor=DONOR,
        donor_manifest=MANIFEST, original_prefix=PREFIX, material_cut=cut, inner_sleeve_shape=state.port.shape_parameters,
        topology=topology, held_vertices=int(hold.sum()), seam_max_abs=seams,
        held_max_before_roundoff_rounding=max_h_drift, output_sha256=digest(path),
        geometry_note="The quantitative certificate, if recorded below, refers to this exact terminal field.")
    if name == "r372-cartesian":
        if audit["coefficient"] != "1bf5e8279af0ef9ec1e34cb401e7bdbab9ede93c9d198e50fe9969c9e112e3b8":
            raise ValueError("A different terminal coefficient cannot use the original certificate")
        provenance.update(original_complete_certificate={
            "job": 141620802905, "completed_utc": "2026-11-30T07:05:39Z",
            "joint_receipt": "01d6e59d612ceb7a6d674f774851fba6bd7cd4eb588155eae6e806d2d207c0ba",
            "position_packet": "d541ef7bc396e04aafbc9c16b7af075e78f69728efed05efd412d22410ee4b78",
            "whole_gram_upper": .0007333431190080278, "point_gram_lower": .0006545584628741242,
            "whole_geometry": True, "uncovered_rows": 0, "paid_radial_units": 20480,
            "bridge_norm_upper": 1.6996845984342974, "bridge_mixed_upper": 3.633617394106409,
            "mounted_geometry_source": "R365 sections 5-6 and R372 section 3 with the same original arm/port bounds",
            "initial_D_upper": 3.759, "reach_lower": .115, "held_over_D_lower": .22137004,
            "diam_H_over_D_lower": .38828677, "euclidean_quotient_over_D_lower": .06480047,
            "reach_over_D_lower": .03059324})
    else:
        provenance["geometry_note"] = ("Final six-grid audit for the 37adc descendant. "
            "Any numerical whole-domain or reach statement requires its own terminal receipt.")
    (output / (name + "-provenance.json")).write_text(json.dumps(provenance, indent=2, allow_nan=False)+"\n")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--work", type=Path, help="Existing or new historical replay workspace")
    parser.add_argument("--shared-work", type=Path, help="Shared, locked donor and frozen git sources")
    parser.add_argument("--branch", choices=("auto", *CASES), default="auto")
    parser.add_argument("--frames", type=int, default=17)
    args = parser.parse_args()
    if args.frames < 3 or args.frames % 2 == 0:
        parser.error("Use an odd number of frames so the actual middle phase is sampled")
    root = Path(os.environ.get("RUNNER_TEMP", tempfile.gettempdir()))
    work = (args.work or (root / "astra-render-torus-replay")).resolve()
    shared = (args.shared_work or (root / "astra-render-shared")).resolve()
    work.mkdir(exist_ok=True, parents=True)
    recovered = replay(work, shared, args.branch)
    result = sample(*recovered, work, shared, args.output.resolve(), args.frames)
    print("Authenticated samples:", result, flush=True)


if __name__ == "__main__":
    main()
