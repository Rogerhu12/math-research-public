"""Export directly from an accepted physical position and four authenticated writer inputs."""
import argparse
import errno
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--work", type=Path, required=True, help="Local native recovery root with checked training and direction archives")
parser.add_argument("--export-root", type=Path, help="Alternate temporary filesystem for mesh generation and all four user files")
args = parser.parse_args()
work = args.work.resolve()
export_root = args.export_root.resolve() if args.export_root else work
export_root.mkdir(exist_ok=True, parents=True)
production = work / "original-native-paged"
stage = production / "h2-c2-m48-g12-04r1"
field_sha = "5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8"
journal = "49414816ca22b5d05260ce05d7c62e17bb8eaa2a6d5c07af32eb9851340ff5a7"
trial = stage / ("nonlinear-trial-" + field_sha + ".npz")
directions = work / "original-native-checked-directions" / journal
training = "31e650d44b80327e64a9076231530245765813a5a8dfc2c3f749ea6a53e72cd2"
observe = work / "original-native-observation-history" / stage.name / ("observe-" + training)
expected_mesh = {
    "0": ("0", "35ae84ff330d0cdcfc7db6f241410f843c3221d175521df670847f50abf09aef"),
    "1/4": ("quarter", "6d94e6f957a050fbb9585cf985881c8225bec0b999507c63957f41ade2a70318"),
    "1/2": ("half", "e90790e3e31d669c81129b34d4ee73225b9a4130b6ff0cfec0447f0912d5778d")
}

def sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()

def read(path):
    return json.loads(path.read_text())

direction = read(directions / "checked-original-direction-before-observation.json")
if (
    direction["binding"]["native_journal"] != journal
    or direction["change_sha256"] != sha(directions / "checked-original-direction-before-observation.npy")
    or direction["factor_record_sha256"] != sha(directions / "native-factor-complete.json")
    or sha(trial) != field_sha
):
    raise ValueError("Original numerical trial does not match its checked physical solver handoff")

paths = {
    "field": trial,
    "grid": stage / "grid.json",
    "query_report": stage / "exact-tail-queries.json",
    "query_cache": stage / "exact-tail-queries.json.npz",
}
identity = {k + "_sha256": sha(p) for k, p in paths.items()}
if any(identity[k+"_sha256"] != direction["binding"]["inputs"][k] for k in ("grid", "query_report", "query_cache")):
    raise ValueError("Changed original writer input")
row_files = sorted(observe.glob("row-*.json"))
if len(row_files) != 244:
    raise ValueError("Expected all 244 actual nonlinear rows")
rows = [read(f) for f in row_files]
if any(row["j"] != i or row["binding"] != training for i,row in enumerate(rows)):
    raise ValueError("Mixed physical training observations")
peak = max(row["stat"]["metric_peak"] for row in rows)
if peak != 5.376994763128501e-10:
    raise ValueError("Unexpected original accepted position")
identity.update(schema="accepted-native-G12-physical-input-binding-only", corrected_direction_sha256=direction["change_sha256"],
                real_training_observer=training, real_training_rows=len(rows), actual_training_peak=peak,
                meaning="Four original writer input identities. The complete independent local observation report is recorded separately.")
descriptor = export_root / "original-5778-mesh-input-binding-only"
descriptor.mkdir(exist_ok=True)
for filename,key in (("grid.json","grid"),("exact-tail-queries.json","query_report"),("exact-tail-queries.json.npz","query_cache"),("result.json.field.npz","field")):
    link = descriptor / filename
    if link.exists():
        if sha(link) != identity[key+"_sha256"]:
            raise ValueError("Different physical writer input at destination")
    else:
        link.symlink_to(paths[key].resolve())
descriptor_report = descriptor / "result.json"
if descriptor_report.is_file() and read(descriptor_report) != identity:
    raise ValueError("Different existing four-input description")
descriptor_report.write_text(json.dumps(identity, sort_keys=True, indent=2)+"\n")
scripts = work / "runtime-topic" / "scripts"
out = (production if export_root == work else export_root) / "three-authenticated-historical-STLs"
if out.exists() and not (out/"identity.json").is_file():
    # Leave partial earlier exports intact; the original writer requires a fresh directory.
    old = out.with_name(out.name+".incomplete-"+str(time.time_ns()))
    out.rename(old)
if not (out/"identity.json").exists():
    subprocess.run([sys.executable, "-u", str(scripts/"3f95_r262_export_meshes.py"), "--scripts", str(scripts),
                    "--work", str(production), "--field-dir", str(descriptor), "--out", str(out)], check=True)
receipt=read(out/"identity.json")
if receipt["field_sha256"] != field_sha or not receipt["historical_field_equal"] or set(receipt["mesh_sha256"])!=set(expected_mesh):
    raise ValueError("Historical mesh field mismatch")
manifest=read(out/"mesh-manifest.json")
if manifest["fieldSHA256"] != field_sha or manifest["topology"] is None or sha(out/"mesh-manifest.json") != receipt["mesh_manifest_sha256"]:
    raise ValueError("Mesh manifest binding mismatch")
items=[(trial,"R262-5778bee4c19c-G12-field.npz",field_sha)]
for row in manifest["meshFiles"]:
    t=row["timeExact"]; label,h=expected_mesh[t];p=out/row["file"]
    if sha(p)!=h or p.stat().st_size!=4471284 or receipt["mesh_sha256"][t]!=h or not receipt["historical_mesh_equal"][t]:
        raise ValueError("Wrong direct STL")
    items.append((p,"R262-5778bee4c19c-time-"+label+".stl",h))
if len(items)!=4:raise ValueError("Incomplete material frames")
deliver=export_root/"original-5778-verified-final"
deliver.mkdir(exist_ok=True)
for src,name,h in items:
    dest=deliver/name
    if dest.exists():
        if sha(dest)!=h:raise ValueError("A different output already occupies "+name)
    else:
        try:
            os.link(src,dest)
        except OSError as error:
            if error.errno != errno.EXDEV:
                raise
            with tempfile.NamedTemporaryFile(dir=deliver,delete=False) as temp:
                tmp = Path(temp.name)
            try:
                shutil.copyfile(src,tmp)
                if sha(tmp) != h:
                    raise IOError("Cross-filesystem copy changed " + name)
                os.replace(tmp,dest)
            finally:
                tmp.unlink(missing_ok=True)
    print(name, dest.stat().st_size, sha(dest),flush=True)
