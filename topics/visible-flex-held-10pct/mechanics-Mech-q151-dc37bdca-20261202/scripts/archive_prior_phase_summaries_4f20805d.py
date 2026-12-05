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
    protected = published_markdown_targets(task, current, ALLOWED)
    ordered = sorted(ALLOWED, key=lambda p: (-ALLOWED[p][0],p))
    removed, paths = 0, []
    for name in ordered:
        size, oid, script = ALLOWED[name]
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
        summary = outputs.get("path_summary.json", {})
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
        saved = records.get(name)
        if saved and (saved["git_blob"] != oid or saved["sha256"] != sha or saved["bytes"] != size):
            raise ValueError("Conflicting previous summary registration")
        records.setdefault(name, dict(path=name, bytes=size, sha256=sha, git_blob=oid,
            source_commit=source, producer_script=script, retained_curve=curve_name, retained_curve_sha256=curve["sha256"]))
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
