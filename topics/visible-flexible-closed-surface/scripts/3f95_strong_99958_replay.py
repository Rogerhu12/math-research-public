#!/usr/bin/env python3
"""Recover the available registered R327/99958 parents once, then run a new physical solve."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

S=Path(__file__).resolve().parent
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
def module(name):
    spec=importlib.util.spec_from_file_location(name,S/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(stage,**v): print(json.dumps({"stage":stage,**v}),flush=True)
def run(cmd):subprocess.run(list(map(str,cmd)),check=True)
def py(name,*args):run([sys.executable,"-u",S/(name+".py"),*args])

def main(o):
    work=o.work.resolve();work.mkdir(parents=True,exist_ok=True)
    expected=module("3f95_strong_99958_frame").EXPECTED.copy()
    expected.update(local42="c22f9b8eef3a729bf8ccbc9e3b5acedb21eb0d621483b57b19572aa47259b7a2",
                    e599="e59910916e5670697f2850c13a648ec9b45ea824ac0c896fa7da4338f617cc7d",
                    inner="7b70bb62f5ad74ab6c5a55fb98b637ab9f1479451b753526db238c1b60aa06e8",
                    wide24="e298c87c76a5929569b48e5a9715376637e71524af4f4ab4e803bc4fae599c2a",
                    cb4c="cb4c8eae12c7b042825ba2856d5440fbc89a06974c535b77746c4e01aa433e28")
    actual={};by_hash={v:k for k,v in expected.items()}
    for root in o.checkpoint:
        if not root.exists():continue
        for p in root.rglob("*"):
            if not p.is_file() or p.suffix not in (".npz",".json") or p.stat().st_size>170_000_000:continue
            k=by_hash.get(digest(p))
            if k and k not in actual:actual[k]=p.resolve()
    emit("checkpoint-index",found={k:str(p) for k,p in actual.items()})
    def register(k,p):
        p=Path(p)
        h=digest(p);expected_id=expected.get(k)
        emit("replay-parent",name=k,sha=h,historical=(h==expected_id if expected_id else None))
        if expected_id and h!=expected_id and not o.new_literal:
            raise ValueError(f"{k} differs from the historical literal on this backend")
        actual[k]=p;return p
    if "collar" not in actual:
        p=work/"k617-level6144.npz"
        if not p.exists():py("3f95_strong_material_collar","--angular-primitive","--levels",6144,"--out",p.with_suffix(".json"))
        register("collar",p)
    if "port" not in actual:
        provider=module("3f95_r329_m15_port_replay")
        paths=provider.provide_disk(work/"disk",scripts=S,new_candidate=o.new_literal,existing=False)
        register("port",paths["port"])
    collar,port=actual["collar"],actual["port"]
    if "frozen" not in actual or "seed" not in actual:
        legacy=work/"legacy-scripts";legacy.mkdir(exist_ok=True)
        for p in S.iterdir():
            if p.name in ("3f95_short_curvature_bridge.py","3f95_strong_raised_bridge.py") or not p.is_file():continue
            target=legacy/p.name
            if not target.exists():target.symlink_to(p.resolve())
        shutil.copyfile(S/"3f95_strong_raised_bridge.py",legacy/"3f95_strong_raised_bridge.py")
        source=legacy/"3f95_short_curvature_bridge.py"
        if o.legacy_source:shutil.copyfile(o.legacy_source,source)
        elif not source.exists():
            repo=Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],cwd=S,text=True).strip())
            relative=(S/source.name).relative_to(repo).as_posix()
            source.write_bytes(subprocess.check_output(["git","-C",str(repo),"show","efc44bdf86c736c2e2bda2fa280f9c7bf6d07681:"+relative]))
        if digest(source)!="093ecd5ba0940da0de752dfc02dfacc11d22bdea7d1cf739ad201ec97c8a29e9":
            raise ValueError("Wrong legacy h12/h24 solver")
        cli=[sys.executable,"-u",legacy/"3f95_strong_raised_bridge.py","--port-height","1.55",collar,port]
        if "frozen" not in actual:
            p=work/"h12.npz"
            if not p.exists():run([*cli,p,"--length",1.23,"--spans",12,"--modes",6,"--steps",35,"--penalty",.012,"--support-weight",.045,"--support-limit",.18,"--curvature-limit",7.9])
            register("frozen",p)
        if "seed" not in actual:
            p=work/"h24.npz"
            if not p.exists():run([*cli,p,"--initial",actual["frozen"],"--frozen",actual["frozen"],"--length",1.23,"--spans",24,"--modes",11,"--steps",13,"--penalty",.017,"--support-weight",.025,"--support-limit",.24,"--curvature-limit",8.0])
            register("seed",p)
    prefix=[collar,port,actual["frozen"],actual["seed"]]
    if not (work/"intrinsic-curvature.json").exists():py("3f95_strong_99958_target_curvature",*prefix[:3],"--out",work/"intrinsic-curvature.json")
    def produce(k,program,front,*opts):
        if k in actual:return actual[k]
        p=work/(k+".npz")
        if not p.exists():py(program,*prefix,*front,p.with_suffix(".json"),*opts)
        return register(k,p)
    if "core" not in actual or ("overlay" not in actual and "cb4c" not in actual and "wide24" not in actual):
        if "inner" not in actual:
            if "e599" not in actual:
                if "local42" not in actual:
                    s15=produce("s15","3f95_strong_local_bridge",[],"--height",1.55,"--region",0,.36,"--spans",15,"--modes",18,"--steps",8)
                    s30=produce("s30","3f95_strong_banded_local",[s15],"--spans",30,"--modes",30,"--steps",9)
                    produce("local42","3f95_strong_banded_local",[s30],"--spans",60,"--modes",42,"--steps",12)
                produce("e599","3f95_strong_small_xyz",[actual["local42"]],"--length-rows","--steps",16)
            produce("inner","3f95_strong_conditioned_xyz",[actual["e599"]],"--length-rows","--steps",12)
        e=work/"overlap-xyz-01.npz"
        if not e.exists():py("3f95_strong_overlapping_xyz","solve",*prefix,actual["inner"],e.with_suffix(".json"),"--length-rows","--steps",32)
        c=work/"alternate-xyz-01.npz";w=c.with_suffix(".overlay.npz")
        if not c.exists() or not w.exists():
            if c.exists() or w.exists():raise ValueError("Incomplete alternate pair in a reused temporary directory")
            py("3f95_strong_alternate_xyz",*prefix,actual["inner"],e,c.with_suffix(".json"),"--length-rows")
        register("core",c);register("wide24",w)
    if "overlay" not in actual:
        if "cb4c" not in actual:
            produce("cb4c","3f95_strong_signed_wide_xyz",[actual["core"],actual["wide24"]],"--steps",24,"--bands",0,1,2,3,4,5,6,7,8,9,10,12,15,20,33,48,63,80)
        produce("overlay","3f95_strong_normal_projection",[actual["core"],actual["cb4c"]],"--steps",3)
    stage=work/"new-frame"
    command=[sys.executable,"-u",S/"3f95_strong_99958_frame.py",*prefix,actual["core"],actual["overlay"],stage,"--steps",o.steps]
    if o.new_literal:command.append("--new-literal")
    if o.spans:command.extend(["--spans",o.spans])
    emit("new-actual-solve",inputs={k:str(v) for k,v in actual.items() if k in expected},command=list(map(str,command)))
    accepted=[];proc=subprocess.Popen(list(map(str,command)),stdout=subprocess.PIPE,text=True)
    for line in proc.stdout:
        print(line,end="",flush=True)
        try:q=json.loads(line)
        except json.JSONDecodeError:continue
        if q.get("stage")=="accepted-full-field":accepted.append(q)
    if proc.wait():raise subprocess.CalledProcessError(proc.returncode,command)
    if o.material or o.cdf:
        old=Path(accepted[-1]["state"]) if accepted else actual["overlay"]
        if accepted:peak=accepted[-1]["peak"]
        else:peak=json.loads((stage/"initial-global.json").read_text())["allKnots"]["wholeAndSeam"][-1]["peak"]
        if o.material:py("3f95_strong_99958_material",*prefix,actual["core"],old,work/"new-material.json","--baseline",peak)
        if o.cdf:py("3f95_strong_99958_angular_cdf",*prefix,actual["core"],old,work/"new-cdf.json","--baseline",peak,"--density",o.density)
    if o.geometry and accepted:
        fr=work/"frenet.json"
        if not fr.exists():run(["node",S/"3f95_strong_material_frenet.cjs",fr])
        out=work/"new-field-geometry.json";sel=Path(accepted[-1]["state"])
        py("3f95_strong_rebudgeted_bridge_geometry",collar,port,actual["seed"],fr,actual["core"],sel,out)
        q=json.loads(out.read_text());emit("changed-domain-continuous-geometry",state=digest(sel),receipt=digest(out),remaining=q["remaining"],historical_parent_identity={k:digest(actual[k])==expected[k] for k in ("collar","port","seed","core")},requires_own_unchanged_domain_if_parent_differs=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("work",type=Path)
    p.add_argument("--checkpoint",type=Path,action="append",default=[])
    p.add_argument("--legacy-source",type=Path,help="Archived efc44bdf original curvature solver when this script runs from a git archive")
    p.add_argument("--cdf",action="store_true");p.add_argument("--density",type=int,default=1536);p.add_argument("--spans",type=int);p.add_argument("--new-literal",action="store_true");p.add_argument("--material",action="store_true");p.add_argument("--geometry",action="store_true");p.add_argument("--steps",type=int,default=5)
    main(p.parse_args())
