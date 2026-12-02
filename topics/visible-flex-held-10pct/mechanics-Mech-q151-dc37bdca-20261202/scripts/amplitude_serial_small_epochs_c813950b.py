"""Small scalar receipts for serial-native angle continuations; no field arrays are opened."""
import hashlib
import json
import os
from pathlib import Path
import tempfile


LIMIT = 99_000
COLUMNS = ("branch", "alpha_deg", "C_mm", "U_J", "Um_J", "Ub_J", "torque_Nmm", "radial_force_N",
           "orientation_dual_sqrt_Nmm", "orientation_kkt_dual_sqrt_Nmm", "orientation_kkt_pass",
           "active_zero", "critical_positive", "critical_negative", "critical_near_zero",
           "full_inertia_checked", "stable_computed_tangent", "native_stationarity_pass", "frame_proper",
           "rigid_orbit_rank", "accepted_step", "turnaround_alias", "state_sha256_i", "parent_state_sha256_i",
           "readback_polish_state_hash_match", "state_source_commit_i", "entry_written_by_run_id", "state_source_run_id",
           "entry_source_commit_i", "readback_source_commit_i", "readback_source_run_id", "readback_kind",
           "integration_sha256_i", "hessian_integration_sha256_i", "peak_grid_sha256_i", "configured_peak_sha256_i",
           "peak_search_performed")


def encode(value):
    return (json.dumps(value, ensure_ascii=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load_bytes(path):
    raw = path.read_bytes()
    return json.loads(raw), sha(raw)


def atomic(path, raw):
    if len(raw) >= LIMIT:
        raise ValueError("Scalar output exceeds the fixed small-file size")
    if path.is_file() and path.read_bytes() == raw:
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(raw)
    os.replace(tmp.name, path)


def compact(head, items):
    hashes, positions = [], {}
    def index(value):
        if value is None:
            return None
        if value not in positions:
            positions[value] = len(hashes)
            hashes.append(value)
        return positions[value]
    rows = []
    for values in items:
        rows.append([index(v) if k.endswith("_i") else v for k, v in zip(COLUMNS, values, strict=True)])
    return dict(head, columns=COLUMNS, hashes=hashes, rows=rows)


def source_epochs(journal):
    steps, recipe = journal["steps"], journal["recipe"]
    changes = journal.get("numerical_source_transitions", [])
    source, key = recipe["numerical_source_commit"], journal["fingerprint"]
    scripts = dict(recipe.get("script_sha256") or {})
    by_source = {source:dict(scripts)}
    entries = [source] * len(steps)
    upper = len(steps)
    for change in reversed(changes):
        count = change.get("prior_accepted")
        if (change.get("kind") != "explicit_native_phase_predictor_continuation" or
                type(count) is not int or not 0 < count <= upper or
                change.get("new_source") != source or change.get("new_fingerprint") != key):
            raise ValueError("Invalid serial numerical source transition")
        last = steps[count-1]
        if (last["entry_sha256"] != change.get("prior_last_entry_sha256") or
                last["record"]["state"]["sha256"] != change.get("prior_last_state_sha256") or
                not change.get("parent_run_id") or not change.get("parent_segment_sha256") or
                not change.get("parent_journal_sha256")):
            raise ValueError("Transition does not identify the archived predecessor boundary")
        for name, edit in change["changed_script_sha256"].items():
            if scripts.get(name) != edit["after"]:
                raise ValueError("Changed script differs from the numerical epoch")
            if edit["before"] is None:
                scripts.pop(name, None)
            else:
                scripts[name] = edit["before"]
        source, key, upper = change["old_source"], change["old_fingerprint"], count
        entries[:count] = [source] * count
        if by_source.setdefault(source,dict(scripts)) != scripts:
            raise ValueError("Conflicting script hashes for a numerical source")
    return entries, by_source


def summarize(out, case, level, run_id, label, mode):
    if mode != "cycle" or label != f"serial-{case}-{level}-{run_id}":
        return 0
    out = Path(out)
    snapshots = sorted(out.glob(f"{case}_{level}_serial_s*_checkpoint.json"))
    if not snapshots:
        return 0
    if len(snapshots) != 1:
        raise ValueError("Summary requires a single serial trajectory in the output directory")
    cp = snapshots[0]
    journal, cp_sha = load_bytes(cp)
    steps = journal["steps"]
    if not steps:
        return 0
    key = journal["fingerprint"]
    prefix = cp.name.removesuffix("_checkpoint.json")
    legs = {s["branch"] for s in steps}
    if not legs <= {"forward", "reverse"} or "_" + key[:12] != prefix[-13:]:
        raise ValueError("Unexpected serial checkpoint identity")
    sources = {cp.name: cp_sha}
    recipe = journal["recipe"]
    docs = {}
    entry_sources, epoch_scripts = source_epochs(journal)
    for leg in sorted(legs):
        path = out / (prefix + "_" + leg + ".json")
        if not path.exists():
            return 0  # The checkpoint is atomically written before the canonical receipts.
        doc, file_sha = load_bytes(path)
        if (doc.get("native_polish_before_next_angle") is not True or
                doc.get("native_polish_applied_after_compact_continuation") is not False or
                doc.get("continuation_scheme") != "native_predecessor" or doc.get("branch") != leg or
                doc.get("trajectory_fingerprint") != key or doc.get("case_id") != case or
                doc.get("level") != level or str(doc.get("run_id")) != str(journal["first_run_id"]) or
                doc.get("source_commit") != recipe.get("numerical_source_commit") or
                doc.get("numerical_source_transitions", []) != journal.get("numerical_source_transitions", [])):
            raise ValueError("Source is not this native-predecessor trajectory")
        records = doc.pop("records")
        if records != [s["record"] for s in steps if s["branch"] == leg] or doc["status"] != journal["status"]:
            return 0  # In-flight canonical writes; retain the previous complete snapshot.
        docs[leg] = doc
        sources[path.name] = file_sha

    values = []
    previous_state = previous_entry = previous_leg = None
    prior_readback = (None, None)
    state_origins = {}
    integration_axes, searched_peak_axes, configured_peak_axes = {}, {}, {}
    for step, entry_source in zip(steps, entry_sources, strict=True):
        leg, r = step["branch"], step["record"]
        doc = docs[leg]
        entry = dict(branch=leg, record=r, parent_entry_sha256=previous_entry)
        normalized = json.dumps(entry, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
        if step.get("entry_sha256") != sha(normalized) or step.get("parent_entry_sha256") != previous_entry:
            raise ValueError("Serial checkpoint entry chain mismatch")
        previous_entry = step["entry_sha256"]
        if r.get("accepted_step") is not True:
            raise ValueError("Unaccepted candidate appeared in the canonical step list")
        rb, audit = r.get("native_readback") or {}, r.get("native_polish") or {}
        inertia = audit.get("critical_tangent_inertia") or {}
        plan = rb.get("native_quadrature") or {}
        axes_used = [(rb.get("native_quadrature_identity"), plan.get("positive_axis_sha256"), integration_axes)]
        axes_used.append((plan.get("peak_rule_sha256"), plan.get("peak_axis_sha256"), configured_peak_axes))
        if rb.get("native_peak_search_performed") is True:
            axes_used.append((rb.get("native_peak_grid_identity"), plan.get("peak_axis_sha256"), searched_peak_axes))
        for grid, axes, registry in axes_used:
            if grid is not None and axes:
                signature = "\n".join(k + ":" + v for k, v in sorted(axes.items())).encode("ascii")
                if sha(signature) != grid or registry.setdefault(grid, axes) != axes:
                    raise ValueError("Observed grid identity differs from its axis byte digests")
        state = (r.get("state") or {}).get("sha256")
        parent = r.get("parent_native_state_sha256")
        if previous_state is not None and parent != previous_state:
            raise ValueError("Serial accepted-state predecessor mismatch")
        if previous_leg is not None and previous_leg != leg:
            if not (previous_leg == "forward" and leg == "reverse" and r.get("turnaround_alias") is True
                    and r.get("alpha_deg") == 180 and values[-1][1] == 180 and state == parent):
                raise ValueError("Unverified forward-to-reverse turnaround")
        if r.get("turnaround_alias") and not (previous_leg == "forward" and leg == "reverse"):
            raise ValueError("Turnaround alias outside the actual accepted direction transition")
        trio = (state, rb.get("state_sha256"), audit.get("state_sha256"))
        match = len(set(trio)) == 1 if all(trio) else None
        if match is False:
            raise ValueError("Serial state, readback and tangent refer to different coefficient hashes")
        written = r.get("entry_written_by_run_id")
        source, origin = r.get("native_state_source_commit"), written
        rb_source, rb_run = source, written
        kind = r.get("predictor_kind")
        if r.get("turnaround_alias"):
            source, origin = state_origins.get(state, (None, None))
            rb_source, rb_run = prior_readback
            readback_kind = "unchanged_at_turnaround"
        elif kind == "same_native_strict_zero_state":
            cert = (r.get("step_selection") or {}).get("strict_zero_alias") or {}
            if (not state or state != parent or cert.get("state_sha256") != state or
                    rb.get("strict_zero_control_recomputed") is not True or rb.get("active_zero") is not True):
                raise ValueError("Strict zero-amplitude alias does not identify its predecessor coefficients")
            source, origin = state_origins.get(state, (None, None))
            rb_source, rb_run = entry_source, written
            readback_kind = "strict_zero_angle_reactions_recomputed_on_predecessor_coefficients"
        elif kind == "external_already_verified_native_equilibrium":
            # The runner overwrites the anchor row's writer ID on import. The donor
            # receipt's first_run_id is not necessarily the field's actual producer.
            anchor = doc.get("anchor") or {}
            if not state or anchor.get("state_sha256") != state or parent != state:
                raise ValueError("External anchor and accepted coefficients differ")
            source, origin = r.get("coefficient_source_commit"), r.get("coefficient_source_run_id")
            if r.get("external_anchor_peak_readback") is True:
                rb_source, rb_run = entry_source, written
                readback_kind = "external_anchor_with_new_native_peak_readback"
            else:
                rb_source, rb_run = None, None
                readback_kind = "upstream_external_anchor_receipt"
        else:
            readback_kind = "fresh_native_state_readback"
        if (kind not in ("external_already_verified_native_equilibrium", "same_native_turnaround_state") and
                r.get("native_state_source_commit") is not None and r["native_state_source_commit"] != entry_source):
            raise ValueError("Accepted row differs from its declared numerical source epoch")
        if state:
            state_origins[state] = (source, origin)
        prior_readback = (rb_source, rb_run)
        values.append((leg, r.get("alpha_deg"), rb.get("control_C_mm"), rb.get("U_J"), rb.get("Um_J"),
                       rb.get("Ub_J"), rb.get("torque_Nmm"), rb.get("radial_force_N"),
                       rb.get("orientation_dual_residual"), rb.get("orientation_kkt_dual_residual"),
                       rb.get("orientation_kkt_pass"), rb.get("active_zero"), inertia.get("positive"),
                       inertia.get("negative"), inertia.get("near_zero"), inertia.get("full_inertia_checked"),
                       audit.get("stable_computed_tangent"), audit.get("native_stationarity_pass"),
                       r.get("frame_proper"), r.get("rigid_orbit_rank"), r["accepted_step"], r.get("turnaround_alias"),
                       state, parent, match, source, written, origin, entry_source, rb_source, rb_run, readback_kind,
                       rb.get("native_quadrature_identity"),
                       audit.get("hessian_quadrature_identity"), rb.get("native_peak_grid_identity"),
                       plan.get("peak_rule_sha256"), rb.get("native_peak_search_performed")))
        previous_state, previous_leg = state, leg
    doc = next(iter(docs.values()))
    head = dict(schema="q151.serial-native-scalar-table.v1", host_run_id=str(run_id),
                trajectory_first_run_id=str(journal["first_run_id"]), trajectory_fingerprint=key,
                source_commit=recipe.get("numerical_source_commit"), source_files_sha256=sources,
                input_sha256=recipe.get("input_sha256"), script_sha256=recipe.get("script_sha256"),
                parameter_sha256=recipe.get("parameter_sha256"), helper_sha256=sha(Path(__file__).read_bytes()),
                case_id=case, size=doc.get("size"), h_mm=doc.get("h_mm"), level=level,
                frame=(doc.get("mesh") or {}).get("frame"), family_order=(doc.get("mesh") or {}).get("family_order"),
                angle_step_deg=doc.get("angle_step_deg"), minimum_refined_step_deg=doc.get("minimum_refined_step_deg"),
                requested_direction=doc.get("requested_direction"), source_status=journal["status"],
                trajectory_anchor=doc.get("anchor"),
                accepted_steps=len(values), final_journal_entry_sha256=previous_entry,
                integration_axis_sha256_by_identity=integration_axes, searched_peak_axis_sha256_by_identity=searched_peak_axes,
                configured_peak_axis_sha256_by_identity=configured_peak_axes,
                protocol="native_predecessor", field_arrays_read=False,
                interpretation="Only writer-accepted native steps. Null is missing or inapplicable. Every _i column indexes the local hashes array. Configured peak identity describes the planned grid; peak_grid is populated only for observed searches. Coefficient producers are inherited across strict-zero and turnaround aliases. External anchor receipt provenance is retained when its coefficient producer is unavailable. Raw KKT and inertia flags refer to one discrete state; the table grants no spatial or angular convergence.")
    if journal.get("numerical_source_transitions"):
        head.update(numerical_source_transitions=journal["numerical_source_transitions"],
                    script_sha256_by_numerical_source=epoch_scripts)
    result = compact(head, values)
    target = out / "serial_native_accepted_small.json"
    raw = encode(result)
    if len(raw) < LIMIT:
        atomic(target, raw)
    else:
        # Very dense adapted paths can exceed one small file. Keep all accepted rows
        # in physical angle intervals and make their identity explicit in one index.
        pieces = []
        def by_interval(leg, lo, hi, group):
            body = encode(compact(dict(trajectory_fingerprint=key, direction=leg,
                                        interval_deg=[lo, hi]), group))
            if len(body) >= LIMIT:
                mid = (lo + hi) / 2
                left = [v for v in group if v[1] < mid]
                right = [v for v in group if v[1] >= mid]
                if not (lo < mid < hi) or (len(group) > 1 and group[0][1] == group[-1][1]):
                    raise ValueError("Cannot subdivide dense identical-angle states")
                if left:
                    by_interval(leg, lo, mid, left)
                if right:
                    by_interval(leg, mid, hi, right)
                return
            file = f"serial_native_{leg}_{lo:g}_{hi:g}_small.json"
            atomic(out / file, body)
            pieces.append(dict(file=file, direction=leg, interval_deg=[lo, hi],
                               accepted_steps=len(group), sha256=sha(body)))
        for leg in ("forward", "reverse"):
            g = [v for v in values if v[0] == leg]
            if g:
                by_interval(leg, 0, 180, g)
        atomic(target, encode(dict(head, pieces=pieces)))
    return len(values)
