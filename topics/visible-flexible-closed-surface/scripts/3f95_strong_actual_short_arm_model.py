"""Mount any completely verified actual R327 four-group bridge on the fixed shortened rigid arms."""
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
from types import SimpleNamespace as NS

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
BASE="3c0eea0822969f044b47e84da770b3b7314af1098f33d2e6ad7abf62ad0fbf2c"
MESH="cf36b87197d7e369952e897d39adb51b0bfed89d14f82b28f1accdbb15f36263"
HISTORICAL_COLLAR="acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd"
MATERIAL="2ecf-r262-material-curvature-k617-cut.py"
QUARTIC="11bf99757c4fa8a7d6411d6e4d51e2605d65418576cce4d998c45cad9e2178da"


def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def identity(obj):
    return hashlib.sha256(json.dumps(obj,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def module(stem,expected):
    path=HERE/(stem+".py")
    if sha(path)!=expected:raise ValueError(("Different sealed physical consumer",stem))
    sp=importlib.util.spec_from_file_location(stem,path)
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj)
    return obj


def actual_collar(S,files,folder,explicit):
    cpath=files["collar"];ident=sha(cpath)
    with np.load(cpath,allow_pickle=False) as z:
        zmesh=z["mesh"]
        if (str(z["materialSHA"])!=sha(HERE/MATERIAL) or zmesh.shape!=(257,)
            or zmesh[0]!=0. or zmesh[-1]!=.16):
            raise ValueError("The supplied collar does not have the precise R327 belt inlet")
    if ident==HISTORICAL_COLLAR:
        return {"field":ident,"proof":"R334 and R339 registered actual 6144 field"}
    if explicit is None:
        matches=[]
        for path in cpath.parent.rglob("whole-collar-summary.json"):
            r=json.loads(path.read_text())
            if r.get("actualNPZ")==ident and r.get("consumer")==QUARTIC:matches.append(path)
        if matches:explicit=sorted(matches)[0]
        else:
            S.current_collar(NS(collar=cpath,work=folder,collar_proof=None))
            explicit=folder/"current-quartic/whole-collar-summary.json"
    r=json.loads(explicit.read_text())
    if (r["consumer"]!=QUARTIC or r["actualNPZ"]!=ident or r["spans"]!=256 or r["cells"]!=256*16384
        or r["unresolved"]!=0 or not 0<=r["relativeGram"]<1e-6 or not r["minW"]>.115
        or not r["maxNorm"]<1.737 or not r["maxMixed"]<3.590 or not r["minHeight"]>.348):
        raise ArithmeticError("The actual complete quartic lacks its own Gram/curvature/support/size cover")
    return {"field":ident,"proof":sha(explicit),"relative_gram":r["relativeGram"],"cells":r["cells"]}


def physical_binding(R,S,m,files,folder,collar_proof):
    S.prod.verify_disk(files["port"])
    disk=files["port"].parent
    grid,coef=disk/"d3fine.json",disk/"d3m15.npz"
    proof=disk/"r332-r330-candidate-proof.json"
    raw=json.loads(files["port"].read_text());pr=json.loads(proof.read_text())
    sources={p.name:sha(p) for p in (grid,coef,files["port"])}
    if pr["R330_input_file_sha256"]!=sources or pr["rational_R_mouth"]!="27/20":
        raise ValueError("Disk source bytes differ from this certificate")
    knots=np.asarray([v[3] for v in json.loads(grid.read_text())["rows"]])
    with np.load(coef,allow_pickle=False) as z:
        tensors=(knots,*tuple(z[k] for k in ("delta","derivative","second")))
    arrays=dict(zip(("radius","position","first","second"),
                    (hashlib.sha256(np.ascontiguousarray(a,dtype="<f8").tobytes()).hexdigest() for a in tensors),strict=True))
    if (arrays!=pr["field_array_sha256"] or arrays!=raw["certificate"]["hashes"]
        or raw["physicalScale"]!=.5 or raw["correctedAxisHeight"]!=.85):
        raise ValueError("The native material tensors do not define this disk and port")
    cc=actual_collar(S,files,folder,collar_proof)
    chart=S.module("3f95_strong_material_warp")
    with np.load(files["chart"],allow_pickle=False) as z:
        if (str(z["frozenSHA"])!=sha(files["frozen"]) or float(z["L"])!=1.23 or float(z["cap"])!=.72
            or not np.isfinite(z["C"]).all()):
            raise ValueError("Changed actual fixed chart domain, length or target")
        positive=chart.diffeo(z["C"],int(z["spans"]),int(z["modes"]),float(z["cap"]),float(z["L"]))
    if not positive["squaredFrobeniusUpper"]<1:raise ArithmeticError("The complete chart has no global positive-map certificate")
    fixed=R.arm()
    metric=dict(fixed["complete_metric"])
    metric.update(collar=sha(files["collar"]),corrected_disk_port=sha(files["port"]),frozen_reference=sha(files["frozen"]))
    spec=dict(fixed,complete_metric=metric,complete_metric_SHA256=identity(metric))
    desc=dict(fixed["complete_family"],complete_metric=identity(metric))
    for role in ("seed","core","physical","chart","background"):desc[role]=sha(files[role])
    desc["exact_nest_parent"]=m["exact_nest_parent_sha256"]
    spec.update(complete_family=desc,complete_family_SHA256=identity(desc))
    checks=dict(schema="actual R327 shortened complete branch",source=sha(__file__),arm_source=sha(HERE/"3f95_strong_reduced_rigid_arms.cjs"),
                arm_model=R.ARM,geometry_gates=R.GATES,metric=metric,complete_metric=identity(metric),
                nonarm_collar=cc,port_proof=sha(proof),disk_array_hashes=arrays,native_disk_files=sources,
                material_chart=sha(files["chart"]),positive_chart=positive)
    return spec,checks,grid,coef


def mount(R,spec,checks):
    R.G=spec["complete_metric_SHA256"]
    R.arm=lambda:spec
    body=inspect.getsource(R.certify)
    old="report.update(reduced_arm_proof_source=digest(__file__),"
    new="report.update(actual_mounted_input=mount_checks,actual_mount_source=mount_checks['source'],reduced_arm_proof_source=digest(__file__),"
    if body.count(old)!=1:raise ArithmeticError("Changed final short-arm certificate composition")
    body=body.replace(old,new)
    env=dict(R.__dict__,mount_checks=checks)
    exec(compile(body,R.__file__,"exec"),env)
    R.certify=env["certify"]


def render(S,spec,checks,manifest,grid,coef,out):
    meta=json.loads(manifest.read_text())
    files={k:Path(v) for k,v in S.module("3f95_strong_99958_whole_manifest").checked(meta).items()}
    path=Path(meta["terminal_geometry_path"]);r=json.loads(path.read_text())
    image=dict(spec["complete_family"])
    for role in ("seed","core","physical","chart","background"):image[role]=sha(files[role])
    image["exact_nest_parent"]=meta["exact_nest_parent_sha256"]
    field=identity(image)
    if (r["remaining"]!=0 or r["checkedAxis"]!=[0,1] or r["short_arm_exact_gates"]!=checks["geometry_gates"]
        or sha(path)!=meta["terminal_whole_geometry"] or meta["complete_fixed_metric"]!=spec["complete_metric_SHA256"]
        or field!=meta["complete_family"] or field!=r["complete_family"] or r["actual_mounted_input"]!=checks
        or r["overlapSHA"]!=image["physical"] or r["localSHA"]!=image["core"] or r["registered_chart"]!=image["chart"]
        or r["frozenSpatialCorrectionSHA"]!=image["background"]):
        raise ValueError("Mesh inputs do not match their own complete short-arm geometry")
    local=dict(spec,complete_family=image,complete_family_SHA256=field,geometry_receipt=sha(path))
    mesh=module("3f95_strong_reduced_arm_meshes",MESH)
    body=inspect.getsource(mesh.main)
    left=body.index('    source=HERE/"3f95_strong_reduced_rigid_arms.cjs"')
    right=body.index("    meta=json.loads(a.manifest.read_text());",left)
    body=body[:left]+"    bound=actual_spec\n    old.ARRAYS=actual_disk_array_hashes\n"+body[right:]
    phrase="source_SHA256=digest(__file__),original_mesh_assembly=old_sha"
    if body.count(phrase)!=1:raise ArithmeticError("Changed native mesh identity report")
    body=body.replace(phrase,"source_SHA256=actual_mount_consumer,nominal_mesh_assembly=digest(__file__),original_mesh_assembly=old_sha")
    env=dict(mesh.__dict__,actual_spec=local,actual_disk_array_hashes=tuple(checks["disk_array_hashes"].values()),actual_mount_consumer=sha(__file__))
    exec(compile(body,mesh.__file__,"exec"),env)
    env["main"](NS(manifest=manifest,grid=grid,m15=coef,out=out,registered_97d=False,original_run_log=None))


def main(o):
    R=module("3f95_strong_reduced_arm_geometry",BASE)
    S=R.module("3f95_strong_99958_sobolev_continuation")
    meta=json.loads(o.manifest.read_text())
    files={k:Path(v) for k,v in S.module("3f95_strong_99958_whole_manifest").checked(meta).items()}
    o.work.mkdir(parents=True,exist_ok=False)
    spec,checks,grid,coef=physical_binding(R,S,meta,files,o.work,o.collar_proof)
    mount(R,spec,checks)
    print(json.dumps(dict(stage="actual-short-arm-complete-material-input",**checks),allow_nan=False),flush=True)
    directory=o.work/"position"
    R.main(NS(manifest=o.manifest,work=directory,steps=o.steps,strategy=o.strategy,fixture=False))
    actual=directory/"parent-with-short-arms.json"
    for k in ("outer","coupled"):
        candidate=directory/k/"actual-short-arm-winner.json"
        if candidate.exists():actual=candidate
    winner=json.loads(actual.read_text())
    if not winner["complete_family"] or winner["complete_fixed_metric"]!=spec["complete_metric_SHA256"]:
        raise ArithmeticError("The complete metric or actual shortened material family was lost")
    if o.meshes:render(S,spec,checks,actual,grid,coef,o.work/"actual-three-frames")
    print(json.dumps(dict(stage="actual-mounted-short-arm-terminal",complete_metric=spec["complete_metric_SHA256"],
                         complete_family=winner["complete_family"],physical=winner["physical_sha"],chart=winner["chart_sha"],
                         manifest=str(actual.resolve()),continuous_geometry=winner["terminal_whole_geometry"],meshes=o.meshes)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path);p.add_argument("work",type=Path)
    p.add_argument("--collar-proof",type=Path)
    p.add_argument("--strategy",choices=("proof","outer","coupled","outer-coupled"),default="proof")
    p.add_argument("--steps",type=int,default=3);p.add_argument("--meshes",action="store_true")
    main(p.parse_args())
