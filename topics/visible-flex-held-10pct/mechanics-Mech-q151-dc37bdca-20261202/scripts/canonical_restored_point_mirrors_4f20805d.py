"""Reuse unchanged exported point records from the same restored canonical history."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat


PRODUCER = re.compile(r"([0-9]+)/([0-9]+)/([A-Za-z0-9_-]{1,80})/([1-9][0-9]*)/([0-9a-f]{64})")
POINT = re.compile(r"points/cycle_[0-9]{3}/(?:point_result[.]json|progress[.]json|forces/(G[35])/[0-9a-f]{64}/\1_force[.]json)")


def restored_point_records(runs, output, dest, job, archive_id):
    try:
        args = job["args"]
        if not str(archive_id).isdigit() or int(archive_id) <= 0 or args.count("--resume") != 1:
            return {}
        resume = args[args.index("--resume") + 1]
        match = PRODUCER.fullmatch(resume)
        if not match or not (output / "restoration.json").is_file():
            return {}
        run, attempt, case, _, _ = match.groups()
        previous = runs / run / ("extension-" + attempt + "-" + case)
        if previous.resolve() != runs.resolve() / run / previous.name or previous.resolve() == dest.resolve():
            return {}
        restored = json.loads((output / "restoration.json").read_bytes())
        old_manifest = (previous / "run.json").read_bytes()
        if (restored["producer"] != resume or restored["producer_manifest_rewritten"] is not False
                or hashlib.sha256(old_manifest).hexdigest() != restored["manifest_sha256"]):
            return {}
        old = json.loads(old_manifest)
        if (str(old["run_id"]), str(old["attempt"]), old["case"]) != (run, attempt, case):
            return {}
        old_out = previous / "output"
        identity = (output / "history_identity.json").read_bytes()
        signed = old["outputs"]["history_identity.json"]
        digest = hashlib.sha256(identity).hexdigest()
        if (identity != (old_out / "history_identity.json").read_bytes()
                or signed != {"bytes": len(identity), "sha256": digest}
                or restored["restored_members"]["history_identity.json"] != digest
                or json.loads(identity)["contract"] != restored["contract"]):
            return {}
        result = {}
        for name, sha in restored["restored_members"].items():
            if POINT.fullmatch(name) and old["outputs"][name]["sha256"] == sha:
                result[name] = old_out / name, old["outputs"][name]
        return result
    except (KeyError, ValueError, IndexError, OSError, RuntimeError, TypeError):
        return {}


def link_restored_point(source, dest, current, candidate, runs):
    if not candidate:
        return False
    try:
        old, signed = candidate
        if signed != current or os.path.lexists(dest):
            return False
        regular = old.resolve(strict=True)
        parts = regular.relative_to(runs.resolve(strict=True)).parts
        # The very first coarse field may use a producer-specific point folder.
        if (len(parts) < 5 or not parts[0].isdigit() or not re.fullmatch(r"extension-[0-9]+-[A-Za-z0-9_-]{1,80}", parts[1])
                or parts[2] != "output" or regular.suffix != ".json" or not stat.S_ISREG(regular.lstat().st_mode)):
            return False
        data = regular.read_bytes()
        if len(data) != current["bytes"] or hashlib.sha256(data).hexdigest() != current["sha256"] or data != source.read_bytes():
            return False
        dest.symlink_to(os.path.relpath(regular, dest.parent))
        return True
    except (OSError, ValueError, TypeError, KeyError, RuntimeError):
        return False
