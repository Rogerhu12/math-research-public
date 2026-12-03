"""Use paid bf82 derivatives with explicitly different current bf5e observations.

This is a quasi-Newton prediction only. Neither the old matrices nor their
identities are relabelled; the current direct observer also differs from the
legacy world-FFT derivative observation. No controls are materialized here.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy

from fit_common_continuous_space import build, require
from joint_full_shape_axis_model import fit

DERIVATIVE_RAW = "bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e"
CURRENT_RAW = "bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9"
PAID_MODEL = "65b7481a0cfafd5f13fed87e3c89cb1059ac4ae4a2ef215ea611233b0e8748ab"
CURRENT_SHOULDER = "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac"
CURRENT_CAP = "47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a"
CURRENT_CAP_SPACE = "fd5f60390e98c26d30a43f58aff4f800ebf317554d918f6d00e965dd4f050f6c"
DIRECT_FINE = "12721c143ba689461dd713b5ffe34ed8c8ee2f68c753f8fe9808c3320f31fb60"
DIRECT_COARSE = "d480e653e6d3629b5dcf0c5e831a73219f590e0cd1e36fb1486ae97c21cee975"
SOURCE_HASHES = {
    "fit_common_continuous_space.py": "483cf9bebda09f28eb731efb12d4569978980d7ef3611dcf5f5eca0b3e8dc73b",
    "joint_full_shape_axis_model.py": "953b7d8505edf3b56d2c08974d0084f573a7fdb5ca686de92e93384682c5cc67",
    "read_paid_common_control_observations.cjs": "ea9e6cc1041a6d5187070d5a575e7227179378dc65107eec0659eda54fcd354d",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def save(p, value):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".partial")
    tmp.write_text(json.dumps(value, indent=2) + "\n")
    tmp.replace(p)


def restored(root, name, expected=None):
    p = root / name
    packed = p.with_name(p.name + ".gz")
    if p.exists():
        data = p.read_bytes()
    else:
        require(packed.exists(), "Missing paid input: " + name)
        data = gzip.decompress(packed.read_bytes())
        require(expected is not None, "Unbound compressed input: " + name)
        require(hashlib.sha256(data).hexdigest() == expected, "Changed compressed paid input: " + name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    if expected:
        require(hashlib.sha256(data).hexdigest() == expected, "Changed paid input: " + name)
    return p


def spatial_rhs(name, value, reference, quarter):
    b, ref = np.asarray(value), np.asarray(reference)
    require(b.shape == ref.shape and b.shape[0] == 6 and b.shape[2] == 3,
            "Different current physical seam dimensions")
    radial, angular = ref[1], ref[2]
    an, bn = np.linalg.norm(radial, axis=1), np.linalg.norm(angular, axis=1)
    require(np.all(an > 0) and np.all(bn > 0), "Singular frozen reference")
    e0 = radial / an[:, None]
    transverse = angular - np.einsum("nc,nc->n", angular, e0)[:, None] * e0
    tn = np.linalg.norm(transverse, axis=1)
    require(np.all(tn > 0), "Singular frozen tangent plane")
    e1 = transverse / tn[:, None]
    normal = np.cross(e0, e1)
    tangent = np.stack((e0, e1), axis=1)
    weight = np.ones(b.shape[1])
    if quarter:
        weight[[0, -1]] = .5
    weight = np.sqrt(weight / weight.sum())
    factors = [np.ones(b.shape[1]), an, bn, an**2, an * bn, bn**2]
    answer = {}
    for jet in range(6):
        value = b[jet] / factors[jet][:, None]
        answer[name + "_jet" + str(jet) + "_tangent"] = (
            np.einsum("nac,nc->na", tangent, value) * weight[:, None]).reshape(-1)
        answer[name + "_jet" + str(jet) + "_normal"] = (
            np.einsum("nc,nc->n", normal, value) * weight).reshape(-1)
    return answer


def native_summary(value, reference):
    v, ref = np.asarray(value), np.asarray(reference)
    normal = np.cross(ref[1], ref[2])
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    scalar = np.einsum("nc,nc->n", v[0], normal)
    tangent = v[0] - scalar[:, None] * normal
    return dict(
        six_peak=np.linalg.norm(v, axis=2).max(axis=1).tolist(),
        six_rms=np.sqrt(np.mean(np.sum(v*v, axis=2), axis=1)).tolist(),
        position_normal=dict(rms=float(np.sqrt(np.mean(scalar**2))),
                             peak=float(np.max(abs(scalar)))),
        position_full_tangent=dict(rms=float(np.sqrt(np.mean(np.sum(tangent*tangent, axis=1)))),
                                   peak=float(np.linalg.norm(tangent, axis=1).max())))


def actual_shoulder(edge):
    value = np.asarray(edge["final"]).transpose(1, 0, 2) - np.asarray(edge["target"]).transpose(1, 0, 2)
    value[0, :, 2] -= edge["dz"]
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["scripts", "paid", "current", "direct", "out"]:
        p.add_argument("--" + name, type=Path, required=True)
    a = p.parse_args()
    s, paid, current, direct, out = [getattr(a, k).resolve()
                                   for k in ["scripts", "paid", "current", "direct", "out"]]
    out.mkdir(parents=True, exist_ok=True)
    for name, expected in SOURCE_HASHES.items():
        require(sha(s / name) == expected, "Changed frozen objective source: " + name)
    model_path = restored(paid, "common-model.json", PAID_MODEL)
    model = load(model_path)
    require(model["raw"] == DERIVATIVE_RAW, "Different derivative base point")
    paths = {
        "cap": restored(paid, "cap/quintic-response.json", model["sources"]["cap"]),
        "cap_space": restored(paid, "cap/spatial-response.json", model["sources"]["cap_space"]),
        "shoulder": restored(paid, "shoulder/response/response.json", model["sources"]["shoulder"]),
        "shoulder_space": restored(paid, "shoulder/response/cartesian-response.npz", model["sources"]["shoulder_space"]),
        "manifest": restored(paid, "shoulder/response/cartesian-response.json",
                             "75fb74d9f6efa7b53796bbe6bcf33f6f0da47c5de31a9fb169fd11cd1061c668"),
    }
    cap, cap_space, shoulder, manifest = [load(paths[k]) for k in ["cap", "cap_space", "shoulder", "manifest"]]
    require(sha(paths["cap"]) == cap_space["identity"]["response"] and
            sha(paths["shoulder_space"]) == manifest["response_sha256"],
            "Changed old matrix linkage")
    with np.load(paths["shoulder_space"]) as data:
        space = {k: data[k].copy() for k in data.files}
    groups, units, polar_units = build(cap, cap_space, shoulder, space, manifest)
    require(len(units) == 128 and len(polar_units) == 6 and
            [d["raw_column"] for d in cap["definitions"] if d["type"] == "shape"] == shoulder["columns"],
            "The complete paid 134-column space is required")
    nvar = 134
    # Verify the frozen projections against the unchanged original builder first.
    old_replay = spatial_rhs("shoulder", space["base"], space["target"], False)
    for side in ["inner", "outer"]:
        old = cap_space["sides"][side]
        old_replay.update(spatial_rhs("cap_" + side, np.asarray(old["baseline"]).transpose(1, 0, 2),
                                     np.asarray(old["reference"]).transpose(1, 0, 2), True))
    for g in groups:
        if g["name"] in old_replay:
            require(np.array_equal(g["base"], old_replay[g["name"]]),
                    "A frozen old projection did not replay exactly: " + g["name"])
    original_matrix_sha = hashlib.sha256(b"".join(
        np.asarray(g["matrix"], dtype="<f8").tobytes() for g in groups)).hexdigest()

    restored(current, "full/shoulder/field.json", CURRENT_SHOULDER)
    restored(current, "full/cap/quintic.json", CURRENT_CAP)
    current_space_path = restored(current, "full/cap/cartesian.json", CURRENT_CAP_SPACE)
    current_space = load(current_space_path)
    fine_path, coarse_path = direct / "jets-24.json", direct / "jets-12.json"
    require(sha(fine_path) == DIRECT_FINE and sha(coarse_path) == DIRECT_COARSE,
            "Different paid direct physical observations")
    fine, coarse = load(fine_path), load(coarse_path)
    for key in ["field_sha256", "curve", "inputs", "u", "target"]:
        require(fine[key] == coarse[key], "Different coarse/fine direct identities: " + key)
    require(fine["field_sha256"] == CURRENT_SHOULDER and fine["curve"] == CURRENT_RAW and
            fine["position_fourier_derivative_order"] == 0 and
            fine["body_fourier_derivative_order"] == 1 and
            fine["physical_angle_chart_inactive"] and
            current_space["identity"]["field"] == CURRENT_CAP and
            current_space["identity"]["canonical"] == CURRENT_RAW,
            "Different current observation point or operator")
    small_path = out / "current-small-observations.json"
    subprocess.run(["node", "--max-old-space-size=1024",
                    str(s / "read_paid_common_control_observations.cjs"),
                    str(current), str(direct), str(small_path)], check=True, cwd=s)
    small = load(small_path)
    require(small["identity"]["canonical"] == CURRENT_RAW and
            small["fields"] == dict(shoulder=CURRENT_SHOULDER, cap=CURRENT_CAP),
            "Different current small original observations")
    current_vector = actual_shoulder(fine)
    coarse_vector = actual_shoulder(coarse)
    require(current_vector.shape == space["base"].shape and len(fine["u"]) == 1024,
            "The complete original raw-angle indexed array is required")
    rhs = spatial_rhs("shoulder", current_vector, space["target"], False)
    actual_reference = {"shoulder": np.asarray(fine["target"]).transpose(1, 0, 2)}
    actual_vectors = {"shoulder": current_vector}
    physical_jac = {"shoulder": np.concatenate(
        (np.zeros(space["jacobian"].shape[:-1] + (6,)), space["jacobian"]), axis=-1)}
    for side in ["inner", "outer"]:
        key = "cap_" + side
        old, new = cap_space["sides"][side], current_space["sides"][side]
        require(old["theta"] == new["theta"] and
                cap_space["identity"]["angles"] == current_space["identity"]["angles"] == 1024 and
                cap_space["identity"]["splits"] == current_space["identity"]["splits"] == 2 and
                current_space["jet_order"] == cap_space["jet_order"],
                "Different whole-chart cap material labels or readback")
        value = np.asarray(new["baseline"]).transpose(1, 0, 2)
        rhs.update(spatial_rhs(key, value, np.asarray(old["reference"]).transpose(1, 0, 2), True))
        actual_vectors[key] = value
        actual_reference[key] = np.asarray(new["reference"]).transpose(1, 0, 2)
        physical_jac[key] = np.asarray([q["derivative"] for q in old["columns"]]).transpose(2, 1, 3, 0)
        dn = np.asarray(small["cap_signed"][side])
        require(dn.shape == np.asarray(cap["actual"][side]["signed"]).shape,
                "A current DN spectrum is outside the old observation space")
        weight = np.full(len(dn), 1 / np.sqrt(2))
        weight[0] = 1
        rhs[key + "_dn"] = dn * weight
    rhs["shoulder_original_endpoint"] = np.asarray(small["shoulder_endpoint"])
    K = shoulder["K"]
    for name in ["M", "N"]:
        first = K if name == "M" else K + 1
        require(len(small["cone"][name]) == len(shoulder["cone"]["base"][name]),
                "A current cone spectrum is outside the old observation space")
        rhs["shoulder_cone_tail_" + name] = np.asarray(small["cone"][name])[first:]
    rhs["material_gap_change"] = np.zeros(1)
    require(set(rhs) == {g["name"] for g in groups}, "A full objective RHS group is missing")
    group_rows = []
    for g in groups:
        value = np.asarray(rhs[g["name"]]).reshape(-1)
        require(value.shape == g["base"].shape and np.isfinite(value).all(),
                "Different current RHS dimension: " + g["name"])
        group_rows.append(dict(name=g["name"], rows=len(value), scale=g["scale"],
                               derivative_base_norm=float(np.linalg.norm(g["base"])),
                               observation_norm=float(np.linalg.norm(value))))
        g["base"] = value
    current_matrix_sha = hashlib.sha256(b"".join(
        np.asarray(g["matrix"], dtype="<f8").tobytes() for g in groups)).hexdigest()
    require(original_matrix_sha == current_matrix_sha, "An old matrix was changed")
    packed_rhs = out / "current-rhs.npz"
    np.savez_compressed(packed_rhs, **rhs)
    before = {name: native_summary(value, actual_reference[name])
              for name, value in actual_vectors.items()}
    observed_resolution = native_summary(current_vector - coarse_vector, actual_reference["shoulder"])
    candidates = []
    for cap_weight in [1., 8.]:
        for pressure in [1., 4.]:
            for radius in [.25, 1., 4.]:
                weights = {g["name"]: (cap_weight if g["name"].startswith("cap_") else 1.)
                           * (pressure if "_jet0_" in g["name"] else 1.) for g in groups}
                row = fit(groups, weights, radius)
                row.update(position_pressure=pressure, cap_preservation_weight=cap_weight)
                x = np.asarray(row["coordinates"])
                require(x.shape == (nvar,) and np.isfinite(x).all(), "Invalid quasi-Newton direction")
                for g in groups:
                    if "point_weights" in g:
                        pw = g["point_weights"][:, None]
                        old = g["base"].reshape(-1, g["point_channels"]) / pw
                        new = (g["base"] + g["matrix"] @ x).reshape(-1, g["point_channels"]) / pw
                        row["groups"][g["name"]].update(
                            physical_sample_peak_before=float(np.linalg.norm(old, axis=1).max()),
                            physical_sample_peak_after=float(np.linalg.norm(new, axis=1).max()))
                vectors = {name: value + np.einsum("jrck,k->jrc", physical_jac[name], x)
                           for name, value in actual_vectors.items()}
                row["native_physical_prediction"] = {
                    name: native_summary(value, actual_reference[name]) for name, value in vectors.items()}
                row["same_direction_coarse_observation"] = native_summary(
                    coarse_vector + np.einsum("jrck,k->jrc", physical_jac["shoulder"], x),
                    actual_reference["shoulder"])
                candidates.append(row)
                print(json.dumps(dict(stage="explicit_quasi_newton_prediction", index=len(candidates)-1,
                    radius=radius, pressure=pressure, cap_weight=cap_weight, norm=row["norm"],
                    shoulder=row["native_physical_prediction"]["shoulder"],
                    cap_outer=row["native_physical_prediction"]["cap_outer"],
                    signed_dn={side: row["groups"]["cap_" + side + "_dn"]["after"]
                               for side in ["inner", "outer"]})), flush=True)
    report = dict(
        raw=CURRENT_RAW, derivative_raw=DERIVATIVE_RAW, observation_raw=CURRENT_RAW,
        derivative_fields=dict(shoulder=shoulder["field_sha256"], cap=cap["identity"]["quintic"]),
        observation_fields=small["fields"], mode_order=model["mode_order"],
        units=units.tolist(), polar_units=polar_units, columns=cap["definitions"],
        sources={k: sha(v) for k, v in paths.items()}, paid_model=PAID_MODEL,
        observation_sources=dict(fine=DIRECT_FINE, coarse=DIRECT_COARSE, cap_space=CURRENT_CAP_SPACE,
                                 small=sha(small_path), rhs=sha(packed_rhs)),
        matrix_sha256_before=original_matrix_sha, matrix_sha256_after=current_matrix_sha,
        all_old_projection_bases_replayed_exactly=True, complete_rhs_groups=group_rows,
        observations=before, direct_resolution_difference=observed_resolution,
        original_residuals=small["original_residuals"], current_material_gap=small["material_gap"],
        shoulder_observer=dict(
            derivative="old bf82 sub6 legacy whole-frame FFT observation, original complete 128 shape columns",
            current="bf5e sub24 physical six-jet reconstruction from signed small bodies and Cartesian frame",
            indices="same ordered original raw-angle sample labels; current material u values are not relabelled as old ones",
            target_change_peak=np.linalg.norm(actual_reference["shoulder"]-space["target"], axis=2).max(axis=1).tolist()),
        projections="old reference planes and chart norms frozen exactly; current native-plane diagnostics are also reported",
        current_cap_readback=dict(angles=1024, splits=2,
            radial={side: current_space["sides"][side]["radial_substep_difference"] for side in ["inner","outer"]},
            angular={side: current_space["sides"][side]["angular_node_difference"] for side in ["inner","outer"]}),
        source=sha(Path(__file__)), source_hashes=SOURCE_HASHES,
        runtime=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__),
        candidates=candidates,
        scope="Quasi-Newton predictions using unchanged paid bf82 matrices and accurately identified current bf5e RHS; no new nonlinear return, physical field, bridge or certificate",
        warning="Different base point and shoulder observation discretization. Small predictions require actual nonlinear return and its own complete bounds before use.")
    save(out / "quasi-newton-model.json", report)
    print(json.dumps(dict(stage="explicit_quasi_newton_complete", output=sha(out/"quasi-newton-model.json"),
        derivative_raw=DERIVATIVE_RAW, observation_raw=CURRENT_RAW,
        matrix_unchanged=original_matrix_sha==current_matrix_sha, groups=group_rows,
        observations=before, candidates=len(candidates))), flush=True)


if __name__ == "__main__":
    main()
