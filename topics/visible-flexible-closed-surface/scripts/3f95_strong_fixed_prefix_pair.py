"""Prepare the four true collar/disk/h12/h24 files once and reuse them for different physical position trials."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS


ROOT=Path(__file__).resolve().parent


def load(k):
    path=ROOT/(k+".py")
    spec=importlib.util.spec_from_file_location(k,path);m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m);return m


def sha(p):
    with Path(p).open("rb") as fp:return hashlib.file_digest(fp,"sha256").hexdigest()


def prepare(o):
    B=load("3f95_strong_terminal_mean_position")
    seq,grid,coeff=B.original_prefix(NS(work=o.work,legacy_source=o.legacy_source,new_literal=True))
    names=("collar","port","frozen","seed","native_grid","native_coeff","native_certificate")
    files=dict(zip(names,[*seq,grid,coeff,grid.parent/"r332-r330-candidate-proof.json"],strict=True))
    data={k:{"path":str(v.resolve()),"sha256":sha(v)} for k,v in files.items()}
    with o.file.open("x") as out:json.dump(data,out,indent=2);out.write("\n")
    print(json.dumps({"stage":"one-actual-four-file-prefix","file_sha256":sha(o.file),
                      "actual_inputs":[data[n]["sha256"] for n in names[:4]]}),flush=True)


def run(o):
    m=load("3f95_strong_round_cuff_actual" if o.mode=="round" else "3f95_strong_ascending_vertical_positions")
    m.fixture()
    data=json.loads(o.file.read_text())
    paths={k:Path(v["path"]) for k,v in data.items()}
    if any(sha(p)!=data[k]["sha256"] for k,p in paths.items()):raise ArithmeticError("Changed physical prefix file")
    o.work.mkdir(parents=True,exist_ok=True)
    seq=[paths[k] for k in ("collar","port","frozen","seed")]
    def existing(args):return seq,paths["native_grid"],paths["native_coeff"]
    m.R.B.original_prefix=existing
    opt=NS(work=o.work,manifest=None,legacy_source=None)
    if o.mode=="round":m.run(opt)
    else:m.observe(m.initial(opt),o.work)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("prepare","round","ascending"));p.add_argument("work",type=Path)
    p.add_argument("file",type=Path);p.add_argument("--legacy-source",type=Path)
    o=p.parse_args()
    if o.mode=="prepare":
        if not o.legacy_source:p.error("The actual historical solver source is needed for the four-input production")
        prepare(o)
    else:run(o)
