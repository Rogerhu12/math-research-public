"""Restore 33 signed, superseded, nonstationary H040 scalar reports before readers.

These originals contain measured energies, forces, strains and array identities.
Only their storage changes. This module performs no material integration or solve.
"""
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess

TASK_PATH = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
SOURCE = "bf0460e43ce7b97938effc73ebaea1b721999169"
CATALOG = "results/source_receipts/archived_unstationary_H040_return105_scalar_reports_4f20805d.json"
CATALOG_SIGNATURE = (20193, "a3e2d457b7cf02868b81a611ced3debf35492b23b146b661f55247c36df7c830", "6bfc87943607beb90b35fa855f442323ca6e4ca0")
PREFIX = ("results/runs/47929301429/"
          "extension-1-H040-fixed-sync-return105-from-13-accepted-steps-and-1135-tiles/"
          "output/material_fields/")
PATTERN = re.compile(re.escape(PREFIX) + r"([0-9a-f]{64})_([0-9a-f]{64})/g5t1024_measured\.json")
OPERATOR = "2f601c3f551a3710f8c5f17ba6aaf8022473efe9513a031b14d73aa533f87fa5"
EXCLUDED = {
    "a44888b642cdfae7260abea1f587314e2c1e38be4f6c2d7c9480906776963662",
    "9578105fe51d1c4a611ae581029331ddf0a98912fa409c0649b15ce994d130f0",
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def identity(data):
    return (len(data), hashlib.sha256(data).hexdigest(),
            hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest())


def compact(value):
    return (json.dumps(value, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def location(row):
    return compact(dict(schema="q151-immutable-unstationary-scalar-location-v1",
                        catalog=CATALOG, sha256=row["sha256"]))


def target(task, relative):
    check(isinstance(relative, str) and not relative.startswith("/") and
          all(p not in ("", ".", "..") for p in relative.split("/")),
          "Out-of-scope scalar recovery path")
    path = task
    for part in relative.split("/"):
        path = path / part
        check(not path.is_symlink(), "Unexpected symlink in scalar recovery path")
    if path.exists():
        check(path.is_file() and not path.stat().st_mode & 0o111,
              "Unexpected scalar recovery file mode")
    return path


def catalog(task):
    body = target(task, CATALOG).read_bytes()
    check(identity(body) == CATALOG_SIGNATURE, "Different scalar recovery catalog")
    value = json.loads(body)
    check(value["schema"] == "q151-exact-git-unstationary-scalar-recovery-v1" and
          value["source_commit"] == SOURCE and value["task_path"] == TASK_PATH and
          value["operator"] == OPERATOR and value["stationarity_threshold"] == 2e-5,
          "Different scalar recovery scope")
    rows = value["records"]
    check(len(rows) == 33 and sum(r["bytes"] for r in rows) == 169631 and
          len({r["path"] for r in rows}) == len(rows), "Different scalar recovery records")
    for row in rows:
        match = PATTERN.fullmatch(row["path"])
        check(match is not None and match[1] not in EXCLUDED and
              type(row["bytes"]) is int and 0 < row["bytes"] < 100000 and
              re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) is not None and
              re.fullmatch(r"[0-9a-f]{40}", row["git_blob"]) is not None,
              "Out-of-scope scalar recovery record")
    return value


def verify_original(data, row):
    check(identity(data) == (row["bytes"], row["sha256"], row["git_blob"]),
          "Different immutable scalar original")
    point, travel = PATTERN.fullmatch(row["path"]).groups()
    value = json.loads(data)
    for order, key in (("4", "rect4_projected_inf"), ("8", "primary_projected_inf")):
        result = value["orders"][order]
        actual = result["actual"]
        check(result["allowed"] is False and actual["source_rule"] == "g5t1024_rect" + order and
              (actual["x_sha256"], actual["d_sha256"], actual["operator_identity"]) ==
              (point, travel, OPERATOR) and math.isfinite(actual["projected_inf"]) and
              actual["projected_inf"] == row[key] and actual["projected_inf"] > 2e-5,
              "Different nonstationary scalar evidence")
    actual = value["uniform"]
    check((actual["x_sha256"], actual["d_sha256"], actual["operator_identity"], actual["source_rule"]) ==
          (point, travel, OPERATOR, "g5t1024") and math.isfinite(actual["projected_inf"]) and
          actual["projected_inf"] == row["uniform_projected_inf"] and actual["projected_inf"] > 2e-5,
          "Different uniform scalar evidence")


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def ensure_source(root):
    if subprocess.run(["git", "cat-file", "-e", SOURCE + "^{commit}"], cwd=root,
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        from archive_restore_diagnostics_4f20805d import git_transfer
        git_transfer(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", SOURCE)


def restore(task):
    task = Path(task)
    check(not task.is_symlink(), "Unexpected scalar task symlink")
    task = task.resolve(strict=True)
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    check(task.relative_to(root).as_posix() == TASK_PATH, "Out-of-scope scalar task root")
    value = catalog(task)
    rows = value["records"]
    paths = [TASK_PATH + "/" + row["path"] for row in rows]
    index_before = git(root, "ls-files", "--stage", "-z", "--", *paths)
    pending = []
    # Check every existing target before any fetch or restoration. A changed
    # original or changed location record must never be silently overwritten.
    for row in rows:
        path = target(task, row["path"])
        if not path.exists():
            pending.append(row)
            continue
        data = path.read_bytes()
        if identity(data) == (row["bytes"], row["sha256"], row["git_blob"]):
            verify_original(data, row)
        else:
            check(data == location(row), "Unexpected changed scalar recovery target")
            pending.append(row)
    if pending:
        ensure_source(root)
        from archive_restore_diagnostics_4f20805d import git_transfer
        git_transfer(root, "restore", "--source=" + SOURCE, "--worktree", "--",
                     *(TASK_PATH + "/" + row["path"] for row in pending))
    for row in rows:
        verify_original(target(task, row["path"]).read_bytes(), row)
    check(git(root, "ls-files", "--stage", "-z", "--", *paths) == index_before,
          "Unexpected index change during scalar recovery")
    return dict(schema="q151-unstationary-scalar-restoration-v1", source_commit=SOURCE,
                catalog_sha256=CATALOG_SIGNATURE[1], registered=len(rows),
                restored=len(pending), already_original=len(rows)-len(pending),
                original_bytes=sum(row["bytes"] for row in rows), index_unchanged=True,
                new_material_integrations=0, new_equilibria=0)


if __name__ == "__main__":
    from archive_restore_diagnostics_4f20805d import record_failure
    with record_failure("unstationary H040 scalar restoration"):
        print(json.dumps(restore(Path(__file__).resolve().parents[1]), separators=(",", ":")))
