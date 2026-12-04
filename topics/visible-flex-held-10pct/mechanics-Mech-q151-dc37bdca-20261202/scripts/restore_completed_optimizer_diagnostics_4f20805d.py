"""Restore the original optimizer progress files for older finished fields."""
import csv
import hashlib
import io
from pathlib import Path
import tarfile
import tempfile


def restore(base):
    folder = base / "results/source_receipts"
    prefix = "completed_original_optimizer_diagnostics_4f20805d"
    with (folder / (prefix + ".csv")).open() as source:
        records = {r["path"]:r for r in csv.DictReader(source)}
    with tarfile.open(folder / (prefix + ".tar.gz"), "r:gz") as archive:
        seen = set()
        for member in archive:
            key = member.name
            path = Path(key)
            if (key not in records or key in seen or not member.isfile() or path.is_absolute() or ".." in path.parts
                    or path.parts[:2] != ("results", "runs") or path.name != "progress.json"):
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
    print("Original completed optimizer diagnostics:", restore(Path(__file__).resolve().parents[1]))
