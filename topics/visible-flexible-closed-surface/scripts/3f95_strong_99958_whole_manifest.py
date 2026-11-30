"""Select an actual completed production stage and verify its complete input chain before proof."""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ROLES=("collar","port","frozen","seed","core","physical","chart")


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def checked(data):
    files=data["files"]; ids=data["sha256"]
    if set(files)!=set(ids) or set(files) not in (set(ROLES),set(ROLES)|{"background"}):
        raise ValueError("Incomplete actual spatial specification")
    for k,v in files.items():
        if digest(v)!=ids[k]:
            raise ValueError(("Physical file changed",k))
    if (data["physical_sha"]!=ids["physical"] or data["chart_sha"]!=ids["chart"] or data["frozen"]!=ids["frozen"] or
        digest(data["terminal_geometry_path"])!=data["terminal_whole_geometry"]):
        raise ValueError("The shape, marking, frozen metric or complete geometry receipt differs")
    geometry=json.loads(Path(data["terminal_geometry_path"]).read_text())
    if (geometry["remaining"]!=0 or geometry["checkedAxis"]!=[0,1] or geometry["overlapSHA"]!=ids["physical"] or
        geometry.get("frozenSpatialCorrectionSHA")!=ids.get("background")):
        raise ArithmeticError("No matching whole-domain geometry proof")
    for k in ("physical","chart","background","nest_parent"):
        p=data["comparison_parent"][k]
        a=data["comparison_parent_sha256"][k]
        if (digest(p) if p else None)!=a or (k in ("physical","chart") and not p):
            raise ValueError(("Invalid marked predecessor",k))
    parent=data["exact_nest_parent"]
    if (digest(parent) if parent else None)!=data["exact_nest_parent_sha256"]:
        raise ValueError("The exact refinement ancestor differs")
    if not math.isfinite(data["terminal_common_grid_peak"]) or data["terminal_common_grid_peak"]<0:
        raise ValueError("Invalid actual common-grid peak")
    return files


def select(o):
    stages=[]
    with o.log.open() as f:
        for line in f:
            s=line.lstrip()
            if not s.startswith("{") or '"Sobolev-actual-result"' not in s:
                continue
            data=json.loads(s)
            if data.get("stage")=="Sobolev-actual-result":
                stages.append(data)
    if not stages:
        raise ValueError("No completed actual production stage")
    end=stages[-1]
    if o.require_fine and not end.get("exact_nest_parent"):
        raise ValueError("The scheduled fine production stage did not complete")
    for row in stages:
        checked(row)
        if row["terminal_accepted_count"]!=len(row["history"]):
            raise ArithmeticError("Incomplete accepted control history")
    clean={k:v for k,v in end.items() if k not in ("history","stage")}
    clean["accepted_total"]=sum(row["terminal_accepted_count"] for row in stages)
    text=json.dumps(clean,indent=2,allow_nan=False)+"\n"
    o.manifest.write_text(text)
    result=dict(accepted=clean["accepted_total"],peak=clean["terminal_common_grid_peak"],field=clean["physical_sha"])
    if o.github_output:
        with o.github_output.open("a") as f:
            for k,v in result.items():
                print(f"{k}={v}",file=f)
    print(json.dumps(dict(stage="selected-actual-Sobolev-geometry-proved-field",manifest=digest(o.manifest),**result)),flush=True)


def proof(o):
    data=json.loads(o.manifest.read_text())
    files=checked(data);cp=data["comparison_parent"]
    cmd=[sys.executable,"-u",str(ROOT/"3f95_strong_99958_correlated_gram.py"),*[files[k] for k in ROLES],str(o.work),
         "--angles",str(o.angles),"--radial",str(o.radial),"--depth",str(o.depth),"--moments","--phase-witness",
         "--coarse-physical",cp["physical"],"--coarse-chart",cp["chart"],"--coarse-angles",str(o.angles)]
    for flag,p in (("--background",files.get("background")),("--nest-parent",data["exact_nest_parent"]),
                   ("--coarse-background",cp["background"]),("--coarse-nest-parent",cp["nest_parent"])):
        if p:
            cmd.extend((flag,p))
    print(json.dumps(dict(stage="actual-same-runner-composed-proof-command",selected=data["physical_sha"],command=cmd)),flush=True)
    subprocess.run(cmd,check=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("select");a.add_argument("log",type=Path);a.add_argument("manifest",type=Path)
    a.add_argument("--github-output",type=Path);a.add_argument("--require-fine",action="store_true")
    b=sub.add_parser("proof");b.add_argument("manifest",type=Path);b.add_argument("work",type=Path)
    b.add_argument("--angles",type=int,default=256);b.add_argument("--radial",type=int,default=500);b.add_argument("--depth",type=int,default=2)
    opts=ap.parse_args()
    (select if opts.mode=="select" else proof)(opts)
