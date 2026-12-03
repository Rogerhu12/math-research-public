"""Collect fixed-amplitude and orientation-controlled free-shell receipts.

Keep both continuations. The lowest sampled stable candidate at a target is
an envelope of sampled solutions, not a proof of a global minimum or a
continuous mechanical trajectory. All CSV values have units in their names.
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("U_J", "Um_J", "Ub_J", "mid_peak_pct", "face_peak_pct", "face_vm_MPa",
          "outer_peak_pct", "inner_peak_pct", "outer_vm_MPa", "inner_vm_MPa")
SOURCE = ("run_id", "source_commit", "script_sha256", "parameter_sha256", "input_sha256")
BRANCHES = ("fixed", "forward", "reverse")


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def emit_csv(folder, name, rows):
    if not rows:
        return None
    path = folder / (name + ".csv")
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in rows:
            writer.writerow({k:json.dumps(v, separators=(",", ":"), sort_keys=True)
                             if isinstance(v, (dict, list)) else v for k,v in r.items()})
    if path.stat().st_size > 1_000_000:
        compressed = path.with_suffix(".csv.gz")
        with path.open("rb") as src, compressed.open("wb") as dst:
            with gzip.GzipFile(fileobj=dst, mode="wb", mtime=0, filename="") as gz:
                shutil.copyfileobj(src, gz)
        path.unlink()
        return compressed
    return path


def mixed_native_source(doc, rec):
    """Bind a retry state to the original or newly corrected numerical run."""
    origin = rec.get("native_retry_origin")
    if doc.get("per_row_native_sources") is not True:
        if origin is not None:
            raise ValueError("Per-row retry origin lacks a mixed-source receipt declaration")
        return {}
    if not isinstance(origin, dict):
        raise ValueError("Mixed-source receipt lacks a per-row native origin")
    state = rec["state"]["sha256"]
    parent = origin.get("parent_state_sha256")
    if (not isinstance(parent, str) or len(parent) != 64 or
            any(c not in "0123456789abcdef" for c in parent)):
        raise ValueError("Invalid original state SHA in a retry row")
    parent_run_id = doc.get("parent_original_run_id")
    parent_commit = doc.get("parent_original_source")
    if not parent_run_id or not parent_commit or not doc.get("parent_receipt_sha256"):
        raise ValueError("Incomplete original receipt provenance")
    role = origin.get("role")
    if role == "reused_original_with_verified_npy_no_new_solve":
        if parent != state or rec.get("converged") is not True:
            raise ValueError("Reused native state differs from its accepted parent")
        source, run_id = parent_commit, parent_run_id
        scripts = doc["parent_original_sha256"]
        receipt_sha256 = doc["parent_receipt_sha256"]
    elif role == "corrected_from_original_failed_native_checkpoint":
        if rec["solver_state_before_native_polish"]["sha256"] != parent:
            raise ValueError("Native retry predictor differs from its failed parent")
        receipt_sha256 = origin.get("part_receipt_sha256")
        if (not isinstance(receipt_sha256, str) or len(receipt_sha256) != 64 or
                any(c not in "0123456789abcdef" for c in receipt_sha256)):
            raise ValueError("Invalid corrected-state part receipt SHA")
        source, run_id, scripts = doc["source_commit"], doc["run_id"], doc["script_sha256"]
    else:
        raise ValueError("Unrecognized mixed-source native row role")
    if origin.get("source_commit") != source or not scripts:
        raise ValueError("Native numerical source differs from its declared role")
    return dict(native_state_source_role=role, native_state_source_commit=source,
                native_state_source_run_id=str(run_id), native_state_source_script_sha256=scripts,
                native_state_source_receipt_sha256=receipt_sha256,
                native_state_parent_sha256=parent)


def load_runs(files, selected_frame=None, selected_cycle=None, serial_leaf_runs=()):
    from amplitude_serial_provenance_c813950b import select_sealed
    files, sealed_paths = select_sealed(files, serial_leaf_runs)
    frames = set()
    cycle_protocols = set()
    serial_trajectories = {}
    rows, receipts = [], {}
    identities = set()
    sources = json.loads((ROOT/"SOURCE_MANIFEST.json").read_text())["inputs"]
    expected_sha = {Path(k).name: v["sha256"] for k,v in sources.items()
                    if Path(k).name in ("tensor.npz", "cap-field.npz", "cartesian-cap-basis.npz")}
    for p in sorted(files):
        sealed = sealed_paths.get(p.resolve())
        doc = json.loads(p.read_text())
        if p.name.endswith("_native_polish.json") and doc.get("status") in ("native_correction_in_progress","native_correction_finished") and "records" not in doc:
            continue
        if p.name=="progress.json" and "last_output" in doc and "process_returncode" in doc:
            continue
        if p.name.endswith("_quadrature.json") and "quadrature_audit" in doc and "records" not in doc:
            continue
        if p.name=="readback_algorithm_audit.json" and "B_registered_rms" in doc and "orientation_KKT" in doc:
            continue
        if p.name=="run.json" and doc.get("stage") in ("start","progress","finish") and "hashes" in doc:
            continue
        if "records" not in doc and "readback" in p.name and "states" in doc and doc.get("status") in ("complete","incomplete"):
            continue
        mesh = doc.get("mesh", {})
        config = doc.get("parameters", {})
        # These two pilot runs predate explicit frame metadata. Their source
        # commits use the full-area Eckart frame; never infer later frames.
        frame = doc.get("frame",mesh.get("frame",config.get("frame")))
        if frame is None:
            if str(doc.get("run_id")) not in ("46917640095","46922258110"):
                raise ValueError(f"Missing physical body frame in {p}")
            frame = "area_eckart"
        if selected_frame is not None and frame!=selected_frame:
            continue
        frames.add(frame)
        if len(frames)>1:
            raise ValueError("Multiple body frames in the requested files; select --frame to keep control definitions consistent")
        family_order = int(doc.get("family_order",mesh.get("family_order",config.get("family_order",0))))
        serial = bool(doc.get("native_polish_before_next_angle",False))
        after = bool(doc.get("native_polish_applied_after_compact_continuation",False))
        if serial and (after or doc.get("branch") not in ("forward","reverse")):
            raise ValueError(f"Conflicting continuation methods in {p}")
        protocol = None
        if doc.get("branch") in ("forward","reverse"):
            protocol = "native_predecessor" if serial else "compact_predecessor"
            if selected_cycle is not None and protocol!=selected_cycle:
                continue
            cycle_protocols.add(protocol)
            if len(cycle_protocols)>1:
                raise ValueError("Multiple cycle predecessor methods; select --cycle-continuation")
        targets_complete = None
        if serial:
            trajectory = doc.get("trajectory_fingerprint")
            if not trajectory:
                raise ValueError(f"Serial receipt lacks trajectory fingerprint in {p}")
            case_key = (doc["size"],doc["h_mm"],frame,family_order,doc["level"],doc["angle_step_deg"])
            if serial_trajectories.setdefault(case_key,trajectory)!=trajectory:
                raise ValueError("Different serial trajectories within one case/level/step; collect each trajectory separately")
            nominal = doc.get("nominal_target_angles_deg")
            if nominal is not None:
                got = {round(r["alpha_deg"],9) for r in doc["records"] if r.get("accepted_step") is True}
                targets_complete = {round(a,9) for a in nominal}<=got
        src = {k:doc[k] for k in SOURCE}
        actual_sha = {Path(k).name:v for k,v in src["input_sha256"].items()}
        if any(actual_sha.get(k) != v for k,v in expected_sha.items()) or len(expected_sha) != 3:
            raise ValueError(f"Geometry source mismatch in {p}")
        original_scope = doc.get("support", "")
        if "six" not in original_scope.lower() or "no pointwise" not in original_scope.lower():
            raise ValueError(f"Unrecognized support in {p}: {original_scope!r}")
        source_host_id = sealed["host"] if sealed is not None else doc["run_id"]
        rid = f"{source_host_id}/{p.name}"
        if rid in receipts:
            raise ValueError(f"Duplicate receipt {rid}")
        raw_sha = digest(p)
        archive = p.parent/"run.json"
        archive_sha = None
        archive_hashes = {}
        if archive.is_file() and archive != p:
            manifest = json.loads(archive.read_text())
            if manifest.get("stage") in ("finish","progress") and str(manifest.get("run_id"))==str(source_host_id):
                if manifest["hashes"].get(p.name) != raw_sha:
                    raise ValueError(f"Cloud archive hash mismatch in {p}")
                archive_sha = digest(archive)
                archive_hashes = manifest["hashes"]
        receipts[rid] = dict(src, file=p.name, sha256=raw_sha, run_manifest_sha256=archive_sha, mesh=doc.get("mesh"),
                             support=original_scope, frame=frame, family_order=family_order, status=doc.get("status"),
                             cycle_continuation=protocol)
        if serial:
            receipts[rid]["serial_document_run_id"] = str(doc["run_id"])
            receipts[rid]["serial_host_run_id"] = sealed["host"] if sealed is not None else None
            receipts[rid]["serial_provenance_status"] = ("verified_sealed_leaf" if sealed is not None else
                                                       "unverified_or_unsealed_receipt")
            if sealed is not None:
                receipts[rid].update(serial_segment_sha256=sealed["seal_sha"],
                    serial_prior_accepted=sealed["seal"].get("prior_accepted",0),
                    serial_accepted_in_host_segment=sealed["seal"]["accepted_this_segment"])
        for extra in ("predecessor_receipts","compact_seed_source_commit","compact_seed_script_sha256",
                      "native_execution_source","native_part_sources","anchor","trajectory_fingerprint",
                      "requested_direction","nominal_target_angles_deg","minimum_refined_step_deg",
                      "per_row_native_sources","parent_original_run_id","parent_original_source","parent_original_sha256",
                      "parent_receipt_sha256","request_sha256","retry_manifest_sha256","new_execution_scope",
                      "numerical_source_transitions"):
            if extra in doc:
                receipts[rid][extra] = doc[extra]
        last_native_sha = None
        for rec in doc["records"]:
            r = {k:doc[k] for k in ("size", "h_mm", "branch", "level", "level_order")}
            r.update(rec)
            r.update(mixed_native_source(doc, rec))
            if ("frame" in r and r["frame"]!=frame) or ("family_order" in r and int(r["family_order"])!=family_order):
                raise ValueError(f"Per-state body frame or basis differs from run metadata in {p}")
            r.update(receipt_id=rid, run_id=doc["run_id"], frame=frame, family_order=family_order, cycle_continuation=protocol,
                     direction=doc.get("continuation_direction", ""), angle_step_deg=doc.get("angle_step_deg"))
            if serial:
                r["serial_provenance_status"] = receipts[rid]["serial_provenance_status"]
                r["serial_document_run_id"] = str(doc["run_id"])
                r["serial_raw_native_state_source_commit"] = rec.get("native_state_source_commit")
                if sealed is not None:
                    r.update(sealed["details"][(doc["branch"],rec["alpha_deg"])])
                r.update(trajectory_fingerprint=trajectory, requested_cycle_direction=doc.get("requested_direction"),
                         all_nominal_targets_present=targets_complete, cycle_status=doc.get("status"))
                step_detail = r.get("step_selection",{})
                r["actual_step_deg"] = (0. if r.get("turnaround_alias") else step_detail.get("advanced_angle_deg"))
            if r["branch"] not in BRANCHES:
                raise ValueError(f"Unknown branch in {rid}")
            identity = (point(r), r["direction"], r["level_order"])
            if identity in identities:
                raise ValueError(f"Duplicate physical point {identity}; select the intended receipts")
            identities.add(identity)
            native = r.pop("native_readback", None) or {}
            state = r.get("state", {})
            state_sha = state.get("sha256")
            if serial:
                parent = r.get("parent_native_state_sha256")
                if "parent_native_state_sha256" not in r or not isinstance(r.get("accepted_step"),bool):
                    raise ValueError(f"Missing serial predecessor or accepted-step field at {identity}")
                if parent is not None and (not isinstance(parent,str) or len(parent)!=64):
                    raise ValueError(f"Invalid serial predecessor SHA at {identity}")
                if last_native_sha is not None and parent!=last_native_sha:
                    raise ValueError(f"Serial native predecessor chain is broken at {identity}")
                if r.get("turnaround_alias") and (r["branch"]!="reverse" or parent!=state_sha):
                    raise ValueError(f"Reused turnaround does not match its native parent at {identity}")
                if r["accepted_step"]:
                    last_native_sha = state_sha
            if "state_sha256" in native and native["state_sha256"]!=state_sha:
                raise ValueError(f"Readback and solved field SHA differ at {identity}")
            if state and archive_hashes:
                archive_state = archive_hashes.get("states/"+state["file"])
                if archive_state is not None and archive_state!=state_sha:
                    raise ValueError(f"Cloud archive state SHA differs at {identity}")
            polish = r.pop("native_polish", None)
            r["native_polish_applied"] = serial or after
            if r["native_polish_applied"]!=bool(polish):
                raise ValueError(f"Inconsistent correction flags at {identity}")
            if polish:
                backup = r.get("solver_state_before_native_polish",{})
                backup_sha = backup.get("sha256","")
                if (len(state_sha or "")!=64 or native.get("state_sha256")!=state_sha
                    or polish.get("state_sha256")!=state_sha or len(backup_sha)!=64):
                    raise ValueError(f"Invalid corrected-state hash chain at {identity}")
                control = polish["controls"]
                kind = "fixed" if r["branch"]=="fixed" else "orientation"
                if control.get("kind")!=kind or abs(control["alpha_deg"]-r["alpha_deg"])>1e-9:
                    raise ValueError(f"Native correction control differs at {identity}")
                if "states/"+backup.get("file","") in archive_hashes and archive_hashes["states/"+backup["file"]]!=backup_sha:
                    raise ValueError(f"Source field hash differs from cloud archive at {identity}")
                tang = polish.get("critical_tangent_inertia") or {}
                matched_grid = (polish.get("hessian_native_gauss_order")==native.get("native_gauss_order")
                                and polish.get("hessian_native_n_angle")==native.get("n_angle"))
                identity_sha = native.get("native_quadrature_identity")
                if identity_sha:
                    matched_grid = (polish.get("hessian_quadrature_identity")==identity_sha)
                elif r["frame"]=="polar_caps":
                    matched_grid = False
                r.update(native_polish_state_sha256=state_sha, solver_seed_sha256=backup_sha,
                         native_polish_stationarity_pass=polish["native_stationarity_pass"],
                         native_hessian_stable=bool(polish.get("stable_computed_tangent") is True and matched_grid
                                                   and tang.get("negative")==0 and tang.get("near_zero")==0),
                         native_hessian_negative=tang.get("negative"),native_hessian_near_zero=tang.get("near_zero"),
                         native_polish_iterations=len(polish.get("history",[])))
            r["native_quadrature_identity"] = native.get("native_quadrature_identity")
            r["native_peak_grid_identity"] = native.get("native_peak_grid_identity")
            r["native_peak_search_performed"] = native.get("native_peak_search_performed")
            if "native_quadrature" in native:
                r["native_quadrature_rule"] = native["native_quadrature"]["rule"]
            r["native_fields"] = [k for k in FIELDS if k in native]
            for k in r["native_fields"]:
                if not polish:
                    r.setdefault("solver_"+k,r[k])
                r[k] = native[k]
            for k in ("projected_gradient_dual_norm","orientation_dual_residual","orientation_kkt_dual_residual",
                      "orientation_kkt_pass","complementarity_pass","ray_feasible","radial_force_N",
                      "gauge_only_dual_residual","gauge_only_stationary_at_tolerance","gauge_only_stationarity_tolerance",
                      "radial_force_tolerance_N","radial_compliance_mm_per_N","active_zero",
                      "B_registered_rms_mm","B_rms_roundoff_scale_mm","B_unregistered_rms_mm",
                      "B_alignment_rotation_det","B_registration_area_A_mm2","dU_dqx_N","dU_dqy_N",
                      "status","source_script_sha256","native_gauss_order","n_angle"):
                if k in native:
                    r["native_"+k] = native[k]
            if "dU_dqx_N" in native and "dU_dqy_N" in native:
                angle = math.radians(2*r["alpha_deg"])
                dx,dy = native["dU_dqx_N"],native["dU_dqy_N"]
                r.setdefault("solver_dU_dC_N",r["dU_dC_N"])
                r.setdefault("solver_torque_Nmm",r["torque_Nmm"])
                r["dU_dC_N"] = math.cos(angle)*dx + math.sin(angle)*dy
                r["torque_Nmm"] = 2*r["C_mm"]*(-math.sin(angle)*dx + math.cos(angle)*dy)
            if "torque_Nmm" in native:
                r.setdefault("solver_torque_Nmm",r["torque_Nmm"])
                r["torque_Nmm"] = native["torque_Nmm"]
                r["native_torque_scope"] = native.get("torque_scope",native.get("control_kind"))
            if "angular_reaction_N" in native:
                r["native_angular_reaction_N"] = native["angular_reaction_N"]
            for k in ("C_mm", "U_J", "Um_J", "Ub_J", "alpha_deg"):
                if not math.isfinite(r[k]):
                    raise ValueError(f"Nonfinite physical observation {k} at {identity}")
            r["Um_over_h_J_per_mm"] = r["Um_J"]/r["h_mm"]
            r["Ub_over_h3_J_per_mm3"] = r["Ub_J"]/r["h_mm"]**3
            # At fixed shape this is a partial derivative. It equals the
            # derivative of the relaxed energy only on a stationary smooth
            # branch with thickness-independent controls.
            r["fixed_shape_dU_dh_J_per_mm"] = (r["Um_J"]+3*r["Ub_J"])/r["h_mm"]
            if r["branch"]=="fixed" and stable(r) and native_stationary(r):
                r["fixed_C_envelope_derivative_candidate_J_per_mm"] = r["fixed_shape_dU_dh_J_per_mm"]
            if "state" in r:
                state = r.pop("state")
                r.update(state_file=state["file"], state_sha256=state["sha256"])
            rows.append(r)
    if not rows:
        raise ValueError("No relaxed solver records in the selected frame and input receipts")
    serial_rows = [r for r in rows if r.get("cycle_continuation")=="native_predecessor"]
    def cycle_key(r):
        return (r["size"],r["h_mm"],r["frame"],r["family_order"],r["level"],r["angle_step_deg"])
    turns = {cycle_key(r):r for r in serial_rows if r["branch"]=="forward" and
             abs(r["alpha_deg"]-180.)<=1e-9 and r.get("accepted_step") is True}
    for r in serial_rows:
        if r["branch"]!="reverse" or abs(r["alpha_deg"]-180.)>1e-9:
            continue
        # A stand-alone, externally anchored local reverse segment can begin
        # at 180. Its recorded anchor is not a forward-to-reverse turnaround.
        if (r.get("requested_cycle_direction")=="reverse" and not r.get("turnaround_alias") and
                receipts[r["receipt_id"]].get("anchor",{}).get("state_sha256")==r["state_sha256"]):
            continue
        forward = turns.get(cycle_key(r))
        if (r.get("turnaround_alias") is not True or forward is None or
                forward["state_sha256"]!=r["state_sha256"] or
                forward["state_sha256"]!=r.get("parent_native_state_sha256")):
            raise ValueError("Serial reverse turnaround must reuse the matched accepted forward 180-degree field")
        r["turnaround_forward_receipt_id"] = forward["receipt_id"]
    return rows, receipts


def point(r):
    fraction = round(r["fraction"], 10) if r["branch"]=="fixed" else None
    return (r["size"], r["h_mm"], r["branch"], r["angle_step_deg"], round(r["alpha_deg"], 10), fraction)


def proper_frame(r):
    if r["frame"]=="polar_caps":
        return r.get("frame_proper") is True and r.get("rigid_orbit_rank")==6
    return r.get("gauge_covariance_min_eig_mm2",-math.inf)>0.


def stationary(r):
    key = "projected_gradient_dual_norm" if r["branch"]=="fixed" else "orientation_dual_residual"
    return (r.get("converged") is True and r.get(key, math.inf) <= 2e-5
            and proper_frame(r))


def native_stationary(r):
    if not proper_frame(r) or (r.get("cycle_continuation")=="native_predecessor" and r.get("accepted_step") is not True):
        return False
    if r["branch"]=="fixed":
        return r.get("native_projected_gradient_dual_norm",math.inf)<=2e-5
    return (r.get("native_orientation_dual_residual",math.inf)<=2e-5 and
            r.get("native_orientation_kkt_pass") is True)


def stable(r):
    if r.get("native_polish_applied"):
        return native_stationary(r) and r["native_polish_stationarity_pass"] is True and r["native_hessian_stable"]
    field = "stable_fixed_C" if r["branch"]=="fixed" else "orientation_stable"
    return stationary(r) and r.get(field) is True


def floor_value(k, r, ref):
    # Numerical floor flags an unresolved relative difference; never grants acceptance.
    energy = ref * (r["h_mm"]/.6)**3
    amp = abs(r["C0_mm"])
    scale = {"U_J":energy, "Ub_J":energy, "Um_J":energy, "C_mm":amp,
             "torque_Nmm":1000*energy, "dU_dC_N":1000*energy/amp}.get(k, 1.)
    return 64 * sys.float_info.epsilon * scale


def compare(rows, ref):
    grouped, levels = defaultdict(dict), defaultdict(set)
    for r in rows:
        key = point(r) + (r["direction"],)
        grouped[key][r["level_order"]] = r
        levels[key[:4] + (r["direction"],)].add(r["level_order"])
    gates = []
    for key, group in grouped.items():
        available = sorted(levels[key[:4] + (key[-1],)])
        for order, r in group.items():
            i = available.index(order)
            prev = group.get(available[i-1]) if i else None
            r["spatial_check"] = "no_adjacent_point"
            if r["branch"]!="fixed":
                r["cycle_primary_spatial_check"] = "no_adjacent_point"
            if prev is None or order != available[i-1]+1:
                continue
            g = {k:r[k] for k in ("receipt_id", "branch", "direction", "level", "alpha_deg",
                                  "fraction", "size", "h_mm", "angle_step_deg")}
            g.update(frame=r["frame"],family_order=r["family_order"],previous_family_order=prev["family_order"],
                     previous_receipt_id=prev["receipt_id"], previous_level=prev["level"])
            metrics = FIELDS + ("torque_Nmm", "dU_dC_N" if key[2]=="fixed" else "C_mm")
            statuses = []
            same_readback_grid = all(prev.get("native_"+k) is not None and
                                     prev.get("native_"+k)==r.get("native_"+k)
                                     for k in ("native_gauss_order","n_angle"))
            if r["native_quadrature_identity"] or prev["native_quadrature_identity"] or r["frame"]=="polar_caps":
                same_readback_grid = bool(r["native_quadrature_identity"] and
                                          prev["native_quadrature_identity"]==r["native_quadrature_identity"])
            explicit_peaks = (r["native_peak_grid_identity"] or prev["native_peak_grid_identity"] or
                              r["native_peak_search_performed"] is not None or
                              prev["native_peak_search_performed"] is not None or r["frame"]=="polar_caps")
            same_peaks = (bool(r["native_peak_grid_identity"]) and
                          r["native_peak_grid_identity"]==prev["native_peak_grid_identity"] and
                          all(v["native_peak_search_performed"] is True for v in (prev,r))) if explicit_peaks else same_readback_grid
            g["same_native_peak_grid"] = same_peaks
            g["same_native_readback_grid"] = same_readback_grid
            for m in metrics:
                a,b = prev.get(m),r.get(m)
                if m!="C_mm":
                    # Keep compact-grid differences separate. The formal gate
                    # requires observations on a shared original-span grid.
                    coarse_solver = prev.get("solver_"+m,None if prev["native_polish_applied"] else a)
                    fine_solver = r.get("solver_"+m,None if r["native_polish_applied"] else b)
                    if coarse_solver is not None and fine_solver is not None:
                        if abs(fine_solver)>floor_value(m,r,ref):
                            g[m+"_solver_grid_relative_diag"] = abs(fine_solver-coarse_solver)/abs(fine_solver)
                    if m in FIELDS:
                        common = all(m in v["native_fields"] for v in (prev,r))
                    else:
                        common = all("native_dU_dqx_N" in v and "native_dU_dqy_N" in v for v in (prev,r))
                    if m=="torque_Nmm" and key[2]!="fixed":
                        common = common and prev.get("native_torque_scope")==r.get("native_torque_scope")
                    is_peak = m in FIELDS and m not in ("U_J","Um_J","Ub_J")
                    if not common or not same_readback_grid or (is_peak and not same_peaks):
                        status = "no_common_native_readback"
                        g[m+"_gate"] = status
                        statuses.append(status)
                        continue
                status = "missing"
                if a is not None and b is not None and math.isfinite(a) and math.isfinite(b):
                    g[m+"_abs_diff"] = abs(b-a)
                    if abs(b) <= floor_value(m, r, ref):
                        status = "near_zero"
                    else:
                        diff = abs(b-a)/abs(b)
                        g[m+"_relative_diff"] = diff
                        status = "pass" if diff <= (.01 if m in ("U_J","torque_Nmm") else .02) else "fail"
                g[m+"_gate"] = status
                statuses.append(status)
            g["both_stationary"] = all(stationary(v) for v in (r,prev))
            native_norm = "native_projected_gradient_dual_norm" if key[2]=="fixed" else "native_orientation_dual_residual"
            g["both_native_stationary"] = all(v.get(native_norm,math.inf)<=2e-5 for v in (r,prev))
            if key[2]!="fixed":
                g["both_native_stationary"] = g["both_native_stationary"] and all(
                    v.get("native_orientation_kkt_pass") is True for v in (r,prev))
            if key[2]=="fixed" and abs(r["fraction"])<1e-9:
                a = prev.get("native_B_registered_rms_mm")
                b = r.get("native_B_registered_rms_mm")
                g["B_registered_rms_gate"] = "unavailable"
                if not same_readback_grid:
                    g["B_registered_rms_gate"] = "no_common_native_readback"
                elif a is not None and b is not None:
                    uncertainty = max(v.get("native_B_rms_roundoff_scale_mm",0.) for v in (r,prev))
                    g["B_registered_rms_abs_diff_mm"] = abs(b-a)
                    if abs(b) <= max(uncertainty,64*sys.float_info.epsilon*r["C0_mm"]):
                        g["B_registered_rms_gate"] = "near_zero"
                    else:
                        rel = abs(b-a)/abs(b)
                        g["B_registered_rms_relative_diff"] = rel
                        g["B_registered_rms_gate"] = "pass" if rel<=.02 else "fail"
                r["B_registered_rms_gate"] = g["B_registered_rms_gate"]
            g["both_stable"] = all(stable(v) for v in (r,prev))
            g["both_native_readback"] = all(set(FIELDS)<=set(v["native_fields"]) for v in (r,prev))
            if not g["both_stationary"]:
                status = "not_stationary"
            elif not g["both_stable"]:
                status = "stability_unresolved"
            elif "fail" in statuses:
                status = "above_tolerance"
            elif not g["both_native_readback"] or not g["both_native_stationary"] or any(s!="pass" for s in statuses):
                status = "incomplete_or_near_zero"
            else:
                status = "observables_pass"
            if r["branch"]!="fixed":
                primary = [g[k+"_gate"] for k in ("C_mm","U_J","torque_Nmm")]
                primary_status = ("not_stationary" if not (g["both_stationary"] and g["both_native_stationary"]) else
                                  "stability_unresolved" if not g["both_stable"] else
                                  "above_tolerance" if "fail" in primary else
                                  "observables_pass" if same_readback_grid and all(v=="pass" for v in primary) else
                                  "incomplete_or_near_zero")
                r["cycle_primary_spatial_check"] = g["cycle_primary_spatial_check"] = primary_status
            r["spatial_check"] = g["spatial_check"] = status
            gates.append(g)
    return gates


def gate_summary(gates):
    """Count each observable separately and identify the actual worst matched pair."""
    result = {}
    for g in gates:
        metrics = [k[:-5] for k in g if k.endswith("_gate")]
        for k in metrics:
            key = (g["size"],g["h_mm"],g["branch"],g["direction"],g["angle_step_deg"],
                   g["previous_level"],g["level"],k)
            if key not in result:
                result[key] = dict(zip(("size","h_mm","branch","direction","angle_step_deg",
                                       "coarse_level","fine_level","observable"),key))
                result[key].update(total=0,passed=0,above_tolerance=0,near_zero=0,
                                   unavailable=0,both_native_stationary=0,matched_stable=0)
            summary = result[key]
            summary["frame"] = g["frame"]
            summary["fine_family_order"] = g["family_order"]
            summary["coarse_family_order"] = g["previous_family_order"]
            summary["total"] += 1
            bucket = {"pass":"passed","fail":"above_tolerance","near_zero":"near_zero"}.get(g[k+"_gate"],"unavailable")
            summary[bucket] += 1
            summary["both_native_stationary"] += int(g["both_native_stationary"])
            summary["matched_stable"] += int(g["both_stable"])
            rel = g.get(k+"_relative_diff")
            if rel is not None and rel>summary.get("max_relative_difference",-1.):
                summary.update(max_relative_difference=rel,at_alpha_deg=g["alpha_deg"],at_fraction=g["fraction"],
                               receipt_id=g["receipt_id"],previous_receipt_id=g["previous_receipt_id"])
    return list(result.values())


def select_candidates(rows):
    groups = defaultdict(list)
    for r in rows:
        r["selected_for_plot"] = r["branch"] != "fixed"
        if r["branch"]=="fixed":
            groups[(point(r),r["level_order"])].append(r)
    for group in groups.values():
        eligible = [r for r in group if stable(r)]
        stationary_only = [r for r in group if stationary(r)]
        native_eligible = [r for r in eligible if native_stationary(r)]
        selected = min(native_eligible or eligible or stationary_only or group, key=lambda r:r["U_J"])
        selected["selected_for_plot"] = True
        selected["selection"] = ("native_stationary_section_candidate" if native_eligible else
                                 "solver_grid_section_candidate" if eligible else
                                 "stationary_only" if stationary_only else "unresolved_seed")
        selected["candidate_count"] = len(group)


def curve_summary(rows, ref):
    groups = defaultdict(list)
    for r in rows:
        if r["branch"]=="fixed":
            k = (r["size"],r["h_mm"],r["alpha_deg"],r["level_order"])
            groups[k+(r["direction"],)].append(r)
            if r["selected_for_plot"]:
                groups[k+("sampled_envelope",)].append(r)
    curves = []
    for (size,h,alpha,order,direction), group in sorted(groups.items()):
        ordered = sorted(group, key=lambda r:-r["fraction"])
        first,last = ordered[0],ordered[-1]
        peak = max(ordered, key=lambda r:r["U_J"])
        full = abs(first["fraction"]-1.)<1e-9 and abs(last["fraction"])<1e-9
        out = dict(size=size,h_mm=h,alpha_deg=alpha,level=first["level"],level_order=order,
                   direction=direction,frame=first["frame"],family_order=first["family_order"],
                   large_lobe_escape_barrier_J=None,large_lobe_escape_over_prescribed_bending_barrier=None,
                   escape_barrier_reason=("The sampled envelope can switch continuations and has no verified adjacent saddle."
                                          if direction=="sampled_envelope" else
                                          "This path receipt has no verified connected large-lobe minimum and adjacent escape saddle."),
                   points=len(ordered),endpoints_present=full,
                   all_reported_solves_stationary=all(stationary(r) for r in ordered),
                   native_stationary_points=sum(native_stationary(r) for r in ordered),
                   all_stable=all(stable(r) for r in ordered),
                   all_spatial_checks_pass=all(r["spatial_check"]=="observables_pass" for r in ordered),
                   sampled_max_membrane_pct=max(r["mid_peak_pct"] for r in ordered),
                   sampled_max_surface_pct=max(r["face_peak_pct"] for r in ordered),
                   receipt_ids=sorted({r["receipt_id"] for r in ordered}))
        if full:
            dU = peak["U_J"] - first["U_J"]
            unit = ref*(h/.6)**3
            increments = [b["U_J"]-a["U_J"] for a,b in zip(ordered,ordered[1:])]
            # A rise above the initial endpoint and a rise out of a lower
            # intermediate well are different observables on sampled states.
            energy_roundoff = 64*sys.float_info.epsilon*max(abs(r["U_J"]) for r in ordered)
            rises = any(v>energy_roundoff for v in increments)
            falls = any(v<-energy_roundoff for v in increments)
            sampled_trend = ("both_rises_and_falls" if rises and falls else "rises" if rises
                             else "falls" if falls else "flat_at_machine_scale")
            low = first
            uphill = 0.
            from_fraction = to_fraction = None
            for obs in ordered[1:]:
                rise = obs["U_J"]-low["U_J"]
                if rise>uphill+energy_roundoff:
                    uphill,from_fraction,to_fraction = rise,low["fraction"],obs["fraction"]
                if obs["U_J"]<low["U_J"]:
                    low = obs
            free_stationary = last.get("native_gauge_only_stationary_at_tolerance")
            full_scope = ("not_stationary_at_native_tolerance" if free_stationary is False else
                          "stationary_requires_gauge_only_spectrum" if free_stationary is True else
                          "native_gauge_only_residual_unavailable")
            out.update(stability_scope="fixed (qx,qy) section; a free-amplitude classification is separate",
                       zero_amplitude_gauge_only_stationarity=full_scope,
                       zero_amplitude_gauge_only_classification=last.get("gauge_only_classification",full_scope),
                       zero_amplitude_gauge_only_negative=(last.get("gauge_only_tangent_inertia") or {}).get("negative"),
                       zero_amplitude_gauge_only_near_zero=(last.get("gauge_only_tangent_inertia") or {}).get("near_zero"),
                       zero_amplitude_gauge_only_native_dual=last.get("native_gauge_only_dual_residual"),
                       zero_amplitude_native_dU_dqx_N=last.get("native_dU_dqx_N"),
                       zero_amplitude_native_dU_dqy_N=last.get("native_dU_dqy_N"),
                       zero_amplitude_ray_native_radial_force_N=last.get("native_radial_force_N"),
                       zero_amplitude_B_registered_rms_mm=last.get("native_B_registered_rms_mm"),
                       zero_amplitude_B_rms_roundoff_scale_mm=last.get("native_B_rms_roundoff_scale_mm"),
                       zero_amplitude_B_distance_gate=last.get("B_registered_rms_gate","unavailable"),
                       sampled_climb_above_full_lobe_J=dU,
                       sampled_energy_trend_full_to_zero=sampled_trend,
                       largest_sampled_uphill_from_prior_low_J=uphill,
                       uphill_from_fraction=from_fraction,uphill_to_fraction=to_fraction,
                       climb_membrane_change_J=peak["Um_J"]-first["Um_J"],
                       climb_bending_change_J=peak["Ub_J"]-first["Ub_J"],
                       sampled_peak_fraction=peak["fraction"],
                       sampled_peak_C_mm=peak["C_mm"],sampled_peak_Um_J=peak["Um_J"],
                       sampled_peak_Ub_J=peak["Ub_J"],full_lobe_Um_J=first["Um_J"],full_lobe_Ub_J=first["Ub_J"],
                       zero_amplitude_U_J=last["U_J"],minimum_sampled_increment_J=min(increments),
                       maximum_sampled_increment_J=max(increments),prescribed_bending_barrier_J=unit,
                       sampled_full_amplitude_reference_climb_over_prescribed_bending_barrier=dU/unit)
        curves.append(out)
    return curves


def cycle_summary(rows):
    groups = defaultdict(lambda:defaultdict(dict))
    for r in rows:
        if r["branch"]!="fixed":
            k = (r["size"],r["h_mm"],r["level_order"],r["angle_step_deg"])
            groups[k][r["branch"]][r["alpha_deg"]] = r
    cycles = []
    for (s,h,o,step), group in sorted(groups.items()):
        f,b = group["forward"],group["reverse"]
        aa = sorted(f.keys() & b.keys())
        serial = any(r.get("cycle_continuation")=="native_predecessor" for r in (*f.values(),*b.values()))
        if serial:
            all_states = [*f.values(),*b.values()]
            complete = bool(f and b and set((0.,180.))<=set(aa) and
                            all(r.get("requested_cycle_direction")=="cycle" and
                                r.get("all_nominal_targets_present") is True and
                                r.get("cycle_status")=="complete_native_predecessor_sequence" for r in all_states))
        else:
            complete = bool(aa and f.keys()==b.keys() and aa[0]==0 and aa[-1]==180 and
                            all(abs((v-u)-step)<=1e-9 for u,v in zip(aa,aa[1:])))
        out = dict(size=s,h_mm=h,level_order=o,angle_step_deg=step,common_angles=len(aa),
                   complete_loop=complete,forward_points=len(f),reverse_points=len(b))
        representative = next(iter(f.values()),None) or next(iter(b.values()))
        out.update(frame=representative["frame"],family_order=representative["family_order"],
                   cycle_continuation=representative.get("cycle_continuation"))
        if aa:
            both = [*f.values(),*b.values()]
            out.update(stability_scope="imposed azimuthal ray including C>=0; both Fourier components are not released",
                       receipt_ids=sorted({x["receipt_id"] for x in both}),
                       all_reported_solves_stationary=all(stationary(x) for x in both),
                       native_stationary_points=sum(native_stationary(x) for x in both),
                       all_stable=all(stable(x) for x in both),
                       all_spatial_checks_pass=all(x["spatial_check"]=="observables_pass" for x in both),
                       all_primary_spatial_checks_pass=all(x.get("cycle_primary_spatial_check")=="observables_pass" for x in both),
                       forward_angles_deg=sorted(f),reverse_angles_deg=sorted(b,reverse=True))
            for key in ("C_mm","U_J","torque_Nmm"):
                out["max_abs_forward_reverse_diff_"+key] = max(abs(f[a][key]-b[a][key]) for a in aa)
            if complete:
                work = 0.
                for sign,branch in ((1.,f),(-1.,b)):
                    grid = sorted(branch)
                    work += sign*sum(.5*(branch[u]["torque_Nmm"]+branch[v]["torque_Nmm"])*
                                     math.radians(v-u)/1000 for u,v in zip(grid,grid[1:]))
                out["sampled_loop_work_J"] = work
        cycles.append(out)
    return cycles


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runs",type=Path,nargs="+",required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--frame",help="Only collect this physical body frame, e.g. polar_caps or area_eckart")
    p.add_argument("--cycle-continuation",choices=("compact_predecessor","native_predecessor"),
                   help="Select one method if both serial-native and compact-predecessor cycles are present")
    p.add_argument("--serial-leaf-run", action="append", default=[],
                   help="Choose a sealed native host run when the supplied case has multiple terminal branches; "
                        "repeat for other ambiguous cases")
    a = p.parse_args()
    reference = ROOT/"results/engineering_summary.json"
    ref = json.loads(reference.read_text())["fine"]["models"]["q151"]["bending_max_J"]
    rows, receipts = load_runs(a.runs,a.frame,a.cycle_continuation,a.serial_leaf_run)
    gates = compare(rows, ref)
    select_candidates(rows)
    curves,cycles = curve_summary(rows,ref),cycle_summary(rows)
    groups = {"amplitude_records":rows, "amplitude_adjacent":gates, "amplitude_curves":curves,
              "amplitude_cycles":cycles,"amplitude_gate_summary":gate_summary(gates)}
    a.out.mkdir(parents=True, exist_ok=True)
    outputs = [emit_csv(a.out,name,values) for name,values in groups.items()]
    sizes = [("H150",h) for h in (.1,.2,.4,.6,.8)]+[("D150",.6)]
    wanted = {(s,h,alpha) for s,h in sizes for alpha in (0,30,45,60,90)}
    envelopes = [c for c in curves if c["direction"]=="sampled_envelope" and c["endpoints_present"]]
    done = {(c["size"],c["h_mm"],c["alpha_deg"]) for c in envelopes}
    data = dict(run_sources=receipts,records=len(rows),frame=rows[0]["frame"],collector_sha256=digest(__file__),
                outputs_sha256={v.name:digest(v) for v in outputs if v},
                reference_file="results/engineering_summary.json",reference_sha256=digest(reference),
                thickness_derivative_scope="(Um+3Ub)/h is the partial derivative at the reported shape. The fixed-C envelope derivative candidate requires native stationarity at this point and a common smooth stable branch with unchanged physical C and alpha across h. Differences spanning branch changes or jumps are not validation.",
                prescribed_bending_barrier_H150_h06_J=ref,
                gates={"U_and_torque":.01,"other_observables":.02,"dual_residual_sqrt_Nmm":2e-5,
                       "near_zero":"64 machine eps times physical scale; unresolved, no automatic pass"},
                evidence={"1_fixed_paths":{"required_size_h_angle":len(wanted),"endpoints_sampled":len(wanted & done),
                          "missing":sorted(wanted-done),"near_zero_classification_requires":"directional derivatives and constrained inertia"},
                          "2_critical_h":"Requires free-amplitude stability change and a refined thickness bracket; no extrapolation from fixed-shape factors.",
                          "3_return_sweep":{"H150_thicknesses_with_complete_loop":sorted({c["h_mm"] for c in cycles if c["size"]=="H150" and c["complete_loop"]}),
                          "limitation":"A loop-work estimate also requires angular refinement before physical interpretation."},
                          "4_thickness_ratios":{"sampled_full_amplitude_reference_climb":"Maximum sampled E minus E at the relaxed full-amplitude endpoint, divided by the prescribed-family bending barrier at the same thickness.",
                          "largest_sampled_uphill_from_prior_low":"Largest E(later)-E(earlier) in decreasing C order; the two states need not be neighboring stationary extrema.",
                          "large_lobe_escape_barrier":{"value_J":None,"ratio":None,"reason":"Path samples supply no verified pair consisting of a connected large-lobe minimum and its adjacent escape saddle at the same thickness and orientation."}},
                          "5_support":"Report sections 3 and 4.1 distinguish prescribed hand-held drive and hard-clamped patches."},
                scope="Both seed continuations remain in the tables. Their lower sampled stable envelope does not certify a global minimum, a continuous branch, a continuum energy barrier, a critical h, or hysteresis.")
    (a.out/"amplitude_summary.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
