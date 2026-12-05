"""Read the tracked byte total of this engineering directory from the local Git tree."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    task = Path(__file__).resolve().parents[1]
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    raw = git(root, "ls-tree", "-r", "-l", "-z", "--full-tree", "HEAD", "--", relative)
    entries = []
    by_first = defaultdict(int)
    by_run = defaultdict(int)
    for record in raw.split(b"\0"):
        if not record:
            continue
        header, name = record.split(b"\t", 1)
        mode, kind, oid, size = header.split()
        if kind != b"blob":
            continue
        full = name.decode("utf-8")
        if not full.startswith(relative + "/"):
            raise ValueError("Git returned a path outside the engineering directory")
        path = full[len(relative) + 1:]
        count = int(size)
        entries.append(dict(path=path, bytes=count, git_blob=oid.decode("ascii")))
        by_first[path.split("/")[0]] += count
        parts = path.split("/")
        if len(parts) >= 4 and parts[:2] == ["results", "runs"]:
            by_run[parts[2]] += count
    limit = 200000000
    total = sum(item["bytes"] for item in entries)
    result = dict(
        schema="q151-tracked-directory-bytes-v1",
        source_commit=git(root, "rev-parse", "HEAD").decode().strip(),
        task=relative,
        root_README_git_blob=git(root, "rev-parse", "HEAD:README.md").decode().strip(),
        measured_at_UTC=datetime.now(timezone.utc).isoformat(),
        tracked_blob_count=len(entries),
        tracked_total_bytes=total,
        directory_limit_bytes=limit,
        remaining_bytes=limit-total,
        within_existing_directory_limit=total < limit,
        git_metadata_sha256=hashlib.sha256(raw).hexdigest(),
        grouped_bytes=dict(sorted(by_first.items())),
        largest_run_directories=sorted(
            [dict(run_id=k, bytes=v) for k, v in by_run.items()],
            key=lambda row: row["bytes"], reverse=True)[:24],
        largest_tracked_files=sorted(entries, key=lambda row: row["bytes"], reverse=True)[:16],
        read_only=True,
        physics_file_contents_read=0,
        new_shell_evaluations=0,
        scope="Tracked Git blob bytes at this immutable commit. This is directory housekeeping, not a new physical convergence criterion."
    )
    args.out.mkdir(parents=True, exist_ok=True)
    target = args.out / "tracked_directory_bytes.json"
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in (
        "source_commit", "tracked_blob_count", "tracked_total_bytes", "remaining_bytes",
        "within_existing_directory_limit")}, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
