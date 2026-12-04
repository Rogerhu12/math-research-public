"""Diagnose the actual canonical F5 replay identity before any physical solve.

This run reports exact coordinate and native-array identities. It does not repeat
the completed 16 source-grid audits, assemble a natural matrix, or find a state.
"""
import argparse
import json
from pathlib import Path
import platform
import tempfile
import time

import numpy as np
import scipy

import amplitude_actual_canonical_F5_first_point_4f20805d as first

geom, radial, canonical, full = first.geom, first.radial, first.canonical, first.full
require = first.require


def work(a, p, tmp):
    require(p["diagnostic_only"] and not p["physical_solve"], "Wrong replay diagnostic scope")
    for name, checksum in p["operators"].items():
        require(radial.sha(a.base / "scripts" / name) == checksum, "Changed diagnostic dependency " + name)
    fp = geom.load_signed(a.base, p["first_point_plan"], p["first_point_plan_sha256"])
    prior = p["actual_failed_attempt"]
    receipt = a.base / first.safe_member(prior["manifest"])
    failure = a.base / first.safe_member(prior["incomplete"])
    require(radial.sha(receipt) == prior["manifest_sha256"] and
            radial.sha(failure) == prior["incomplete_sha256"], "Different actual replay failure")
    mf, failed = json.loads(receipt.read_bytes()), json.loads(failure.read_bytes())
    require(mf["script_sha256"] == radial.sha(Path(first.__file__)) and
            set(mf["outputs"]) == {"incomplete.json"} and
            failed["status"] == "failed" and failed["exception"] == "ValueError" and
            failed["reason"] == "The restored physical columns differ from the qualified dictionary",
            "The predecessor is not the identified pre-physics failure")
    gp, docs, chart, candidate, proof = first.qualified_geometry(a, fp, tmp)
    original = geom.load_signed(a.base, gp["original_pilot_plan"], gp["original_pilot_plan_sha256"])
    anchor = geom.load_signed(a.base, original["original_anchor_plan"], original["original_anchor_plan_sha256"])
    _, _, old0, basis = geom.hierarchy(a, anchor)
    old = geom.material(old0, .6)
    retained = canonical.build(old)
    model, chart_proof, restored = full.build(retained, saved=chart)
    require(model is not None and model.size == 3009, "The saved complete chart could not be built")
    rules = [radial.RadialRule(old._geom, *rule) for rule in radial.RULES]
    identity = docs["source_column_audit_progress.json"]["identity"]
    mapping = dict(transform=model.phase_transform, inverse=model.phase_inverse,
                   marker_projection=model.phase_marker_projection, old_projection=model.phase_old_projection,
                   marker_indices=model.phase_marker_indices)
    coordinates = {name: dict(expected=identity["phase_coordinate_sha256"][name],
                              actual=radial.digest(value),
                              equal=radial.digest(value) == identity["phase_coordinate_sha256"][name],
                              shape=list(value.shape), dtype=str(value.dtype))
                   for name, value in mapping.items()}
    native = []
    ca = docs["canonical_F15_geometry.json"]
    for i, (label, value) in enumerate(zip(canonical.LABELS, model.parent.basis.extra, strict=True)):
        actual = radial.digest(value)
        native.append(dict(index=i, label=label, actual=actual,
                           expected_initial=ca["native_canonical_extra_sha256"][i],
                           expected_final=identity["canonical_extra_sha256"][i],
                           equal=actual == ca["native_canonical_extra_sha256"][i] ==
                                 identity["canonical_extra_sha256"][i],
                           shape=list(value.shape), dtype=str(value.dtype)))
    triangular = []
    for i, label in enumerate(canonical.LABELS):
        value = np.asarray(retained.enrichment_coeff[label])
        actual = radial.digest(value)
        triangular.append(dict(index=i, label=label, actual=actual,
                               expected=ca["triangular_rows_sha256"][i],
                               equal=actual == ca["triangular_rows_sha256"][i],
                               actual_values=value.tolist()))
    verified, error = False, None
    try:
        first.verify_source_identity(model, rules, docs, chart)
        verified = True
    except ValueError as exc:
        error = str(exc)
    report = dict(schema="q151-canonical-F5-exact-replay-diagnostic-v1",
        parameter_sha256=a.plan_sha, entry_sha256=radial.sha(Path(__file__)),
        failed_attempt=prior, qualified_geometry=fp["qualified_geometry"],
        restored_members=proof["members"], coordinate_identities=coordinates,
        canonical_native_columns=native, canonical_triangular_maps=triangular,
        direct_verifier_passed=verified, direct_verifier_error=error,
        source_rules_match=identity["rules"] == [r.meta for r in rules],
        all_chart_payloads_match=all(np.array_equal(chart[k], restored[k]) for k in chart),
        fixed_chart_diagnostics=chart_proof,
        native_geometry=dict(q_sha256=radial.digest(model.grid.q),
            u_sha256=radial.digest(model.grid.u), y0_sha256=radial.digest(model.grid.y0),
            yr_sha256=radial.digest(model.grid.yr), gauge_sha256=radial.digest(model.gauge),
            observable_sha256=radial.digest(model.observables),
            centroid_mm=np.asarray(model.centroid).tolist(),
            material_ring_q=model.grid.q[model.rings].tolist()),
        runtime=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                     machine=platform.machine(), longdouble_mantissa=np.finfo(np.longdouble).nmant),
        passed_source_geometry_audits_repeated=0, natural_components_assembled=0,
        new_equilibria=0, physical_acceptance_inferred=False)
    radial.save(a.out / "source_identity_replay.json", report)
    radial.save(a.out / "finished.json", dict(status="exact_replay_identity_assessed",
        direct_verifier_passed=verified, diagnostic="source_identity_replay.json",
        diagnostic_sha256=radial.sha(a.out / "source_identity_replay.json"),
        new_equilibria=0, natural_components_assembled=0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cache", "grid-dir", "out", "plan"):
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--plan-sha", required=True)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    require(radial.sha(a.plan) == a.plan_sha, "Changed signed diagnostic request")
    a.deadline = time.monotonic() + 600.
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            work(a, json.loads(a.plan.read_bytes()), Path(temporary))
    except Exception as exc:
        radial.save(a.out / "incomplete.json", dict(status="failed", exception=type(exc).__name__, reason=str(exc)))
        raise


if __name__ == "__main__":
    main()
