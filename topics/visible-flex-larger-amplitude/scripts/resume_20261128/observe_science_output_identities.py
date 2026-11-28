#!/usr/bin/env python3
"""Record source, run, whole-output identities and finite conclusions, with no output copies."""
import argparse
import hashlib
import json
from pathlib import Path

import observe_run48_readme_publications as runner


_hashes = {}
_publish = runner.publish


def identity(path,root):
    with path.open("rb") as stream:
        import os
        st = os.fstat(stream.fileno())
        key = (str(path),st.st_ino,st.st_mtime_ns,st.st_size)
        if key not in _hashes:
            h = hashlib.sha256()
            for block in iter(lambda:stream.read(1<<20),b""):
                h.update(block)
            _hashes[key] = h.hexdigest()
    return dict(path=str(path.relative_to(root)),bytes=st.st_size,sha256=_hashes[key])


def documents(value,note):
    root = Path(value["command"][-1])
    result = {}
    if not root.is_dir():
        return result,{}
    terminal = bool(value.get("terminal"))
    parents = list(sorted(root.rglob("closed-geometry-index.json")))
    paths = list(sorted(root.rglob("*"))) if terminal else (
            list(sorted(root.glob("stage-*-return.json")))+list(sorted(root.glob("stage-*-transfer.json")))+
            [root/"summary.json",root/"checkpoint-latest.json",root/"worker-events.json"]+parents)
    files = []
    for p in paths:
        if p.is_file() and not p.name.endswith(".tmp"):
            files.append(identity(p,root))
    summary = next((item for item in files if item["path"]=="summary.json"),None)
    if summary:
        result["summary"] = dict(file=summary)
    # The identity of the full inventory is available even if its text
    # cannot fit. Never split data or the inventory to fit a public limit.
    inventory = (json.dumps(files,separators=(",",":"),sort_keys=True)+"\n").encode()
    result["runner_output_inventory"] = dict(file_count=len(files),bytes=len(inventory),
                                             sha256=hashlib.sha256(inventory).hexdigest(),
                                             terminal=terminal)
    if len(inventory)<26000:
        result["runner_output_inventory"]["files"] = files
    conclusions = {}
    for p in parents:
        if p.stat().st_size>=100000:
            continue
        try:
            with p.open() as fin:
                obj = json.load(fin)
        except (OSError,ValueError):
            continue
        extrema = obj.get("finite_extrema",{})
        measured = {}
        for k in ("relative_gram_op","abs_principal_curvature","maximum_ordered_inverse_normal_chord",
                  "finite_mesh_hausdorff_lower","possible_extra_contact_pairs"):
            row = extrema.get(k)
            if isinstance(row,dict) and isinstance(row.get("max"),(int,float)):
                measured[k] = row["max"]
        conclusions[str(p.relative_to(root))] = dict(point_sha256=obj.get("point_sha256"),
            all_requested_finite_phases=obj.get("all_phase_measurements_returned"),
            all_requested_meshes=obj.get("complete_requested_meshes"),
            phase_count=obj.get("phase_count"),finite_maxima=measured)
    if conclusions:
        result["finite_terminal_conclusions"] = conclusions
    return result,{}


def publish(value,note):
    clean = dict(value)
    # A physical jet, checkpoint, stage packet or subprocess log is never
    # republished in the attempt note. Whole program log hashes remain.
    clean.pop("latest_observed_scalar_line",None)
    clean.pop("returned_terminal_log_lines",None)
    inv = clean.get("whole_runner_field_files")
    if isinstance(inv,dict):
        clean["whole_runner_field_files"] = {k:v for k,v in inv.items()
              if k in ("complete_inventory","original_file_count")}
    if clean.get("scientific_summary"):
        clean["scientific_summary"] = {"file":clean["scientific_summary"]["file"]}
    return _publish(clean,note)


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args = p.parse_args()
    runner.scientific_documents = documents
    runner.publish = publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
