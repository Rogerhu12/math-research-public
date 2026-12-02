"""Restore only paid controls, install the true wide cone port, and fit the physical shoulder.

The small cone reference below cites the already registered R224 certificate.
It supplies only provenance to the finite constructor, and is not a new
certificate or an unverified substitute for any geometric bound.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

SHOULDER="c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83"
CAP="3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c"
FIELD="7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c"
GEOMETRY="80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30"
SHARED="24c449f552599d0839d35b536735a55d1f9a5429d421f592a974fc95a9f161f0"
CONE="7e46ae74fba798f1239c7d1b334591978a72210be034db8f3f3baa1774213ec1"
WIDE="2f12b5b694ac260a063d689c18f2c73ad18c323aebf4fee11d4582b796d3541e"
PORT="71a76ffe58b0bd5bad7c15e8f31b0d7af63fde11770ebf9d88cb9a6d55685943"
CERT="576990d5e130d2c82c342d867db4d1c4e51e2cc57364ae9f600f4911bc2b0126"
ZIP="d527a9a080a6009bdd43f5233f07b507a6b4348ff57be6391843a1d7eafe4016"
RAW="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"
FIXED="8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b"
SOURCE=Path(__file__).resolve().parent


def sha(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def check(p,want):
    got=sha(p)
    if got!=want:
        raise ValueError(f"Original-byte guard failed at {p}: {got} != {want}")


def save(p,d):
    p=Path(p)
    tmp=p.with_suffix(".partial-json")
    tmp.write_text(json.dumps(d,indent=2)+"\n")
    tmp.replace(p)


def run(name,*args):
    subprocess.run([sys.executable,"-u","-m","held10_portable_main",
                    str(SOURCE/name),*map(str,args)],check=True)


def prepare(a):
    root=a.work.resolve()
    pair=root/"ready-pair"
    ann=root/"ready-trial/annulus"
    out=root/"wide-inner"
    out.mkdir(exist_ok=True)
    old=pair/"refined-shoulder-16.npz"
    cap=pair/"refined-cap-16.npz"
    field=ann/"field-001.npz"
    geometry=ann/"geometry-001.json"
    for f,h in ((old,SHOULDER),(cap,CAP),(field,FIELD),(geometry,GEOMETRY)):
        check(f,h)
    check(a.port_zip,ZIP)
    found={}
    with zipfile.ZipFile(a.port_zip) as z:
        for name in z.namelist():
            if name.endswith("/"):
                continue
            info=z.getinfo(name)
            if info.file_size>200000:
                continue
            data=z.read(name)
            digest=hashlib.sha256(data).hexdigest()
            if digest in (PORT,CERT):
                dest=out/("cert-387.npz" if digest==PORT else "cert-387.json")
                dest.write_bytes(data)
                found[digest]=dest
    if set(found)!={PORT,CERT}:
        raise ValueError("The actual successful Wiener artifact does not contain both original files")
    # These frozen constructors check every prior field before continuing.
    run("replay_arc_cap.py","--old-shoulder",old,"--old-cap",cap,
        "--field",field,"--geometry",geometry,"--build-only","--out",root/"arc")
    run("replay_material_shoulder.py","--prior",root/"arc/level/shoulder.npz",
        "--levels",4,"--out",root/"material")
    raw=SOURCE/"parameters/keep-shared-cap/raw-100.json"
    fixed=SOURCE/"parameters/keep-shoulder/fixed-target.json"
    check(raw,RAW);check(fixed,FIXED)
    port=out/"shared-port.npz"
    run("new_port.py","--raw",raw,"--cap",cap,"--field",field,
        "--out",port.with_suffix(".json"))
    check(port,"39ad94f66a536f81de0d9385b7947690ac304260001d917863f9ac7a6e4bf03c")
    run("replay_shared_shoulder.py","--prior",root/"material/shoulder-3.npz",
        "--port",port,"--out",root/"shared")
    base=root/"shared/fitted.npz"
    check(base,SHARED)
    reference=out/"registered-cone-reference.json"
    save(reference,{
        "kind":"reference to the completed R224 proof; no bounds recomputed",
        "changed_raw":RAW,"physical_profile":FIXED,
        "registered_certificate_sha256":"e2e5546d0aab5e0034fa08d9d5081bc9eb4f13a8dd7ab2248b5f9c368d419f13",
        "proof":"results/R224-exact-common-analytic-cap-and-entire-outgoing-cone.md",
        "scope":"Provenance for constructing the finite field. All new metric and geometry must be evaluated independently."})
    cone=out/"changed-cone.npz"
    run("install_changed_cone.py","--initial",old,"--shoulder",base,
        "--cone",reference,"--raw",raw,"--field",field,"--fixed",fixed,
        "--out",cone.with_suffix(".json"))
    check(cone,CONE)
    wide=out/"wide-shape.npz"
    run("install_inner_cone_port.py","--shoulder",cone,"--port",found[PORT],
        "--certificate",found[CERT],"--out",wide.with_suffix(".json"))
    check(wide,WIDE)
    # Retain a small independent input set so no future stage needs the paid ZIPs.
    for src in (field,geometry,ann/"history.json"):
        shutil.copyfile(src,out/src.name)
    save(out/"prepared.json",{
        "source":sha(__file__),"old_shoulder":SHOULDER,"old_cap":CAP,"field":FIELD,
        "geometry":GEOMETRY,"R222_shoulder":SHARED,"changed_cone":CONE,
        "wide_shoulder":WIDE,"strict_port":PORT,"strict_certificate":CERT,
        "raw":RAW,"fixed_metric":FIXED,"certificates_repeated":False})


def fit(a):
    root=a.work.resolve();out=root/"wide-inner"
    shape=out/"wide-shape.npz"
    if a.start is not None:
        shape=a.start.resolve()
    else:
        check(shape,WIDE)
    fixed=SOURCE/"parameters/keep-shoulder/fixed-target.json"
    target=out/a.label
    target.mkdir(exist_ok=True)
    grid=target/"training.json"
    run("sample_inner_port_grid.py","--shoulder",shape,"--fixed",fixed,
        "--quarter",a.quarter,"--sub",2,"--offset",.23,"--edge-count",319,
        "--save-grid","--out",grid)
    control=target/"control.json"
    run("fit_inner_ports.py","--grid",grid.with_suffix(".npz"),"--shoulder",shape,
        "--radial",a.radial,"--modes",a.modes,"--rounds",a.rounds,
        "--ridge",a.ridge,"--min-material-gap",a.min_material_gap,
        "--core-modes","all","--out",control)
    installed=target/"installed.json"
    run("install_inner_ports.py","--shoulder",shape,"--control",control.with_suffix(".npz"),
        "--core-modes","all","--out",installed)
    independent=target/"independent.json"
    run("sample_inner_port_grid.py","--shoulder",installed.with_suffix(".npz"),
        "--fixed",fixed,"--quarter",max(197,a.quarter+31),"--sub",3,
        "--offset",.69,"--radial-offset",.31,"--edge-count",383,
        "--out",independent)
    diagnosis=json.loads(independent.read_bytes())
    save(target/"stage.json",{
        "source":sha(__file__),"base":sha(shape),"control":sha(control.with_suffix(".npz")),
        "installed":sha(installed.with_suffix(".npz")),"independent":sha(independent),
        "sampled_maximum":diagnosis["maximum"],
        "scope":"Actual fitted Cartesian field and independent original-metric samples. No whole-domain certificate or complete closed family is asserted."})


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage",choices=("prepare","fit"))
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--port-zip",type=Path)
    p.add_argument("--start",type=Path)
    p.add_argument("--label",default="all32-m28")
    p.add_argument("--quarter",type=int,default=96)
    p.add_argument("--radial",type=int,default=160)
    p.add_argument("--modes",type=int,default=28)
    p.add_argument("--rounds",type=int,default=36)
    p.add_argument("--ridge",type=float,default=5e-11)
    p.add_argument("--min-material-gap",type=float,default=.2994)
    a=p.parse_args()
    if a.stage=="prepare":
        if a.port_zip is None:p.error("--port-zip is required for prepare")
        prepare(a)
    else:
        fit(a)
