"""Inspect direct relative-link replacements for registered, identical old history payloads."""

import argparse
import hashlib
import json
import os
import posixpath
import subprocess
from collections import defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from urllib.request import urlopen

INVENTORY = "parameters/inspect_existing_path_object_aliases_4f20805d.json"
INVENTORY_SHA = "0e42cc3b80393daa8899507c79460336b0d339a61953a5312066c27a9546a530"
MAX_RESULT_BYTES = 27000


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def blob_id(value):
    return hashlib.sha1(b"blob " + str(len(value)).encode() + b"\0" + value).hexdigest()


def regular_identity(path, size, oid, sha):
    if path.is_symlink() or not path.is_file() or path.stat().st_size != size:
        return False
    if size >= 100000:
        # The tracked ordinary OID, local stat and original producer entry identify this payload.
        return True
    g = hashlib.sha1(b"blob " + str(size).encode() + b"\0")
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            g.update(block)
            d.update(block)
    return g.hexdigest() == oid and d.hexdigest() == sha


def tracked_tree(base):
    rows = {}
    root = Path(git(base, "rev-parse", "--show-toplevel").decode().strip())
    prefix = base.relative_to(root).as_posix() + "/"
    for record in git(root, "ls-tree", "-rz", "HEAD", "--", prefix.rstrip("/")).split(b"\0"):
        if not record:
            continue
        info, raw_path = record.split(b"\t", 1)
        mode, kind, oid = info.decode().split()
        full_path = os.fsdecode(raw_path)
        if not full_path.startswith(prefix):
            raise ValueError("unexpected path outside project")
        path = full_path[len(prefix):]
        if kind == "blob":
            rows[path] = (mode, oid)
    return rows


def reverse_links(base, rows):
    incoming, links = defaultdict(list), {}
    for path, (mode, oid) in rows.items():
        if mode != "120000":
            continue
        local = base / path
        if local.is_symlink():
            raw = os.fsencode(os.readlink(local))
        else:
            if int(git(base, "cat-file", "-s", oid)) >= 100000:
                raise ValueError("oversize tracked link")
            raw = git(base, "cat-file", "blob", oid)
        if blob_id(raw) != oid:
            raise ValueError("tracked link does not match its original Git object: " + path)
        text = os.fsdecode(raw)
        actual = Path(os.path.normpath(os.path.join(base, posixpath.dirname(path), text)))
        try:
            dest = actual.relative_to(base).as_posix()
        except ValueError:
            # An external destination has no in-project lexical edge. Check whether
            # filesystem directory links route that same absolute path back inside.
            try:
                dest = actual.resolve(strict=False).relative_to(base).as_posix()
            except (ValueError, RuntimeError):
                continue
        links[path] = (dest, len(raw))
        incoming[dest].append(path)
    # Git tracks a link to a directory as a single leaf. Expand intermediate
    # directory components as well as ordinary file-to-file link chains.
    for path, (dest, _) in links.items():
        current = dest
        seen = set()
        while current not in seen and len(seen) < 64:
            seen.add(current)
            components = current.split("/")
            for i in range(1, len(components) + 1):
                stem = "/".join(components[:i])
                if stem in links:
                    current = posixpath.normpath(posixpath.join(links[stem][0], *components[i:]))
                    break
            else:
                if current != dest:
                    incoming[current].append(path)
                break
    return incoming, links


def original_members(base, spec):
    owners = spec["owner_directories"]
    manifests = spec["owner_original_manifests"]
    if len(owners) != len(manifests):
        raise ValueError("incomplete original case list")
    matches = 0
    for i, (owner, m) in enumerate(zip(owners, manifests)):
        if m["path"] != owner + "/run.json" or not 0 < m["bytes"] < 100000:
            raise ValueError("invalid original run manifest")
        local = base / m["path"]
        raw = local.read_bytes() if local.is_file() and local.stat().st_size == m["bytes"] else b""
        if hashlib.sha256(raw).hexdigest() != m["sha256"]:
            path = spec["project_directory"] + "/" + m["path"]
            url = "https://raw.githubusercontent.com/" + spec["source_repository"] + "/" + m["publication"] + "/" + quote(path)
            with urlopen(url, timeout=30) as source:
                length = source.headers.get("Content-Length")
                if length is not None and int(length) != m["bytes"]:
                    raise ValueError("HTTP size differs from original manifest")
                raw = source.read(m["bytes"] + 1)
        if len(raw) != m["bytes"] or hashlib.sha256(raw).hexdigest() != m["sha256"] or blob_id(raw) != m["git_blob"]:
            raise ValueError("original manifest changed at " + owner)
        manifest = json.loads(raw)
        case = manifest.get("case") or manifest.get("job", {}).get("name")
        if (str(manifest["run_id"]) != owner.split("/")[2] or
                "extension-1-" + str(case) != owner.split("/")[-1]):
            raise ValueError("wrong original run")
        for g in spec["groups"]:
            if i not in g["owners"]:
                continue
            name = "path_objects/" + g["sha256"] + ".json"
            entry = manifest["outputs"][name]
            if (entry["bytes"], entry["sha256"]) != (g["bytes"], g["sha256"]):
                raise ValueError("wrong original field registration at " + owner)
            matches += 1
    if matches != spec["original_members_checked"]:
        raise ValueError("incomplete proof of original members")
    return matches


def inspect_group(base, rows, incoming, links, owners, group):
    digest, oid, size = group["sha256"], group["git_blob"], group["bytes"]
    if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
        raise ValueError("invalid content SHA-256")
    files = sorted(owners[i] + "/output/path_objects/" + digest + ".json"
                   for i in group["owners"])
    if len(files) != len(set(files)) or len(files) < 2:
        raise ValueError("duplicate owner or missing counterpart")
    for f in files:
        if rows.get(f) != ("100644", oid) or not regular_identity(base / f, size, oid, digest):
            return None, "original regular changed or is absent from checkout"

    retained, others = files[0], files[1:]
    todo = list(others)
    aliases = set()
    while todo:
        for a in incoming.get(todo.pop(), ()):
            if a in aliases:
                continue
            if not a.startswith("results/runs/") or "/output/" not in a:
                return None, "incoming link outside the registered run output scope"
            aliases.add(a)
            todo.append(a)
    # All paths in this reverse closure reach one of the original regulars.
    # The one published link per changed path would point directly to retained.
    changes = []
    saved = 0
    for f in others + sorted(aliases):
        mode, old_oid = rows[f]
        old_bytes = size if mode == "100644" else links[f][1]
        replacement = posixpath.relpath(retained, posixpath.dirname(f))
        raw = os.fsencode(replacement)
        if posixpath.normpath(posixpath.join(posixpath.dirname(f), replacement)) != retained:
            raise ValueError("new link misses retained file")
        changes.append([f, mode, old_oid, old_bytes, blob_id(raw), len(raw)])
        saved += old_bytes - len(raw)
    if saved <= 0:
        return None, "nonpositive net change"
    return {"sha256": digest, "git_blob": oid, "bytes": size, "retained": retained,
            "changes": changes, "tracked_bytes_saved_before_receipt": saved}, None


def inspect(base, out):
    base = base.resolve()
    spec_raw = (base / INVENTORY).read_bytes()
    if hashlib.sha256(spec_raw).hexdigest() != INVENTORY_SHA:
        raise ValueError("unexpected candidate inventory")
    spec = json.loads(spec_raw)
    owners = spec["owner_directories"]
    for owner in owners:
        p = PurePosixPath(owner)
        if p.is_absolute() or ".." in p.parts or len(p.parts) != 4 or p.parts[:2] != ("results", "runs"):
            raise ValueError("out-of-project registered owner")
    source_members = original_members(base, spec)
    if git(base, "rev-parse", "--show-prefix").decode().strip().rstrip("/") != spec["project_directory"]:
        raise ValueError("checkout is not the registered engineering project")
    rows = tracked_tree(base)
    incoming, links = reverse_links(base, rows)
    head = git(base, "rev-parse", "HEAD").decode().strip()
    repo_path = git(base, "rev-parse", "--show-prefix").decode().strip().rstrip("/")
    engineering_tree = git(base, "rev-parse", head + ":" + repo_path).decode().strip()
    result = {"schema": "q151-checked-one-hop-history-payload-candidates-v1",
              "read_only": True, "current_commit": head, "current_engineering_tree": engineering_tree,
              "inventory_sha256": INVENTORY_SHA, "tracked_link_count": sum(m == "120000" for m, _ in rows.values()),
              "source_commit": spec["donor_commit"],
              "columns": ["path", "original_mode", "original_git_oid", "original_bytes", "proposed_link_oid", "proposed_link_bytes"],
              "groups": [], "skipped": [], "possible_tracked_bytes_before_receipt": 0,
              "original_member_registrations_rechecked": source_members,
              "large_member_policy": "Original manifest SHA and byte count, tracked regular Git OID and local file size only for members of 100000 bytes or more; payload not opened.",
              "applied_bytes": 0}
    used = set()
    directories = []
    result["directories"] = directories
    result["change_path_representation"] = "[directory_index, basename_or_null]; null means the group SHA-256 and .json"

    def pack(path):
        folder, name = posixpath.split(path)
        if folder not in directories:
            directories.append(folder)
        return [directories.index(folder), None if name == g["sha256"] + ".json" else name]

    all_groups = sorted(spec["groups"], key=lambda g: (-(len(g["owners"])-1)*g["bytes"], g["git_blob"]))
    for g in all_groups:
        record, reason = inspect_group(base, rows, incoming, links, owners, g)
        if reason:
            result["skipped"].append([g["git_blob"], reason])
            continue
        touched = {ch[0] for ch in record["changes"]}
        if used.intersection(touched) or record["retained"] in used:
            raise ValueError("overlapping content groups")
        before = len(directories)
        target = record["retained"]
        record["retained"] = pack(target)
        for ch in record["changes"]:
            ch[0] = pack(ch[0])
        result["groups"].append(record)
        # The report remains one complete small JSON. A candidate content group
        # is either reported whole or omitted with a reason.
        if len((json.dumps(result, ensure_ascii=False, separators=(",", ":"))+"\n").encode()) > MAX_RESULT_BYTES-6000:
            result["groups"].pop()
            del directories[before:]
            result["skipped"].append([g["git_blob"], "outside the size budget for complete groups"])
        else:
            used.update(touched)
            result["possible_tracked_bytes_before_receipt"] += record["tracked_bytes_saved_before_receipt"]
    report = (json.dumps(result, ensure_ascii=False, separators=(",", ":"))+"\n").encode()
    if len(report) >= MAX_RESULT_BYTES:
        raise ValueError("receipt exceeds the stated output budget")
    out.mkdir(parents=True, exist_ok=True)
    (out / "checked_one_hop_history_payload_candidates.json").write_bytes(report)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    inspect(args.base, args.out)
