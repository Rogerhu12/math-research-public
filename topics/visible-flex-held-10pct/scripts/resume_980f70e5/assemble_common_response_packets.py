"""Assemble immutable same-point original response packets without solving again.

Every input keeps its own exact SHA and column numbering. The written outputs
are explicitly derived assemblies; their source identity never claims that a
single original solver invocation produced all assembled columns.
"""
import argparse
import copy
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    path = Path(path)
    return json.loads(gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes())


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".partial")
    temp.write_text(json.dumps(value, separators=(",", ":")) + "\n")
    temp.replace(path)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def equal_keys(a, b, keys, label):
    for key in keys:
        require(a[key] == b[key], label + ": different " + key)


def logical_sha(path):
    path = Path(path)
    data = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    return hashlib.sha256(data).hexdigest()


def assemble(paths, out):
    caps = [load(paths[k]) for k in ["cap", "append_cap"]]
    cspaces = [load(paths[k]) for k in ["cap_space", "append_cap_space"]]
    shoulders = [load(paths[k]) for k in ["shoulder", "append_shoulder"]]
    manifests = [load(paths[k].with_suffix(".json")) for k in ["shoulder_space", "append_shoulder_space"]]
    inputs = load(paths["append_inputs"])
    for i, prefix in enumerate(["", "append_"]):
        c, cs, s, m = caps[i], cspaces[i], shoulders[i], manifests[i]
        require(logical_sha(paths[prefix + "cap"]) == cs["identity"]["response"],
                "Whole-chart columns are not bound to their original quintic response")
        require(sha(paths[prefix + "shoulder_space"]) == m["response_sha256"],
                "Changed original shoulder matrix packet")
        require(c["columns"] == cs["columns"] == [x["column"] for x in c["variations"]],
                "Incomplete original cap packet")
        require(c["definitions"] == cs["definitions"],
                "Different original cap physical definitions")
        equal_keys(c["identity"], {"canonical": cs["identity"]["canonical"],
                    "control": cs["identity"]["control"], "quintic": cs["identity"]["field"],
                    "stored_jet": cs["identity"]["stored_jet"], "cauchy_response": cs["identity"]["boundary"]},
                   ["canonical", "control", "quintic", "stored_jet", "cauchy_response"],
                   "Original cap and spatial packet")
        require(cs["identity"]["shared"] == s["joint_sha256"] and
                c["identity"]["canonical"] == s["binding"]["raw"],
                "The two sides do not have the same complete input words")
        equal_keys(s, m["identity"], ["binding", "field_sha256", "edge_sha256", "joint_sha256",
                   "K", "count", "sub", "columns", "units", "sources", "radial_rule", "dense_words_exact"],
                   "Original shoulder spatial packet")
        shape = [d for d in c["definitions"] if d["type"] == "shape"]
        require([d["raw_column"] for d in shape] == s["columns"] and
                [d["unit"] for d in shape] == s["units"],
                "The appended shoulder and cap do not have identical raw units/order")
        for side in ["inner", "outer"]:
            require([q["column"] for q in cs["sides"][side]["columns"]] == c["columns"],
                    "Incomplete original Cartesian cap packet")
    c0, c1 = caps
    p0, p1 = cspaces
    s0, s1 = shoulders
    m0, m1 = manifests
    n = len(c0["columns"])
    require(c0["columns"] == list(range(n)) and
            c1["columns"] == list(range(n, n + len(c1["columns"]))),
            "Append columns must continue the original numbered columns without gaps")
    require([d["type"] for d in c0["definitions"][:6]] == ["polar"] * 6 and
            all(d["type"] == "shape" for d in c0["definitions"][6:] + c1["definitions"]),
            "Exactly the original six polar columns must precede all raw columns")
    keys = [tuple(c) for s in shoulders for c in s["columns"]]
    require(len(set(keys)) == len(keys), "Repeated original raw columns")
    equal_keys(c0["identity"], c1["identity"],
               ["canonical", "control", "quintic", "stored_jet", "original_equation",
                "jacobian_source", "angles", "modes", "cells", "linear_tolerance",
                "base_residual", "minimum_B"], "Same-point original cap")
    equal_keys(c0, c1, ["actual", "axis_baseline_extra", "axis_quadrature_difference"],
               "Appended columns changed original cap observations")
    equal_keys(p0["identity"], p1["identity"],
               ["canonical", "control", "shared", "raw", "geometry", "field", "stored_jet",
                "sources", "angles", "splits"], "Same-point complete cap space")
    equal_keys(p0, p1, ["jet_order", "quarter_nodes", "full_circle_angular_nodes"],
               "Different cap space discretizations")
    for side in ["inner", "outer"]:
        equal_keys(p0["sides"][side], p1["sides"][side],
                   ["theta", "actual", "reference", "baseline", "maximum", "phase",
                    "radial_substep_difference", "angular_node_difference"],
                   "The appended whole-chart packet changed original " + side)
    equal_keys(s0, s1, ["binding", "field_sha256", "edge_sha256", "joint_sha256", "K",
                       "count", "sub", "sources", "radial_rule", "dense_words_exact"],
               "Same-point original shoulder")
    equal_keys(s0["endpoint"], s1["endpoint"], ["base", "order", "nodes", "gap", "interior"], "Changed original shoulder endpoint")
    require(s0["cone"]["base"] == s1["cone"]["base"], "Changed original cone ports")
    extension = inputs["extension"]
    require(logical_sha(paths["append_inputs"]) == c1["identity"]["cauchy_response"],
            "Different appended analytic boundary package")
    require(extension["parent_inputs_sha256"] == c0["identity"]["cauchy_response"] and
            extension["parent_columns"] == n and extension["global_indices"] == c1["columns"] and
            extension["raw_columns"] == s1["columns"] and extension["units"] == s1["units"] and
            extension["canonical"] == c0["identity"]["canonical"] and
            extension["quintic"] == c0["identity"]["quintic"] and
            extension["stored_jet"] == c0["identity"]["stored_jet"],
            "No exact old-boundary lineage for appended columns")
    receipt = dict(
        operation="derived assembly of immutable original same-point packets",
        canonical=c0["identity"]["canonical"],
        shoulder_field=s0["field_sha256"], cap_field=c0["identity"]["quintic"],
        parent_columns=n, appended_columns=len(c1["columns"]),
        source=sha(Path(__file__)),
        inputs={k: dict(path=str(v), sha256=logical_sha(v), stored_sha256=sha(v))
                for k, v in paths.items()},
        shoulder_spatial_manifests=[dict(path=str(paths[k].with_suffix(".json")),
            sha256=sha(paths[k].with_suffix(".json")))
            for k in ["shoulder_space", "append_shoulder_space"]],
        original_cap_identities=[c["identity"] for c in caps],
        original_shoulder_identities=[m["identity"] for m in manifests],
        warning="All columns remain at this bf82 point; no new nonlinear field or new-point Jacobian is claimed")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    joined_cap = copy.deepcopy(c0)
    joined_cap["identity"].update(driver=receipt["source"], assembly=receipt,
        cauchy_response=[c["identity"]["cauchy_response"] for c in caps])
    for key in ["columns", "definitions", "variations"]:
        joined_cap[key] = c0[key] + c1[key]
    save(out / "cap/quintic-response.json", joined_cap)
    joined_space = copy.deepcopy(p0)
    joined_space["identity"].update(driver=receipt["source"], assembly=receipt,
        boundary=joined_cap["identity"]["cauchy_response"],
        response=sha(out / "cap/quintic-response.json"))
    for key in ["columns", "definitions"]:
        joined_space[key] = p0[key] + p1[key]
    for side in ["inner", "outer"]:
        joined_space["sides"][side]["columns"] = p0["sides"][side]["columns"] + p1["sides"][side]["columns"]
    save(out / "cap/spatial-response.json", joined_space)

    joined_shoulder = copy.deepcopy(s0)
    joined_shoulder.update(source=receipt["source"], assembly=receipt,
        columns=s0["columns"] + s1["columns"], units=s0["units"] + s1["units"])
    for key in ["columns", "gapJac", "steps"]:
        joined_shoulder["endpoint"][key] = s0["endpoint"][key] + s1["endpoint"][key]
    joined_shoulder["endpoint"]["J"] = np.concatenate(
        [np.asarray(s["endpoint"]["J"]) for s in shoulders], axis=1).tolist()
    joined_shoulder["cone"]["columns"] = s0["cone"]["columns"] + s1["cone"]["columns"]
    for key in ["M", "N"]:
        joined_shoulder["cone"][key] = s0["cone"][key] + s1["cone"][key]
    save(out / "shoulder/response.json", joined_shoulder)
    with np.load(paths["shoulder_space"]) as x, np.load(paths["append_shoulder_space"]) as y:
        for key in ["base", "target", "u"]:
            require(np.array_equal(x[key], y[key]), "Appended shoulder space changed literal " + key)
        require(np.array_equal(x["units"], s0["units"]) and np.array_equal(y["units"], s1["units"]),
                "Changed original spatial unit array")
        np.savez_compressed(out / "shoulder/cartesian-response.npz",
            base=x["base"], target=x["target"], u=x["u"],
            jacobian=np.concatenate([x["jacobian"], y["jacobian"]], axis=-1),
            vertical_shift=np.concatenate([x["vertical_shift"], y["vertical_shift"]]),
            units=np.concatenate([x["units"], y["units"]]))
    manifest = copy.deepcopy(m0)
    manifest["identity"].update(source=receipt["source"], assembly=receipt,
        columns=joined_shoulder["columns"], units=joined_shoulder["units"])
    manifest.update(source=receipt["source"],
        response_sha256=sha(out / "shoulder/cartesian-response.npz"),
        original_scaled_equations=dict(kind="separate original packet checks", packets=[m["original_scaled_equations"] for m in manifests]),
        original_replay_maximum_by_jet=np.maximum(*[np.asarray(m["original_replay_maximum_by_jet"]) for m in manifests]).tolist(),
        stage_check_packets=[m["stage_checks_sha256"] for m in manifests],
        maximum_scaled_stage_row=max(m["maximum_scaled_stage_row"] for m in manifests),
        assembly=receipt,
        warning="Derived concatenation of original complete packets at one unchanged field")
    manifest.pop("stage_checks_sha256", None)
    save(out / "shoulder/cartesian-response.json", manifest)
    outputs = ["cap/quintic-response.json", "cap/spatial-response.json",
               "shoulder/response.json", "shoulder/cartesian-response.json",
               "shoulder/cartesian-response.npz"]
    receipt["outputs"] = {name: sha(out / name) for name in outputs}
    save(out / "assembly.json", receipt)
    print(json.dumps(receipt), flush=True)
    return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    names = ["cap", "cap_space", "shoulder", "shoulder_space",
             "append_cap", "append_cap_space", "append_shoulder", "append_shoulder_space",
             "append_inputs"]
    for name in names:
        p.add_argument("--" + name.replace("_", "-"), type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    assemble({name: getattr(a, name) for name in names}, a.out)


if __name__ == "__main__":
    main()
