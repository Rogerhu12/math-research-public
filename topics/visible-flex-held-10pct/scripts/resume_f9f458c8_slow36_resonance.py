#!/usr/bin/env python3
"""Evaluate the true slow36 positive-G seed at the first-mode linear resonance."""
import argparse
import json
import os
from pathlib import Path
import shutil

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from geometry_f9f458c8_low_g_resonant_seed import resonant_seed
from resume_f9f458c8_newton import make_model
from resume_f9f458c8_slow36_cartesian import save,sha
from resume_f9f458c8_slow36_leaves import measure


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for f in ("repo","work","original","out"):
        p.add_argument("--"+f,required=True,type=Path)
    args=p.parse_args()
    repo,work,source,out=(r.resolve() for r in (args.repo,args.work,args.original,args.out))
    if work.is_relative_to(repo) or out.is_relative_to(repo):
        raise ValueError("Write numerical states outside Git")
    out.mkdir(parents=True)
    S=Path(__file__).resolve().parent
    for name in ("chart.json","linear-port.json","slow36-profile.json"):
        shutil.copyfile(source/name,out/name)
    chart,port,profile=out/"chart.json",out/"linear-port.json",out/"slow36-profile.json"
    if sha(chart)!="dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93":
        raise ValueError("Use the original physical coordinate chart")
    if sha(port)!="55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2":
        raise ValueError("Use the original complete M24 physical port")
    if json.loads(profile.read_text())!=json.loads((S/"geometry_f9f458c8_cap_slow36_profile.json").read_text()):
        raise ValueError("Use the exact slow36 physical profile")
    config=out/"core.json"
    save(config,dict(homotopy=0.,gauge_design=.012,q_scale=.012))
    options=json.loads((source/"cold-input.json").read_text())["options"]
    rebind={"source-topic":work/"multistage-source",
        "short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "core-module":S/"resume_f9f458c8_gauge/material_support_factory.py","core-config":config,
        "chart":chart,"profile":profile,"port":port}
    for k,v in rebind.items():
        options[options.index("--"+k)+1]=str(v)
    save(out/"options.json",dict(options=options))
    model=make_model(options)
    x,y,par,scale,description=resonant_seed(model)
    if (par.shape!=(24,) or np.any(par[1:]!=0) or
            description["physical_positive_gauge"]!=.012 or model.cfg["delta"]!=.0645):
        raise ValueError("The complete small-positive-G physical controls differ")
    raw=out/"unaccepted-resonant.npz"
    np.savez_compressed(raw,x=x,y=y,p=par,pscale=scale)
    actual_port=json.loads(port.read_text())
    report=dict(kind="slow36_original_window_native_pure_a1_resonance_seed",detail=description,
        raw_sha256=sha(raw),chart_sha256=sha(chart),physical_port_sha256=sha(port),
        actual_port_cut=actual_port["cut"],linear_slopes_24=actual_port["linearSlope"][:24],
        source_sha256={n:sha(S/n) for n in (
            "geometry_f9f458c8_low_g_resonant_seed.py","resume_f9f458c8_slow36_leaves.py",
            "resume_f9f458c8_slow36_resonance.py")})
    report.update(measure(model,x,y,par,out))
    save(out/"native-resonance.json",report)
    print(json.dumps({"native_resonance":report},allow_nan=False),flush=True)
    if not report["finite_native_initial_field"]:
        raise SystemExit(2)


if __name__=="__main__":
    main()
