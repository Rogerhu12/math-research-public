"""Continue the sealed 12142-coefficient zero-amplitude field on one selected radial refinement."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_l48_direction_c813950b import read_inputs
from amplitude_meridian_common96_c813950b import make_plans, meridians
from amplitude_meridian_next_axes_c813950b import make_next_plans
from locate_local16_meridian_change_c813950b import member, read_terminal
from q151_geometry import Q151Geometry
from run_meridian_local16_c813950b import digest, run_pair

ROOT = Path(__file__).resolve().parents[1]
PARENT = ROOT/"parameters/amplitude_meridian_local16_c813950b.json"
NEW_AXES = ROOT/"results/amplitude_c813950b/meridian_N192_axes_c813950b.json"
SOURCE = "central16_L64x64"


def proposal(regional, coverage):
    options = [m for m in regional["candidate_meshes"] if m["energy_change_coverage_target"] == coverage]
    if len(options) != 1 or not options[0]["polar_preserving_nested_insertion_possible"]:
        raise ValueError("need one measured shortlist with unchanged analytic polar supports")
    chosen = options[0]
    _, old, _ = meridians()
    grid = np.linspace(-1., 1., 193)
    idx = np.searchsorted(grid, old)
    bins = chosen["selected_parent_span_indices"]
    if (not np.array_equal(grid[idx], old) or not np.array_equal(old, regional["parent_nodes_t"])
            or bins != sorted(set(bins)) or len(bins) == 0 or min(bins) < 2 or max(bins) >= len(old)-3):
        raise ValueError("candidate source spans do not preserve the parent space")
    cuts = grid[[(idx[i]+idx[i+1])//2 for i in bins]].astype("<f8")
    target = np.sort(np.r_[old, cuts]).astype("<f8")
    if (not np.array_equal(chosen["new_t"], cuts) or
            hashlib.sha256(target.tobytes()).hexdigest() != chosen["target_nodes_little_endian_float64_sha256"]
            or chosen["coefficients"] != 3*((len(target)-2)*64+6)+28
            or chosen["common_radial_n"] != (96 if np.isin(cuts, grid[::2]).all() else 192)):
        raise ValueError("measured candidate, midpoint coordinates or coefficient dimension differs")
    return chosen, old, target


def freeze(regional_path, terminal, archive_digest, coverage, artifact_id):
    reg = json.loads(regional_path.read_text())
    doc = json.loads(terminal.read_text())
    parent = json.loads(PARENT.read_text())
    picked, old, new = proposal(reg, coverage)
    if (str(doc["run"]) != "47002812056" or doc["stage"] != "completed_adjacent_local_meridian_observations"
            or doc["parameter_sha256"] != digest(PARENT) or reg["source_run"] != doc["run"]
            or reg["archive_sha256"] != archive_digest or reg["terminal_receipt_sha256"] != digest(terminal)
            or reg["state_sha256"] != [doc["levels"][k]["rules"]["G"+str(reg["order"])]["state"]["sha256"]
                                      for k in ("uniform_L48x64", SOURCE)]
            or type(artifact_id) is not int or artifact_id <= 0):
        raise ValueError("regional table or archive does not identify the terminal physical source")
    grid_n = picked["common_radial_n"]
    n192 = json.loads(NEW_AXES.read_text())
    guards = ("U_relative_gate", "other_relative_gate", "stationarity_tolerance", "time_budget_minutes",
              "expected_free_spline_sha256")
    return dict(schema="q151-meridian-followon-v1", source_run=47002812056,
                source_commit=doc["numerical_source"], source_artifact_id=artifact_id, source_zip_sha256=archive_digest,
                source_receipt_sha256=digest(terminal), regional_receipt_sha256=digest(regional_path),
                regional_gauss_order=reg["order"], coverage=coverage, original_parameters_sha256=digest(PARENT),
                original_L48_zip_sha256=parent["source_zip_sha256"],
                source_state_sha256=doc["levels"][SOURCE]["rules"]["G4"]["state"]["sha256"],
                source_G6_state_sha256=doc["levels"][SOURCE]["rules"]["G6"]["state"]["sha256"],
                n192_receipt_sha256=digest(NEW_AXES) if grid_n == 192 else None,
                common_radial_n=grid_n, selected_parent_span_indices=picked["selected_parent_span_indices"],
                source_nodes_t=old.tolist(), destination_nodes_t=new.tolist(),
                target_nodes_sha256=picked["target_nodes_little_endian_float64_sha256"],
                expected_grids=parent["expected_grids"] if grid_n == 96 else n192["N192"]["expected_grids"],
                **{k: parent[k] for k in guards})


def run(a):
    p = json.loads(a.parameters.read_text())
    with zipfile.ZipFile(a.artifact) as z:
        raw = member(z, "meridian_local16.json")
    with tempfile.TemporaryDirectory() as td:
        terminal = Path(td)/"meridian_local16.json"
        terminal.write_bytes(raw)
        expected = freeze(a.regional, terminal, digest(a.artifact), p["coverage"], p["source_artifact_id"])
    if expected != p or digest(a.original_l48_zip) != p["original_L48_zip_sha256"]:
        raise ValueError("frozen decision, physical rows, source archive, rules or tolerances differ")
    doc = json.loads(raw)
    # These are the original energy, constraint, integration and stationarity
    # implementations in the terminal G4/G6 proof. Changed run plumbing and
    # more general Boehm knot insertion do not enter these computations.
    for f, hs in doc["script_sha256"].items():
        if f not in ("run_meridian_local16_c813950b.py", "amplitude_meridian_insert_c813950b.py"):
            if digest(Path(__file__).with_name(f)) != hs:
                raise ValueError("source material/space/gradient/tangent implementation differs: "+f)
    original, _, _, _ = read_inputs(a.original_l48_zip)
    inputs = original["provenance"]["input_sha256"]
    if inputs != doc["source_input_sha256"] or any(digest(a.cache/f) != hs for f, hs in inputs.items()):
        raise ValueError("geometric data differ from the original common-grid source")
    geom = Q151Geometry.from_cache(a.cache)
    n48 = original["G4"]["positive_grid"]["native_quadrature"]
    parent = json.loads(PARENT.read_text())
    archived_rules = make_plans(geom, n48, parent)
    n = p["common_radial_n"]
    measured = json.loads(NEW_AXES.read_text())["N192"] if n == 192 else None
    actual_rules, audit = make_next_plans(geom, n48, parent, n, measured)
    # Perform the same full source/array/dual/inertia checks for both source
    # quadrature equilibria before either is used as a warm start.
    means = {}
    for o in (4, 6):
        verify = SimpleNamespace(artifact=a.artifact, artifact_sha256=p["source_zip_sha256"],
                                 parameters=PARENT, receipt_sha256=p["source_receipt_sha256"], order=o)
        _, xx = read_terminal(verify, archived_rules, parent)
        means[o] = xx[1]
    old = np.asarray(p["source_nodes_t"])
    fine = np.asarray(p["destination_nodes_t"])
    label = "refined_L%dx64" % (len(fine)-1)
    previous = {}
    src = doc["levels"][SOURCE]
    original_rules = src["rules"]
    if n == 96:
        # Transfer only the two fully accepted terminal records and their NPYs.
        # Intermediate chunks in the old artifact are not needed by this run.
        kept = ("state", "final", "native_dual", "inertia", "controls", "frame",
                "original_Hessian_sha256", "q_hessian_N_per_mm", "angular_peak_doubling")
        r = {}
        a.states.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(a.artifact) as z:
            for key, rule in original_rules.items():
                info = rule["state"]
                arr = member(z, info["file"])
                path = a.states/info["file"]
                if path.exists() and digest(path) != info["sha256"]:
                    raise ValueError("existing physical source filename has a different checksum")
                path.write_bytes(arr)
                r[key] = {k: rule[k] for k in kept if k in rule}
        previous[SOURCE] = dict(coefficients=src["coefficients"], basis_signature=src["basis_signature"],
                                G4_to_G6=src["G4_to_G6"], rules=r, reused_terminal_source=p["source_receipt_sha256"])
    extra = ("run_meridian_followon_c813950b.py", "amplitude_meridian_next_axes_c813950b.py",
             "locate_local16_meridian_change_c813950b.py")
    case = SimpleNamespace(coarse=old, fine=fine, plans=actual_rules, spaces=((SOURCE, old), (label, fine)),
                           source_states=means, source_finals={o:original_rules["G"+str(o)]["final"] for o in (4,6)},
                           source_inputs=inputs, previous=previous, extra_scripts=extra, source_grid="N96", grid="N"+str(n),
                           provenance=dict(parent_run=p["source_run"], parent_source_commit=p["source_commit"],
                               parent_receipt_sha256=p["source_receipt_sha256"], regional_receipt_sha256=p["regional_receipt_sha256"],
                               common_rule_audit=audit, source_mesh_nodes_t=old.tolist(), target_mesh_nodes_t=fine.tolist()))
    if a.preflight_only:
        from amplitude_meridian_insert_c813950b import inject
        from amplitude_native_reference_c813950b import state_sha
        seed = inject(means[4], old, fine, 64, 28)
        data = dict(source_zip_sha256=p["source_zip_sha256"], source_receipt_sha256=p["source_receipt_sha256"],
                    source_state_sha256=state_sha(means[4]), source_G6_state_sha256=state_sha(means[6]),
                    injected_archived_G4_sha256=state_sha(seed), coefficients=len(seed), radial_common_n=n,
                    same_rule_source_reused=bool(previous), target_nodes_sha256=p["target_nodes_sha256"],
                    scope="Archive, quadrature and coefficient preflight. The full six-jet/energy replay and native solve are in the physical run.")
        a.out.mkdir(parents=True,exist_ok=True)
        (a.out/"meridian_followon_preflight.json").write_text(json.dumps(data,indent=2)+"\n")
        return
    run_pair(a, p, case)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    pin = sub.add_parser("freeze")
    for k in ("regional", "terminal", "out"):
        pin.add_argument("--"+k, type=Path, required=True)
    pin.add_argument("--artifact-sha256", required=True)
    pin.add_argument("--artifact-id", type=int, required=True)
    pin.add_argument("--coverage", type=float, choices=(.5, .8, .9), required=True)
    solve = sub.add_parser("solve")
    for k in ("parameters", "artifact", "original-l48-zip", "regional", "cache", "out", "states", "work"):
        solve.add_argument("--"+k, type=Path, required=True)
    solve.add_argument("--resume", action="store_true")
    solve.add_argument("--preflight-only", action="store_true")
    solve.add_argument("--local-run-id")
    solve.add_argument("--frozen-commit")
    args = parser.parse_args()
    if args.op == "freeze":
        frozen = freeze(args.regional, args.terminal, args.artifact_sha256, args.coverage, args.artifact_id)
        args.out.write_text(json.dumps(frozen, indent=2, allow_nan=False)+"\n")
    else:
        run(args)

