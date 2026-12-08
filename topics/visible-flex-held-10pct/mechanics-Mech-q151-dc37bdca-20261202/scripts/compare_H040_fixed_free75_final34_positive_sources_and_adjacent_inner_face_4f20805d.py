"""Compare three existing H040 fixed/free75 convergence checks without evaluating a shell."""
import argparse
import hashlib
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = "current_H040_fixed_free75_final34_three_existing_comparisons_4f20805d.json"
FACE_KEYS = (
    "membrane_J", "bending_J", "shell_J", "middle_max_abs_strain",
    "exterior_max_abs_strain", "interior_max_abs_strain",
    "surface_most_compressive_strain", "surface_most_tensile_strain",
    "exterior_von_mises_MPa", "interior_von_mises_MPa", "surface_von_mises_MPa",
)
COORD_KEYS = ("middle_min", "middle_max", "exterior_min", "exterior_max", "interior_min", "interior_max")
RULES = (("g3t512", "4"), ("g3t512", "8"), ("g5t512", "4"), ("g5t512", "8"))
PAIRS = ((0, 2), (1, 3), (0, 1), (2, 3))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(body):
    return hashlib.sha256(body).hexdigest()


def signed(spec):
    name = Path(spec["path"])
    require(not name.is_absolute() and ".." not in name.parts, "Nonlocal signed input")
    body = (BASE / name).read_bytes()
    identity = (
        len(body), sha(body),
        hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest(),
    )
    require(len(body) < 100000 and identity == (
        spec["bytes"], spec["sha256"], spec["git_blob"],
    ), "Changed signed input " + spec["path"])
    return body


def finite(value):
    require(isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value), "Nonfinite or nonnumeric comparison")
    return value


def comparison(parent, current, threshold):
    finite(parent)
    finite(current)
    delta = abs(current - parent)
    ratio = delta / abs(current) if current != 0 else None
    return [parent, current, delta, ratio, delta <= threshold * abs(current)]


def numbers(actual):
    result = {}
    for key, value in actual.items():
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            result[key] = finite(value)
        elif isinstance(value, list):
            for index, entry in enumerate(value):
                result[key + "[" + str(index) + "]"] = finite(entry)
    return result


def maximum(rows, ratio_index):
    available = [row for row in rows if row[ratio_index] is not None]
    if not available:
        return None
    row = max(available, key=lambda entry: entry[ratio_index])
    return dict(quantity=row[0], relative_to_fine=row[ratio_index],
                percent_to_fine=100 * row[ratio_index])


def calculate(p, docs, input_worker, plan_sha):
    current = docs["current"]
    parent_document = docs["parent_faces"]
    registration = docs["face_registration"]
    table = parent_document["fixed_free_outgoing_75"]
    parent = table["fields"][1]
    old = registration["fields"][1]
    current_point = current["current_x_d"]
    state = current["accepted_field"]
    history = state["history"]
    prefix = current["continuation_of_received_field"]
    require(p["threshold"] == 0.02 and p["case"] == "H040_free75", "Changed comparison scope")
    require(current["case"] == p["case"] and current["archive_read_complete"]
            and current["last_report_matches_accepted_field"], "Missing measured terminal field")
    require(current["material_frame"]["shell_and_allowed"] == [1830, 1824]
            and current["material_frame"]["constraints"] == 6
            and current["material_frame"]["spring_coordinates"] == 0, "Different current space")
    require(len(history) == 34 and [row["i"] for row in history] == list(range(34))
            and [history[-1]["x"], history[-1]["d"]] == current_point
            and [state["x"], state["d"]] == current_point
            and state["state"]["payload"][:2] == current_point, "Different 34-step field")
    require(prefix == dict(prior_updates=32, current_updates=34, received_history_prefix_matches=True,
                           additional_accepted_updates=2), "Different received 32-to-34 prefix")
    require(table["original_readback_plan"] == p["inputs"]["face_registration"]["sha256"]
            and parent["M"] == old["M"] == 12 and parent["grid"] == [96, 512]
            and parent["owner"][:2] == [table["original_readback_plan"], old["receipt_sha256"]]
            and parent["owner"][3:] == [parent["field"]["x_sha256"], parent["field"]["d_sha256"]]
            and old["members"]["field/states/" + parent["owner"][2] + ".npz"] == parent["owner"][2],
            "Different registered 1821 parent face")
    require("t['full_allowed']==1821" in input_worker and
            "allowed_dimensions=[1821,1824]" in input_worker and
            "row['grid']==[96,512]" in input_worker, "Different signed space relation")
    require(parent["new_envelope"]["interior_max_abs_strain"]
            == parent["principal_coordinates"]["interior_max"]["strain"],
            "Parent inner envelope is not the registered tensile maximum")
    labels = [rule + "_rect" + order for rule, order in RULES]
    sources = [current["current_measured_sources"][rule][order] for rule, order in RULES]
    for label, source in zip(labels, sources):
        actual = source["actual"]
        require(actual["source_rule"] == label and
                [actual["x_sha256"], actual["d_sha256"]] == current_point and
                actual["operator_identity"] == current["material_frame"]["operator"]
                and actual["proper_pose"] is True, "Different field among material sources")
    values = [numbers(source["actual"]) for source in sources]
    keys = sorted(values[0])
    require(all(sorted(item) == keys for item in values), "Different measured quantities")
    comparisons = [
        [[key] + comparison(values[i][key], values[j][key], p["threshold"]) for key in keys]
        for i, j in PAIRS
    ]
    pairs = []
    for (i, j), rows in zip(PAIRS, comparisons):
        pairs.append(dict(parent=labels[i], current=labels[j], passed=all(row[-1] for row in rows),
                          maximum=maximum(rows, 4),
                          energy_maximum=maximum([row for row in rows if row[0].endswith("_J")], 4)))
    stationarity = [source["stationary"] is True for source in sources]
    require(all(source["actual"]["projected_inf"] >= 0 for source in sources), "Negative norm")
    coarse = current["face_grids"]["48x512"]
    fine = current["face_grids"]["96x512"]
    require(set(coarse["envelope"]) == set(fine["envelope"]) == set(FACE_KEYS), "Different face quantities")
    require(set(coarse["coordinates"]) == set(fine["coordinates"]) == set(COORD_KEYS), "Different signed extrema")
    faces = [[key] + comparison(coarse["envelope"][key], fine["envelope"][key], p["threshold"])
             for key in FACE_KEYS]
    signed_faces = [
        dict(name=key, parent=coarse["coordinates"][key], current=fine["coordinates"][key],
             scalar_comparison=comparison(coarse["coordinates"][key]["strain"],
                                          fine["coordinates"][key]["strain"], p["threshold"]))
        for key in COORD_KEYS
    ]
    inner = comparison(parent["new_envelope"]["interior_max_abs_strain"],
                       fine["envelope"]["interior_max_abs_strain"], p["threshold"])
    require(inner[1] == fine["coordinates"]["interior_max"]["strain"], "Different current inner peak")
    member_name = "separate_fixed75_faces/matched_96_by_512.json"
    container = parent_document["registration"]
    original_member = dict(
        path=container["receipt_path"].removesuffix("run.json") + "output/" + member_name,
        **container["registered_outputs"][member_name],
    )
    gates = dict(
        four_sources=all(stationarity) and all(item["passed"] for item in pairs),
        same_field_48_to_96=all(row[-1] for row in faces),
        adjacent_space_inner_1821_to_1824=inner[-1],
    )
    result = dict(
        schema="q151-existing-H040-free75-three-comparisons-v1", case=p["case"],
        threshold=p["threshold"], formula="abs(fine-parent)/abs(fine)",
        zero_policy="If fine is zero, ratio is null; pass requires an exactly zero difference.",
        provenance=dict(repository_commit=p["repository_commit"], inputs=p["inputs"],
                        reproducer=p["script"], plan_sha256=plan_sha,
                        current_physical_archive=current["archive"],
                        original_1821_field=dict(run=old["run"], case=old["case"], source_commit=old["source_sha"],
                                                 receipt_path=old["receipt_path"], receipt_sha256=old["receipt_sha256"]),
                        original_face_member_registered_in_accepted_input=original_member,
                        original_face_member_separately_read=False),
        field=dict(x=current_point[0], d=current_point[1],
                   operator=current["material_frame"]["operator"], allowed_dimension=1824,
                   accepted_updates=len(history), previous_measurement=current["previous_measurement"],
                   continuation=prefix,
                   prefix_evidence="32-step prefix was verified by the signed 448 reader; this arithmetic replay checks its statement and the 34-step current history."),
        material_sources=dict(
            rules=labels, value_columns=["quantity"] + labels,
            values=[[key] + [item[key] for item in values] for key in keys],
            relative_columns=["quantity"] + [labels[i] + "_to_" + labels[j] for i, j in PAIRS],
            relative_differences=[[key] + [rows[index][4] for rows in comparisons]
                                  for index, key in enumerate(keys)],
            pairs=pairs, stationary=stationarity,
            maximum_projected_inf=max(source["actual"]["projected_inf"] for source in sources)),
        face_grid_comparison=dict(
            field=current_point, grids=[[48, 512], [96, 512]],
            columns=["quantity", "parent", "current", "absolute_difference", "relative_to_current", "within_two_percent"],
            rows=faces, maximum=maximum(faces, 4), signed_extrema=signed_faces),
        adjacent_space_inner_comparison=dict(
            dimensions=[1821, 1824], common_grid=[96, 512], source_pointer="/fixed_free_outgoing_75/fields/1",
            parent_field=[parent["field"]["x_sha256"], parent["field"]["d_sha256"]],
            current_field=current_point,
            columns=["parent", "current", "absolute_difference", "relative_to_current", "within_two_percent"],
            row=inner, percent_to_current=100 * inner[3],
            parent_coordinate=parent["principal_coordinates"]["interior_max"],
            current_coordinate=fine["coordinates"]["interior_max"],
            comparison_kind="Global inner-face peak on the common grid; extrema locations are retained separately.",
            quantities_not_used_as_spatial_comparison="Original source-rule energies and quadrature extrema."),
        reported_final=dict(
            source_rule=sources[-1]["actual"]["source_rule"],
            source_response=sources[-1]["actual"], face_grid=[96, 512], face_envelope=fine["envelope"]),
        primary_gates=gates, three_primary_gates_pass=all(gates.values()),
        new_integrations=0, new_equilibria=0,
        scope="Only the three specified existing-data comparisons; other accepted gates are not recomputed.",
    )
    return result


def run(a):
    plan_body = a.plan.read_bytes()
    require(sha(plan_body) == a.plan_sha256, "Different comparison plan")
    p = json.loads(plan_body)
    require(p["script"] == ["scripts/" + Path(__file__).name, sha(Path(__file__).read_bytes())],
            "Different arithmetic implementation")
    bodies = {name: signed(spec) for name, spec in p["inputs"].items()}
    docs = {name: json.loads(body) for name, body in bodies.items() if name != "space_worker"}
    result = calculate(p, docs, bodies["space_worker"].decode(), a.plan_sha256)
    expected = a.expected.read_bytes()
    require(sha(expected) == a.expected_sha256, "Different expected arithmetic JSON")
    require(result == json.loads(expected), "Arithmetic replay differs from the expected object")
    body = (json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n").encode()
    require(len(body) < 95000, "Oversize arithmetic receipt")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / OUT).write_bytes(body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "expected", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--expected-sha256", required=True)
    run(parser.parse_args())
