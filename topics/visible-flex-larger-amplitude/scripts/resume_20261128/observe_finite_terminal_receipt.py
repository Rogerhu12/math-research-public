"""Publish one original finite terminal receipt and one binding for each scientific input."""
import builtins
import hashlib
import json


IDENTITY_FIELDS = ("path","bytes","sha256","git_blob_sha")
CAPTURE_FIELDS = {"original_path","path","bytes","sha256","git_blob_sha"}


def source_bindings(value):
    declared = value.get("scientific_inputs",{})
    captured = value.get("actual_frozen_inputs")
    if captured is None:
        captured = {}
    rows = {}
    locations = {}
    exceptions = {}
    for key, original in declared.items():
        # The immutable request retains each original description. Keep one
        # entire source identity here for comparison against the actual file.
        rows[key] = {k:original[k] for k in IDENTITY_FIELDS if k in original}
        actual = captured.get(key)
        if actual is None:
            if key in captured:
                exceptions[key] = None
            continue
        expected_path = original.get("path")
        actual_path = actual.get("path")
        agrees = (set(actual)==CAPTURE_FIELDS and actual.get("original_path")==expected_path
                  and all(actual.get(k)==original.get(k) for k in ("bytes","sha256","git_blob_sha")))
        if agrees and isinstance(actual_path,str) and isinstance(expected_path,str):
            suffix = "/"+expected_path
            if actual_path.endswith(suffix):
                location = actual_path[:-len(suffix)]
                locations.setdefault(location,[]).append(key)
                continue
        exceptions[key] = actual
    for key, actual in captured.items():
        if key not in declared:
            exceptions[key] = actual
    result = {"declared_sources":rows,"actual_source_mapping_was_returned":"actual_frozen_inputs" in value,
              "matching_frozen_roles_by_worktree_root":locations}
    if "actual_frozen_inputs" in value and value["actual_frozen_inputs"] is None:
        result["actual_source_mapping_was_null"] = True
    if exceptions:
        result["other_observed_frozen_records"] = exceptions
    return result


def durable_measurements(records):
    """Headline arithmetic in git, with every additional finite value in the one Actions receipt."""
    from finite_conclusion_tables import table
    kept = dict(records)
    spec = {"measured_stage_values":{
                (a,b) for a in ("gram","curvature","normal_ball")
                for b in ("value","phase")} | {
                ("actual_finite_extrema",a,b) for a in ("gram","curvature","normal_ball","area")
                for b in ("value","phase")},
            "frozen_macro_lip_fields_measured_values":{
                (a,) for a in ("level","success","phase_count","sampled_sixjet_sha256",
                "maximum_gram","maximum_curvature","maximum_normal_chord","minimum_area",
                "maximum_position_difference","maximum_sixjet_difference",
                "maximum_gram_vs_finest_real_F0","failure")}}
    for name, requested in spec.items():
        if name not in records:
            continue
        src = records[name]
        select = {j:p for j,p in enumerate(src["column_paths"]) if tuple(p) in requested}
        rows = {}
        for i,label in enumerate(src["row_labels"]):
            pattern = src["presence_patterns"][src["row_presence_pattern"][i]]
            row = {}
            for j,path in select.items():
                present = (j in pattern["present"]) if "present" in pattern else (j not in pattern["absent"])
                if present:
                    node = row
                    for field in path[:-1]:
                        node = node.setdefault(field,{})
                    node[path[-1]] = src["values"][i][j]
            rows[label] = row
        kept[name] = table(rows)
    return kept


def install(runner, identities, collect):
    # The collector receives the original supervisor value. Only the public
    # record removes duplicate source identities after the numerical read.
    packet = {}
    printed = {}

    def public_print(*args, **kwargs):
        # The original supervisor can print its raw, locally retained conclusion
        # when it is small. Its file and hash still exist on the runner. The
        # terminal scientific readout here supplies the public conclusions.
        if len(args)==1 and isinstance(args[0],str) and args[0].startswith("{") and "\n" in args[0]:
            try:
                obj = json.loads(args[0])
            except ValueError:
                obj = {}
            if obj.get("terminal") is True and "actual_frozen_inputs" in obj and "scientific_summary" in obj:
                return
        return builtins.print(*args, **kwargs)

    def documents(value, note):
        return packet["documents"]

    def publish(value, note):
        records, files = collect(value,note)
        packet["documents"] = (records,files)
        original = source_bindings(value)
        clean = dict(value)
        clean.pop("scientific_inputs",None)
        clean.pop("actual_frozen_inputs",None)
        clean["complete_public_source_bindings"] = original
        if value.get("terminal") and value.get("phase")=="scientific-return":
            key = (value.get("source_commit"),value.get("run"),value.get("attempt"))
            if key not in printed:
                keys = ("run_number","run","attempt","source_commit","initial_readme_checked_commit",
                        "child_pid","child_started_utc","child_returned_utc","child_returncode",
                        "command_identity_sha256","request","actual_numeric_versions","stdout_stderr")
                receipt = {"event":"public-finite-science-terminal-receipt-v1",
                           "original_execution":{k:value[k] for k in keys if k in value},
                           "complete_public_source_bindings":original,
                           "finite_scientific_documents":records}
                raw = (json.dumps(receipt,ensure_ascii=False,allow_nan=False,sort_keys=True,
                                  separators=(",",":"))+"\n").encode()
                # Emit the single finite receipt once before any retry of the
                # repository publication. The numerical worker has returned.
                print(raw.decode(),end="",flush=True)
                printed[key] = {"event":receipt["event"],"bytes":len(raw),
                                "sha256":hashlib.sha256(raw).hexdigest()}
            clean["original_finite_terminal_receipt_in_actions_log"] = printed[key]
            # The whole single readout is already on this original Actions
            # run. Persist the original file identities, stage outcomes, frozen
            # labels and final whole-surface conclusions in the public note.
            durable = durable_measurements(records)
            durable["full_measured_tables_in_original_terminal_receipt"] = {
                "event":printed[key]["event"], "sha256":printed[key]["sha256"],
                "run_url":"https://github.com/"+runner.REPOSITORY+"/actions/runs/"+str(value["run"])}
            packet["documents"] = (durable,files)
        return identities.publish(clean,note)

    runner.print = public_print
    runner.scientific_documents = documents
    runner.publish = publish
