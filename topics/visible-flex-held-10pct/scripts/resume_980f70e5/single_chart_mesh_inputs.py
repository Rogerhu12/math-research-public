"""Recover the original paid ingredients or an authenticated mesh precursor and reconstruct the marked pair."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tarfile
import zipfile
import numpy as np

KEEP_ZIP="9d823e866fc458dfc7e21b1e15a520b5cee46f8f69e254960238430727eba53f"
KEEP_TAR="9a59d90af079339e3f7f89daa93a8bab5b41d7039e6ef708f8a6eac0ce7435b4"
KEEP_REPORT="df3c8a90fdd14b086c9a645f4b0553a03885ae1295150e21dbb5351e7898498c"
INTERIOR_ZIP="1028472d530c71a46d64ef6f9a83bd8e20001ed46b835df1cb0bfcb961fa0684"
TRIAL="fe2622bd01ed7e75a6eb051aaa1a71ad8a4765c4bf3a4486a557c7a95d20f1f2"
TENSOR="f1839a492d63abee6cb2ddb15f28a398f4325ca5716a9dcebf10f9fdf447f170"
FIELD="7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c"
GEOMETRY="80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30"
SHOULDER="c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83"
CAP="3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c"


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def check(p,want):
    actual=sha(p)
    if actual!=want:
        raise ValueError(f"Different physical bytes at {p}: got {actual}, expected {want}")


def read(p):
    return json.loads(p.read_bytes())


def save(p,data):
    p.write_text(json.dumps(data,indent=2)+"\n")


def copy_stream(src,dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open("wb") as fp:
        shutil.copyfileobj(src,fp,1<<20)


def restore(work,keep,interior):
    check(keep,KEEP_ZIP);check(interior,INTERIOR_ZIP)
    dest=work/"paid";temp=work/"paid.tgz"
    with zipfile.ZipFile(keep) as zipf:
        code=zipf.read("checkpoint-columns.json")
        assert hashlib.sha256(code).hexdigest()==KEEP_REPORT
        head=json.loads(code)
        assert head["phase"]=="columns"
        with zipf.open("checkpoint-columns.tgz") as stream:
            copy_stream(stream,temp)
    check(temp,KEEP_TAR)
    names=["annulus/field-001.npz","annulus/geometry-001.json","annulus/history.json","columns/receipt.json",
           "columns/all-node-tangents.npz","shoulder/regular-port-48.json","shoulder/dirichlet-001/state.npz",
           "shoulder/dirichlet-001/physical.npz","shoulder/dirichlet-001/summary.json","shoulder-bound/shoulder-dn.npz",
           "shoulder-bound/shoulder-dn.json"]
    with tarfile.open(temp) as archive:
        members={str(PurePosixPath(m.name)):m for m in archive if str(PurePosixPath(m.name)) in names}
        for name in names:
            m=members[name];assert m.isfile() or m.islnk()
            with archive.extractfile(m) as stream:
                copy_stream(stream,dest/name)
            if name in head["small_receipts"]:
                check(dest/name,head["small_receipts"][name])
    temp.unlink()
    check(dest/"annulus/field-001.npz",FIELD);check(dest/"annulus/geometry-001.json",GEOMETRY)
    check(dest/"columns/all-node-tangents.npz",read(dest/"columns/receipt.json")["nodal_tangent_file"])
    with zipfile.ZipFile(interior) as zz:
        for name,digest in (("interior-return.json","339427bda77708404f5929d26f96c0a957ad7ef89e1f68f7d2399a2c0b6f338b"),("all-interior-directions.npz","97c3fe7fb0a0004c5b0712c57baad19d77e96a4c11420bf77a22878cdc873bb6")):
            with zz.open(name) as stream:
                copy_stream(stream,work/"interior"/name)
            check(work/"interior"/name,digest)
    save(work/"restored.json",dict(keep_zip=KEEP_ZIP,keep_tar=KEEP_TAR,interior_zip=INTERIOR_ZIP,files={n:sha(dest/n) for n in names}))


def command(script,*options):
    runner=["-m","held10_portable_main"] if os.environ.get("HELD10_CANONICAL_MATH")=="1" else []
    subprocess.run([sys.executable,"-u",*runner,str(script),*map(str,options)],check=True)


def prepare_trial(a):
    work=a.work;src=a.scripts/"resume_980f70e5";paid=work/"paid";out=work/"ready-trial";out.mkdir(exist_ok=True)
    from e459_shoulder_diameter import build
    shoulder=a.source/"bundle/topics/visible-flexible-closed-surface"
    if not (out/"tensor.npz").exists():
        build(paid/"shoulder/dirichlet-001",shoulder,out,1024,175,1)
    check(out/"tensor.npz",TENSOR)
    command(src/"replay_coupled_step.py","--paid",paid,"--geometry",paid/"annulus/geometry-001.json",
            "--shoulder-source",shoulder,"--interior",work/"interior","--tensor",out/"tensor.npz","--scripts",a.scripts,
            "--out",work/"structural","--skip-readback")
    for name in ("closed-metric-trial.npz","closed-metric-trial.json"):
        shutil.copyfile(work/"structural"/name,out/name)
    (out/"annulus").mkdir(exist_ok=True)
    for name in ("field-001.npz","geometry-001.json","history.json"):
        shutil.copyfile(paid/"annulus"/name,out/"annulus"/name)
    check(out/"closed-metric-trial.npz",TRIAL)
    save(out/"checkpoint.json",dict(source=sha(Path(__file__)),phase="trial",restore=read(work/"restored.json"),files={str(f.relative_to(out)):sha(f) for f in out.rglob("*") if f.is_file() and f.name!="checkpoint.json"}))


def prepare_pair(a):
    work=a.work;src=a.scripts/"resume_980f70e5";par=src/"parameters";prior=work/"ready-trial";out=work/"ready-pair";out.mkdir(exist_ok=True)
    h=read(prior/"checkpoint.json")
    assert h["phase"]=="trial"
    for k,v in h["files"].items():
        path=PurePosixPath(k);assert not path.is_absolute() and ".." not in path.parts
        check(prior/path,v)
    tensor=prior/"tensor.npz";trial=prior/"closed-metric-trial.npz";field=prior/"annulus/field-001.npz";geometry=prior/"annulus/geometry-001.json"
    for f,d in ((tensor,TENSOR),(trial,TRIAL),(field,FIELD),(geometry,GEOMETRY)):
        check(f,d)
    c=read(par/"keep-single-chart/metric-controls-16.json");assert not c["vertical"] and c["cap"] is None and c["shoulder"] is None
    arr=lambda v:np.array([float.fromhex(x) for x in v],dtype="<f8")
    fitted=work/"fitted.npz"
    np.savez_compressed(fitted,coefficients=np.stack([arr(row) for row in c["coefficients"]]),cap_amplitudes=arr(c["amplitudes"]),
                        knots=arr(c["knots"]),radial_degree=c["radial_degree"],angular_modes=c["angular_modes"],vertical=False,
                        max_original_grid=c["training_max"],shoulder_band=c["band"],cap_source="",shoulder_source="")
    check(fitted,c["optimizer_npz"])
    common=["--trial",trial,"--field",field,"--geometry",geometry]
    intermediate=work/"nonlinear-shoulder.npz";sh=out/"refined-shoulder-16.npz";cap=out/"refined-cap-16.npz"
    command(src/"refine_coupled_shoulder.py",*common,"--tensor",tensor,"--parameter",par/"keep-closed-band/full-band-parameters.json","--out",intermediate.with_suffix(".json"))
    command(src/"apply_tensor_spline.py","--tensor",intermediate,"--controls",fitted,"--out",sh.with_suffix(".json"))
    check(sh,SHOULDER)
    command(src/"refine_coupled_cap.py",*common,"--original",tensor,"--shoulder",sh,"--out",cap.with_suffix(".json"))
    check(cap,CAP)
    save(out/"checkpoint.json",dict(source=sha(Path(__file__)),phase="pair",trial=TRIAL,inputs_sha256=sha(prior/"checkpoint.json"),
         field=FIELD,geometry=GEOMETRY,tensor=TENSOR,shoulder=SHOULDER,cap=CAP))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("stage",choices=("restore","trial","pair"))
    for k in ("work","keep","interior","source","scripts"):
        p.add_argument("--"+k,type=Path,required=k=="work")
    a=p.parse_args();a.work.mkdir(parents=True,exist_ok=True)
    if a.stage=="restore":restore(a.work,a.keep,a.interior)
    elif a.stage=="trial":prepare_trial(a)
    elif a.stage=="pair":prepare_pair(a)
