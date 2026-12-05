"""Classify one archived, positive-amplitude 30-degree equilibrium on its full fixed-phase tangent."""
from hashlib import sha1
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

import amplitude_D150_actual45_control_replayed_event_4f20805d as diameter
import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event
import amplitude_private_mapped_samples_4f20805d as mapped

original = event.original
history, native, radial = event.history, event.native, event.radial
section, recovery = original.section, original.recovery
require, save = event.require, event.save


def read_field(a, spec, tmp):
    manifest_path, mf = history.manifest_for(a, spec["producer"])
    payload = manifest_path.read_bytes()
    oid = sha1(b"blob " + str(len(payload)).encode() + b"\0" + payload).hexdigest()
    run_id, attempt, case, _, _ = spec["producer"].split("/")
    require((len(payload),oid) == (spec["manifest_git"]["bytes"],spec["manifest_git"]["sha1"])
            and (str(mf["run_id"]),str(mf["attempt"]),mf["case"]) == (run_id,attempt,case)
            and mf["solver_step"] == "success" and mf["source_sha"] == spec["source_commit"]
            and mf["script_sha256"] == spec["entry_sha256"], "Different actual history or numerical entry")
    catalog = a.base/"results/source_receipts/archived_run_manifest_bodies_4f20805d.json"
    path_in_project = manifest_path.relative_to(a.base).as_posix()
    archived = [entry for entry in json.loads(catalog.read_bytes())["files"] if entry["path"]==path_in_project]
    require(len(archived)==1 and archived[0]["bytes"]==len(payload) and archived[0]["git_blob"]==oid
            and archived[0]["sha256"]==radial.sha(manifest_path),
            "Restored history manifest differs from its original SHA256 registration")
    expected = spec["members"]
    require(all(mf["outputs"][name]["sha256"]==checksum for name,checksum in expected.items()),
            "Changed registered samples, field, forces or references")
    root, proof = history.pilot.previous.spectrum.fetch_members(a, spec["producer"], list(expected), tmp)
    require(proof["members"] == expected and proof["receipt_sha256"] == radial.sha(manifest_path),
            "Different archived source members")
    for name in spec["restore_reference"]:
        history.copy_member(root,a,name,expected[name])
    def read(name):
        return json.loads((root/name).read_bytes())
    source, identity = read("source.json"), read("history_identity.json")
    point, progress, previous = (read(spec[k]) for k in ("point","progress","previous"))
    row = {"degree":30., "target_mm":None}
    require(point["contract"] == source["contract"] == identity["contract"] == spec["history_contract"]
            and point["control"] == row and point["degree"] == 30 and point["index"] == 6
            and point["h_mm"] == identity["h_mm"] == source["h_mm"] == spec["h_mm"]
            and point["size"] == source["size"] == spec["body"] and point["n_coeff"] == 3009
            and point["scale"] == source["scale"] and point["source_stationarity_both"]
            and point["same_fixed_material_dictionary_for_every_control"]
            and not point["complete_deformed_stability_classification"]
            and point["G3_status"] == progress["status"] == "G3_assessed"
            and source["parameter_sha256"] == identity["parameter_sha256"] == spec["physical_plan"][1],
            "Different material-point identity, phase, thickness or state")
    parent = point["actual_previous_parent"]
    require(previous["index"] == parent["index"] == 5 and previous["degree"] == 25
            and previous["source_stationarity_both"] and previous["field"]==parent["field"]
            and previous["node_contract"] == parent["node_contract"]
            and parent["document_sha256"] == expected[spec["previous"]]
            and parent == progress["actual_previous_parent"], "Different measured 25-degree predecessor")
    field, witness = point["field"], progress["sample_witness"]
    require(field==progress["field"] and point["node_contract"]==progress["contract"]
            and field["x_sha256"]==witness["x_sha256"]==spec["x_sha256"]
            and field["npz_sha256"]==expected[field["member"]] and witness["sha256"]==expected[witness["file"]]
            and point["G5"]["C_mm"]==spec["original_G5_C_mm"]
            and all(point[k]["C_mm"]>1e-7 and not point[k]["active_C_nonnegative"]
                    and point[k]["stationarity_pass"] for k in event.LABELS), "Different positive interior field")
    x = event.nested.checked_x(root/field["member"],field["x_sha256"],point["node_contract"])
    gradients = {}
    for label in event.LABELS:
        part = point[label+"_force"]
        fn = root/history.safe(part["member"])
        require(part["contract"]==point["node_contract"] and part["x_sha256"]==field["x_sha256"]
                and part["npz_sha256"]==expected[part["member"]]==radial.sha(fn), "Different same-field force")
        with np.load(fn,allow_pickle=False) as data:
            require(data.files==["g"],"Unexpected force archive")
            g = data["g"].copy()
        require(g.shape==x.shape and np.isfinite(g).all() and radial.digest(g)==part["g_payload_sha256"],
                "Different complete physical gradient")
        gradients[label]=g
    return root, proof, source, point, progress, x, gradients


def prepare(a, config, spec, source, tmp):
    hp=history.geom.load_signed(a.base,*spec["physical_plan"])
    require(hp["h_mm"]==spec["h_mm"] and hp["size"]==spec["body"], "Different physical plan")
    native.install(a,config["archived_frame"],tmp,hp["first_point"])
    if spec["body"]=="H150":
        plan,docs,_,_,_=history.incoming(a,hp,tmp)
        result=event.harmonic.prepare(a,plan,docs,tmp,spec["h_mm"])
    else:
        require(spec["body"]=="D150" and source["own_D150_natural_A_ancestry"] and hp["scale"]==source["scale"],
                "Different D150 material scaling or natural ancestor")
        prior=history.geom.load_signed(a.base,*config["D150_control_plan"])
        require(prior["original_history_plan"]==spec["physical_plan"]
                and prior["physical_history_contract"]==source["contract"]
                and prior["target_reference_contract"]==source["target_reference_contract"],
                "Different D150 material-control history")
        a.D150_parameters=hp
        a.D150_control_replay=prior["complete_control_replay"]
        phys=diameter.original.physical
        plan,docs,_,_,_=phys.incoming(a,hp,tmp)
        inherited=native.proxy(phys.inherited,prepared_model=event.harmonic.prepare)
        module=native.proxy(phys,inherited=inherited)
        result=diameter.replay.prepare(a,plan,docs,tmp,spec["h_mm"],module=module,
                                       implementation=phys.prepared_model)
        require(result[0].target_reference_contract==source["target_reference_contract"]
                and result[0].D150_phase_coordinate_map==source["D150_phase_coordinate_map"],
                "Different physical D150 controls, reference or displacement map")
    model, solver, lower, rules, chart = result[:5]
    require(model.size==3009 and model.h==model.parent.h==spec["h_mm"] and model.scale==source["scale"]
            and chart==source["fixed_dictionary_chart"] and [q.meta for q in rules]==source["physical_rules"]
            and model.target_thickness_references==source["target_thickness_references"]
            and np.array_equal(model.parent_indices,np.arange(2985)), "Different actual thickness/reference/chart")
    return model, solver, lower, rules


def work(a, config, tmp):
    require(radial.sha(a.plan)==a.plan_sha and config["stationarity_gate"]==radial.GATE
            and config["spectral_sign_gate"]==section.SIGN_GATE, "Different physical or sign conventions")
    for name,checksum in config["operators"].items():
        require(radial.sha(a.base/"scripts"/name)==checksum, "Changed source operator "+name)
    spec=config["history_point"]
    root, proof, source, point, progress, x, gradients=read_field(a,spec,tmp)
    model, solver, lower, rules=prepare(a,config,spec,source,tmp)
    row=point["control"]
    require(point["material_ring_q"]==model.grid.q[model.rings].tolist() and point["C0_mm"]==model.natural_C,
            "Different material rings or amplitude reference")
    witness=dict(progress)
    history.corrector.verify_witness(type("Source",(),{"out":root})(),witness,model,row,x)
    node=dict(plan_sha256=a.plan_sha,entry_sha256=radial.sha(Path(__file__)),field=point["field"],
              point_sha256=spec["members"][spec["point"]],history_contract=source["contract"],
              h_mm=spec["h_mm"],size=spec["body"],source_rules=[q.meta for q in rules],control=row,
              natural_H_sha256=radial.digest(model._reference),force_sha256={k:radial.digest(v) for k,v in gradients.items()})
    restored=original.bind(original.restore_prefix,__file__=__file__)(a,node,tmp)
    save(a.out/"tangent_identity.json",node)
    report=dict(schema="q151-actual-low30-fixed-S-interior-inertia-v1",size=spec["body"],h_mm=spec["h_mm"],
                control=row,field=point["field"],previous_parent=point["actual_previous_parent"],
                original_source=spec["producer"],source_members=proof["members"],restored=restored,
                sixjet_relative=witness["resume_six_jet_relative"],C0_mm=point["C0_mm"],
                G3_G5_source={},tangents={},new_equilibrium_solves=0,new_natural_integrals=0,
                displacement_space_classification="canonical F5 at this stored positive-amplitude field")
    dest=a.out/"low30_fixed_phase_inertia.json"
    for label,g in gradients.items():
        status, passed=event.readings(model,solver,lower,row,x,event.raw_from_signed(point[label],g,x))
        require(passed and not status["active_C_nonnegative"] and status["C_mm"]>1e-7 and
                all(abs(status[k]-point[label][k])<=1e-7 for k in
                    ("C_mm","S_mm","projected_l2","old_L1_reference_projected_inf","S_constraint_reaction_N")),
                "The stored physical source forces do not replay at this positive interior point")
        report["G3_G5_source"][label]=dict(C_mm=status["C_mm"],g_inf=status["projected_inf"],
            torque_Nm=status["torque_Nm"],S_reaction_N=status["S_constraint_reaction_N"])
    save(dest,report)
    lowest=original.bind(section.lowest_specific,physical_coefficients=recovery.coefficients)
    inspect=original.bind(section.inspect,lowest_specific=lowest,atomic_json=original.scalar_atomic_json)
    identity=event.nested.signature(node)
    with patch.object(event.fixed_cache,"FrozenSampleCache",mapped.MappedSampleCache),event.source_rules(a,model,identity):
        for label,rule in zip(event.LABELS,rules,strict=True):
            folder=a.out/"source_tangents"/label
            recovery.begin(folder)
            contract=event.nested.signature(dict(parent=node,rule=rule.meta,label=label))
            rec=original.json_scalars(inspect(a,folder,model,solver,row,x,point[label],rule,contract,
                                               "positive_low30",expected_gradient=gradients[label]))
            item=dict(complete=bool(rec.get("complete")),status=rec.get("status"),document="source_tangents/"+label+"/tangent.json",
                      sha256=radial.sha(folder/"tangent.json"))
            if item["complete"]:
                v=rec["generalized"]
                require(v["n"]==3002 and v["all_modes_assembled"] and rec["phase_only_interior"]["amplitude_is_free"],
                        "Different physical tangent dimension or fixed amplitude")
                item.update(dimension=v["n"],classification=rec["classification"],lambda_min=v["lambda_min"],
                            negative=v["negative"],near_zero=v["near_zero"],lowest_residual=v["lowest_eigenpair_residual"],
                            physical=rec["phase_only_interior"],force_replay=rec["archived_gradient_relative_replay"])
            report["tangents"][label]=item
            save(dest,report)
            if not item["complete"]:
                return
    classes=[v["classification"] for v in report["tangents"].values()]
    report["two_source_classification"]=classes[0] if classes[0]==classes[1] else "source_signs_disagree_or_unresolved"
    save(dest,report)
    print(json.dumps(dict(size=spec["body"],h_mm=spec["h_mm"],x=spec["x_sha256"],
                          classification=report["two_source_classification"],tangents=report["tangents"]),
                     allow_nan=False,separators=(",",":")),flush=True)


if __name__=="__main__":
    native.bind(event.main,work=work,__file__=__file__)()
