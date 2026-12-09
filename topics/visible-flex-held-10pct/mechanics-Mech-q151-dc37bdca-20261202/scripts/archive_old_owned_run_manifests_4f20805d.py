"""Move old owned large run-manifest bodies out of main, retaining exact Git recovery."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess

SESSION = "Mech-q151-4f20805d-20261202"
REGISTRY = "results/source_receipts/archived_run_manifest_bodies_4f20805d.json"
SOURCE_KEY = "engineering_archived_run_manifests_4f20805d"
CUTOFF = 47_483_000_000
MIN_BODY_BYTES = 1000
PATTERN = re.compile(r"^results/runs/([0-9]+)/extension-[0-9]+-[A-Za-z0-9_.-]+/run\.json$")

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def dump(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def encode_registry(document):
    return (json.dumps(document, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")

def source_manifest_value_span(text, wanted):
    """Find one exact root key by JSON grammar, independently of indentation."""
    decoder = json.JSONDecoder()

    def whitespace(i):
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        return i

    i = whitespace(0)
    if text[i:i+1] != "{":
        raise ValueError("The source manifest must be an object")
    i = whitespace(i+1)
    found = None
    while text[i:i+1] != "}":
        key_start = i
        key, i = decoder.raw_decode(text, i)
        i = whitespace(i)
        if not isinstance(key, str) or text[i:i+1] != ":":
            raise ValueError("Invalid source-manifest root member")
        start = whitespace(i+1)
        _, end = decoder.raw_decode(text, start)
        if key == wanted:
            if found is not None:
                raise ValueError("Ambiguous source-manifest root key")
            found = (key_start, start, end)
        i = whitespace(end)
        if text[i:i+1] == "}":
            break
        if text[i:i+1] != ",":
            raise ValueError("Invalid source-manifest root separator")
        i = whitespace(i+1)
    return found


def compact_source_manifest_bytes(raw):
    """Remove layout whitespace while retaining all original JSON token bytes."""
    before = json.loads(raw)
    packed = bytearray()
    quoted = escaped = False
    for value in raw:
        if quoted:
            packed.append(value)
            if escaped:
                escaped = False
            elif value == 92:
                escaped = True
            elif value == 34:
                quoted = False
        elif value == 34:
            quoted = True
            packed.append(value)
        elif value not in (32, 9, 13, 10):
            packed.append(value)
    if quoted or escaped:
        raise ValueError("Unterminated source-manifest string")
    text = bytes(packed).decode("utf-8")
    # Old already-running publishers still locate this exact root-key marker.
    key = "engineering_archived_run_manifests_4f20805d"
    span = source_manifest_value_span(text, key)
    if span is not None:
        at = span[0]
        if not text.startswith(json.dumps(key) + ":", at):
            raise ValueError("Different literal legacy source-manifest root key")
        text = text[:at] + "\n  " + text[at:]
    result = (text + "\n").encode("utf-8")
    if json.loads(result) != before:
        raise ValueError("Source-manifest whitespace edit changed a value")
    return result


def tree(root, revision, task_relative):
    records = {}
    raw = git(root, "ls-tree", "-r", "-l", "-z", "--full-tree", revision, "--", task_relative)
    for row in raw.split(b"\0"):
        if not row:
            continue
        header, name = row.split(b"\t", 1)
        mode, kind, oid, count = header.split()
        full = name.decode("utf-8")
        if kind != b"blob" or not full.startswith(task_relative + "/"):
            continue
        records[full[len(task_relative)+1:]] = dict(mode=mode.decode(), git_blob=oid.decode(), bytes=int(count))
    return records

def registry_document(records):
    return dict(schema="q151-exact-git-manifest-recovery-v1", owner_session=SESSION,
        restore_script="scripts/restore_archived_run_manifests_4f20805d.py",
        scope="Only old large run-manifest bodies from this engineering session; immutable Git objects retain every original byte.",
        files=[records[name] for name in sorted(records)])

def select(task, root, out):
    relative = task.relative_to(root).as_posix()
    source = git(root, "rev-parse", "HEAD").decode().strip()
    all_files = tree(root, source, relative)
    total = sum(row["bytes"] for row in all_files.values())
    candidates = []
    for name, record in all_files.items():
        match = PATTERN.fullmatch(name)
        if not match or int(match.group(1)) >= CUTOFF or record["mode"] != "100644" or record["bytes"] < MIN_BODY_BYTES:
            continue
        data = (task/name).read_bytes()
        oid = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if len(data) != record["bytes"] or oid != record["git_blob"]:
            raise ValueError("Changed source body: " + name)
        value = json.loads(data)
        script = (value.get("job") or {}).get("script") or ""
        if not isinstance(script, str):
            continue
        if not (script.endswith("_4f20805d.py") or script.endswith("_4f20805d.mjs")):
            continue
        candidates.append(dict(path=name, bytes=len(data), sha256=digest(data), git_blob=oid,
                               source_commit=source, producer_script=script))
    candidates.sort(key=lambda row: (-row["bytes"], row["path"]))
    registry_path = task/REGISTRY
    existing = json.loads(registry_path.read_bytes()) if registry_path.exists() else dict(files=[])
    recovery_records = {row["path"]: row for row in existing["files"]}
    selected, removed = [], 0
    for item in candidates:
        trial = selected + [item]
        next_records = dict(recovery_records)
        next_records.setdefault(item["path"], item)
        if len(dump(dict(files=trial))) > 90000 or len(encode_registry(registry_document(next_records))) >= 1000000:
            break
        selected = trial
        recovery_records = next_records
        removed += item["bytes"]
        if total - removed <= 170000000:
            break
    plan = dict(schema="q151-old-owned-run-manifest-storage-v1", owner_session=SESSION,
        source_commit=source, task=relative,
        root_README_git_blob=git(root, "rev-parse", "HEAD:README.md").decode().strip(),
        created_at_UTC=datetime.now(timezone.utc).isoformat(),
        selection=dict(run_id_less_than=CUTOFF, minimum_body_bytes=MIN_BODY_BYTES,
                       only_own_script_suffix=True, only_run_json=True),
        tracked_total_before_bytes=total, selected_body_bytes=removed,
        expected_total_without_registry_bytes=total-removed,
        selected_count=len(selected), eligible_count=len(candidates), files=selected,
        recovery="Restore exact tracked bodies from source_commit; no shell calculation is repeated.",
        excluded="All point results, numerical CSV files, figures, source scripts, parameter files, accepted report text and other sessions remain outside this selection.")
    out.mkdir(parents=True, exist_ok=True)
    (out/"archival_plan.json").write_bytes(dump(plan))
    (out/"archival_summary.json").write_bytes(dump({k: plan[k] for k in (
        "schema", "owner_session", "source_commit", "tracked_total_before_bytes",
        "selected_body_bytes", "expected_total_without_registry_bytes", "selected_count", "eligible_count")}))
    print(json.dumps(dict(selected_count=len(selected), removed_bytes=removed, expected_bytes=total-removed)))

def store_recovery_registry(task, root, records, remove):
    relative = task.relative_to(root).as_posix()
    registry_path = task/REGISTRY
    registry = registry_document(records)
    encoded = encode_registry(registry)
    if len(encoded) >= 1000000:
        raise ValueError("Recovery index exceeded one megabyte")
    source_path = task/"SOURCE_MANIFEST.json"
    text = source_path.read_text(encoding="utf-8")
    old_doc = json.loads(text)
    reference = dict(owner_session=SESSION, registry=REGISTRY, registry_sha256=digest(encoded),
                     original_body_count=len(records), restore_script=registry["restore_script"],
                     preserves_original_bytes=True, recalculation_required=False)
    if SOURCE_KEY in old_doc:
        _, start, end = source_manifest_value_span(text, SOURCE_KEY)
        replacement = json.dumps(reference, ensure_ascii=False, indent=2).replace("\n", "\n  ")
        updated = text[:start] + replacement + text[end:]
    else:
        body = text.rstrip()
        insertion = json.dumps({SOURCE_KEY: reference}, ensure_ascii=False, indent=2)[2:-2]
        updated = body[:-1].rstrip() + ",\n" + insertion + "\n}\n"
    new_doc = json.loads(updated)
    if any(new_doc.get(key) != value for key, value in old_doc.items() if key != SOURCE_KEY):
        raise ValueError("Unrelated source metadata changed")
    updated = compact_source_manifest_bytes(updated.encode("utf-8")).decode("utf-8")
    if len(updated.encode("utf-8")) >= 1000000:
        raise ValueError("Source metadata cannot fit without changing its values")
    if remove:
        subprocess.check_call(["git", "rm", "--", *remove], cwd=root)
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_bytes(encoded)
    source_path.write_text(updated, encoding="utf-8")
    subprocess.check_call(["git", "add", "--", relative+"/"+REGISTRY, relative+"/SOURCE_MANIFEST.json"], cwd=root)
    return encoded, updated

def apply(task, root, plan_path, status):
    plan_data = plan_path.read_bytes()
    plan = json.loads(plan_data)
    relative = task.relative_to(root).as_posix()
    if plan["schema"] != "q151-old-owned-run-manifest-storage-v1" or plan["owner_session"] != SESSION or plan["task"] != relative:
        raise ValueError("Different storage request")
    if git(root, "rev-parse", "HEAD:README.md").decode().strip() != plan["root_README_git_blob"]:
        raise ValueError("Root rules changed; read the actual diff before applying this request")
    run_path = plan_path.parents[1]/"run.json"
    run = json.loads(run_path.read_bytes())
    if run["outputs"]["archival_plan.json"]["sha256"] != digest(plan_data):
        raise ValueError("Changed recorded storage plan")
    current = tree(root, "HEAD", relative)
    registry_path = task/REGISTRY
    existing = json.loads(registry_path.read_bytes()) if registry_path.exists() else dict(files=[])
    records = {row["path"]: row for row in existing["files"]}
    remove = []
    removed = 0
    for item in plan["files"]:
        name = item["path"]
        match = PATTERN.fullmatch(name)
        if (not match or int(match.group(1)) >= CUTOFF or item["bytes"] < MIN_BODY_BYTES
            or item["source_commit"] != plan["source_commit"]
            or not item["producer_script"].endswith(("_4f20805d.py", "_4f20805d.mjs"))):
            raise ValueError("Out-of-scope manifest selection")
        old = records.get(name)
        if old and any(old[key] != item[key] for key in ("bytes", "sha256", "git_blob")):
            raise ValueError("Conflicting previous recovery record")
        present = current.get(name)
        if present:
            if present["git_blob"] != item["git_blob"] or present["bytes"] != item["bytes"]:
                raise ValueError("Upstream changed a selected manifest: " + name)
            data = (task/name).read_bytes()
            if len(data) != item["bytes"] or digest(data) != item["sha256"]:
                raise ValueError("Working body differs from original: " + name)
            remove.append(relative + "/" + name)
            removed += item["bytes"]
        records.setdefault(name, item)
    encoded, updated = store_recovery_registry(task, root, records, remove)
    staged = git(root, "write-tree").decode().strip()
    after = sum(row["bytes"] for row in tree(root, staged, relative).values())
    status.parent.mkdir(parents=True, exist_ok=True)
    status.write_bytes(dump(dict(schema="q151-applied-manifest-storage-v1",
        plan_sha256=digest(plan_data), source_commit=plan["source_commit"],
        actual_latest_base=git(root, "rev-parse", "HEAD").decode().strip(),
        removed_now_count=len(remove), removed_now_bytes=removed,
        registered_original_bodies=len(records), registry_bytes=len(encoded), registry_sha256=digest(encoded),
        staged_tree=staged, staged_directory_bytes_before_final_small_publication=after,
        existing_directory_limit_bytes=200000000, within_existing_limit=after < 200000000,
        numerical_recomputations=0, source_manifest_bytes=len(updated.encode("utf-8")),
        source_manifest_original_values_preserved=True)))
    print(json.dumps(dict(removed_now=len(remove), staged_bytes=after, exact_recovery_records=len(records))))

def compact_publication(task, root, source, receipts):
    """Retain a numerical receipt while recovering old run manifests from the published parent."""
    relative = task.relative_to(root).as_posix()
    target = receipts.resolve().relative_to(task).as_posix() + "/run.json"
    if not PATTERN.fullmatch(target):
        raise ValueError("Publication receipt is outside the owned run directory")
    if git(root, "rev-parse", "HEAD^").decode().strip() != source:
        raise ValueError("Storage must use the parent of the newly prepared receipt commit")
    current = tree(root, "HEAD", relative)
    before = sum(item["bytes"] for item in current.values())
    if before < 197000000:
        return
    registry = task/REGISTRY
    original = registry.read_bytes() if registry.exists() else b""
    if original:
        doc = json.loads(original)
        if doc["schema"] != "q151-exact-git-manifest-recovery-v1" or doc["owner_session"] != SESSION:
            raise ValueError("Different recovery registry")
    else:
        doc = {"files": []}
    records = {item["path"]: item for item in doc["files"]}
    paths = [path for path, item in current.items() if path != target and PATTERN.fullmatch(path)
             and item["mode"] == "100644" and item["bytes"] >= MIN_BODY_BYTES]
    linked = {(task/path).resolve() for path, item in current.items() if item["mode"] == "120000"}
    from archive_prior_phase_summaries_4f20805d import published_markdown_targets
    protected = published_markdown_targets(task, current, paths, basename="run.json")
    paths = [path for path in paths if task/path not in linked and path not in protected]
    paths.sort(key=lambda path: (-current[path]["bytes"], path))
    removed, remove = 0, []
    for path in paths:
        item = current[path]
        # Only an ordinary manifest that already exists at the *published* immutable parent.
        name = relative + "/" + path
        parent_oid = subprocess.run(["git", "rev-parse", "--verify", source+":"+name],
                                    cwd=root, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if parent_oid.returncode or parent_oid.stdout.decode().strip() != item["git_blob"]:
            continue
        raw = (task/path).read_bytes()
        try:
            value = json.loads(raw)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        job = value.get("job") if isinstance(value, dict) else None
        script = job.get("script") if isinstance(job, dict) else None
        if not isinstance(script, str) or not script.endswith(("_4f20805d.py", "_4f20805d.mjs")):
            continue
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if len(raw) != item["bytes"] or blob != item["git_blob"]:
            raise ValueError("Changed local run manifest: " + path)
        new = dict(path=path, bytes=len(raw), sha256=digest(raw), git_blob=blob,
                   source_commit=source, producer_script=script)
        existing = records.get(path)
        if existing and any(existing[k] != new[k] for k in ("bytes", "sha256", "git_blob")):
            raise ValueError("Conflicting original recovery record for " + path)
        records.setdefault(path, new)
        next_bytes = len(encode_registry(registry_document(records)))
        if next_bytes >= 1000000:
            if not existing:
                del records[path]
            break
        remove.append(name)
        removed += len(raw)
        if before - removed + next_bytes - len(original) <= 194000000:
            break
    if remove:
        encoded, _ = store_recovery_registry(task, root, records, remove)
        status = receipts/"archived_prior_manifests_4f20805d.json"
        status.write_bytes(dump(dict(source_commit=source, retained_current_manifest=target,
            selected_count=len(remove), removed_original_bytes=removed,
            tracked_directory_before_bytes=before, registry_sha256=digest(encoded))))
        subprocess.check_call(["git", "add", "--", status.relative_to(root).as_posix()], cwd=root)
    staged = git(root, "write-tree").decode().strip()
    after = sum(item["bytes"] for item in tree(root, staged, relative).values())
    summaries = None
    if after > 194000000:
        from archive_prior_phase_summaries_4f20805d import compact as compact_summaries
        summaries = compact_summaries(task, root, source, target, current, linked, records, after)
        if summaries:
            status = receipts/"archived_prior_manifests_4f20805d.json"
            if remove:
                notice = json.loads(status.read_bytes())
            else:
                notice = dict(source_commit=source, retained_current_manifest=target,
                              selected_count=0, removed_original_bytes=0, tracked_directory_before_bytes=before)
            notice["prior_phase_summaries"] = summaries
            status.write_bytes(dump(notice))
            subprocess.check_call(["git", "add", "--", status.relative_to(root).as_posix()], cwd=root)
            staged = git(root, "write-tree").decode().strip()
            after = sum(item["bytes"] for item in tree(root, staged, relative).values())
    if after > 194000000:
        from archive_free_phase_iterations_4f20805d import compact as compact_iterations
        iterations = compact_iterations(task, root, source, target, current, linked)
        if iterations:
            status = receipts/"archived_prior_manifests_4f20805d.json"
            notice = json.loads(status.read_bytes()) if status.exists() else dict(
                source_commit=source, retained_current_manifest=target, selected_count=0,
                removed_original_bytes=0, tracked_directory_before_bytes=before)
            notice["closed_free_phase_iterations"] = iterations
            status.write_bytes(dump(notice))
            subprocess.check_call(["git", "add", "--", status.relative_to(root).as_posix()], cwd=root)
            staged = git(root, "write-tree").decode().strip()
            after = sum(item["bytes"] for item in tree(root, staged, relative).values())
    if after > 194000000:
        from archive_retired_coarse_readbacks_4f20805d import compact as compact_readbacks
        from archive_retired_phase_search_groups_4f20805d import compact as compact_search_groups
        for key, compact, extra in (("old_coarse_readbacks", compact_readbacks, (linked,)),
                                    ("old_phase_search_groups", compact_search_groups, ())):
            result = compact(task, root, source, target, current, *extra)
            if not result:
                continue
            status = receipts/"archived_prior_manifests_4f20805d.json"
            notice = json.loads(status.read_bytes()) if status.exists() else dict(
                source_commit=source, retained_current_manifest=target, selected_count=0,
                removed_original_bytes=0, tracked_directory_before_bytes=before)
            notice[key] = result
            status.write_bytes(dump(notice))
            subprocess.check_call(["git", "add", "--", status.relative_to(root).as_posix()], cwd=root)
            staged = git(root, "write-tree").decode().strip()
            after = sum(item["bytes"] for item in tree(root, staged, relative).values())
            if after <= 194000000:
                break
    print(json.dumps(dict(archived_manifests=len(remove), archived_prior_phase_summaries=summaries,
                          tracked_before=before, tracked_after=after)))
    if after >= 200000000:
        raise RuntimeError("Receipt retained in the uploaded numerical artifact. More reversible room is required.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path)
    parser.add_argument("--apply-plan", type=Path)
    parser.add_argument("--status", type=Path)
    parser.add_argument("--publication-receipt", type=Path)
    parser.add_argument("--published-parent")
    args = parser.parse_args()
    task = args.task.resolve()
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    if args.publication_receipt:
        if not args.published_parent:
            parser.error("--published-parent requires the actual upstream commit")
        compact_publication(task, root, args.published_parent, args.publication_receipt.resolve())
    elif args.apply_plan:
        if not args.status:
            parser.error("--status is required with --apply-plan")
        apply(task, root, args.apply_plan, args.status)
    else:
        if not args.out:
            parser.error("--out is required")
        select(task, root, args.out)

if __name__ == "__main__":
    main()
