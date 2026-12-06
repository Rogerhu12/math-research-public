"""Check registered location files and repository-relative links in an immutable checkout tree."""
import hashlib
import html
import json
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

STEM = "inspect_registered_location_files_and_current_relative_references_4f20805d"
PARAMETER_SHA = "46dca56c9e9deb4263b95cb73e342dfe1f01413f1096125bdd6199cb84477d34"
LIMIT = 100000
MARKDOWN = (".md", ".markdown", ".mdown", ".mkd")
LINK = re.compile(r'''\]\(\s*(?:<([^>]+)>|([^\s)]+))|^\s{0,3}\[[^\]\n]+\]:\s*(?:<([^>]+)>|(\S+))|(?:href|src)\s*=\s*["']([^"']+)["']|<((?:\.\.?/|/)[^<>\n]+)>''', re.I | re.M)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def keyed_digest(values):
    return sha(("\n".join(sorted(values)) + "\n").encode())


def check(out, stem=STEM, parameter_sha=PARAMETER_SHA):
    task = Path(__file__).resolve().parent.parent
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    prefix = task.relative_to(root).as_posix() + "/"
    topic = task.parent.relative_to(root).as_posix() + "/README.md"
    head = git(root, "rev-parse", "HEAD").decode().strip()
    tree_hash = git(root, "rev-parse", head + ":" + prefix.rstrip("/")).decode().strip()
    command = ("ls-tree", "-r", "-l", "-z", head, "--", prefix, "README.md", topic)
    files = {}
    for line in git(root, *command).split(b"\0"):
        if line:
            meta, name = line.split(b"\t", 1)
            mode, kind, oid, size = meta.split()
            if kind == b"blob":
                files[name.decode()] = (mode.decode(), oid.decode(), int(size))
    proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        def read(name, expected_mode):
            mode, oid, size = files[name]
            if mode != expected_mode or not 0 <= size < LIMIT:
                raise ValueError("Unexpected Git mode or size: " + name)
            proc.stdin.write((oid + "\n").encode())
            proc.stdin.flush()
            header = proc.stdout.readline().split()
            if header != [oid.encode(), b"blob", str(size).encode()]:
                raise ValueError("Unexpected Git object: " + name)
            raw = proc.stdout.read(size)
            if len(raw) != size or proc.stdout.read(1) != b"\n":
                raise ValueError("Incomplete Git object: " + name)
            return raw

        registered = prefix + "parameters/" + stem + ".json"
        settings = read(registered, "100644")
        if sha(settings) != parameter_sha:
            raise ValueError("Different pointer audit registration")
        plan = json.loads(settings)
        approved = set(plan["pointer_oid_prefixes"])
        prefix_length = plan["pointer_prefix_hex"]
        retained = set()
        records = {}
        for basename, oid in plan["catalogs"].items():
            name = prefix + "results/source_receipts/" + basename
            if files[name][1] != oid:
                raise ValueError("Different recovery catalog: " + name)
            registry = json.loads(read(name, "100644"))
            for item in registry["files"]:
                if "retained_regular_path" in item:
                    retained.add(item["retained_regular_path"])
                pointer = item.get("pointer", {})
                if pointer.get("git_blob", "")[:prefix_length] in approved:
                    if item["path"] in records:
                        raise ValueError("Duplicate registered pointer")
                    records[item["path"]] = item
        if keyed_digest(retained) != plan["protected_target_paths_sha256"]:
            raise ValueError("Different retained regular targets")
        selected_oids = {r["pointer"]["git_blob"] for r in records.values()}
        if len(selected_oids) != len(approved) or keyed_digest(selected_oids) != plan["full_pointer_set_sha256"]:
            raise ValueError("Missing registered location file")

        bad = {}
        candidates = {}
        for rel, item in records.items():
            path = prefix + rel
            ptr = item["pointer"]
            if rel in retained or files.get(path) != ("100644", ptr["git_blob"], ptr["bytes"]):
                bad[rel] = "Changed location file or retained target"
                continue
            if sha(read(path, "100644")) != ptr["sha256"]:
                bad[rel] = "Different pointer digest"
                continue
            if item.get("record_type") == "completed_identical_reference_copy":
                keep = item["retained_regular_path"]
                if keep not in retained or files.get(prefix + keep) != ("100644", item["git_blob"], item["bytes"]):
                    bad[rel] = "Different retained ordinary body"
                    continue
                if sha(read(prefix + keep, "100644")) != item["sha256"]:
                    bad[rel] = "Different retained body digest"
                    continue
            candidates[path] = ptr["git_blob"]

        unread = []
        links = {}
        for name, (mode, oid, size) in files.items():
            if mode != "120000":
                continue
            if size >= LIMIT:
                unread.append(name)
                continue
            try:
                target = read(name, "120000").decode()
            except UnicodeError:
                unread.append(name)
                continue
            if not posixpath.isabs(target):
                links[name] = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))

        def resolve(path):
            seen = set()
            while path not in seen:
                seen.add(path)
                parts = path.split("/")
                for i in range(1, len(parts) + 1):
                    key = "/".join(parts[:i])
                    if key in links:
                        path = posixpath.normpath(posixpath.join(links[key], *parts[i:]))
                        break
                else:
                    return path
            return None

        stats_enabled = plan.get("summarize_project_metadata") is True
        images = {name for name, (mode, _, _) in files.items()
                  if stats_enabled and name.startswith(prefix) and mode in ("100644", "100755") and name.lower().endswith(".png")}
        seen_images = set()
        hits = {}
        for name in links:
            target = resolve(name)
            if target:
                seen_images.update(p for p in images if p == target or p.startswith(target.rstrip("/") + "/"))
                for candidate in candidates:
                    if candidate == target or candidate.startswith(target.rstrip("/") + "/"):
                        hits.setdefault(candidate, name)

        documents = 0
        for name, (mode, oid, size) in files.items():
            if not name.lower().endswith(MARKDOWN):
                continue
            target = resolve(name)
            if not target or target not in files or files[target][0] not in ("100644", "100755") or files[target][2] >= LIMIT:
                unread.append(name)
                continue
            try:
                body = read(target, files[target][0]).decode()
            except UnicodeError:
                unread.append(name)
                continue
            documents += 1
            folder = posixpath.dirname(name)
            normalized = unquote(html.unescape(body))
            for candidate in candidates.keys() - hits.keys():
                if posixpath.relpath(candidate, folder or ".") in normalized or candidate in normalized or candidate[len(prefix):] in normalized:
                    hits[candidate] = name
            for png in images - seen_images:
                if png[len(prefix):] in normalized or posixpath.relpath(png, folder or ".") in normalized:
                    seen_images.add(png)
            for match in LINK.finditer(normalized):
                value = next(s for s in match.groups() if s is not None)
                try:
                    u = urlsplit(value)
                except ValueError:
                    unread.append(name)
                    break
                if not u.path or u.scheme or u.netloc:
                    continue
                path = posixpath.normpath(u.path.lstrip("/") if u.path.startswith("/") else posixpath.join(folder, u.path))
                final = resolve(path)
                if final in images:
                    seen_images.add(final)
                if final in candidates:
                    hits.setdefault(final, name)
        passed = {oid for p, oid in candidates.items() if p not in hits}
        report = dict(git_head=head, project_tree=tree_hash, parameter_sha256=parameter_sha,
                      checked_scope=[prefix, "README.md", topic], inspected_markdown=documents,
                      inspected_relative_git_links=len(links), registered=len(records), valid_location_files=len(candidates),
                      changed_or_unverified=bad, reference_hits={k[len(prefix):]:v for k,v in hits.items()},
                      unread_paths=sorted(set(unread)), unchanged_unlinked_count=len(passed),
                      unchanged_unlinked_pointer_oids_sha256=keyed_digest(passed),
                      complete=not unread, new_equilibria=0, new_integrations=0)
        if stats_enabled:
            directories, large_text, png_files = {}, {}, {}
            def tally(table, key, size):
                counts = table.setdefault(key, {"files": 0, "bytes": 0})
                counts["files"] += 1
                counts["bytes"] += size
            for path, (mode, _, size) in files.items():
                if not path.startswith(prefix):
                    continue
                rel = path[len(prefix):]
                top = rel.split("/", 1)[0] if "/" in rel else "."
                tally(directories, top, size)
                suffix = posixpath.splitext(rel)[1].lower()
                if mode in ("100644", "100755") and size >= LIMIT and suffix in (".json", ".jsonl", ".csv", ".txt", ".md", ".py", ".mjs", ".yaml", ".yml"):
                    key = ("run manifests" if posixpath.basename(rel) == "run.json" else
                           "full_section indexes" if rel.endswith("/states/blocks/full_section/index.json") else
                           top + "/" + suffix)
                    tally(large_text, key, size)
                if path in images:
                    group = "results/runs" if rel.startswith("results/runs/") else top
                    state = "referenced" if path in seen_images else "without a reference in the inspected scope"
                    tally(png_files, group + "/" + state, size)
            report["project_tree_metadata"] = {"top_level": directories, "text_at_least_100000_bytes": large_text,
                                               "png_by_reference": png_files, "reference_scan_complete": not unread}
        payload = (json.dumps(report, separators=(",",":"), allow_nan=False) + "\n").encode()
        if len(payload) >= LIMIT:
            raise ValueError("Reference-check output exceeds the small document limit")
        out = Path(out)
        out.mkdir(exist_ok=True, parents=True)
        (out / "registered_location_reference_check.json").write_bytes(payload)
    finally:
        proc.stdin.close()
        proc.stdout.close()
        proc.wait()


def audit(out, stem=STEM, parameter_sha=PARAMETER_SHA):
    try:
        check(out, stem, parameter_sha)
    except Exception as exc:
        root = Path(out)
        root.mkdir(exist_ok=True, parents=True)
        failure = {"complete": False, "unverified_scope": "Registered location and reference audit",
                   "error_type": type(exc).__name__, "message": str(exc)[:1000],
                   "new_equilibria": 0, "new_integrations": 0}
        (root / "registered_location_reference_check.json").write_text(
            json.dumps(failure, separators=(",",":"), allow_nan=False) + "\n", encoding="utf-8")

if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser()
    cli.add_argument("--out", required=True, type=Path)
    cli.add_argument("--registration", choices=(STEM, "inspect_completed_publication_and_transport_location_files_4f20805d"), default=STEM)
    cli.add_argument("--registration-sha", default=PARAMETER_SHA)
    a = cli.parse_args()
    audit(a.out, a.registration, a.registration_sha)
