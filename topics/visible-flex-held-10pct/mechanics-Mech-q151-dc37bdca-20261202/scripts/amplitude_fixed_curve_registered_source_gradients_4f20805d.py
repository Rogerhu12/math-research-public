"""Read exact complete source gradients at registered fields. No assembly or integration."""
import hashlib
import io
import json
from pathlib import PurePosixPath

import numpy as np

from amplitude_H060_fixed_curve_archived_source_fields_4f20805d import array_digest, content, require


def signature(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def has_member(case, member):
    return member in case.names or (member in case.outputs and (case.directory / "output" / member).is_file())


def source_block(case, folder, token, blocks, observed, row=None):
    path = folder + "/" + token
    cursor_member = path + "/cursor.json"
    if not has_member(case, cursor_member):
        return None
    cursor_bytes = content(case, cursor_member)
    cursor = json.loads(cursor_bytes)
    require(cursor["contract"] == token and 0 < cursor["blocks"] <= blocks, "Wrong source cursor " + path)
    if cursor["blocks"] < blocks:
        return None
    require(cursor["file"] == f"source_block_{blocks}.npz", "Different source block number")
    member = path + "/" + cursor["file"]
    binary = content(case, member, cursor["sha256"])
    with np.load(io.BytesIO(binary), allow_pickle=False) as z:
        force = z["gradient"]
        energy = z["energy"]
        moments = z["moments"]
        if row is None:
            require(moments.shape == (1, 27), "Wrong single-field moments")
            index = 0
        else:
            require(force.ndim == 2 and energy.shape == (len(force), 2)
                    and moments.shape == (len(force), 27), "Wrong multi-field bank axes")
            force, energy, index = force[row], energy[row], row
        require(force.shape == (2985,) and force.dtype == np.float64 and np.isfinite(force).all()
                and energy.shape == (2,) and np.isfinite(moments[index]).all()
                and moments[index, 1] == blocks, "Incomplete stored source gradient")
        energies = [observed["membrane_J"], observed["bending_J"]]
        require(np.allclose(energy, energies, rtol=1e-11, atol=1e-14), "Wrong field/source energy " + member)
        provenance = dict(member=member, member_sha256=cursor["sha256"], cursor=cursor_member,
                          cursor_sha256=hashlib.sha256(cursor_bytes).hexdigest(), contract=token,
                          blocks=blocks, bank_row=row, gradient_sha256=array_digest(force))
        return force.copy(), provenance


def saved_force(case, folder, field_sha, node):
    member = str(folder / "G3_force.json")
    if not has_member(case, member):
        return None
    raw = content(case, member)
    record = json.loads(raw)
    if record["x_sha256"] != field_sha:
        return None
    require(record["contract"] == node, "Wrong G3 force owner " + member)
    with np.load(io.BytesIO(content(case, record["member"], record["npz_sha256"])), allow_pickle=False) as z:
        f = z["g"]
        require(f.shape == (2985,) and f.dtype == np.float64 and np.isfinite(f).all()
                and array_digest(f) == record["g_payload_sha256"], "Invalid G3 force payload")
        return f.copy(), dict(member=record["member"], member_sha256=record["npz_sha256"],
                              cursor=member, cursor_sha256=hashlib.sha256(raw).hexdigest(),
                              contract=node, blocks=None, bank_row=None, gradient_sha256=array_digest(f))


def registered_force(case, row, point, original, reference, rules, full_rows, tag):
    i, xsha = row["i"], row["x_sha256"]
    rule, count = rules[tag], 328 if tag == "G3" else 556
    h = row["h_mm"]
    node = point["state_storage_contract"] if i == 24 else point["node_contract"]
    observed = point[("source_" if i == 24 else "") + tag]
    if tag == "G3":
        stored = point["actual_corrected_state"] if i == 24 else point["field"]
        parent = PurePosixPath(stored["member"]).parent.parent
        direct = saved_force(case, parent, xsha, node)
        if direct is not None:
            return direct
    if i == 0:
        by_label = {r["label"]: r["x_sha256"] for r in full_rows}
        if tag == "G3":
            origins = original["original"]
            by_label = {label: v["field_transfer"]["embed_x_sha256"] for label, v in origins.items()}
            if by_label[row["label"]] != xsha:
                return None
            token = signature(dict(source=original["contract"], axis=original["numeric_axes"][0], x=by_label))
            folder = "G3_signed_native"
        else:
            token = signature(dict(contract=original["contract"], rule=original["numeric_axes"][1], x=by_label))
            folder = "G5_corrected"
        keys = sorted({(by_label[r["label"]], r["h_mm"]) for r in full_rows})
        return source_block(case, folder, token, count, observed, keys.index((xsha, h)))
    if i == 24:
        if tag == "G3":
            return None
        common = original["actual_common"]["common_field"]["x_sha256"]
        identity = signature(dict(origin=original["contract"], rule=rule, layout=reference,
                                  common=common, h=original["h_mm"]))
        token = signature(dict(source=identity, recovered_x=xsha, new_energy=True))
        return source_block(case, "G5", token, count, observed)
    outline = next(r for r in original["physical_rules"] if r["order"] == rule["order"])
    require(outline["nt"] == rule["nt"] and outline["cap_panels"] == rule["cap_panels"]
            and outline["original_knots"] == rule["original_shoulder_knots_sha256"]
            and all(q == rule["axes"][name]["edges_sha256"] for name, q in outline["edges"].items()),
            "Different original phase material quadrature")
    layout = signature(dict(contract=original["contract"], rule=rule, geometry=original["source_layout"]))
    token = signature(dict(layout=layout, x=xsha, h=h))
    return source_block(case, "G3_predictors" if tag == "G3" else "G5_corrected", token, count, observed)
