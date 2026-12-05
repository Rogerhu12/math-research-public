"""Retain earlier signed phase summaries in immutable Git and leave the measured curves in main."""
import hashlib
import json
from pathlib import Path
import subprocess

SESSION = "Mech-q151-4f20805d-20261202"
REGISTRY = "results/source_receipts/archived_prior_phase_summaries_4f20805d.json"
SCHEMA = "q151-exact-git-prior-measured-phase-summaries-v1"
ALLOWED = {
    "results/runs/47360470464/extension-1-H060-actual-step2p5-prefix-and42p5-iterate-numeric-resume/output/path_summary.json":
        (345291, "2e6bf0d4e9eae302318716122db010d05621b6e5", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47363289643/extension-1-H060-actual-zero-face-original-step5-history-continuation/output/path_summary.json":
        (207648, "e22186b51df33e2955d5cf59de1fac573c9835b6", "amplitude_actual_zero_face_history_4f20805d.py"),
    "results/runs/47398014025/extension-1-H020-actual-40deg-iteration29-material-history-continue/output/path_summary.json":
        (144191, "a315bb2cfbeac8be740e97dd164b28e5929c6b91", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47414895521/extension-1-H040-own-actual-zero-face45-accepted-prefix-and-original-phase-tail/output/path_summary.json":
        (207735, "9ede13aa423c21b4e39053d9065c47b3fd0e486c", "amplitude_H040_actual_zero_face_history_4f20805d.py"),
    "results/runs/47416840103/extension-1-H060-actual-step2p5-out177p5-from-saved-iteration1/output/path_summary.json":
        (423518, "740d0cd78311ecb63f296a3dce0b31f58fee8f4b", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47416840103/extension-1-H060-step5-return145-from-actual-iteration1/output/path_summary.json":
        (330355, "b43504f3a4648286083f9eb14326028554554d75", "amplitude_actual_zero_face_history_4f20805d.py"),
    "results/runs/47419595031/extension-1-D150-own-actual-zero-face45-and-original-outgoing-return-history/output/path_summary.json":
        (202406, "e61f649f30d82b1a03f289cbbff7a18b6afdc3e3", "amplitude_D150_actual_zero_face_history_4f20805d.py"),
    "results/runs/47453163981/extension-1-H020-actual-150deg-iteration49-material-history-continue/output/path_summary.json":
        (198178, "8a2029aba2eb1492b551240abcdb7adbcee73095", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47453163981/extension-1-H080-own-45-degree-zero-face-actual-outgoing-and-return-history/output/path_summary.json":
        (187891, "f3c46aafdc9d9016aefd0fd3dde918e2bb409100", "amplitude_H080_actual_zero_face_history_4f20805d.py"),
    "results/runs/47457971285/extension-1-H040-actual-return145-iteration12-zero-face-history-continue/output/path_summary.json":
        (354646, "298462ba5b00db822202c7da91c7f658e1cf6650", "amplitude_H040_actual_zero_face_history_4f20805d.py"),
    "results/runs/47458606490/extension-1-H060-actual-step2p5-return142p5-source-iterate32-to-original-zero/output/path_summary.json":
        (438458, "09f50dbadff56dce5c04319c0765e69b3a142c8f", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/path_summary.json":
        (354723, "c4aa53f3ddf279ae1c9b901b92d2502fa63ee995", "amplitude_actual_zero_face_history_4f20805d.py"),
    "results/runs/47462810417/extension-1-D150-return150-actual-iteration11-zero-face-history/output/path_summary.json":
        (353755, "b6c52e311ccaaeb44d64ce9fc4b68f9d18236ac6", "amplitude_D150_actual_zero_face_history_4f20805d.py"),
    "results/runs/47462810417/extension-1-H010-own-45-degree-zero-face-actual-outgoing-and-return-history/output/path_summary.json":
        (155239, "c492019664c988977ffcb106337dbd59c2b29cdd", "amplitude_H010_actual_zero_face_history_4f20805d.py"),
    "results/runs/47404844908/extension-1-H010-actual-35deg-iteration65-cached-G3-inverse-continue/output/path_summary.json":
        (41427, "3622f97b81cf337da88866abaf992df45a519899", "amplitude_actual_history_from_archived_force_4f20805d.py"),
    "results/runs/47481123765/extension-1-H080-return165-actual-iteration2-mapped-current-source/output/path_summary.json":
        (217446, "999b856bb45089a8e6c2dc44d2ccc45088a24b54", "amplitude_actual_H020_H080_return_registered_source_4f20805d.py"),
    "results/runs/47484218549/extension-1-H010-out160-actual-iteration65-mapped-current-source/output/path_summary.json":
        (160172, "ab71f75ad31c055ff586f11c107d4de0d3f3be25", "amplitude_H010_actual_phase_history_from_mapped_checkpoint_4f20805d.py"),
}

RESTORATION_LEDGER = {
    "results/runs/47416840103/extension-1-H060-actual-step2p5-out177p5-from-saved-iteration1/output/restoration.json":
        (134311, "482d84004887c51c221f3cfa92472bd99dee10fb", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47458606490/extension-1-H060-actual-step2p5-return142p5-source-iterate32-to-original-zero/output/restoration.json":
        (171920, "960507a501e5b5c9f6d28ddc2cd457946f29846f", "amplitude_actual_iteration_cached_history_4f20805d.py"),
    "results/runs/47458606490/extension-1-H060-actual-step5-return20-source-iterate0-to-original-zero/output/restoration.json":
        (124254, "11bdd80891bd07b21fb132d72237fb565eadceeb", "amplitude_actual_zero_face_history_4f20805d.py"),
    "results/runs/47470335805/extension-1-H060-fine-return135-from-measured-137p5-and-stopped30-to-original-zero/output/restoration.json":
        (179928, "423b5648f6b83dd4745e3b7927f2c2e429079cba", "amplitude_H060_fine_return135_actual_same_control_corrector_4f20805d.py"),
    "results/runs/47481123765/extension-1-H080-return165-actual-iteration2-mapped-current-source/output/restoration.json":
        (74501, "9c931cb0c45b8ae1234503446f22dff24fa8db02", "amplitude_actual_H020_H080_return_registered_source_4f20805d.py"),
    "results/runs/47484218549/extension-1-H010-out160-actual-iteration65-mapped-current-source/output/restoration.json":
        (61749, "7d1c4b96e35711194916338c3b2b4196cbb4b70f", "amplitude_H010_actual_phase_history_from_mapped_checkpoint_4f20805d.py"),
    "results/runs/47496293428/extension-1-H080-return135-from-actual-return140-and-stopped33-with-own-zero-face/output/restoration.json":
        (92338, "4a1d63ef41474d44784162f7f9220a38d99bce19", "amplitude_H080_return135_measured_face_and_actual_tail_4f20805d.py"),
    "results/runs/47498768423/extension-1-H060-step2p5-return17p5-actual21-mapped-to-own-terminal-zero/output/restoration.json":
        (251607, "3b78832d9f3594b0677903505404f31ff8b81618", "amplitude_H060_fine_actual_return17p5_registered_source_4f20805d.py"),
}


def only_restored_hashes(raw):
    """Keep a restoration report in main if its contents include any unrecognized data."""
    try:
        document = json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return False
    if not isinstance(document, dict):
        return False
    allowed_fields = {"contract", "producer", "manifest_sha256", "restored_members",
                      "actual_producer_entry_sha256", "original_physical_entry_sha256",
                      "accepted_previous_cache_driver_sha256", "producer_manifest_rewritten"}
    members = document.get("restored_members")
    if set(document) != allowed_fields or document["producer_manifest_rewritten"] is not False:
        return False
    if not isinstance(document["producer"], str) or not isinstance(members, dict) or not members:
        return False
    digests = [document[key] for key in allowed_fields - {"producer", "restored_members", "producer_manifest_rewritten"}]
    return all(isinstance(value, str) and len(value) == 64 and
               all(ch in "0123456789abcdef" for ch in value) for value in (*digests, *members.values()))

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def blob_oid(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def original_manifest(root, relative, parent, name, records):
    full = relative+"/"+name
    probe = subprocess.run(["git", "rev-parse", "--verify", parent+":"+full], cwd=root,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if probe.returncode == 0:
        return json.loads(git(root, "show", parent+":"+full))
    record = records.get(name)
    if not record:
        return None
    origin = record["source_commit"]
    if len(origin) != 40 or any(c not in "0123456789abcdef" for c in origin):
        raise ValueError("Invalid original manifest commit")
    seen = subprocess.run(["git", "cat-file", "-e", origin+"^{commit}"], cwd=root,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if seen.returncode:
        subprocess.check_call(["git", "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", origin], cwd=root)
    data = git(root, "show", origin+":"+full)
    if (len(data) != record["bytes"] or blob_oid(data) != record["git_blob"]
            or hashlib.sha256(data).hexdigest() != record["sha256"]):
        raise ValueError("Different recovered source manifest")
    return json.loads(data)

def published_markdown_targets(task, current, candidates, basename="path_summary.json"):
    protected = set()
    names = set(candidates)
    for path, item in current.items():
        if item["mode"] != "100644" or not path.lower().endswith(".md"):
            continue
        text = (task/path).read_text(encoding="utf-8")
        if basename not in text:
            continue
        for name in names - protected:
            if name in text:
                protected.add(name)
                continue
            # Also catch relative shorthand in a README inside a particular run.
            for href in text.split("](")[1:]:
                local = href.split(")", 1)[0].split("#", 1)[0].strip(" <>")
                if (Path(local).name == basename and "://" not in local and
                        ((task/path).parent/local).resolve() == task/name):
                    protected.add(name)
                    break
    return protected

def compact(task, root, source, current_receipt, current, linked, manifests, before):
    relative = task.relative_to(root).as_posix()
    table = task/REGISTRY
    old = table.read_bytes() if table.exists() else b""
    doc = json.loads(old) if old else dict(schema=SCHEMA, owner_session=SESSION, files=[])
    if doc.get("schema") != SCHEMA or doc.get("owner_session") != SESSION:
        raise ValueError("Different phase-summary registry")
    records = {row["path"]: row for row in doc["files"]}
    candidates = {**ALLOWED, **RESTORATION_LEDGER}
    protected = published_markdown_targets(task, current, ALLOWED)
    protected.update(published_markdown_targets(task, current, RESTORATION_LEDGER, basename="restoration.json"))
    ordered = sorted(candidates, key=lambda p: (-candidates[p][0], p))
    removed, paths = 0, []
    for name in ordered:
        size, oid, script = candidates[name]
        item = current.get(name)
        if (name in protected or task/name in linked or not item or item["mode"] != "100644"
                or item["bytes"] != size or item["git_blob"] != oid):
            continue
        case = name.rsplit("/output/", 1)[0]
        manifest_name = case+"/run.json"
        if manifest_name == current_receipt:
            continue
        full = relative+"/"+name
        parent_oid = subprocess.run(["git", "rev-parse", "--verify", source+":"+full], cwd=root,
                                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if parent_oid.returncode or parent_oid.stdout.decode().strip() != oid:
            continue
        manifest = original_manifest(root, relative, source, manifest_name, manifests)
        if not manifest or manifest.get("job", {}).get("script") != script:
            continue
        outputs = manifest.get("outputs", {})
        summary = outputs.get(Path(name).name, {})
        curve = outputs.get("phase_history.csv", {})
        curve_name = case+"/output/phase_history.csv"
        if summary.get("bytes") != size or not curve or curve_name not in current:
            continue
        curve_bytes = (task/curve_name).read_bytes()
        if len(curve_bytes) != curve["bytes"] or hashlib.sha256(curve_bytes).hexdigest() != curve["sha256"]:
            continue
        raw = (task/name).read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        if len(raw) != size or blob_oid(raw) != oid or sha != summary.get("sha256"):
            raise ValueError("Different registered summary: "+name)
        if name in RESTORATION_LEDGER and not only_restored_hashes(raw):
            continue
        saved = records.get(name)
        if saved and (saved["git_blob"] != oid or saved["sha256"] != sha or saved["bytes"] != size):
            raise ValueError("Conflicting previous summary registration")
        records.setdefault(name, dict(path=name, bytes=size, sha256=sha, git_blob=oid,
            source_commit=source, producer_script=script, retained_curve=curve_name, retained_curve_sha256=curve["sha256"]))
        if name in RESTORATION_LEDGER:
            records[name]["kind"] = "hash_only_restoration_ledger"
        paths.append(full)
        removed += size
        doc["files"] = [records[k] for k in sorted(records)]
        if before-removed+len(encoded(doc))-len(old) <= 194000000:
            break
    if not paths:
        return None
    data = encoded(doc)
    if len(data) >= 1000000:
        raise ValueError("Phase-summary recovery registry is too large")
    subprocess.check_call(["git","rm","--",*paths], cwd=root)
    table.write_bytes(data)
    subprocess.check_call(["git","add","--",relative+"/"+REGISTRY], cwd=root)
    return dict(removed_count=len(paths), original_bytes=removed, registry=REGISTRY,
                registry_bytes=len(data), registry_sha256=hashlib.sha256(data).hexdigest(),
                original_source=source, all_curve_bytes_retained=True)
