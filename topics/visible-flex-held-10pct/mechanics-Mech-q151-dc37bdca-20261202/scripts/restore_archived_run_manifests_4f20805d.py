"""Restore archived run-manifest bodies exactly from their immutable Git commits."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def main():
    task = Path(__file__).resolve().parents[1]
    registry = task/"results/source_receipts/archived_run_manifest_bodies_4f20805d.json"
    if not registry.exists():
        print("No additional archived run manifests to restore.")
        return
    data = json.loads(registry.read_bytes())
    if data["schema"] != "q151-exact-git-manifest-recovery-v1" or data["owner_session"] != "Mech-q151-4f20805d-20261202":
        raise ValueError("Different recovery owner")
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    pending = defaultdict(list)
    def verify(item):
        name = Path(item["path"])
        if name.is_absolute() or ".." in name.parts or not item["path"].startswith("results/runs/") or name.name != "run.json":
            raise ValueError("Out-of-scope recovery path")
        path = task/name
        if not path.exists():
            return False
        raw = path.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"] or blob != item["git_blob"]:
            raise ValueError("Existing local manifest is not the archived original: " + item["path"])
        return True
    for item in data["files"]:
        if not verify(item):
            pending[item["source_commit"]].append(item)
    restored = 0
    for source, items in pending.items():
        if len(source) != 40 or any(c not in "0123456789abcdef" for c in source):
            raise ValueError("Invalid immutable source commit")
        probe = subprocess.run(["git", "cat-file", "-e", source+"^{commit}"], cwd=root,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if probe.returncode:
            subprocess.check_call(["git", "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", source], cwd=root)
        paths = [relative+"/"+item["path"] for item in items]
        subprocess.check_call(["git", "restore", "--source="+source, "--worktree", "--", *paths], cwd=root)
        for item in items:
            if not verify(item):
                raise ValueError("Restoration did not produce the original body")
        restored += len(items)
    print(json.dumps(dict(restored_original_manifest_bodies=restored,
                          verified_registered_bodies=len(data["files"]), numerical_recomputations=0)))

if __name__ == "__main__":
    main()
