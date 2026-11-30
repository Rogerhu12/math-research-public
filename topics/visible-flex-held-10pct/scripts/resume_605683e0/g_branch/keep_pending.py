"""Keep the latest returned or interrupted full-field Jacobian input after a native run."""
import json
from pathlib import Path
import shutil
import sys

from restore import digest, read

work, save = map(Path, sys.argv[1:])
patterns = ("latest-unaccepted-nodal-checkpoint.json", "latest-unaccepted-newton-nodal.json")
files = [p for pattern in patterns for p in work.rglob(pattern)]
if files:
    pointer = max(files, key=lambda p: p.stat().st_mtime_ns)
    obj = read(pointer)
    name = obj["file"]
    field = pointer.parent / name
    if Path(name).name != name or digest(field) != obj["sha256"]:
        raise ValueError("Broken terminal checkpoint")
    dest = save / "last-full-Newton-input"
    dest.mkdir(parents=True, exist_ok=True)
    for p in (pointer, field, pointer.parent/"run.json", pointer.parent/"gauge-first-boundary.json",
              pointer.parent.parent.parent/"command.json", pointer.parent.parent.parent/"core.json",
              work/(pointer.parent.name+"-core.json")):
        if p.is_file():
            shutil.copyfile(p, dest/p.name)
    print(json.dumps(dict(original_path=str(pointer.relative_to(work)), sha256=obj["sha256"])))
