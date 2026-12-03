"""Derive candidate N192 common quadratures while retaining the verified N96 cell boundaries."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from amplitude_derived_cap_g6_c813950b import cap_rule, read_parameters
from amplitude_free_spline import _arc
from amplitude_meridian_common96_c813950b import make_plans
from amplitude_native_quadrature import NativeQuadrature, _augment, _gauss
from q151_ritz import DC, HALF, L, R


def make_next_plans(geom, original_n48, prior_spec, radial_n, frozen=None):
    """Return the physical rules and a small independent replay record for a candidate grid."""
    base = make_plans(geom, original_n48, prior_spec)
    if radial_n == 96:
        return base, dict(radial_common_n=96, prior_axes_reused=True)
    if radial_n != 192:
        raise ValueError("only the archived common N96 or its N192 refinement is supported")
    n96 = np.linspace(-1, 1, 97)
    n192 = np.linspace(-1, 1, 193)
    if not np.array_equal(n96, n192[::2]):
        raise ArithmeticError("N192 does not preserve the N96 break coordinates")
    shoulder_96 = _augment(geom.data["knots"], np.r_[HALF*np.abs(n96), geom.data["lift_width"], .75*L])
    cap48, _, _ = cap_rule(read_parameters())
    cap96 = _augment(cap48, prior_spec["new_cap_roots_model"])
    distances = 2*HALF*np.arange(1, 192, 2)/192.
    expected = np.array([brentq(lambda q: _arc(q)-d, 0., R) for d in distances if 1e-12 < d < DC-1e-12])
    cap_add = expected if frozen is None else np.asarray(frozen["new_cap_roots_model"], dtype="<f8")
    if cap_add.shape != expected.shape or np.max(np.abs(cap_add-expected)) > 2e-12:
        raise ValueError("new N192 cap roots differ from the meridian arc law")
    old_edges = dict(shoulder=shoulder_96, cap=cap96)
    edges = dict(shoulder=_augment(shoulder_96, HALF*np.abs(n192[1::2])), cap=_augment(cap96, cap_add))
    if any(not np.isin(v, edges[k]).all() for k, v in old_edges.items()):
        raise ArithmeticError("an archived N96 edge was lost")
    hashes = {}
    plans = {}
    for (order, peaks), old in base.items():
        for k in ("shoulder", "cap"):
            if any(not np.array_equal(a, b) for a, b in zip(_gauss(old_edges[k], order), old.radial[k], strict=True)):
                raise ArithmeticError("per-chart N96 Gauss-axis reconstruction failed")
        cfg = {k: v for k, v in old.config.items() if k not in ("radial_order", "peak_angular_rule")}
        cfg["radial_common_n"] = 192
        next_rule = NativeQuadrature(geom, order, 64*order, cfg)
        for k in edges:
            next_rule.radial[k] = _gauss(edges[k], order)
            next_rule.peak_q[k] = np.unique(np.r_[old.peak_q[k], edges[k], next_rule.radial[k][0]])
        next_rule._metadata = next_rule._make_metadata()
        meta = next_rule.metadata()
        hashes[f"G{order}_peak{peaks}"] = {k: meta[k] for k in ("integration_sha256", "peak_rule_sha256")}
        plans[order, peaks] = next_rule
    audit = dict(radial_common_n=192, prior_common_n=96, parent_and_child_use_same_new_rules=True,
                 previous_edges_retained_bitwise=True, previous_radial_peak_nodes_retained=True,
                 split_counts={k: len(edges[k])-len(v) for k, v in old_edges.items()},
                 new_cap_roots_model=cap_add.tolist(), expected_grids=hashes)
    if frozen is not None and audit != frozen:
        raise ValueError("derived N192 positive or peak grid differs from its frozen receipt")
    return plans, audit


if __name__ == "__main__":
    import argparse
    from amplitude_l48_direction_c813950b import read_inputs
    from q151_geometry import Q151Geometry

    ap = argparse.ArgumentParser(description=__doc__)
    for arg in ("cache", "original-l48-zip", "parameters", "out"):
        ap.add_argument("--"+arg, type=Path, required=True)
    args = ap.parse_args()
    physical, _, _, _ = read_inputs(args.original_l48_zip)
    geom = Q151Geometry.from_cache(args.cache)
    spec = json.loads(args.parameters.read_text())
    old = physical["G4"]["positive_grid"]["native_quadrature"]
    plans, proof = make_next_plans(geom, old, spec, 192)
    replay, proof2 = make_next_plans(geom, old, spec, 192, proof)
    if proof != proof2 or any(plans[k].metadata() != replay[k].metadata() for k in plans):
        raise ArithmeticError("N192 guard failed exact replay")
    args.out.write_text(json.dumps(dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               source_geometry_sha256=physical["provenance"]["input_sha256"], prior_parameters_sha256=hashlib.sha256(args.parameters.read_bytes()).hexdigest(),
               original_N48=old["integration_sha256"], N192=proof,
               scope="Physical quadrature construction and exact metadata replay. No equilibrium or spatial comparison was computed."), indent=2)+"\n")

