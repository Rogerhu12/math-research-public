"""Measure fixed-Git signatures without executing sources."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
CASE = "retain-historical-reception-source-signatures"
SOURCE = "de90998d5c5f67f8eaebc627ba095501d972a193"
REGISTRY = "parameters/registered_historical_reception_source_locations_4f20805d.json"
RESTORER = "scripts/restore_registered_historical_reception_sources_4f20805d.py"
SCOPE = ("Exact historical source retained in immutable Git; restored before existing numerical "
         "Step 6 consumers. This pointer does not assert historical execution or absence of references.")
DONOR = ["scripts/restore_additional_completed_reception_programs_4f20805d.py", 5026,
         "350b40e863f2d5f29d73d9e871fd9ea81e8849961f0aeaec8e59b8f270dac5ef",
         "b587d786cc39fca934ff330340630c7532ad9245"]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def encoded(value, pretty=False):
    options = {"indent": 2} if pretty else {"separators": (",", ":")}
    return (json.dumps(value, ensure_ascii=True, allow_nan=False, **options) + "\n").encode("utf-8")


def identity(path, data):
    return dict(path=path, bytes=len(data), sha256=sha(data), git_blob=blob(data))


def git(root, *args):
    result = subprocess.run(["git", *args], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError("Git " + args[0] + " failed with exit " + str(result.returncode))
    return result.stdout


def changed_once(body, old, new):
    check(body.count(old) == 1, "Different exact restoration donor anchor")
    return body.replace(old, new)


def restorer(body, table):
    changes = [
        ('"""Restore the exact archived historical reception programs; no receiver is executed."""',
         '"""Restore the exact registered historical reception sources; no program is executed."""'),
        ('REGISTRY = "parameters/additional_completed_reception_program_locations_4f20805d.json"',
         'REGISTRY = "' + REGISTRY + '"'),
        ('REGISTRY_BYTES = 36516', 'REGISTRY_BYTES = ' + str(len(table))),
        ('REGISTRY_SHA256 = "365f0e0d1b08ceefe00cc4c3610b77ce8055dd435d259bded398514d9f86dda9"',
         'REGISTRY_SHA256 = "' + sha(table) + '"'),
        ('def run(args):\n',
         'def run(args=None):\n    if args is None:\n        args = argparse.Namespace(only=None, verify_only=False)\n'),
        ('"q151-immutable-additional-completed-reception-program-locations-v1"',
         '"q151-immutable-historical-reception-source-locations-v1"'),
        ('re.fullmatch(r"receive_[A-Za-z0-9_.-]+\\.mjs", parts[1])',
         're.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\\.(?:mjs|py)", parts[1])'),
    ]
    original = body
    for old, new in changes:
        body = changed_once(body, old, new)
    reverse = body
    for old, new in reversed(changes):
        reverse = changed_once(reverse, new, old)
    check(reverse == original, "Restoration donor reverse comparison failed")
    return body.encode("utf-8")


def execution(root):
    return dict(run_id=os.environ.get("GITHUB_RUN_ID"), attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
                source_commit=os.environ.get("GITHUB_SHA"), case=os.environ.get("CASE"),
                git_head=git(root, "rev-parse", "HEAD").decode("ascii").strip())


def run(a):
    a.out.mkdir(parents=True, exist_ok=True)
    state = dict(schema="q151-actual-historical-reception-source-signatures-v1",
                 complete=False, source=SOURCE, checked_sources=0,
                 source_programs_executed=0, numerical_evaluations=0)
    try:
        raw_plan = a.plan.read_bytes()
        check(len(raw_plan) < 100000 and sha(raw_plan) == a.plan_sha256, "Different signature request")
        q = json.loads(raw_plan)
        root = Path(git(BASE, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve()
        check(BASE == root / TASK and q["task"] == TASK, "Different task root")
        check(q["schema"] == "q151-historical-reception-source-signature-request-v1" and
              q["source"] == SOURCE and q["case"] == CASE and os.environ.get("CASE") == CASE,
              "Different registered signature-only case or fixed source")
        worker = HERE.read_bytes()
        check(q["entry"] == [str(HERE.relative_to(BASE)), sha(worker)], "Different signature worker")
        rows = q["files"]
        check(len(rows) == 164 and q["original_bytes"] == 1094835 and
              sum(r[1] for r in rows) == q["original_bytes"] and q["mode"] == "100644",
              "Different selected inventory size or mode")
        check(q["donor"] == DONOR and q["registry"] == REGISTRY and q["restorer"] == RESTORER,
              "Different restoration protocol")
        check(len({r[0] for r in rows}) == len(rows), "Duplicate selected source")
        for index, row in enumerate(rows):
            check(len(row) == 3 and re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\.(?:mjs|py)", row[0])
                  and isinstance(row[1], int) and 0 < row[1] < 100000 and
                  re.fullmatch(r"[0-9a-f]{40}", row[2]), "Invalid registered source " + str(index))
            check(not (row[0].startswith("receive_") and row[0].endswith(".mjs")) and
                  row[0] not in q["excluded"], "Excluded source selected " + row[0])
        requested = {TASK + "/scripts/" + name: (size, object_id) for name, size, object_id in rows}
        requested[TASK + "/" + DONOR[0]] = (DONOR[1], DONOR[3])
        paths = list(requested)
        before = sha(git(root, "ls-files", "--stage", "-z", "--", *paths))
        state["execution"] = execution(root)
        present = subprocess.run(["git", "cat-file", "-e", SOURCE + "^{commit}"], cwd=root,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
        if not present:
            git(root, "fetch", "--no-write-fetch-head", "--no-tags", "--depth=1",
                "--filter=blob:none", "origin", SOURCE)
        payload = git(root, "-c", "tar.umask=0022", "archive", "--format=tar", SOURCE, "--", *paths)
        sources = {}
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:") as archive:
            for member in archive:
                if member.isdir():
                    continue
                name = member.name
                check(name in requested and name not in sources and member.isfile(),
                      "Unexpected or repeated fixed-Git member")
                size, object_id = requested[name]
                check(member.size == size and member.mode & 0o777 == 0o644,
                      "Different source size or mode: " + name + "; expected bytes=" + str(size) +
                      " mode=0644; actual bytes=" + str(member.size) + " mode=" + format(member.mode & 0o777, "04o"))
                data = archive.extractfile(member).read()
                check(len(data) == size and blob(data) == object_id, "Different source Git blob: " + name)
                data.decode("utf-8", errors="strict")
                sources[name] = data
                state["checked_sources"] = len(sources) - int(TASK + "/" + DONOR[0] in sources)
        check(set(sources) == set(requested), "Fixed-Git archive omitted registered sources")
        entries, hashes = [], []
        for name, size, object_id in rows:
            path = "scripts/" + name
            original_sha = sha(sources[TASK + "/" + path])
            hashes.append(original_sha)
            pointer = encoded(dict(schema="q151-immutable-historical-reception-source-location-v1",
                                   original=dict(ref=SOURCE, path=path, bytes=size,
                                                 sha256=original_sha, git_blob=object_id),
                                   restore=RESTORER, scope=SCOPE), pretty=True)
            entries.append([path, size, original_sha, object_id, len(pointer), sha(pointer), blob(pointer)])
        table = encoded(dict(schema="q151-immutable-historical-reception-source-locations-v1",
                             task=TASK, source=SOURCE, entries=entries))
        donor = sources[TASK + "/" + DONOR[0]]
        check(sha(donor) == DONOR[2], "Different signed restoration donor")
        helper = restorer(donor.decode("utf-8"), table)
        check(len(table) < 100000 and len(helper) < 100000, "Generated restoration metadata too large")
        after = sha(git(root, "ls-files", "--stage", "-z", "--", *paths))
        check(after == before, "Git index changed while measuring source signatures")
        pointer_bytes = sum(row[4] for row in entries)
        state.update(complete=True, checked_sources=len(rows),
                     request=identity(str(a.plan.resolve().relative_to(BASE)), raw_plan),
                     worker=identity(str(HERE.relative_to(BASE)), worker),
                     files_in_plan_order=len(rows), source_sha256=hashes,
                     selection_sha256=sha(encoded(rows)), original_bytes=sum(row[1] for row in rows),
                     pointers=dict(count=len(entries), bytes=pointer_bytes,
                                   metadata_sha256=sha(encoded([row[4:] for row in entries]))),
                     registry=identity(REGISTRY, table), restorer=identity(RESTORER, helper),
                     restoration_donor=identity(DONOR[0], donor),
                     net_bytes_before_future_hook=sum(row[1] for row in rows) - pointer_bytes - len(table) - len(helper),
                     index=dict(before=before, after=after, unchanged=True),
                     archive_changes_written=0)
        output = encoded(state)
        check(len(output) <= 18000, "Compact signature report exceeds 18000 bytes")
        (a.out / "registered_historical_reception_source_signatures.json").write_bytes(output)
        print(json.dumps(dict(complete=True, count=len(rows), report_bytes=len(output))))
        return 0
    except Exception as exc:
        state.update(complete=False, error_type=type(exc).__name__, error=str(exc)[:1500])
        output = encoded(state)
        check(len(output) < 18000, "Signature stop record too large")
        (a.out / "historical_reception_source_signature_stop.json").write_bytes(output)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    raise SystemExit(run(parser.parse_args()))
