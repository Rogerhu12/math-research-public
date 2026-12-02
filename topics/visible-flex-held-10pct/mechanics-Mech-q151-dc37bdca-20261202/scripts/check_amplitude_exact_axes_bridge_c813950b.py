"""Test exact grid continuation without assembling any shell field."""
import argparse
import copy
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np

import amplitude_exact_axes_bridge_c813950b as bridge
import amplitude_native_quadrature as quad
import amplitude_restore_cap_axes_c813950b as cap
from amplitude_free_spline import _arc
from q151_ritz import DC, HALF, L, R
from scipy.optimize import brentq


def checked_error(fn):
    try:
        fn()
    except (ValueError, KeyError):
        return True
    raise AssertionError("Expected an integrity rejection")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cfg = dict(angular_rule="cell_gauss", angular_cells=64, angular_order=4, radial_common_n=48, peak_n_angle=512)
    geom = SimpleNamespace(R=R, data=dict(knots=np.linspace(0., L, 9), lift_width=.018))
    original = quad.NativeQuadrature
    plan = lambda: original(geom, 4, 256, cfg)
    target = plan().metadata()
    state = "e"*64
    def row(meta):
        return dict(accepted_step=True, state=dict(sha256=state),
                    native_readback=dict(native_quadrature=meta, native_quadrature_identity=meta["integration_sha256"],
                                         native_peak_search_performed=False, state_sha256=state),
                    native_polish=dict(state_sha256=state, hessian_quadrature_identity=meta["integration_sha256"]))
    def changed():
        changed_plan = plan()
        cq, w = changed_plan.radial["cap"]
        cq = cq.copy()
        cq[1] = np.nextafter(cq[1], np.inf)
        changed_plan.radial["cap"] = cq, w
        changed_plan._metadata = changed_plan._make_metadata()
        return changed_plan
    results = {}
    journal = dict(steps=[dict(record=row(target)), dict(record=row(target))])
    results["all_parent_rows_checked"] = bridge.expected_metadata(journal) == target
    journal["steps"][1]["record"] = row(changed().metadata())
    results["mixed_parent_rejected"] = checked_error(lambda: bridge.expected_metadata(journal))
    bad = row(target)
    bad["native_polish"]["state_sha256"] = "a"*64
    results["foreign_tangent_rejected"] = checked_error(lambda: bridge.expected_metadata(dict(records=[bad])))
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        archive = base / "first"
        data, how = bridge.prepare_witness(plan(), target, archive, cap)
        results["first_grid_and_nine_axes"] = how["method"] == "direct_local_grid" and set(data) == set(bridge.AXES)
        again, how = bridge.prepare_witness(changed(), target, archive, cap)
        results["different_host_full_witness"] = (how["method"] == "previous_full_artifact" and
               how["host_axis_mismatch"]["positive_axis_sha256"]["cap_q"] and
               all(np.array_equal(data[k], again[k]) for k in data))
        cap_plan = plan()
        donor = base / "cap.npz"
        cq, w = cap_plan.radial["cap"]
        np.savez_compressed(donor, q=cq, w=w, peak_q=cap_plan.peak_q["cap"])
        _, how = bridge.prepare_witness(changed(), target, base/"donor", cap, donor, bridge.sha(donor))
        results["three_axis_donor"] = how["method"] == "verified_original_cap_witness"
        pole = np.geomspace(1e-9, 1e-5, 17)
        t = np.unique(np.abs(np.linspace(-1., 1., 49)))
        roots = [brentq(lambda q: _arc(q)-d, 0., R) for d in HALF*(1.-t) if 1e-12<d<DC-1e-12]
        roots = quad._augment(np.array([0.,R]), roots)[1:-1]
        params = base / "cap.json"
        doc = dict(schema=1, scope="native_cap_rule_parameters", near_pole_edges=list(pole),
                   common_cap_roots=list(roots), archived_metadata=target)
        bridge.write(params, doc)
        _, how = bridge.prepare_witness(changed(), target, base/"parameters", cap, params, bridge.sha(params))
        results["twenty_parameter_reconstruction"] = how["method"] == "verified_original_cap_witness"
        doc["near_pole_edges"][2] = float(np.nextafter(pole[2],np.inf))
        bridge.write(params, doc)
        results["wrong_rule_parameters_rejected"] = checked_error(
            lambda: bridge.prepare_witness(changed(), target, base/"bad_parameters", cap, params))
        results["foreign_donor_digest_rejected"] = checked_error(
            lambda: bridge.prepare_witness(changed(), target, base/"badsha", cap, donor, "0"*64))
        tamper = archive / bridge.ARCHIVE
        with tamper.open("ab") as stream:
            stream.write(b"changed")
        results["tampered_artifact_rejected"] = checked_error(lambda: bridge.prepare_witness(plan(), target, archive, cap))
        module = SimpleNamespace(NativeQuadrature=original)
        bridge.install(module, original, target, data, True)
        results["same_axes_in_all_consumers"] = bridge.identity(module.NativeQuadrature(geom,4,256,cfg).metadata()) == bridge.identity(target)
        finer = module.NativeQuadrature(geom,4,256,dict(cfg,peak_n_angle=1024)).metadata()
        results["extra_peak_angles_positive_grid_unchanged"] = (
            finer["integration_sha256"]==target["integration_sha256"] and
            finer["peak_rule_sha256"]!=target["peak_rule_sha256"] and
            finer["peak_axis_sha256"]["cap_q"]==target["peak_axis_sha256"]["cap_q"])
        results["unrequested_integration_refinement_rejected"] = checked_error(
            lambda: module.NativeQuadrature(geom,6,256,dict(cfg,angular_order=6)))
    report = dict(status="passed" if all(results.values()) else "failed", checks=results,
                  reference_integration_sha256=target["integration_sha256"], reference_peak_sha256=target["peak_rule_sha256"],
                  environment=bridge.environment())
    if args.out:
        bridge.write(args.out, report)
    print(json.dumps(report))
    if not all(results.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
