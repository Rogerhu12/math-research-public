"""Correct the actual 135-degree return at 0.8 mm and continue the same history."""
import argparse
from copy import copy
import inspect
import json
from pathlib import Path

import numpy as np
import amplitude_H060_fine_return135_actual_same_control_corrector_4f20805d as measured
import amplitude_actual_H020_H080_return_registered_source_4f20805d as previous
import amplitude_H080_actual_zero_face_history_4f20805d as history_driver

transport = previous.transport
require, directory, load_field, assess = measured.require, measured.directory, measured.load_field, measured.assess
as_raw, candidate_admission = measured.as_raw, measured.candidate_admission
event, LABELS = measured.event, measured.LABELS


def local_fixed_face(h, a, model, solver, lower, rules, docs, stop, current, gradients):
    # Use this returning field itself when neither measured candidate gives a
    # full, downhill, admissible step. This solves only its fixed-C,S correction.
    folder = a.out / "return135_fixed_face"
    folder.mkdir(parents=True, exist_ok=True)
    row = dict(degree=135., target_mm=0.)
    parent = stop["actual_previous_parent"]
    node = h.nested.signature(dict(returning=stop["node_contract"], fixed_CS=row))
    rec = dict(contract=node, original=dict(index=stop["index"], physical_degree=135., parent=parent,
               original_ring_q=model.grid.q[model.rings].tolist()), actual_previous_parent=parent,
               initial_projected_start_sha256=h.radial.digest(current), history=[])
    q = h.pilot.RememberedMaterialRule(h.radial.SplitQuadrature(model, rules[0], False), model)
    native_args = copy(a)
    native_args.out = a.out / "target_thickness_native"
    H0 = h.first.native_preconditioner(native_args, model, stop["contract"])
    pre = event.raw_from_signed(stop["G3"], gradients["G3"], current)
    x, result = h.corrector.correct(a, folder, rec, current.copy(), row, solver, lower, q, H0, pre)
    require(result["G3_valid"], "Return fixed-face correction still unresolved")
    if h.radial.digest(x) == h.radial.digest(current):
        low_force = gradients["G3"]
    elif getattr(q,"last",(None,None))[0] == h.radial.digest(x):
        low_force = q.last[1]
    else:
        low_force = q.evaluate(x)[1]
    low = event.raw_from_signed(result["G3"], low_force, x)
    high = h.fields.physical(a, a.out / "return135_fixed_face_source" / "G5", model, rules[1],
              node, dict(point=dict(x=x, h=model.h)))["point"]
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
    if index == method["return_index"]:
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
        node_contract=node, index=index, degree=angle, size="H150", scale=1., h_mm=model.h,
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
    require(h.radial.sha(ident) == spec["history_identity_sha256"] and model.h == spec["wall_mm"] and
            model.size == 3009, "Different return history or physical coordinate owner")
    identity = json.loads(ident.read_bytes())
    contract = identity["contract"]
    degrees = identity["expected_degrees"]
    require(contract == spec["physical_contract"] and degrees == h.schedule(spec["step_degrees"]), "Different phase schedule")
    first_index = spec["stopped"]["index"]
    point_path = directory(a, first_index) / "point_result.json"
    existing = json.loads(point_path.read_bytes())
    if existing["source_stationarity_both"]:
        require(existing.get("return_face_source", {}).get("stopped_document") ==
                spec["stopped"]["point_sha256"], "Unrelated accepted return field")
        return
    stop, current, gs = load_field(h, a, contract, spec["stopped"])
    incoming = json.loads((directory(a,first_index)/"progress.json").read_bytes())
    h.corrector.verify_witness(a, incoming, model, stop["control"], current)
    registered_parent = spec["accepted_parent"]
    parent = stop["actual_previous_parent"]
    require(parent == registered_parent, "Registered predecessor changed")
    # The original writer serialized its physical angles as floats. A JSON
    # registration of 140 carries the same angle but a different hash from 140.0.
    expected_node = h.nested.signature(dict(task=contract, index=first_index,
        control=stop["control"], actual_parent=parent))
    require(expected_node == stop["node_contract"] == incoming["contract"]
            and incoming["actual_previous_parent"] == parent,
            "Original point, progress, controls and actual predecessor disagree")
    prior = spec["prior_trial"]
    prior_path, manifest = h.manifest_for(a, prior["producer"])
    prior_folder = a.out / "return_face_135"
    prior_folder.mkdir(parents=True, exist_ok=True)
    require(previous.registered_manifest(prior_path, prior, prior_folder)
            and manifest["source_sha"] == prior["source"]
            and manifest["script_sha256"] == prior["execution_script_sha256"]
            and prior["execution_parameter_sha256"] in manifest["job"]["args"],
            "Different returning 135-degree trial producer")
    documents = {}
    for name, checksum in prior["members"].items():
        path = prior_path.parent / "output" / name
        require(h.radial.sha(path) == checksum == manifest["outputs"][name]["sha256"],
                "Different archived 135-degree trial")
        documents[name] = json.loads(path.read_bytes())
    records = documents["return_face_135/candidate_trials.json"]
    require(documents["return_face_135/original_point_result.json"] == stop
            and documents["return_face_135/original_progress.json"] == incoming
            and len(records) == 1 and records[0]["KKT_pass"]
            and records[0]["source_x"] == spec["candidates"][0]["x"]
            and all(z["original_Armijo"] and z["first_variation_Nmm"] < 0
                    and z["delta_energy_Nmm"] < 0 for z in records[0]["actual_step"]["sources"].values()),
            "The previous admissible trial does not match this stopped field")
    h.radial.save(a.out / "prior_return135_trial.json", dict(producer=prior["producer"],
        original_node_contract=expected_node, original_parent=parent,
        registered_parent=registered_parent, prior_trial=records[0]))
    prior_doc, prev_x = h.point_record(a, directory(a,first_index-1) / "point_result.json", contract)
    require(stop["actual_previous_parent"] == parent and prior_doc["field"] == parent["field"]
            and h.radial.sha(directory(a,first_index-1) / "point_result.json") == parent["document_sha256"]
            and prior_doc["source_stationarity_both"] and prior_doc["degree"] == parent["degree"]
            and stop["G3_status"] == "G3_line_search_stalled"
            and stop["field"]["iteration"] == spec["stopped"]["iteration"], "Changed actual last return and its predecessor")
    a.current_G3_layout = h.nested.signature(dict(rule=rules[0].meta, layout=h.sweeps.bank.layout(model),h=model.h))
    archive = a.out / "return_face_135"
    archive.mkdir(parents=True, exist_ok=True)
    for filename, signature in (("point_result.json",spec["stopped"]["point_sha256"]),
                               ("progress.json",spec["stopped"]["progress_sha256"])):
        original = directory(a,first_index) / filename
        require(h.radial.sha(original) == signature, "Changed original 135-degree stop")
        (archive / ("original_" + filename)).write_bytes(original.read_bytes())
    row = dict(degree=135., target_mm=None)
    trials = []
    chosen = None
    measured_candidates = set()
    for signed in spec["candidates"]:
        if signed["x"] in measured_candidates:
            continue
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
        measured_candidates.add(signed["x"])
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
    chosen["return_index"] = first_index
    for index in range(first_index,len(degrees)):
        angle = degrees[index]
        folder = directory(a,index)
        require(index==first_index or not (folder/"point_result.json").exists(), "Existing future field would be overwritten")
        readings, okay = assess(h, model, solver, lower, angle, x, raw)
        off, cs = model.projected_equator(np.deg2rad(angle))
        if not okay or np.max(np.abs(off+cs@x)) >= 1.e-8:
            require(index != first_index, "Accepted line search did not give an admissible zero face")
            break
        initial = h.radial.digest(current if index==first_index else x)
        parent = write_point(h,a,model,contract,index,angle,parent,x,raw,readings,initial,chosen)
        accepted.append(dict(index=index,degree=angle,x_sha256=parent["field"]["x_sha256"],
                             point_sha256=parent["document_sha256"],
                             actual_full_inf={k:readings[k]["projected_inf"] for k in LABELS},
                             actual_retained_inf={k:readings[k]["old_L1_reference_projected_inf"] for k in LABELS}))
        h.radial.save(archive / "returned_boundary_controls.json", dict(stopped=spec["stopped"],method=chosen,
            admitted=accepted, original_curvature_reassigned=False))


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--plan-sha", required=True)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    a, _ = parser.parse_known_args()
    spec_path = a.plan if a.plan.is_absolute() else a.base / a.plan
    require(transport.cached.sha(spec_path) == a.plan_sha, "Different return-history request")
    plan = json.loads(spec_path.read_bytes())
    spec = plan["fixed_sample_transport"]["return_face"]
    registered = plan["fixed_sample_transport"]["actual_return_search"]
    operators = plan["operators"]
    for module in (measured, previous, transport, history_driver):
        source = Path(module.__file__)
        require(transport.cached.sha(source) == operators[source.name], "Changed return source " + source.name)
    require(transport.cached.sha(Path(__file__)) == operators[Path(__file__).name] and
            registered["previous_driver"] == Path(history_driver.__file__).name and
            spec["wall_mm"] == plan["h_mm"] == .8 and spec["step_degrees"] == 5 and
            spec["stopped"]["index"] == 45 and spec["accepted_parent"]["index"] == 44,
            "Different physical owner or returning control")

    def combined_prepare(history, original, outgoing_spec):
        accepted_outgoing = history_driver.zero_face.prepared_wrapper(history, original, outgoing_spec)
        def prepare(args, physical_plan, docs, temporary, target_h):
            result = accepted_outgoing(args, physical_plan, docs, temporary, target_h)
            rescue(history, args, docs, result, spec)
            return result
        return prepare

    def combined_restore(history, original, driver):
        ordinary = history_driver.compatible_restore(history, original, driver)
        def restore(args, contract, temporary, identity):
            ordinary(args, contract, temporary, identity)
            if args.resume == registered["first_parent"]["producer"]:
                return
            _, manifest = history.manifest_for(args, args.resume)
            require(manifest["script_sha256"] == driver["execution_entry_sha256"],
                    "Different producer for saved return-face files")
            extra = [n for n in manifest["outputs"] if
                     n.startswith(("return135_fixed_face/","return135_fixed_face_source/","return_face_135/")) and
                     n.endswith((".npz",".json"))]
            if extra:
                root, proof = history.pilot.previous.spectrum.fetch_members(args,args.resume,extra,temporary)
                for n in extra:
                    history.copy_member(root,args,n,proof["members"][n])
        return restore

    runner = transport.bind(history_driver.main, compatible_restore=combined_restore,
            zero_face=transport.proxy(history_driver.zero_face, prepared_wrapper=combined_prepare))
    # The original mapped history adapter retains the full manifest,
    # parameters and physical gradient guards; its first producer is registered by Git object.
    code = inspect.getsource(transport.attached)
    old = "cached.sha(path)==saved_parent['manifest_sha256']"
    require(code.count(old) == 1, "The original manifest reader changed")
    scope = dict(transport.attached.__globals__, registered_manifest=previous.registered_manifest)
    exec(compile(code.replace(old,"registered_manifest(path,saved_parent,a.out)"),
                 transport.__file__ + "::registered_Git_manifest","exec"),scope)
    scope["attached"](history_driver,runner,__file__)


if __name__ == "__main__":
    main()
