"""Retire old phase-correction iterations only when their accepted points are retained."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

from archive_prior_phase_summaries_4f20805d import blob_oid, published_markdown_targets

PLAN = "parameters/retired_free_phase_iteration_candidates_4f20805d.json"
REGISTRY = "results/source_receipts/archived_free_phase_iterations_with_retained_points_4f20805d.json"
OWNER = "Mech-q151-4f20805d-20261202"
SCHEMA = "q151-exact-git-retired-free-phase-iterations-v1"


def compact(task, root, source, current_receipt, current, linked):
    plan = json.loads((task / PLAN).read_bytes())
    if plan["owner_session"] != OWNER or plan["schema"] != "q151-closed-free-phase-iteration-candidates-v1":
        raise ValueError("Different phase history archive plan")
    candidates = {}
    for directory, rows in plan["histories"].items():
        if not re.fullmatch(r"results/runs/[0-9]+/extension-1-[A-Za-z0-9._-]+/output/points", directory):
            raise ValueError("Invalid original history directory")
        if current_receipt.startswith(directory.rsplit("/output/", 1)[0] + "/"):
            continue
        for index, size, oid, sha, result_bytes, result_oid in rows:
            if type(index) is not int or index in (5, 6) or not 0 <= index <= 144:
                raise ValueError("Invalid phase control")
            parent = f"{directory}/cycle_{index:03d}/"
            name, retained = parent + "progress.json", parent + "point_result.json"
            record, result = current.get(name, {}), current.get(retained, {})
            if record.get("mode") != "100644" or result.get("mode") != "100644":
                continue
            if (record["bytes"], record["git_blob"], result["bytes"], result["git_blob"]) != (
                    size, oid, result_bytes, result_oid):
                continue
            if (task / name) not in linked:
                candidates[name] = (size, oid, sha, retained, result_oid)
    protected = published_markdown_targets(task, current, candidates, basename="progress.json")
    names = sorted(candidates.keys() - protected)
    if not names:
        return None
    relative = task.relative_to(root).as_posix()
    query = "".join(f"{source}:{relative}/{name}\n" for name in names)
    donors = subprocess.check_output(["git", "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
                                     cwd=root, input=query, text=True).splitlines()
    if len(donors) != len(names):
        raise ValueError("Incomplete donor metadata")
    table = task / REGISTRY
    doc = json.loads(table.read_bytes()) if table.exists() else dict(schema=SCHEMA, owner_session=OWNER,
                                                                    source_commit=source, files=[])
    if (doc["schema"], doc["owner_session"]) != (SCHEMA, OWNER):
        raise ValueError("Different free phase recovery catalogue")
    records = {r["path"]: r for r in doc["files"]}
    removed = []
    total = 0
    for name, donor in zip(names, donors):
        size, oid, sha, retained, result_oid = candidates[name]
        if donor != f"{oid} blob {size}":
            continue
        raw = (task / name).read_bytes()
        if len(raw) != size or blob_oid(raw) != oid or hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError("Changed phase iteration " + name)
        point = (task / retained).read_bytes()
        if blob_oid(point) != result_oid:
            raise ValueError("Changed accepted point " + retained)
        past = records.get(name)
        if past and (past["bytes"], past["git_blob"], past["sha256"]) != (size, oid, sha):
            raise ValueError("Conflicting archived phase iteration " + name)
        records.setdefault(name, dict(path=name, source_commit=source, bytes=size, git_blob=oid, sha256=sha))
        removed.append(relative + "/" + name)
        total += size
    if not removed:
        return None
    doc["files"] = [records[p] for p in sorted(records)]
    data = (json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    subprocess.check_call(["git", "rm", "--", *removed], cwd=root)
    table.write_bytes(data)
    subprocess.check_call(["git", "add", "--", relative + "/" + REGISTRY], cwd=root)
    return dict(removed_count=len(removed), original_bytes=total, registry=REGISTRY, registry_bytes=len(data),
                registry_sha256=hashlib.sha256(data).hexdigest(), donor_commit=source)
