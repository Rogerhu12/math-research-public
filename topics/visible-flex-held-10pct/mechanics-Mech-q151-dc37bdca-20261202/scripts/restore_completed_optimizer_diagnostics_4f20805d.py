"""Restore original optimizer progress and first-level contact cycle records."""
import csv
import hashlib
from pathlib import Path
import tarfile
import tempfile


def restore(base, prefix="completed_original_optimizer_diagnostics_4f20805d", member_name="progress.json"):
    folder = base / "results/source_receipts"
    with (folder / (prefix + ".csv")).open() as source:
        records = {r["path"]:r for r in csv.DictReader(source)}
    with tarfile.open(folder / (prefix + ".tar.gz"), "r:gz") as archive:
        seen = set()
        for member in archive:
            key = member.name
            path = Path(key)
            if (key not in records or key in seen or not member.isfile() or path.is_absolute() or ".." in path.parts
                    or path.parts[:2] != ("results", "runs") or path.name != member_name):
                raise ValueError("Unexpected optimizer diagnostic member")
            target = base / path
            if target.parent.resolve() != base.resolve() / path.parent or target.is_symlink():
                raise ValueError("Unexpected optimizer diagnostic location")
            data = archive.extractfile(member).read()
            row = records[key]
            if len(data) != int(row["original_bytes"]) or hashlib.sha256(data).hexdigest() != row["original_sha256"]:
                raise ValueError("Original optimizer diagnostic differs: " + key)
            target.parent.mkdir(exist_ok=True, parents=True)
            if target.exists():
                if target.read_bytes() != data:
                    raise ValueError("Different local optimizer diagnostic: " + key)
            else:
                with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as f:
                    f.write(data)
                    tmp = Path(f.name)
                tmp.replace(target)
            seen.add(key)
        if seen != records.keys():
            raise ValueError("Incomplete optimizer diagnostic archive")
    return len(seen)


if __name__ == "__main__":
    base = Path(__file__).resolve().parents[1]
    print("Original completed optimizer diagnostics:", restore(base))
    print("Original first-level contact cycles:",
          restore(base, "contact_first_level_original_cycles_4f20805d", "cycle.json"))
