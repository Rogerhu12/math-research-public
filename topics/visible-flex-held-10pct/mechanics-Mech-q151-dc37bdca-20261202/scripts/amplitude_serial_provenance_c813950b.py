"""Verify cumulative sealed native angle journals and select one leaf per physical trajectory."""
import csv
import json
from collections import defaultdict
from pathlib import Path

from amplitude_serial_small_epochs_c813950b import load_bytes, sha, source_epochs


def local_name(name):
    if not name or Path(name).name != name:
        raise ValueError(f"Unexpected sealed member name {name!r}")
    return name


def verified_json(path, expected):
    obj, actual = load_bytes(path)
    if actual != expected:
        raise ValueError(f"Sealed member digest mismatch: {path}")
    return obj


def expand_view(view):
    keys, hashes = view["columns"], view["hashes"]
    return [{(k[:-2] if k.endswith("_i") else k):
             (hashes[v] if v is not None and k.endswith("_i") else v)
             for k, v in zip(keys, row, strict=True)} for row in view["rows"]]


def natural_origins():
    file = Path(__file__).resolve().parents[1]/"results/amplitude_c813950b/natural_origin_pair_audit/states.csv"
    if not file.exists():
        return set()
    with file.open() as source:
        return {(r["producer_run_id"],r["state_sha256"],r["case"],r["level"]) for r in csv.DictReader(source)}


def read_seal(directory, manifest, origins):
    host = str(manifest["run_id"])
    verified = manifest["serial_sealed_segment"]
    if manifest["stage"] != "finish" or verified.get("status") != "sealed_bundle_verified_and_read_only":
        raise ValueError(f"Missing verified final serial seal in {directory}")
    seal_sha = verified["segment_sha256"]
    seal = verified_json(directory/"segment.json", seal_sha)
    if manifest["hashes"].get("segment.json") != seal_sha or str(seal["run_id"]) != host:
        raise ValueError(f"Serial host and segment disagree in {directory}")
    derived = verified["derived_files_sha256"]
    small_key = "post_seal/serial_native_accepted_small.json"
    small = verified_json(directory/small_key, derived[small_key])
    if (manifest["hashes"].get(small_key) != derived[small_key] or str(small["host_run_id"]) != host
            or small["protocol"] != "native_predecessor" or small["trajectory_fingerprint"] != seal["fingerprint"]):
        raise ValueError(f"Final native scalar view has the wrong host or trajectory in {directory}")
    if "rows" in small:
        scalar_rows = expand_view(small)
    else:
        scalar_rows = []
        for part in small["pieces"]:
            name = local_name(part["file"])
            key = "post_seal/"+name
            if derived.get(key) != part["sha256"] or manifest["hashes"].get(key) != part["sha256"]:
                raise ValueError(f"Missing final scalar piece {name}")
            piece = verified_json(directory/key, part["sha256"])
            scalar_rows.extend(expand_view(piece))
    # Pieces may be stored by angle interval; journal order governs the chronology.
    by_point = {(r["branch"],r["alpha_deg"]):r for r in scalar_rows}
    if len(by_point) != len(scalar_rows):
        raise ValueError(f"Duplicated canonical branch/angle in {directory}")
    docs = {}
    checkpoint = None
    for file, digest in small["source_files_sha256"].items():
        key = "out/"+local_name(file)
        if (seal["files_sha256"].get(key) != digest or manifest["hashes"].get(file) != digest
                or verified["source_files_sha256"].get(key) != digest):
            raise ValueError(f"Original sealed source mismatch for {file}")
        doc = verified_json(directory/file, digest)
        if file.endswith("_checkpoint.json"):
            if checkpoint is not None:
                raise ValueError("More than one canonical checkpoint")
            checkpoint = doc
            checkpoint_sha = digest
        elif file.endswith(("_forward.json","_reverse.json")):
            leg = doc["branch"]
            if (leg in docs or leg not in ("forward","reverse") or doc.get("continuation_scheme") != "native_predecessor"
                    or doc.get("native_polish_before_next_angle") is not True
                    or doc.get("native_polish_applied_after_compact_continuation") is not False):
                raise ValueError(f"Unrecognized serial canonical branch {file}")
            docs[leg] = (file,doc)
        else:
            raise ValueError(f"Unrecognized serial source {file}")
    if checkpoint is None or not docs:
        raise ValueError("Missing native checkpoint or canonical leg")
    steps = checkpoint["steps"]
    epochs, _ = source_epochs(checkpoint)
    if (len(steps) != len(scalar_rows) or len(steps) != seal["accepted_entries"]
            or steps[-1]["entry_sha256"] != seal["last_entry_sha256"] or
            checkpoint["fingerprint"] != seal["fingerprint"] or checkpoint["status"] != seal["status"]):
        raise ValueError(f"Sealed counts or last journal entry disagree in {directory}")
    for leg, (file, doc) in docs.items():
        if (doc["records"] != [s["record"] for s in steps if s["branch"]==leg]
                or doc["trajectory_fingerprint"] != seal["fingerprint"]
                or str(doc["run_id"]) != str(checkpoint["first_run_id"])
                or doc["source_commit"] != seal["numerical_source"]
                or doc.get("numerical_source_transitions",[]) != checkpoint.get("numerical_source_transitions",[])):
            raise ValueError(f"Canonical records differ from the sealed journal in {file}")
    fields, tangents, details = {}, {}, {}
    prior_state = prior_entry = prior_leg = None
    prior_readback = prior_tangent = (None,None)
    for i,(step, entry_source) in enumerate(zip(steps, epochs, strict=True)):
        leg, raw = step["branch"], step["record"]
        state = raw["state"]["sha256"]
        filename = raw["state"]["file"]
        parent = raw.get("parent_native_state_sha256")
        point = (leg,raw["alpha_deg"])
        scalar = by_point[point]
        native, audit = raw["native_readback"],raw["native_polish"]
        written = str(raw["entry_written_by_run_id"])
        current = (entry_source,written)
        entry = {"branch":leg,"record":raw,"parent_entry_sha256":prior_entry}
        normalized = json.dumps(entry, sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        if (not raw["accepted_step"] or step.get("entry_sha256") != sha(normalized)
                or step["parent_entry_sha256"] != prior_entry or (i and parent != prior_state)
                or scalar["state_sha256"] != state or scalar["parent_state_sha256"] != parent
                or native["state_sha256"] != state or audit["state_sha256"] != state
                or seal["files_sha256"].get("states/"+filename) != state
                or manifest["hashes"].get("states/"+filename) != state
                or scalar["entry_source_commit"] != entry_source or str(scalar["entry_written_by_run_id"]) != written):
            raise ValueError(f"Journal or coefficient identity mismatch at {host}/{point}")
        coefficient = (scalar["state_source_commit"],scalar["state_source_run_id"])
        readback = (scalar["readback_source_commit"],scalar["readback_source_run_id"])
        kind = scalar["readback_kind"]
        if raw.get("turnaround_alias"):
            if (prior_leg != "forward" or leg != "reverse" or raw["alpha_deg"] != 180
                    or steps[i-1]["record"]["alpha_deg"] != 180 or parent != state or readback != prior_readback
                    or coefficient != fields[state]):
                raise ValueError(f"Turnaround did not preserve the forward 180-degree field at {point}")
            tangent, tangent_kind = prior_tangent, "unchanged_at_turnaround"
        elif raw.get("predictor_kind") == "same_native_strict_zero_state":
            cert = raw["step_selection"]["strict_zero_alias"]
            if (parent != state or cert["state_sha256"] != state or not cert["arc"]["strict"]
                    or cert["arc"]["minimum_strict_margin_N"] <= 0 or not native.get("strict_zero_control_recomputed")
                    or not native.get("active_zero") or fields.get(state) != coefficient or readback != current):
                raise ValueError(f"Unverified strict boundary alias at {point}")
            if cert["hessian_loaded_by_native_reassembly"]:
                tangent, tangent_kind = current,"same_field_native_reassembly"
            else:
                if (written,state) not in tangents:
                    raise ValueError(f"No prior tangent in the same process for {point}")
                tangent, tangent_kind = tangents[(written,state)],"same_field_native_tangent_cache"
        elif raw.get("predictor_kind") == "external_already_verified_native_equilibrium":
            # An externally imported audit does not establish the producer of its tangent.
            tangent, tangent_kind = (None,None),"upstream_external_tangent_not_identified"
        else:
            if coefficient != current or readback != current:
                raise ValueError(f"Fresh state and entry sources differ at {point}")
            tangent, tangent_kind = current,"fresh_native_tangent"
        fields[state] = coefficient
        if tangent[0] is not None:
            tangents[(written,state)] = tangent
        origin = (i == 0 and parent is None and (small.get("trajectory_anchor") or {}).get("kind")=="natural_A" and raw["alpha_deg"]==0 and
                  (coefficient[1],state,small["case_id"],small["level"]) in origins)
        details[point] = dict(serial_host_run_id=host, serial_document_run_id=str(checkpoint["first_run_id"]),
            serial_raw_native_state_source_commit=raw.get("native_state_source_commit"),
            serial_coefficient_source_run_id=coefficient[1],serial_coefficient_source_commit=coefficient[0],
            serial_entry_source_run_id=written,serial_entry_source_commit=entry_source,
            serial_readback_source_run_id=readback[1],serial_readback_source_commit=readback[0],
            serial_readback_kind=kind,serial_tangent_source_run_id=tangent[1],serial_tangent_source_commit=tangent[0],
            serial_tangent_source_kind=tangent_kind,serial_journal_index=i,serial_entry_sha256=step["entry_sha256"],
            serial_parent_entry_sha256=prior_entry,serial_segment_sha256=seal_sha,serial_natural_origin_reference=origin)
        prior_state,prior_entry,prior_leg = state,step["entry_sha256"],leg
        prior_readback,prior_tangent = readback,tangent
    return dict(directory=directory,host=host,seal=seal,seal_sha=seal_sha,checkpoint=checkpoint,
                checkpoint_sha=checkpoint_sha,docs={leg:directory/file for leg,(file,_) in docs.items()},
                details=details,small=small,manifest_hashes=manifest["hashes"])

def verify_parent_binding(child, ancestor):
    """Match a seal's inline digest, or its certified parent ZIP receipt for a same-source continuation."""
    seal = child["seal"]
    if "parent_segment_sha256" in seal:
        return seal["parent_segment_sha256"] == ancestor["seal_sha"]
    if (seal["fingerprint"] != ancestor["seal"]["fingerprint"]
            or seal["numerical_source"] != ancestor["seal"]["numerical_source"]):
        return False
    name = "verified_parent_archive_" + ancestor["host"] + ".json"
    digest = seal["files_sha256"].get("out/" + name)
    if not digest or child["manifest_hashes"].get(name) != digest:
        return False
    receipt = verified_json(child["directory"] / name, digest)
    original = ancestor["seal"]
    last = ancestor["checkpoint"]["steps"][-1]
    return (receipt["status"] == "verified_original_parent_zip_before_native_step"
            and str(receipt["run_id"]) == ancestor["host"]
            and str(receipt["resuming_worker_run_id"]) == child["host"]
            and receipt["segment_sha256"] == ancestor["seal_sha"]
            and receipt["fingerprint"] == original["fingerprint"]
            and receipt["numerical_source"] == original["numerical_source"]
            and receipt["accepted_entries"] == original["accepted_entries"]
            and receipt["verified_members"] == len(original["files_sha256"])
            and receipt["last_entry_sha256"] == last["entry_sha256"]
            and receipt["last_state_sha256"] == last["record"]["state"]["sha256"])


def select_sealed(files, chosen_hosts=()):
    """Return requested canonical legs at the newest verified tip in each supplied lineage."""
    paths = [Path(p) for p in files]
    if len({p.resolve() for p in paths}) != len(paths):
        raise ValueError("Duplicate input path; supply each canonical receipt once")
    choices = list(map(str,chosen_hosts or ()))
    if len(set(choices)) != len(choices):
        raise ValueError("Repeated explicit serial leaf run")
    plain, locations, requested = [], {}, defaultdict(set)
    origins = natural_origins()
    for path in paths:
        if "_serial_" not in path.name or not path.name.endswith(("_forward.json","_reverse.json")):
            plain.append(path)
            continue
        manifest_path = path.parent/"run.json"
        manifest = json.loads(manifest_path.read_text()) if manifest_path.is_file() else {}
        if not manifest.get("serial_sealed_segment"):
            plain.append(path)
            continue
        host = str(manifest["run_id"])
        directory = path.parent
        if host in locations and locations[host].resolve()!=directory.resolve():
            raise ValueError(f"Two copies of serial host {host}")
        locations[host] = directory
        requested[host].add(path.name)
    bundles, lineages = {}, {}
    def bundle(host, directory):
        if host not in bundles:
            manifest = json.loads((directory/"run.json").read_text())
            if str(manifest["run_id"])!=host:
                raise ValueError(f"Wrong serial host in {directory}")
            bundles[host] = read_seal(directory,manifest,origins)
        return bundles[host]
    def ancestry(host):
        if host in lineages:
            return lineages[host]
        this = bundle(host,locations[host])
        chain = [host]
        while this["seal"].get("parent_run_id"):
            parent = str(this["seal"]["parent_run_id"])
            if parent in chain:
                raise ValueError("Cycle in sealed native segment parents")
            h = this["small"]
            directory = locations.get(parent, this["directory"].parent.parent/parent/
                                      f"serial-{h['case_id']}-{h['level']}-{parent}")
            locations.setdefault(parent,directory)
            ancestor = bundle(parent,directory)
            n = this["seal"]["prior_accepted"]
            prior_steps = ancestor["checkpoint"]["steps"]
            if (not verify_parent_binding(this, ancestor)
                    or this["seal"].get("parent_fingerprint")!=ancestor["seal"]["fingerprint"]
                    or n!=len(prior_steps) or this["checkpoint"]["steps"][:n]!=prior_steps
                    or this["seal"]["accepted_this_segment"]!=len(this["checkpoint"]["steps"])-n
                    or any(h[k]!=ancestor["small"][k] for k in ("case_id","level","frame","family_order","angle_step_deg"))):
                raise ValueError(f"Unverified cumulative predecessor boundary: {this['host']} / {parent}")
            if h["trajectory_fingerprint"] != ancestor["small"]["trajectory_fingerprint"]:
                changes = h.get("numerical_source_transitions",[])
                if not any(c["prior_accepted"]==n and str(c["parent_run_id"])==parent and
                           c["parent_segment_sha256"]==ancestor["seal_sha"] and
                           c["parent_journal_sha256"]==ancestor["checkpoint_sha"] and
                           c["prior_last_entry_sha256"]==prior_steps[-1]["entry_sha256"] and
                           c["prior_last_state_sha256"]==prior_steps[-1]["record"]["state"]["sha256"]
                           for c in changes):
                    raise ValueError(f"Undeclared serial source migration at {this['host']}")
            this = ancestor
            chain.append(parent)
        lineages[host] = chain
        return chain
    groups = defaultdict(set)
    for host in requested:
        lineage = ancestry(host)
        small = bundles[host]["small"]
        group = tuple(small[k] for k in ("case_id","level","frame","family_order","angle_step_deg"))
        groups[group].add(host)
    selected, used_choices = {}, set()
    for group, hosts in groups.items():
        parents = {p for h in hosts for p in lineages[h][1:]}
        tips = hosts - parents
        explicit = tips & set(choices)
        if len(explicit)>1 or (len(tips)>1 and len(explicit)!=1):
            raise ValueError(f"Forked native case {group}; select one available --serial-leaf-run from {sorted(tips)}")
        host = next(iter(explicit or tips))
        used_choices.update(explicit)
        latest = bundles[host]
        legs = set()
        for ancestor in lineages[host]:
            if ancestor not in requested:
                continue
            mapped = {file.name:leg for leg,file in bundles[ancestor]["docs"].items()}
            for name in requested[ancestor]:
                if name not in mapped:
                    raise ValueError(f"Requested file is not a verified canonical leg: {name}")
                legs.add(mapped[name])
        for leg in sorted(legs):
            file = latest["docs"][leg]
            selected[file.resolve()] = latest
            plain.append(file)
    unknown = set(choices)-used_choices
    if unknown:
        raise ValueError(f"Explicit native leaf not offered as a tip: {sorted(unknown)}")
    return plain, selected
