"""Continue the actual return from 137.5 degrees using its measured 135-degree stop."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from types import FunctionType
import numpy as np

import amplitude_actual_iteration_cached_history_4f20805d as prior
import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event

LABELS = ("G3", "G5")


def require(test, detail):
    if not test:
        raise ValueError(detail)


def directory(a, index):
    return a.out / "points" / f"cycle_{index:03d}"


def load_field(h, a, contract, signed):
    folder = directory(a, signed["index"])
    path = folder / "point_result.json"
    require(h.radial.sha(path) == signed["point_sha256"], "Changed source point")
    doc, x = h.point_record(a, path, contract)
    require(doc["index"] == signed["index"] and doc["degree"] == signed["degree"]
            and doc["field"]["x_sha256"] == signed["x"], "Different phase field")
    gradients = {}
    for label in LABELS:
        ref = doc[label + "_force"]
        require(ref["g_payload_sha256"] == signed[label.lower()]
                and ref["contract"] == doc["node_contract"], "Changed signed source gradient")
        g = h.first.saved_force(a, folder, label, x, doc["node_contract"])
        require(g is not None and h.radial.digest(g) == ref["g_payload_sha256"],
                "Missing complete source gradient")
        gradients[label] = g
    return doc, x, gradients


def assess(h, model, solver, lower, angle, x, raw):
    row = dict(degree=float(angle), target_mm=None)
    values = {}
    for label in LABELS:
        values[label], passed = h.shared.row_status(model, lower, solver, dict(row=row), x, raw[label])
        if not passed:
            return values, False
    return values, True


def as_raw(doc, x, gradients):
    return {label: event.raw_from_signed(doc[label], gradients[label], x) for label in LABELS}


def candidate_admission(model, row, prior_x, current, gradients, old_doc, x, readings):
    # C and S are affine in the registered material coefficients. Feasible
    # endpoints give a feasible straight segment at this fixed control.
    off, rows = model.projected_equator(np.deg2rad(row["degree"]))
    delta = x - current
    cs0, cs1 = off + rows @ current, off + rows @ x
    pose = max(np.max(np.abs(model.gauge @ current)), np.max(np.abs(model.gauge @ x)))
    evidence = dict(C_S_start_mm=cs0.tolist(), C_S_end_mm=cs1.tolist(),
                    gauge_endpoint_max=float(pose), sources={})
    incoming_size = float(np.linalg.norm(current - prior_x))
    candidate_size = float(np.linalg.norm(delta))
    evidence.update(incoming_coefficient_distance=incoming_size, candidate_coefficient_distance=candidate_size)
    passed = candidate_size <= incoming_size and max(abs(cs0[1]), abs(cs1[1]), pose) < 1.e-8 and min(cs0[0], cs1[0]) >= -1.e-8
    for label in LABELS:
        slope = float(gradients[label] @ delta)
        old = 1000. * old_doc[label]["total_J"]
        new = 1000. * readings[label]["total_J"]
        old_r = max(old_doc[label]["projected_inf"], old_doc[label]["old_L1_reference_projected_inf"])
        new_r = max(readings[label]["projected_inf"], readings[label]["old_L1_reference_projected_inf"])
        armijo = bool(np.isfinite(slope) and slope < 0 and new < old and new <= old + 1.e-4*slope)
        evidence["sources"][label] = dict(first_variation_Nmm=slope, delta_energy_Nmm=new-old,
            original_Armijo=armijo, original_residual=old_r, candidate_residual=new_r)
        passed = passed and armijo and new_r < old_r
    return evidence, bool(passed)


def local_fixed_face(h, a, model, solver, lower, rules, docs, stop, current, gradients):
    # Use this returning field itself when neither measured candidate gives a
    # full, downhill, admissible step. This solves only its fixed-C,S correction.
    folder = a.out / "return135_fixed_face"
    folder.mkdir(parents=True, exist_ok=True)
    row = dict(degree=135., target_mm=0.)
    parent = stop["actual_previous_parent"]
    node = h.nested.signature(dict(returning=stop["node_contract"], fixed_CS=row))
    rec = dict(contract=node, original=dict(index=90, physical_degree=135., parent=parent,
               original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
               initial_projected_start_sha256=h.radial.digest(current), history=[])
    q = h.pilot.RememberedMaterialRule(h.radial.SplitQuadrature(model, rules[0], False), model)
    H0 = h.first.native_preconditioner(a, model, docs["source.json"]["contract"])
    pre = event.raw_from_signed(stop["G3"], gradients["G3"], current)
    x, result = h.corrector.correct(a, folder, rec, current.copy(), row, solver, lower, q, H0, pre)
    require(result["G3_valid"], "Return fixed-face correction still unresolved")
    low_force = q.evaluate(x)[1]
    low = event.raw_from_signed(result["G3"], low_force, x)
    high = h.fields.physical(a, a.out / "return135_fixed_face_source" / "G5", model, rules[1],
              node, dict(point=dict(x=x, h=.6)))["point"]
    return x, {"G3":low, "G5":high}


def write_point(h, a, model, contract, index, angle, parent, x, raw, readings, initial, method):
    folder = directory(a, index)
    folder.mkdir(parents=True, exist_ok=True)
    row = dict(degree=float(angle), target_mm=None)
    node = h.nested.signature(dict(task=contract, index=index, control=row, actual_parent=parent))
    rec = dict(contract=node, original=dict(index=index, physical_degree=angle, parent=parent,
            original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
            initial_projected_start_sha256=initial, history=[], G3=readings["G3"], G3_valid=True,
            G3_numeric_layout=a.current_G3_layout, return_face_source=method)
    iteration = 0
    if index == 90:
        old = json.loads((a.out / "return_face_135" / "original_progress.json").read_bytes())
        require(old["contract"] == node and old["actual_previous_parent"] == parent,
                "Return correction changed the original 135-degree ancestry")
        rec["initial_projected_start_sha256"] = old["initial_projected_start_sha256"]
        rec["history"] = list(old["history"])
        iteration = old["field"]["iteration"] + 1
        rec["history"].append(dict(iteration=iteration, correction_start_sha256=initial,
                                   accepted_x_sha256=h.radial.digest(x), method=method["type"]))
    h.corrector.field(a, folder, rec, x, iteration, "G3_assessed", model, row)
    forces = {label: h.first.force_record(a, folder, label, x, raw[label]["gradient"], node)
              for label in LABELS}
    point = dict(schema="q151-canonical-F5-thickness-actual-phase-history-v1", contract=contract,
        node_contract=node, index=index, degree=angle, size="H150", scale=1., h_mm=.6,
        n_coeff=model.size, C0_mm=model.natural_C, material_ring_q=model.grid.q[model.rings].tolist(),
        control=row, actual_previous_parent=parent, field=rec["field"], G3=readings["G3"],
        G5=readings["G5"], G3_force=forces["G3"], G5_force=forces["G5"], G3_status="G3_assessed",
        source_stationarity_both=True, source_quadrature=h.paths.separate(readings["G3"], readings["G5"], row),
        same_fixed_material_dictionary_for_every_control=True, uncomputed_tail_reused=False,
        complete_deformed_stability_classification=False, return_face_source=method)
    path = folder / "point_result.json"
    h.radial.save(path, point)
    return dict(index=index, degree=angle, field=point["field"], node_contract=node,
                document_sha256=h.radial.sha(path))


def rescue(h, a, docs, result, spec):
    model, solver, lower, rules = result[:4]
    ident = a.out / "history_identity.json"
    require(h.radial.sha(ident) == spec["history_identity_sha256"] and model.h == .6 and
            model.size == 3009, "Different fine history or physical coordinate owner")
    identity = json.loads(ident.read_bytes())
    contract = identity["contract"]
    degrees = identity["expected_degrees"]
    require(contract == spec["physical_contract"] and degrees == h.schedule(2.5), "Different phase schedule")
    point90 = directory(a, 90) / "point_result.json"
    existing = json.loads(point90.read_bytes())
    if existing["source_stationarity_both"]:
        require(existing.get("return_face_source", {}).get("stopped_document") ==
                spec["stopped"]["point_sha256"], "Unrelated accepted return field")
        return
    stop, current, gs = load_field(h, a, contract, spec["stopped"])
    incoming = json.loads((directory(a,90)/"progress.json").read_bytes())
    h.corrector.verify_witness(a, incoming, model, stop["control"], current)
    parent = spec["accepted_parent"]
    prior_doc, prev_x = h.point_record(a, directory(a,89) / "point_result.json", contract)
    require(stop["actual_previous_parent"] == parent and prior_doc["field"] == parent["field"]
            and h.radial.sha(directory(a,89) / "point_result.json") == parent["document_sha256"]
            and prior_doc["source_stationarity_both"] and prior_doc["degree"] == 137.5
            and stop["G3_status"] == "G3_line_search_stalled"
            and stop["field"]["iteration"] == 30, "Changed actual last return and its predecessor")
    a.current_G3_layout = h.nested.signature(dict(rule=rules[0].meta, layout=h.sweeps.bank.layout(model),h=.6))
    archive = a.out / "return_face_135"
    archive.mkdir(parents=True, exist_ok=True)
    for filename, signature in (("point_result.json",spec["stopped"]["point_sha256"]),
                               ("progress.json",spec["stopped"]["progress_sha256"])):
        original = directory(a,90) / filename
        require(h.radial.sha(original) == signature, "Changed original 135-degree stop")
        (archive / ("original_" + filename)).write_bytes(original.read_bytes())
    row = dict(degree=135., target_mm=None)
    trials = []
    chosen = None
    for signed in spec["candidates"]:
        candidate_folder = directory(a, signed["index"])
        path = candidate_folder / "point_result.json"
        if not path.exists():
            trials.append(dict(source_index=signed["index"], unavailable="archived point"))
            continue
        require(h.radial.sha(path) == signed["point_sha256"], "Changed candidate record")
        metadata = json.loads(path.read_bytes())
        saved = [metadata["field"]["member"], *[metadata[k+"_force"]["member"] for k in LABELS]]
        if not all((a.out/h.safe(name)).is_file() for name in saved):
            trials.append(dict(source_index=signed["index"], unavailable="archived source arrays"))
            continue
        donor, x, g = load_field(h, a, contract, signed)
        require(donor["source_stationarity_both"] and donor["h_mm"] == model.h,
                "Previously measured candidate is unresolved or has different thickness")
        previous_progress = json.loads((directory(a,signed["index"]) / "progress.json").read_bytes())
        require(previous_progress["field"] == donor["field"], "Different stored candidate witness")
        h.corrector.verify_witness(a, previous_progress, model, donor["control"], x)
        raw = as_raw(donor, x, g)
        readings, okay = assess(h, model, solver, lower, 135., x, raw)
        trial = dict(source_index=signed["index"], source_x=signed["x"], KKT_pass=okay)
        trials.append(trial)
        if okay:
            trial["actual_step"], accepted = candidate_admission(model, row, prev_x, current, gs, stop, x, readings)
            if accepted:
                chosen = dict(type="true_same_control_descent", donor=signed, stopped_document=spec["stopped"]["point_sha256"])
                break
    h.radial.save(archive / "candidate_trials.json", trials)
    if chosen is None:
        x, raw = local_fixed_face(h, a, model, solver, lower, rules, docs, stop, current, gs)
        readings, okay = assess(h, model, solver, lower, 135., x, raw)
        require(okay, "Returning 135-degree field still fails actual two-source KKT")
        chosen = dict(type="actual_return_fixed_face_correction", stopped_document=spec["stopped"]["point_sha256"])
    accepted = []
    for index in range(90,len(degrees)):
        angle = degrees[index]
        folder = directory(a,index)
        require(index==90 or not (folder/"point_result.json").exists(), "Existing future field would be overwritten")
        readings, okay = assess(h, model, solver, lower, angle, x, raw)
        off, cs = model.projected_equator(np.deg2rad(angle))
        if not okay or np.max(np.abs(off+cs@x)) >= 1.e-8:
            require(index != 90, "Accepted line search did not give an admissible zero face")
            break
        initial = h.radial.digest(current if index==90 else x)
        parent = write_point(h,a,model,contract,index,angle,parent,x,raw,readings,initial,chosen)
        accepted.append(dict(index=index,degree=angle,x_sha256=parent["field"]["x_sha256"],
                             point_sha256=parent["document_sha256"],
                             actual_full_inf={k:readings[k]["projected_inf"] for k in LABELS},
                             actual_retained_inf={k:readings[k]["old_L1_reference_projected_inf"] for k in LABELS}))
        h.radial.save(archive / "returned_boundary_controls.json", dict(stopped=spec["stopped"],method=chosen,
            admitted=accepted, original_curvature_reassigned=False))


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--return-request", required=True, type=Path)
    parser.add_argument("--return-request-sha256", required=True)
    new, remaining = parser.parse_known_args()
    project = Path(__file__).resolve().parents[1]
    spec = prior.cached.read_signed(project, str(new.return_request), new.return_request_sha256)
    require(prior.cached.sha(Path(prior.__file__)) == spec["base_sha256"]
            and prior.cached.sha(project/spec["execution_parameter"]) == spec["execution_parameter_sha256"],
            "Changed original finite-angle execution program or parameters")
    require("--plan" in remaining and remaining[remaining.index("--plan")+1] == spec["execution_parameter"]
            and "--plan-sha" in remaining and remaining[remaining.index("--plan-sha")+1] ==
            spec["execution_parameter_sha256"] and "--resume" in remaining,
            "The requested correction must resume the specified fine-angle physical program")
    script_sha = prior.cached.sha(Path(__file__))

    def install(history, previous_restore, driver):
        prepare = history.prepared_model
        driver["accepted_previous_cache_entries"].append(script_sha)
        driver["return_face_request_sha256"] = new.return_request_sha256
        driver["runtime_wrappers"].append("Return 135: check the true incoming step and KKT at its own controls")

        def prepare_and_check(a, plan, docs, temporary, *args, **kwargs):
            result = prepare(a, plan, docs, temporary, *args, **kwargs)
            rescue(history, a, docs, result, spec)
            return result

        history.prepared_model = prepare_and_check
        restore = prior.compatible_restore(history, previous_restore, driver)

        def checked_restore(a, contract, temporary, identity):
            path, manifest = history.manifest_for(a, a.resume)
            require(contract == spec["physical_contract"], "Different original physical history")
            if a.resume == spec["producer"]:
                data = path.read_bytes()
                oid = hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()
                require(len(data) == spec["manifest_bytes"] and oid == spec["manifest_git_blob"]
                        and manifest["script_sha256"] == spec["base_sha256"]
                        and manifest["source_sha"] == spec["source_commit"], "Different actual 160 manifest")
            else:
                require(manifest["script_sha256"] == script_sha, "Different numerical continuation")
            restore(a, contract, temporary, identity)
            if a.resume != spec["producer"]:
                extras = [name for name in manifest["outputs"] if
                          name.startswith(("return135_fixed_face/", "return135_fixed_face_source/",
                                           "return_face_135/")) and name.endswith((".json", ".npz"))]
                if extras:
                    root, proof = history.pilot.previous.spectrum.fetch_members(a,a.resume,extras,temporary)
                    for name in extras:
                        history.copy_member(root,a,name,proof["members"][name])
        return checked_restore

    class BoundPredictor:
        @staticmethod
        def adapted_work(history, driver, settings):
            work, audit = prior.increment.adapted_work(history, driver, settings)
            require(work.__globals__["prepared_model"] is history.prepared_model,
                    "The actual return-field validator was not bound into the executing loop")
            return work, audit

    sys.argv = [sys.argv[0], *remaining]
    namespace = dict(prior.main.__globals__, __file__=__file__, compatible_restore=install,
                     increment=BoundPredictor)
    FunctionType(prior.main.__code__, namespace, prior.main.__name__)()


if __name__ == "__main__":
    main()
