"""Preserve the exact old compressed readbacks in Git while retaining their original numerical sources."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

from archive_prior_phase_summaries_4f20805d import blob_oid, published_markdown_targets

PLAN = "parameters/retired_coarse_free_and_held_readbacks_4f20805d.json"
REGISTRY = "results/source_receipts/archived_coarse_free_and_held_readbacks_4f20805d.json"
OWNER = "Mech-q151-4f20805d-20261202"
SCHEMA = "q151-original-git-coarse-readbacks-v1"


def permitted(case, filename):
    if filename != Path(filename).name or not re.fullmatch(r"[A-Za-z0-9._-]+", filename):
        return False
    if case.startswith("46926975423/extension-1-contact-"):
        return bool(re.fullmatch(r"46926975423/extension-1-contact-h0(?:40|60|80)-(?:compliant|fixed)-(?:free|sync)-L2", case)
                    and filename == "readback.json.gz")
    if case.startswith("46931697963/extension-1-free-"):
        return bool(re.fullmatch(r"46931697963/extension-1-free-[A-Za-z0-9._-]+", case)
                    and re.fullmatch(r"4f20805d-(?:amplitude|cycle)-(?:H150|D150)-[A-Za-z0-9._-]+-readback\.json\.gz", filename))
    return False


def compact(task, root, source, current_receipt, current, linked):
    plan = json.loads((task / PLAN).read_bytes())
    if plan["owner_session"] != OWNER or plan["schema"] != "q151-superseded-original-coarse-readback-candidates-v1":
        raise ValueError("Different coarse readback plan")
    candidates = {}
    by_name = {}
    for case, group in plan["cases"].items():
        output = "results/runs/" + case + "/output/"
        if current_receipt.startswith(output.rsplit("/output/", 1)[0] + "/"):
            continue
        for filename, size, oid, siblings in group["files"]:
            if not permitted(case, filename):
                raise ValueError("Out-of-scope coarse readback " + case + "/" + filename)
            full = output + filename
            if current.get(full) != dict(mode="100644", bytes=size, git_blob=oid):
                continue
            if task / full in linked:
                continue
            retained = [group["identity"], *siblings]
            if any(Path(name).name != name for name, _, _ in retained):
                raise ValueError("Out-of-scope retained readback source")
            if any(current.get(output + name) != dict(mode="100644", bytes=count, git_blob=blob)
                   for name, count, blob in retained):
                continue
            candidates[full] = (size, oid)
            by_name.setdefault(filename, []).append(full)
    protected = set()
    for name, paths in by_name.items():
        protected.update(published_markdown_targets(task, current, paths, basename=name))
    names = sorted(candidates.keys() - protected)
    if not names:
        return None
    relative = task.relative_to(root).as_posix()
    query = "".join(f"{source}:{relative}/{name}\n" for name in names)
    donors = subprocess.check_output(["git", "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
                                     cwd=root, input=query, text=True).splitlines()
    if len(donors) != len(names):
        raise ValueError("Incomplete original Git readback metadata")
    path = task / REGISTRY
    registry = json.loads(path.read_bytes()) if path.exists() else dict(schema=SCHEMA, owner_session=OWNER,
                                                                       source_commit=source, files=[])
    if (registry["schema"], registry["owner_session"]) != (SCHEMA, OWNER):
        raise ValueError("Different coarse readback recovery registry")
    recorded = {item["path"]: item for item in registry["files"]}
    removed = []
    total = 0
    for name, donor in zip(names, donors):
        size, oid = candidates[name]
        if donor != f"{oid} blob {size}":
            continue
        raw = (task / name).read_bytes()
        if len(raw) != size or blob_oid(raw) != oid:
            raise ValueError("Changed compressed Git readback " + name)
        digest = hashlib.sha256(raw).hexdigest()
        old = recorded.get(name)
        if old and (old["bytes"], old["git_blob"], old["sha256"]) != (size, oid, digest):
            raise ValueError("Conflicting original readback " + name)
        recorded.setdefault(name, dict(path=name, source_commit=source, bytes=size, git_blob=oid, sha256=digest,
                                       git_mode="100644"))
        total += size
        removed.append(relative + "/" + name)
    if not removed:
        return None
    registry["files"] = [recorded[name] for name in sorted(recorded)]
    data = (json.dumps(registry, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    subprocess.check_call(["git", "rm", "--", *removed], cwd=root)
    path.write_bytes(data)
    subprocess.check_call(["git", "add", "--", relative + "/" + REGISTRY], cwd=root)
    return dict(removed_count=len(removed), original_bytes=total, registry=REGISTRY, registry_bytes=len(data),
                registry_sha256=hashlib.sha256(data).hexdigest(), donor_commit=source)
