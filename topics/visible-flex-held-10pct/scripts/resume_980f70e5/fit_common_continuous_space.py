"""Fit the same raw words to original Lobatto and continuous-quintic seam jets.

This finite frozen-frame objective selects trial controls. Its scales do not
certify a bridge, a continuum error, a curvature bound, or a nonlinear return.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import scipy

from joint_full_shape_axis_model import fit


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def build(cap, cap_space, shoulder, shoulder_space, manifest):
    raw = cap["identity"]["canonical"]
    require(raw == cap_space["identity"]["canonical"] ==
            shoulder["binding"]["raw"] == manifest["identity"]["binding"]["raw"],
            "Different complete raw curves")
    require(cap["identity"]["control"] == cap_space["identity"]["control"] and
            cap["identity"]["quintic"] == cap_space["identity"]["field"] and
            cap["identity"]["stored_jet"] == cap_space["identity"]["stored_jet"] and
            cap["identity"]["cauchy_response"] == cap_space["identity"]["boundary"],
            "Different original continuous cap fields")
    require(cap_space["identity"]["shared"] == shoulder["joint_sha256"],
            "Different complete shared raw/support controls")
    require(shoulder["field_sha256"] == manifest["identity"]["field_sha256"] and
            shoulder["joint_sha256"] == manifest["identity"]["joint_sha256"] and
            shoulder["edge_sha256"] == manifest["identity"]["edge_sha256"],
            "Different original shoulder fields or observations")
    require(shoulder["radial_rule"] == "lobatto6" and
            manifest["identity"]["radial_rule"] == "lobatto6" and
            shoulder["dense_words_exact"] and manifest["identity"]["dense_words_exact"],
            "The shoulder response must include the original Lobatto stages")
    definitions = cap["definitions"]
    require(definitions == cap_space["definitions"], "Different physical column units")
    polar = [d for d in definitions if d["type"] == "polar"]
    shape = [d for d in definitions if d["type"] == "shape"]
    nshape, nvar = len(shape), len(definitions)
    require(len(polar) == 6 and nvar == nshape + 6 and
            [d["column"] for d in definitions] == list(range(nvar)) and
            [d["index"] for d in polar] == list(range(6)) and
            [d["type"] for d in definitions] == ["polar"] * 6 + ["shape"] * nshape,
            "Incomplete or reordered raw/polar response")
    require(cap["columns"] == cap_space["columns"] == list(range(nvar)) and
            [v["column"] for v in cap["variations"]] == list(range(nvar)),
            "Incomplete original response columns")
    columns = [d["raw_column"] for d in shape]
    units = np.asarray([d["unit"] for d in shape], dtype=float)
    polar_units = [d["unit"] for d in polar]
    require(columns == shoulder["columns"] == manifest["identity"]["columns"] and
            [c[0] + str(c[1]) for c in columns] ==
            shoulder["endpoint"]["columns"] == shoulder["cone"]["columns"],
            "Raw mode order does not agree")
    require(np.array_equal(units, shoulder["units"]) and
            np.array_equal(units, shoulder_space["units"]) and
            np.array_equal(units, manifest["identity"]["units"]),
            "Shoulder directions use different physical units")
    require(cap_space["jet_order"] == ["X", "r", "theta", "rr", "rtheta", "thetatheta"],
            "Unexpected cap Cartesian jet order")
    groups = []

    def add(name, base, matrix, scale):
        b = np.asarray(base, dtype=float).reshape(-1)
        A = np.asarray(matrix, dtype=float).reshape(len(b), nvar)
        require(np.isfinite(b).all() and np.isfinite(A).all() and scale > 0,
                "Nonfinite or unscaled objective group: " + name)
        groups.append(dict(name=name, base=b, matrix=A, scale=float(scale)))

    def extend_physical(matrix):
        A = np.asarray(matrix, dtype=float) * units
        return np.concatenate((np.zeros(A.shape[:-1] + (6,)), A), axis=-1)

    def spatial(name, base, matrix, reference, scales, quarter=False):
        # Jet arrays are [jet, ray, xyz] and [jet, ray, xyz, unit-column].
        b = np.asarray(base, dtype=float)
        A = np.asarray(matrix, dtype=float)
        ref = np.asarray(reference, dtype=float)
        require(b.shape[0] == 6 and b.shape[2] == 3 and ref.shape == b.shape and
                A.shape == b.shape + (nvar,), "Invalid complete Cartesian seam arrays")
        count = b.shape[1]
        radial, angular = ref[1], ref[2]
        an, bn = np.linalg.norm(radial, axis=1), np.linalg.norm(angular, axis=1)
        require(np.all(an > 0) and np.all(bn > 0), "Singular reference material chart")
        e0 = radial / an[:, None]
        transverse = angular - np.einsum("nc,nc->n", angular, e0)[:, None] * e0
        tn = np.linalg.norm(transverse, axis=1)
        require(np.all(tn > 0), "Degenerate reference tangent plane")
        e1 = transverse / tn[:, None]
        normal = np.cross(e0, e1)
        tangent = np.stack((e0, e1), axis=1)
        weight = np.ones(count)
        if quarter:
            weight[[0, -1]] = .5
        weight = np.sqrt(weight / weight.sum())
        factors = [np.ones(count), an, bn, an**2, an * bn, bn**2]
        for jet in range(6):
            value = b[jet] / factors[jet][:, None]
            variation = A[jet] / factors[jet][:, None, None]
            tb = np.einsum("nac,nc->na", tangent, value)
            tA = np.einsum("nac,nck->nak", tangent, variation)
            nb = np.einsum("nc,nc->n", normal, value)
            nA = np.einsum("nc,nck->nk", normal, variation)
            add(name + "_jet" + str(jet) + "_tangent",
                tb * weight[:, None], tA * weight[:, None, None], scales[jet][0])
            groups[-1].update(point_weights=weight, point_channels=2)
            add(name + "_jet" + str(jet) + "_normal",
                nb * weight, nA * weight[:, None], scales[jet][1])
            groups[-1].update(point_weights=weight, point_channels=1)

    for side in ["inner", "outer"]:
        b = np.asarray(cap["actual"][side]["signed"], dtype=float)
        A = np.asarray([v[side]["signed"] for v in cap["variations"]], dtype=float).T
        weight = np.ones(len(b)) / np.sqrt(2)
        weight[0] = 1
        add("cap_" + side + "_dn", b * weight, A * weight[:, None],
            1e-10 if side == "inner" else 1e-8)
        v = cap_space["sides"][side]
        require([q["column"] for q in v["columns"]] == list(range(nvar)),
                "Incomplete whole-chart cap columns")
        baseline = np.asarray(v["baseline"]).transpose(1, 0, 2)
        jac = np.asarray([q["derivative"] for q in v["columns"]]).transpose(2, 1, 3, 0)
        reference = np.asarray(v["reference"]).transpose(1, 0, 2)
        # Both position components are charged at linear order by a bridge.
        # Normal slopes and second jets have distinct curvature/width costs;
        # these fixed scales only choose a direction for a true return.
        scales = ([(1e-12, 1e-12), (1e-10, 1e-9), (1e-10, 1e-10),
                   (1e-6, 1e-4), (1e-6, 1e-4), (1e-6, 1e-4)]
                  if side == "inner" else
                  [(1e-12, 1e-12), (1e-10, 1e-7), (1e-10, 1e-10),
                   (1e-6, 1e-4), (1e-6, 1e-4), (1e-6, 1e-4)])
        spatial("cap_" + side, baseline, jac, reference, scales, quarter=True)

    sj = shoulder_space["jacobian"]
    require(sj.shape[-1] == nshape, "Incomplete full shoulder response")
    full_jac = np.concatenate((np.zeros(sj.shape[:-1] + (6,)), sj), axis=-1)
    spatial("shoulder", shoulder_space["base"], full_jac, shoulder_space["target"],
            [(1e-12, 1e-12), (1e-10, 1e-6), (1e-9, 1e-8),
             (1e-7, 1e-4), (1e-7, 1e-4), (1e-7, 1e-4)])
    endpoint = shoulder["endpoint"]
    add("shoulder_original_endpoint", endpoint["base"],
        extend_physical(endpoint["J"]), 1e-5)
    order = int(endpoint["order"])
    require(order == shoulder["K"] == manifest["identity"]["K"],
            "Different original shoulder angular orders")
    for name in ["M", "N"]:
        first = order if name == "M" else order + 1
        add("shoulder_cone_tail_" + name, np.asarray(shoulder["cone"]["base"][name])[first:],
            extend_physical(np.asarray(shoulder["cone"][name])[:, first:].T),
            1e-5 if name == "M" else 1e-6)
    add("material_gap_change", [0], extend_physical([endpoint["gapJac"]]), 1e-6)
    return groups, units, polar_units


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["cap", "cap_space", "shoulder", "shoulder_space", "out"]:
        p.add_argument("--" + name.replace("_", "-"), dest=name, type=Path, required=True)
    p.add_argument("--radii", default="16,64,256,1024")
    p.add_argument("--position-pressures", default="1,4,16")
    a = p.parse_args()
    radii = [float(x) for x in a.radii.split(",")]
    pressures = [float(x) for x in a.position_pressures.split(",")]
    require(radii and pressures and all(np.isfinite(x) and x > 0 for x in radii + pressures),
            "Finite positive trust radii and position pressures are required")
    cap, cap_space, shoulder = load(a.cap), load(a.cap_space), load(a.shoulder)
    manifest = load(a.shoulder_space.with_suffix(".json"))
    require(sha(a.cap) == cap_space["identity"]["response"],
            "The whole-chart cap response belongs to another Jacobian")
    require(sha(a.shoulder_space) == manifest["response_sha256"],
            "Changed full shoulder spatial response bytes")
    with np.load(a.shoulder_space) as space:
        groups, units, polar_units = build(cap, cap_space, shoulder, space, manifest)
    candidates = []
    for pressure in pressures:
        weights = {g["name"]: pressure for g in groups if "_jet0_" in g["name"]}
        for radius in radii:
            row = fit(groups, weights, radius)
            row["position_pressure"] = pressure
            x = np.asarray(row["coordinates"])
            for g in groups:
                if "point_weights" in g:
                    widths = g["point_weights"][:, None]
                    before = g["base"].reshape(-1, g["point_channels"]) / widths
                    after = (g["base"] + g["matrix"] @ x).reshape(-1, g["point_channels"]) / widths
                    row["groups"][g["name"]].update(
                        physical_sample_peak_before=float(np.linalg.norm(before, axis=1).max()),
                        physical_sample_peak_after=float(np.linalg.norm(after, axis=1).max()))
            row["observed_quintic_axis_extra"] = (
                np.asarray(cap["axis_baseline_extra"]) +
                np.asarray([v["observation"]["axis"] for v in cap["variations"]]).T @ x
            ).tolist()
            candidates.append(row)
            print(json.dumps(dict(
                index=len(candidates) - 1, radius=radius, pressure=pressure, norm=row["norm"],
                selected={k: v["after"] for k, v in row["groups"].items()
                          if "_jet0_" in k or k in ["cap_inner_dn", "cap_outer_dn",
                              "shoulder_jet1_tangent", "shoulder_jet1_normal",
                              "material_gap_change"]}
            )), flush=True)
    result = dict(
        raw=shoulder["binding"]["raw"], mode_order=shoulder["endpoint"]["columns"],
        units=units.tolist(), polar_units=polar_units,
        sources={k: sha(getattr(a, k)) for k in ["cap", "cap_space", "shoulder", "shoulder_space"]},
        shoulder_field=shoulder["field_sha256"], cap_field=cap["identity"]["quintic"],
        cap_spatial_discretization={
            side: {name: cap_space["sides"][side][name]
                   for name in ["radial_substep_difference", "angular_node_difference"]}
            for side in ["inner", "outer"]},
        group_scales={g["name"]: g["scale"] for g in groups},
        source=sha(Path(__file__)),
        scan_configuration=dict(radii=radii, position_pressures=pressures),
        runtime=dict(python=sys.version, numpy=np.__version__, scipy=scipy.__version__),
        method="Original same-raw Lobatto and full-quintic Cartesian seams; frozen orthonormal frames",
        warning="Finite trial selection only; all predicted quantities require original nonlinear returns and continuous bridge costs",
        candidates=candidates)
    a.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
