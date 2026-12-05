"""Archive exact phase-search diagnostics together with their complete tracked relative links."""
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from archive_prior_phase_summaries_4f20805d import blob_oid, published_markdown_targets

OWNER = "Mech-q151-4f20805d-20261202"
PLAN = "parameters/retired_phase_search_groups_4f20805d.json"
REGISTRY = "results/source_receipts/archived_retired_phase_search_groups_4f20805d.json"
SCHEMA = "q151-applied-retired-phase-search-groups-v1"
FIELDS = ("progress.json", "corrector_resume_cache_use.json", "material_increment_predictor.json",
          "material_increment_preserved_source.json")


def groups(task):
    raw = (task / PLAN).read_bytes()
    doc = json.loads(raw)
    if (doc["owner_session"] != OWNER or doc["schema"] != "q151-retired-phase-search-git-groups-v1"
            or tuple(doc["fields"]) != FIELDS):
        raise ValueError("Different retired phase search plan")
    dirs = doc["directories"]
    for path in dirs:
        if not re.fullmatch(r"results/runs/[0-9]+/extension-1-[A-Za-z0-9._-]+/output/points", path):
            raise ValueError("Invalid archived phase search directory")
    entries = []
    seen = set()
    for directory, index, kind, size, oid, retained_size, retained_oid, linked_dirs in doc["rows"]:
        if (type(index) is not int or index in (5, 6) or not 0 <= index <= 144
                or type(kind) is not int or not 0 <= kind < len(FIELDS)
                or any(type(i) is not int or not 0 <= i < len(dirs) for i in [directory, *linked_dirs])):
            raise ValueError("Invalid archived control registration")
        prefix = f"/cycle_{index:03d}/"
        name = dirs[directory] + prefix + FIELDS[kind]
        ordinary = dict(path=name, bytes=size, git_blob=oid, git_mode="100644")
        point = dict(path=dirs[directory] + prefix + "point_result.json", bytes=retained_size, git_blob=retained_oid)
        links = {}
        for dest in linked_dirs:
            link = dirs[dest] + prefix + FIELDS[kind]
            literal = os.fsencode(os.path.relpath(name, os.path.dirname(link)))
            links[link] = dict(path=link, bytes=len(literal), git_blob=blob_oid(literal),
                               sha256=hashlib.sha256(literal).hexdigest(), git_mode="120000", target=name)
        paths = {name, *links}
        if len(paths) != len(linked_dirs) + 1 or paths.intersection(seen):
            raise ValueError("Duplicate archived phase search path")
        seen.update(paths)
        entries.append((ordinary, links, point))
    return hashlib.sha256(raw).hexdigest(), entries


def applied(task, plan_sha):
    path = task / REGISTRY
    if not path.exists():
        return dict(schema=SCHEMA, owner_session=OWNER, plan_sha256=plan_sha, donors=[], groups={})
    doc = json.loads(path.read_bytes())
    if (doc["schema"], doc["owner_session"], doc["plan_sha256"]) != (SCHEMA, OWNER, plan_sha):
        raise ValueError("Different applied phase search groups")
    return doc


def restored_records(task):
    if not (task / REGISTRY).exists():
        return []
    plan_sha, entries = groups(task)
    doc = applied(task, plan_sha)
    result = []
    for key, (donor, sha) in doc["groups"].items():
        if not re.fullmatch(r"[0-9]+", key) or not 0 <= int(key) < len(entries):
            raise ValueError("Invalid applied phase search group")
        if type(donor) is not int or not 0 <= donor < len(doc["donors"]) or not re.fullmatch(r"[a-f0-9]{64}", sha):
            raise ValueError("Invalid phase search donor or checksum")
        ordinary, links, _ = entries[int(key)]
        for item in [dict(ordinary, sha256=sha), *links.values()]:
            result.append((doc["donors"][donor], item, "retired_search_group_member"))
    return result


def matches(row, item):
    return row is not None and (row["mode"], row["bytes"], row["git_blob"]) == (
        item.get("git_mode", "100644"), item["bytes"], item["git_blob"])


def donor_records(root, source, relative, names):
    qualified = [relative + "/" + path for path in names]
    raw = subprocess.check_output(["git", "ls-tree", "-r", "-l", "-z", "--full-tree", source, "--", *qualified], cwd=root)
    records = {}
    for line in raw.split(b"\0"):
        if line:
            header, path = line.split(b"\t", 1)
            mode, kind, oid, size = header.split()
            if kind == b"blob":
                records[os.fsdecode(path)[len(relative)+1:]] = dict(mode=mode.decode(), git_blob=oid.decode(), bytes=int(size))
    return records


def compact(task, root, source, current_receipt, current):
    plan_sha, entries = groups(task)
    active = []
    for idx, (item, links, point) in enumerate(entries):
        names = {item["path"], *links}
        if any(current_receipt.startswith(name.split("/output/points/", 1)[0] + "/") for name in names):
            continue
        if all(matches(current.get(r["path"]), r) for r in [item, point, *links.values()]):
            active.append((idx, item, links, point))
    if not active:
        return None
    incoming = defaultdict(set)
    for path, info in current.items():
        if info["mode"] == "120000":
            literal = os.readlink(task / path)
            target = os.path.relpath(os.path.normpath(os.path.join(task, os.path.dirname(path), literal)), task)
            incoming[target].add(path)
    active = [(idx, f, links, p) for idx, f, links, p in active
              if incoming[f["path"]] == set(links) and all(not incoming[name] for name in links)]
    by_name = defaultdict(set)
    for _, f, links, _ in active:
        by_name[Path(f["path"]).name].update([f["path"], *links])
    protected = set()
    for field, names in by_name.items():
        protected.update(published_markdown_targets(task, current, names, basename=field))
    active = [(idx, f, links, p) for idx, f, links, p in active if not protected.intersection([f["path"], *links])]
    if not active:
        return None
    relative = task.relative_to(root).as_posix()
    names = [name for _, f, links, p in active for name in [f["path"], *links, p["path"]]]
    donors = donor_records(root, source, relative, names)
    doc = applied(task, plan_sha)
    removed = []
    total = 0
    for idx, f, links, point in active:
        if not all(matches(donors.get(r["path"]), r) for r in [f, point, *links.values()]):
            continue
        raw = (task / f["path"]).read_bytes()
        if len(raw) != f["bytes"] or blob_oid(raw) != f["git_blob"] or blob_oid((task / point["path"]).read_bytes()) != point["git_blob"]:
            raise ValueError("Changed phase search or accepted point " + f["path"])
        for record in links.values():
            raw_link = os.fsencode(os.readlink(task / record["path"]))
            if blob_oid(raw_link) != record["git_blob"] or hashlib.sha256(raw_link).hexdigest() != record["sha256"]:
                raise ValueError("Changed archived incoming phase search link")
        sha = hashlib.sha256(raw).hexdigest()
        old = doc["groups"].get(str(idx))
        if old and old[1] != sha:
            raise ValueError("Previously registered phase search body differs")
        if source not in doc["donors"]:
            doc["donors"].append(source)
        doc["groups"].setdefault(str(idx), [doc["donors"].index(source), sha])
        total += f["bytes"] + sum(r["bytes"] for r in links.values())
        removed.extend([relative + "/" + p for p in [f["path"], *links]])
    if not removed:
        return None
    encoded = (json.dumps(doc, separators=(",", ":")) + "\n").encode()
    if len(encoded) >= 100000:
        raise ValueError("Applied phase search registry too large")
    subprocess.check_call(["git", "rm", "--", *removed], cwd=root)
    (task / REGISTRY).write_bytes(encoded)
    subprocess.check_call(["git", "add", "--", relative + "/" + REGISTRY], cwd=root)
    return dict(paths=len(removed), original_bytes=total, registry=REGISTRY, registry_bytes=len(encoded),
                registry_sha256=hashlib.sha256(encoded).hexdigest(), donor_commit=source)
