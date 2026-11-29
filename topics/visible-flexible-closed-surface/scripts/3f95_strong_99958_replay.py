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
    def frame(command):
        results=[];proc=subprocess.Popen(list(map(str,command)),stdout=subprocess.PIPE,text=True)
        for line in proc.stdout:
            print(line,end="",flush=True)
            try:q=json.loads(line)
            except json.JSONDecodeError:continue
            if q.get("stage")=="accepted-full-field":results.append(q)
        if proc.wait():raise subprocess.CalledProcessError(proc.returncode,command)
        return results
    if o.resume_five:
        previous=work/"frame-5af-scripts";previous.mkdir(exist_ok=True)
        script=previous/"3f95_strong_99958_frame.py"
        for p in S.iterdir():
            dest=previous/p.name
            if p.is_file() and p.name!=script.name and not dest.exists():dest.symlink_to(p.resolve())
        if o.frame_source:buf=o.frame_source.read_bytes()
        else:
            repo=Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],cwd=S,text=True).strip())
            relative=(S/script.name).relative_to(repo).as_posix()
            buf=subprocess.check_output(["git","-C",str(repo),"show","5af3e872febdb09ffb46b7f09d2ad3fe2a5ce09b:"+relative])
        if hashlib.sha1(b"blob "+str(len(buf)).encode()+bytes([0])+buf).hexdigest()!="d6b50b5ab5d391f5efffebe8dffff592ab2096b4":raise ValueError("Wrong first five-step spatial executable")
        script.write_bytes(buf)
        old=actual["overlay"]
        first=frame([sys.executable,"-u",script,*prefix,actual["core"],old,work/"first-five","--steps",5,"--new-literal"])
        if first:actual["overlay"]=Path(first[-1]["state"])
        else:emit("no-accepted-first-stage",selected=str(old))
        matches=all(digest(p)==expected[k] for k,p in zip(("collar","port","frozen","seed"),prefix))
        same=matches and digest(actual["core"])=="aee81199e32c4442791e49fbbb3d5e8c45e53207b92d700b00973a5d8bf61e7b" and digest(old)=="305e1bc7ac1056ee3fd768795ba41ff976f19b3b8ec35431a2a685dc353791aa"
        selected=digest(actual["overlay"]);old57="57ef95314daf014f84fabdc120358bfaf4d2698c55cdd6729729d7ae9a6baae6"
        emit("first-five-physical-predecessor",same_original_inputs=same,historical_57ef=(selected==old57),selected=selected,count=len(first),peak=first[-1]["peak"] if first else None)
        if same and (len(first)!=5 or selected!=old57 or abs(first[-1]["peak"]-.0003316444182471487)>3e-11):
            if not o.new_literal:raise ArithmeticError("First five physical fields were not reproduced on this backend")
            emit("different-first-five-on-current-backend",registered=old57,actual=selected)
    stage=work/"new-frame"
    command=[sys.executable,"-u",S/"3f95_strong_99958_frame.py",*prefix,actual["core"],actual["overlay"],stage,"--steps",o.steps]
    if o.new_literal or o.resume_five:command.append("--new-literal")
    if o.spans:command.extend(["--spans",o.spans])
    emit("new-actual-solve",inputs={k:str(v) for k,v in actual.items() if k in expected},command=list(map(str,command)))
    accepted=frame(command)
    selected_physical=Path(accepted[-1]["state"]) if accepted else actual["overlay"]
    if o.material or o.cdf or o.schur or o.schur_exchange:
        old=Path(accepted[-1]["state"]) if accepted else actual["overlay"]
        if accepted:peak=accepted[-1]["peak"]
        else:peak=json.loads((stage/"initial-global.json").read_text())["allKnots"]["wholeAndSeam"][-1]["peak"]
        if o.material:py("3f95_strong_99958_material",*prefix,actual["core"],old,work/"new-material.json","--baseline",peak)
        if o.cdf:py("3f95_strong_99958_angular_cdf",*prefix,actual["core"],old,work/"new-cdf.json","--baseline",peak,"--density",o.density)
        if o.schur or o.schur_exchange:
            joint=work/"new-joint-schur.json"
            py("3f95_strong_99958_joint_schur",*prefix,actual["core"],old,joint,"--baseline",peak,*(["--exchange"] if o.schur_exchange else []))
            result=json.loads(joint.read_text())
            if result["selected"]:selected_physical=Path(result["physical"])
    if o.continue_joint:
        old=selected_physical
        if o.schur or o.schur_exchange or o.cdf or o.material:raise ValueError("Continuation needs the unmodified W96 predecessor chain")
        py("3f95_strong_99958_fixed_chart_step",*prefix,actual["core"],old,work/"joint-continuation","--continuation-steps",o.continuation_steps)
        # Every new accepted literal received a complete changed-domain certificate
        # inside its actual full-grid line search. The start has the D1 certificate.
        return
    if o.geometry:
        fr=work/"frenet.json"
        if not fr.exists():run(["node",S/"3f95_strong_material_frenet.cjs",fr])
        out=work/"new-field-geometry.json";sel=selected_physical
        py("3f95_strong_rebudgeted_bridge_geometry",collar,port,actual["seed"],fr,actual["core"],sel,out)
        q=json.loads(out.read_text());exterior=all(digest(actual[k])==expected[k] for k in ("collar","port","seed"))
        if q["checkedAxis"]!=[0,.72]:raise ArithmeticError("Certificate missed part of an actual overlay support")
        emit("changed-domain-continuous-geometry",state=digest(sel),receipt=digest(out),remaining=q["remaining"],checked_axis=q["checkedAxis"],historical_parent_identity={k:digest(actual[k])==expected[k] for k in ("collar","port","seed","core")},complete_geometry_by_R336_exterior=(exterior and q["remaining"]==0),both_changed_layer_supports_fully_covered=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("work",type=Path)
    p.add_argument("--checkpoint",type=Path,action="append",default=[])
    p.add_argument("--legacy-source",type=Path,help="Archived efc44bdf original curvature solver when this script runs from a git archive")
    p.add_argument("--resume-five",action="store_true",help="First regenerate the actual W48 five-step successor of run 46297596440 before further refinement")
    p.add_argument("--frame-source",type=Path,help="Archived 5af frame script for worktrees lacking its Git commit")
    p.add_argument("--continue-joint",action="store_true",help="Recover the selected d1a2/f834 pair and continue its true full canonical spectral objective")
    p.add_argument("--continuation-steps",type=int,default=4)
    p.add_argument("--schur-exchange",action="store_true",help="Use an exchanged signed supremum LP and continuous line search for the joint physical/material step")
    p.add_argument("--schur",action="store_true",help="Solve both material coordinates and Schur-driven XYZ directions on the actual selected physical field")
    p.add_argument("--cdf",action="store_true");p.add_argument("--density",type=int,default=1536);p.add_argument("--spans",type=int);p.add_argument("--new-literal",action="store_true");p.add_argument("--material",action="store_true");p.add_argument("--geometry",action="store_true");p.add_argument("--steps",type=int,default=5)
    main(p.parse_args())
