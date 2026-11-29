"""Read the strict mixed15 anchor and evaluate its cubic model on the accepted material mesh."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

from resume_f9f458c8_gauge.accepted import accepted_gauge, digest

SCRIPTS=Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes())


def accepted_anchor(folder,profile,port,repo,work,original_head):
    run=folder/"returned/original-prefix/run.json"
    receipt=read(folder/"return-scalars.json")
    if receipt["accepted"] is not True or digest(run)!=receipt["run_sha256"]:
        raise ValueError("Different original accepted mixed15 return")
    command=read(run)["command"]
    option=lambda name:Path(command[command.index("--"+name)+1])
    source=option("raw-restart").parent
    info=read(source/"mixed15-input.json")
    base=read(source/"core.json")
    gauge=float(base["gauge_design"])
    saved_config=folder/"returned/core-config.json"
    original_config=option("core-config")
    if original_config!=work/"returned/core-config.json":
        raise ValueError("Unexpected location of original native core settings")
    original_config.parent.mkdir(exist_ok=True)
    original_config.write_bytes(saved_config.read_bytes())
    rec,arrays=accepted_gauge(run,repo,gauge)
    chart=option("chart")
    original_seed=subprocess.check_output(["git","-C",str(repo),"show",original_head+
            ":topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_mixed15_third_seed.py"])
    if (gauge!=.0002 or info["physical_G"]!=gauge or info["raw_sha256"]!=digest(option("raw-restart"))
            or hashlib.sha256(original_seed).hexdigest()!=info["seed_source_sha256"]
            or info["base_profile_sha256"]!=digest(option("profile")) or rec["physical_profile"]!=profile
            or rec["core_settings"]!=base or rec["modes"]!=24 or rec["gates"]["max_nodes"]!=6000
            or digest(chart)!=info["chart_sha256"] or digest(port)!=info["port_sha256"]
            or rec["raw_return"]["sha256"]!=receipt["raw_sha256"]
            or rec["physical_sha256"]!=receipt["physical_sha256"]):
        raise ValueError("The actual seed, physical inputs or solver return changed")
    proof=dict(gauge=gauge,run_sha256=digest(run),raw_sha256=receipt["raw_sha256"],
               physical_sha256=receipt["physical_sha256"],source_commit=original_head,
               input_sha256=info["raw_sha256"],solver_gates=rec["gates"],rms=rec["raw_return"]["rms"],
               physical_bc=rec["prefix_audit"]["physical_bc_max"],metric=rec["prefix_audit"]["metric_l1"],
               physical_a9_share=rec["raw_return"]["core_summary"]["coefficients"][2]/gauge)
    return (gauge,run,arrays),chart,source,proof


def predict(launch,folder,anchor_run,actual,source,new_options):
    seed=source/"initial.npz"
    with np.load(seed,allow_pickle=False) as z:
        same_mesh=np.array_equal(z["x"],actual["x"])
    if not same_mesh:
        seed=folder.parent/"exact-mixed15-cubic-on-first-accepted-mesh.npz"
        if not seed.is_file():
            launch("evaluate-old-mixed15-cubic",Path(__file__),"--options",source/"command.json",
                   "--mesh",anchor_run.parent/read(anchor_run)["raw_return"]["file"],"--out",seed)
    request=folder/"predictor-options.json"
    request.write_text(json.dumps(dict(command=new_options),indent=2)+"\n")
    target=folder/"target-cubic.npz"
    launch("evaluate-new-mixed15-cubic-"+folder.name,Path(__file__),"--options",request,
           "--mesh",anchor_run.parent/read(anchor_run)["raw_return"]["file"],"--out",target)
    with np.load(seed,allow_pickle=False) as old,np.load(target,allow_pickle=False) as new:
        for z in (old,new):
            if not np.array_equal(actual["x"],z["x"]) or not np.array_equal(actual["pscale"],z["pscale"]):
                raise ValueError("Genuine cubic fields use different material nodes or support scales")
        y=new["y"]+(actual["y"]-old["y"])
        p=new["p"]+(actual["p"]-old["p"])
    print(json.dumps(dict(source_anchor_run=digest(anchor_run),old_analytic_field=digest(seed),
                          new_analytic_field=digest(target),complete_states=y.shape[0],nodes=y.shape[1],
                          free_controls=len(p),original_seed_mesh_reused=same_mesh)),flush=True)
    return y,p


def main():
    from resume_f9f458c8_newton import make_model
    from geometry_f9f458c8_mixed15_third_seed import mixed15_third_seed
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("options","mesh","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    args=parser.parse_args()
    opts=read(args.options)["command"]
    model=make_model(opts)
    with np.load(args.mesh,allow_pickle=False) as z:
        x=z["x"].copy()
    xx,y,p,scale,report=mixed15_third_seed(model,mesh=x,order=3)
    if not np.array_equal(x,xx) or y.shape!=(73,len(x)) or len(p)!=24:
        raise ValueError("The complete cubic projection differs from the requested source mesh")
    np.savez_compressed(args.out,x=xx,y=y,p=p,pscale=scale)
    print(json.dumps(dict(gauge=report["physical_G"],delta=report["physical_delta"],nodes=len(x),
                          output_sha256=digest(args.out),source_sha256=digest(SCRIPTS/"geometry_f9f458c8_mixed15_third_seed.py"))),flush=True)


if __name__=="__main__":
    main()
