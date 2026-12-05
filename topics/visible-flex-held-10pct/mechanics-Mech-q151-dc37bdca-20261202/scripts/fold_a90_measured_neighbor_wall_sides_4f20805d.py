"""Local fixed-wall sections on either side of the measured finite-space 90 degree fold."""
import json
import time
from pathlib import Path
from zipfile import ZipFile

from fold_source_blocks_4f20805d import tiles

import numpy as np

import fold_a90_connected_pair_actual_center_4f20805d as center
import receive_a90_measured_coupled_fold_source_4f20805d as reader

section, roots, branch, radial = center.section, center.roots, center.branch, center.radial
fold, cp, require = center.fold, center.cp, center.require


def recover_center(a, p, tmp, setup):
    model, off, A, L, D, raw, rules = setup
    registration = center.physical.verified(a, p["producer_registration"])
    producer = center.physical.verified(a, [registration["producer_request"], registration["producer_request_sha256"]])
    require(all(radial.sha(a.base/n)==sha for n,sha in producer["operators"].items())
            and radial.sha(a.base/registration["archive_reader"])==registration["archive_reader_sha256"]
            and radial.sha(a.base/registration["producer_entry"])==registration["producer_sha256"],
            "The original source or registered archive reader differs")
    pair = center.physical.verified(a, registration["source_pair"])
    actual = center.physical.verified(a, p["measured_fold"])
    require(actual["producer"]["archive_sha256"] == registration["archive_sha256"]
            and actual["local_fold_h_mm"] is not None and set(actual["centers"]) == {"G3", "G5"},
            "Two actual positive-wall centers are required")
    cur = actual["centers"]["G5"]
    require(cur["npz_sha256"] == p["parent_state_sha256"] and cur["h_mm"] == actual["local_fold_h_mm"]
            and cur["source_blocks"] == 556 and cur["minimum_fixed_section_resolved"]
            and cur["physical_rank"]["fold_rank_resolved"]
            and cur["dk_dC_N_per_mm2"] > 0 and cur["dr_dh_N_per_mm"] != 0,
            "Different positive-wall source or unresolved radial turning point")
    archive = tmp / "original_coupled_fold.zip"
    reader.archived.archive_download(registration, archive)
    raw_state = Path(cur["state"])
    local = tmp / "center_input"
    index = raw_state.parent / "blocks" / "full_section" / "index.json"
    with ZipFile(archive) as z:
        require(reader.read(z, registration, producer, pair) == actual,
                "The registered coupled center differs from the original numerical archive")
        state_path = local / raw_state
        state_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.write_bytes(z.read(raw_state.as_posix()))
        head_payload = z.read(index.as_posix())
        head = json.loads(head_payload)
        idx = local / index
        idx.parent.mkdir(parents=True, exist_ok=True)
        idx.write_bytes(head_payload)
        require(radial.sha(idx) == cur["source"], "Different full fixed-section tangent index")
        for parts in head["members"].values():
            for part in parts:
                name = part["file"]
                require(name == part["sha256"] + ".npz" and Path(name).name == name, "Invalid source member")
                shard = idx.parent / name
                if not shard.exists():
                    shard.write_bytes(z.read((index.parent / name).as_posix()))
    archive.unlink()
    x, meta, evidence = cp.load_state(state_path, cur["npz_sha256"], fold.SCHEMA, a.plan_sha)
    fold.trusted_parent(meta)
    require(meta["x_sha256"] == cur["x_sha256"] == radial.digest(x) and meta["source_sha256"] == a.source_kernels
            and meta["axes"] == rules[5].meta and meta["fixed_section_D_sha256"] == radial.digest(D)
            and meta["one_mm_radial_lift_sha256"] == radial.digest(L[:, 0])
            and meta["profile_contract"] == actual["contract"], "Different wall, source, controls or frame")
    fold.wall(model, cur["h_mm"])
    provenance = branch.inputs.physical_witness(model, x, dict(m=meta, e=evidence),
                                                model._reference @ cp.reference_probes(model.size))
    state = dict(x=x, m=meta, sha=cur["npz_sha256"],
                 member=str(registration["run_id"])+"/"+registration["archive_name"]+"/"+cur["state"])
    w, vh, audit = center.responses(idx, state, setup)
    return actual, state, (w, vh), dict(original_field=provenance, source_tangent=audit)


def observation_at(a, setup, seed, source, contract, role, C, h, w, vh):
    model, off, A, L, D, raw, rules = setup
    dxh = (h - seed["m"]["h_mm"]) * vh
    old_C = seed["m"]["C_mm"]
    x = seed["x"] + dxh
    x = x + L @ ([old_C, 0.] - off - A @ x)
    incoming = dict(seed, x=x, w=w)
    # section.solve applies the previous relaxed radial lift for (C-old_C).
    stages = {}
    for order in (3, 5):
        state = a.solve_section(a, setup, source, contract, role, order, "section", incoming, C)
        if "m" not in state:
            return None, {"status":"fixed_section_unresolved", "order":order, "stage":state}
        stages[order] = state
        incoming = state
    measured = section.comparison(stages)
    predicted = dxh + (C - old_C) * w
    correction = stages[5]["x"] - seed["x"] - predicted
    H0 = model._reference
    distance = lambda d: float(np.sqrt(max(0., d @ (H0 @ d))))
    measured["parent"] = dict(checkpoint=seed["sha"], x_sha256=seed["m"]["x_sha256"], h_mm=seed["m"]["h_mm"],
                              C_mm=old_C, G3=stages[3]["m"]["parent"], G5=stages[5]["m"]["parent"])
    measured["predictor_and_correction_natural_norm"] = [distance(predicted), distance(correction)]
    length2 = float(predicted @ (H0 @ predicted))
    measured["oriented_increment_over_predictor"] = (float((stages[5]["x"]-seed["x"])@(H0@predicted)/length2)
                                           if length2>0 else None)
    return stages, measured


def radial_curvature_at(a, setup, source, role, order, state, w):
    """Two centered HVP differences from the current relaxed fixed-wall section."""
    model, off, A, L, D, raw, rules = setup
    q = radial.SplitQuadrature(model, rules[order], False)
    q.fold_output = a.out / "points" / role / ("G" + str(order))
    q.fold_source_contract = source
    q.fold_external, q.fold_coverage, q.fold_skipped_indices, q.fold_cost_log = {}, {}, [], []
    x = state["x"]
    step = .001 * model.natural_C

    def guard():
        if time.monotonic() >= a.deadline:
            raise TimeoutError("The actual fixed-wall curvature cursor was saved")

    def accumulate(acc, shell, j0, sign, block_index):
        for i, dC in enumerate((step, step / 2.)):
            plus = shell.hessian_action(x + dC * w)(w)
            minus = shell.hessian_action(x - dC * w)(w)
            acc["curvature"][i] += w @ (plus - minus) / (2. * dC)

    data, _ = tiles(q, "fixed_wall_k_C", x, (w, np.array([step])), {"curvature":np.zeros(2)}, guard, accumulate)
    coarse, half = map(float, data["curvature"])
    return dict(x_sha256=state["m"]["x_sha256"], step_C_mm=step, coarse=coarse, half=half,
                richardson=(4.*half-coarse)/3., source_blocks=q.fold_coverage)


def continue_minimum(a, setup, seed, vectors, source, contract, target_C, h, report, save):
    model, off, A, L, D, raw, rules = setup
    for i in range(1, 6):
        role = "force-minimum-" + str(i)
        stages, measured = observation_at(a, setup, seed, source, contract, role, target_C, h, *vectors)
        report["local_minimum_steps"].append(measured)
        save()
        if stages is None:
            return None
        derivatives = {}
        for order, state in stages.items():
            index = a.out / "points" / role / ("G"+str(order)) / "states" / "blocks" / "full_section" / "index.json"
            w, vh, audit = center.responses(index, state, setup)
            derivatives["G"+str(order)] = dict(k_C=radial_curvature_at(a, setup, source, role, order, state, w),
                                               archived_H_sha256=audit["H_sha256"])
            if order == 5:
                vectors = (w, vh)
        measured["local_curvature"] = derivatives
        slopes = [d["k_C"][key] for d in derivatives.values() for key in ("coarse", "half", "richardson")]
        if min(slopes) <= 0:
            measured["status"] = "positive_local_curvature_unresolved"
            save()
            return None
        offsets = []
        for label, item in measured["by_rule"].items():
            k = item["k_N_per_mm"]
            kC = derivatives[label]["k_C"]["richardson"]
            offsets.append((-k/kC, -.5*k*k/kC))
        measured["linear_position_and_quadratic_force_offsets"] = dict(zip(("G3","G5"), offsets))
        interval = measured["measured_force_interval_N"]
        sign = measured["measured_reaction_sign"]
        location = max(abs(p[0]) for p in offsets)
        change = max(abs(p[1]) for p in offsets)
        # Re-use the center solver's position resolution for choosing another point.
        # Report the actual signed force interval and the estimated location correction separately.
        if location <= .001 * model.natural_C and (sign == 0 or change < min(abs(z) for z in interval)):
            measured["status"] = "local_minimum_measured"
            save()
            return stages[5], measured, vectors
        shift = offsets[1][0]
        shift = np.clip(shift, -.03*model.natural_C, .03*model.natural_C)
        seed = stages[5]
        target_C = seed["m"]["C_mm"] + shift
    report["status"] = "local_minimum_uncertain_after_measured_corrections"
    save()
    return None


def travel_to_flank(a, setup, middle, vectors, source, contract, Cgoal, label, report, save):
    """Use the connected-root worker's original tangent, field norm and branch tests."""
    model = setup[0]
    current = dict(middle, w=vectors[0])
    sign = -1 if label == "lower_C" else 1
    target = Cgoal
    for i in range(1, 13):
        prev = current["m"]["C_mm"]
        step = float(np.clip(target-prev, -.03*model.natural_C, .03*model.natural_C))
        if not step or prev+step == prev:
            break
        new, detail = roots.travel(a, setup, current, source, contract, prev+step, i if sign<0 else 20+i)
        report["flank_steps"][label].append(detail)
        save()
        if new is None:
            return None
        link = detail["local_continuation"]
        accepted = link["oriented_actual_increment"]>0 and link["correction_to_predictor_ratio"]<=1.
        detail["continuation_accepted"] = accepted
        save()
        if not accepted:
            target = prev + step/2.
            continue
        measured = detail["measurement"]
        if measured["measured_reaction_sign"]==1 and measured["measured_slope_sign"]==sign:
            return measured
        current = new
        if (Cgoal-new["m"]["C_mm"])*sign>0:
            target=Cgoal
        else:
            extent=new["m"]["C_mm"]-middle["m"]["C_mm"]
            target=float(np.clip(middle["m"]["C_mm"]+1.35*extent, .38*model.natural_C,1.03*model.natural_C))
    return None


def run(a, p, tmp):
    require(all(radial.sha(a.base/n) == expected for n,expected in p["operators"].items()),
            "Changed physical section or source reader")
    side = p["side"]
    require(side in ("thinner","thicker"), "Unknown neighbor-wall case")
    contract = branch.nested.signature([a.request_sha, radial.sha(Path(__file__)), side, p["parent_state_sha256"]])
    branch.bound(branch.restore, __file__=__file__)(a,contract,tmp)
    radial.save(a.out/"identity.json",dict(contract=contract, request_sha256=a.request_sha))
    setup, reg = center.frame(a,p,tmp)
    model, off, A, L, D, raw, rules = setup
    parent, state, vectors, audit = recover_center(a,p,Path(tmp),setup)
    c = parent["centers"]["G5"]
    hf, Cf = c["h_mm"], c["C_mm"]
    target_h = p["target_h_mm"]
    dh = target_h-hf
    ratio = .99 if side=="thinner" else 1.01
    require(target_h>0 and target_h==ratio*hf and p["relative_wall"]==ratio,
            "Wrong side or wall relative to the actual measured center")
    expected_force = dh*c["dr_dh_N_per_mm"]
    initial_C = Cf - dh*c["dk_dh_N_per_mm2"]/c["dk_dC_N_per_mm2"]
    a.target_h_mm = target_h
    a.preferred_inner_read_target = 2e-11
    a.solve_section = branch.bound(roots.make_section_solver,adequate_section_read=center.section_read)()
    source = dict(study=contract, K=65, M=9, angle_deg=90, physical_h_mm=target_h, native_grid=raw,
                  source=a.source_kernels, fixed_section=radial.digest(D), radial_lift=radial.digest(L[:,0]))
    report = dict(contract=contract, parent=state["sha"], parent_source=parent["producer"], source=source,
                  parent_source_linear_h_envelope_mm=parent["local_source_linear_h_envelope_mm"], relative_wall=ratio,
                  target_h_mm=target_h, C_and_force_predictor=[initial_C,expected_force],
                  local_fold_h_mm=hf, measured_fold_source=p["measured_fold"], side=side,
                  original_reference_and_seed=audit, finite_space_registration=reg["reference_sha256"],
                  local_minimum_steps=[],flank_steps={"lower_C":[],"upper_C":[]},
                  global_minimum_certified=False, neighboring_displacement_space_comparison=None)
    dest = a.out/"measured_wall_side.json"
    def save():
        radial.save(dest,report)
    save()
    try:
        with center.at_wall(a,model,target_h,contract):
            result = continue_minimum(a,setup,state,vectors,source,contract,initial_C,target_h,report,save)
            if result is None:
                report.setdefault("status","local_minimum_unresolved")
                return
            middle, mid, vec = result
            report["minimum"] = {k:mid[k] for k in ("h_mm","C_mm","measured_force_interval_N",
                                                    "measured_reaction_sign","linear_position_and_quadratic_force_offsets")}
            sign = mid["measured_reaction_sign"]
            report["status"] = {1:"positive_measured_local_minimum",0:"reaction_sign_unresolved",
                                -1:"negative_measured_local_minimum"}[sign]
            save()
            if sign != -1:
                return
            gamma = mid["local_curvature"]["G5"]["k_C"]["richardson"]
            amplitude = np.sqrt(-2.*mid["by_rule"]["G5"]["relaxed_force_N"]/gamma)
            result = {}
            for name, direction in (("lower_C",-1),("upper_C",1)):
                target = float(np.clip(mid["C_mm"]+direction*1.35*amplitude,
                                       .38*model.natural_C,1.03*model.natural_C))
                flank = travel_to_flank(a,setup,middle,vec,source,contract,target,
                                        name,report,save)
                if flank is not None:
                    result[name] = {k:flank[k] for k in ("h_mm","C_mm","measured_force_interval_N","measured_slope_interval_N_per_mm")}
                report["positive_flanks"]=result
                save()
            if len(result)==2:
                report["status"]="connected_negative_minimum_and_two_measured_positive_flanks"
    finally:
        save()
        print(json.dumps(dict(side=side,target_h_mm=target_h,status=report.get("status","saved_partial"),
                              parent=state["sha"],minimum=report.get("minimum"),flanks=report.get("positive_flanks")),
                         allow_nan=False,separators=(",",":")),flush=True)


if __name__ == "__main__":
    branch.bound(branch.main,__file__=__file__,run=run)()
