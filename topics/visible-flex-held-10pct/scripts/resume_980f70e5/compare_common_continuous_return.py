"""Compare one true common nonlinear return with both full Cartesian tangents."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok, text):
    if not ok:
        raise ValueError(text)


def summary(actual, base, predicted):
    error = actual - predicted
    def maximum(value):
        return np.linalg.norm(value, axis=2).max(axis=1).tolist()
    return dict(
        base_peak=maximum(base), actual_peak=maximum(actual),
        predicted_peak=maximum(predicted), prediction_error_peak=maximum(error),
        prediction_error_rms=np.sqrt(np.mean(np.sum(error**2, axis=2), axis=1)).tolist(),
        actual_change_peak=maximum(actual - base))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ["model", "cap_space", "shoulder_response", "trial_shared", "trial_cap",
                "trial_shoulder_field", "trial_shoulder_edge", "trial_cap_field",
                "trial_cap_space", "out"]:
        p.add_argument("--" + key.replace("_", "-"), dest=key, type=Path, required=True)
    a = p.parse_args()
    model, cap_space = load(a.model), load(a.cap_space)
    shared, cap = load(a.trial_shared), load(a.trial_cap)
    new_cap, new_cap_space = load(a.trial_cap_field), load(a.trial_cap_space)
    new_shoulder, new_edge = load(a.trial_shoulder_field), load(a.trial_shoulder_edge)
    receipt = load(a.shoulder_response / "cartesian-response.json")
    with gzip.open(a.shoulder_response / "state.json.gz", "rt") as stream:
        state = json.load(stream)
    linear_file = a.shoulder_response / "cartesian-response.npz"
    require(sha(a.cap_space) == model["sources"]["cap_space"] and
            sha(linear_file) == model["sources"]["shoulder_space"] ==
            receipt["response_sha256"], "The trial uses another full linear model")
    raw = shared["canonical_sha256"]
    require(shared["parent_canonical_sha256"] == model["raw"] ==
            cap_space["identity"]["canonical"] == receipt["identity"]["binding"]["raw"],
            "Different common baseline")
    require(raw == cap["complete_cartesian_words_sha256"] ==
            new_cap["canonical"] == new_cap_space["identity"]["canonical"] ==
            new_shoulder["binding"]["raw"] == new_edge["binding"]["raw"],
            "The two actual returns do not have identical complete raw words")
    require(sha(a.trial_cap) == new_cap["control"] == new_cap_space["identity"]["control"] and
            sha(a.trial_shared) == cap["shared_definition"]["sha256"] ==
            new_cap["shared"] == new_cap_space["identity"]["shared"],
            "Different common polar or shared control definitions")
    require(sha(a.trial_cap_field) == new_cap_space["identity"]["field"] and
            sha(a.trial_shoulder_field) == new_edge["field_sha256"],
            "Changed actual nonlinear fields")
    direction = shared["direction"]
    require(direction["model_sha256"] == sha(a.model), "Foreign model in trial words")
    require(direction["modes"] == model["mode_order"] ==
            [c[0] + str(c[1]) for c in receipt["identity"]["columns"]] and
            direction["units"] == model["units"] == receipt["identity"]["units"],
            "Different physical raw coordinates")
    x = np.asarray(direction["polar_coordinates"] + direction["coordinates"])
    fraction = float(direction["fraction"])
    requested = np.asarray(model["candidates"][direction["candidate"]]["coordinates"]) * fraction
    require(np.array_equal(x, requested), "Different recorded model step")
    require(new_shoulder["field"]["K"] == receipt["identity"]["K"] and
            new_shoulder["field"]["grid"] == state["grid"] and
            new_shoulder["field"]["radial_rule"] == "lobatto6" and
            new_shoulder["binding"]["radial_rule"] == "lobatto6",
            "The return is on a different original shoulder grid")
    for key in ["inputs", "support", "cut", "chart", "equator"]:
        require(new_shoulder["binding"][key] == receipt["identity"]["binding"][key],
                "Changed shoulder material input: " + key)
    require(new_shoulder["field"]["final"]["f"] < 2e-10,
            "The actual original shoulder equations have not returned")
    require(new_cap_space["jet_order"] == cap_space["jet_order"] and
            new_cap_space["identity"]["angles"] == cap_space["identity"]["angles"] and
            new_cap_space["identity"]["splits"] == cap_space["identity"]["splits"],
            "Different whole-chart cap observations")
    with np.load(linear_file) as response:
        require(np.array_equal(response["units"], model["units"]), "Different shoulder column units")
        actual = np.asarray(new_edge["final"]).transpose(1, 0, 2) - np.asarray(new_edge["target"]).transpose(1, 0, 2)
        actual[0, :, 2] -= new_edge["dz"]
        base = response["base"]
        predicted = base + np.einsum("jrck,k->jrc", response["jacobian"], x[6:])
        require(actual.shape == base.shape, "Different shoulder material ray count")
        shoulder = summary(actual, base, predicted)
    cap_rows = {}
    for side in ["inner", "outer"]:
        old, new = cap_space["sides"][side], new_cap_space["sides"][side]
        require(old["theta"] == new["theta"], "Different cap material ray labels")
        require([v["column"] for v in old["columns"]] == list(range(len(x))),
                "Incomplete original cap directions")
        base = np.asarray(old["baseline"]).transpose(1, 0, 2)
        actual = np.asarray(new["baseline"]).transpose(1, 0, 2)
        jac = np.asarray([v["derivative"] for v in old["columns"]]).transpose(2, 1, 3, 0)
        predicted = base + np.einsum("jrck,k->jrc", jac, x)
        q = summary(actual, base, predicted)
        phase_base = np.asarray(old["phase"])[:, :3]
        phase_direction = np.einsum("knc,k->nc", np.asarray([v["phase"] for v in old["columns"]]), x)
        phase_actual = np.asarray(new["phase"])[:, :3]
        q["whole_chart_phase_prediction_error_peak"] = np.max(
            np.abs(phase_actual - phase_base - phase_direction), axis=0).tolist()
        q["baseline_radial_substep_difference"] = old["radial_substep_difference"]
        q["actual_radial_substep_difference"] = new["radial_substep_difference"]
        q["baseline_angular_node_difference"] = old["angular_node_difference"]
        q["actual_angular_node_difference"] = new["angular_node_difference"]
        cap_rows[side] = q
    output = dict(
        raw=raw, parent=model["raw"], candidate=direction["candidate"], fraction=fraction,
        coordinate_norm=float(np.linalg.norm(x)), source=sha(Path(__file__)),
        inputs={key: sha(getattr(a, key)) for key in
                ["model", "cap_space", "trial_shared", "trial_cap", "trial_shoulder_field",
                 "trial_shoulder_edge", "trial_cap_field", "trial_cap_space"]},
        shoulder_linear_response=sha(linear_file), shoulder=shoulder, cap=cap_rows,
        original_shoulder_residual=new_shoulder["field"]["final"]["f"],
        original_cap_last_collocation=new_cap["collocation"]["history"][-1],
        shoulder_jet_order=["X", "s", "theta", "ss", "stheta", "thetatheta"],
        cap_jet_order=["X", "r", "theta", "rr", "rtheta", "thetatheta"],
        scope="True original same-raw nonlinear returns versus finite complete Cartesian linear predictions; no bridge, continuum, or all-parameter certificate")
    a.out.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
