"""Render the shortened R327 full family using its actual registered nonarm state and material chart."""
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import subprocess
from types import SimpleNamespace

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np

HERE=Path(__file__).resolve().parent


def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj)
    return obj


def digest(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def native_position():
    warp=load("3f95_strong_material_warp")
    code=inspect.getsource(warp.pair_jets)
    for a,b in (("ret=[[],[]]","ret=[[]]"),("enumerate(((1,0),(0,1)))","enumerate(((0,0),))")):
        if code.count(a)!=1:raise ValueError("The sealed native Hermite evaluator changed")
        code=code.replace(a,b)
    scope=dict(warp.__dict__)
    exec(compile(code,str(warp.__file__),"exec"),scope)
    return scope["pair_jets"]


def surface_rings(S,F,sleeve,disk,ancestry,u):
    x=np.linspace(0.,F.br.upper.L,19)
    k=np.arange(sleeve.spectrum.shape[2])
    scale=np.full(len(k),2.);scale[[0,-1]]=1.
    angle=np.exp(1j*u[:,None]*k)*scale
    base=F.br.upper.own_central(sleeve.geo,u)[0]
    cuff=[]
    for v in x:
        xyz=base+(angle@sleeve.coefficients([v],0)[0]).real
        xyz[:,2]+=.350+v;cuff.append(xyz)
    groups=[F.core]
    if getattr(F,"background_group",None) is not None:groups.append(F.background_group)
    if ancestry is None:
        groups.append((F.meta["window"],F.M,F.W))
    else:
        # The exact inserted field equals its original W96 plus the new
        # W192-minus-rounded-insertion coefficients. Retain the W96 term.
        original,rounded,_=S.nest.recipe(ancestry,F.L)
        groups.extend(((original["window"],int(original["modes"]),original["overlapC"]),
                       (F.meta["window"],F.M,F.W-rounded)))
    pos=native_position()
    t=np.unique(np.r_[np.linspace(0.,.095,15),np.linspace(.095,.36,16),
                      np.linspace(.36,.72,19),np.linspace(.72,1.,16),.9821476091476091])
    bridge=[]
    for v in t:
        y,theta,_=F.coords(np.full(len(u),v),u)
        if y.min() < -1e-14 or y.max()>1+1e-14:raise ArithmeticError("Material map left the annulus")
        y=np.clip(y,0.,1.)
        p=pos(F.br,F.ends,F.seed,y,theta)[0]
        for group in groups:
            p+=S.full.paired(F.br,group,y,theta,((0,0),),F.L)[0]
        co,si=np.cos(theta),np.sin(theta)
        bridge.append(np.column_stack((co*p[:,0]-si*p[:,1],si*p[:,0]+co*p[:,1],p[:,2])))
    cap,pole=disk.rings(u)
    return np.array(cuff),np.array(bridge),cap,pole


def main(a):
    S=load("3f95_strong_99958_sobolev_continuation")
    old=load("3f95_r338_closed_meshes")
    old_sha="7fefbe0fbf08afd25d8c2d56c0c88700b20cd0e8226a07175d680f571d9c0421"
    if digest(old.__file__)!=old_sha:raise ValueError("Changed three-frame topology and native filled disk evaluator")
    source=HERE/"3f95_strong_reduced_rigid_arms.cjs"
    cmd=["node",str(source)]
    if not a.registered_97d:
        cmd.extend(("--manifest",str(a.manifest)))
        if a.original_run_log:cmd.extend(("--original-run-log",str(a.original_run_log)))
    bound=json.loads(subprocess.run(cmd,capture_output=True,text=True,check=True).stdout)
    meta=json.loads(a.manifest.read_text());paths={k:Path(v) for k,v in meta["files"].items()}
    image=bound["complete_family"];g=bound["complete_metric"];gsha=bound["complete_metric_SHA256"]
    expected={"collar":g["collar"],"port":g["corrected_disk_port"],"frozen":g["frozen_reference"],
              "seed":image["seed"],"core":image["core"],"physical":image["physical"],"chart":image["chart"]}
    if image["background"]:expected["background"]=image["background"]
    background_parent=False
    if a.registered_97d and paths.get("background") is not None:
        # A full-bridge successor carries that exact compact position as its
        # immutable third spline group; its own active fourth group is separate.
        if digest(paths["background"])!=expected["physical"]:
            raise ValueError("The selected full family does not contain the registered compact 97d parent")
        paths["physical"]=paths.pop("background")
        background_parent=True
    if set(paths)!=set(expected) or any(digest(paths[k])!=v for k,v in expected.items()):
        raise ValueError("The labelled shortened physical family and actual source archives differ")
    ancestor=Path(meta["exact_nest_parent"]) if meta.get("exact_nest_parent") and not background_parent else None
    if (digest(ancestor) if ancestor else None)!=image["exact_nest_parent"]:raise ValueError("Different exact nesting ancestor")
    F=S.actual_field(SimpleNamespace(**paths))
    S.nest.validate(paths["physical"],ancestor,F.L)
    arms=old.load('arms302','2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py')
    body=old.load('belt327','2ecf-r327-k617-0350-complete-physical-belt.py')
    ep=old.load('port336','3f95_short_exact_port.py')
    stl=old.load('stl_m12','6a65-m12-entire-half-closed-stl.py')
    disk=old.Disk(a.grid,a.m15,ep)
    F.ends.rc=np.stack([disk.port[:,c,n//3] for c,n in F.ends.rm],axis=1)
    geo=F.mat.NormalCurve();ports,old_specs=body.setup(arms,F.mat,None,.617,np.pi/3,.350)
    if tuple(old_specs)!=((1.45,1.15,'short'),(1.45,1.05,'short')):
        raise ValueError("Changed central mount or original arm order")
    specs=tuple((omega,float(length),law) for (omega,_,law),length in zip(old_specs,g["arms_terminal_arclengths"],strict=True))
    with np.load(paths["collar"],allow_pickle=False) as z:sleeve=F.br.upper.Collar(geo,z["mesh"],z["deltaSpectrum"])
    family=bound["complete_family_SHA256"]
    result=dict(family=family,fixed_g=gsha,input_SHA256=expected,arm_model=bound["arm_model_sha256"],
                arm_specs=specs,source_SHA256=digest(__file__),original_mesh_assembly=old_sha,
                geometry_receipt=bound["geometry_receipt"],disk=disk.stats,native_disk_arrays=old.ARRAYS,frames=[])
    a.out.mkdir(parents=True,exist_ok=False)
    # Reuse the exact scientific topology, seam, float32 holding and file
    # readback checks of the original display on the new registered field.
    fragment=inspect.getsource(old.main)
    fragment=fragment[fragment.index("    base_h=None;shared_faces=None"):fragment.index("    result['positionSourceSHA256']")]
    changes=(
        ("closure(sleeve,br,ends,rp,loc,state,local,disk,u-phase)","surface_rings(S,F,sleeve,disk,ancestor,u-phase)"),
        ("out=a.out/f'r338-{label}.stl'","out=a.out/f'short-arms-{label}.stl'"),
        ("header=f'R338 R327 belt arms R334 sleeve h24+c22f M15. held arm 2. eta={phase:.8g}'",
         "header=f'R327 shortened .86/.76 {family[:24]} H2 eta={phase:.8g}'"),
        ("raw=out.read_bytes()","raw=out.read_bytes()\n        require(len(raw)<5_000_000,'Requested STL size limit')"))
    for x,y in changes:
        if fragment.count(x)!=1:raise ValueError("Changed common material-frame rendering")
        fragment=fragment.replace(x,y)
    env={**old.__dict__,**locals(),"surface_rings":surface_rings}
    exec(compile("def render():\n"+fragment,__file__,"exec"),env)
    env["render"]()
    (a.out/"three-shortened-frames.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="actual-reduced-arms-three-STLs",family=family,fixed_g=gsha,
                          files=[row["sha256"] for row in result["frames"]],material=result["materialConnectivitySHA256"])),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("manifest","grid","m15","out"):p.add_argument(name,type=Path)
    p.add_argument("--registered-97d",action="store_true",help="Require the original seven actual archives and registered complete geometry receipt")
    p.add_argument("--original-run-log",type=Path)
    main(p.parse_args())
