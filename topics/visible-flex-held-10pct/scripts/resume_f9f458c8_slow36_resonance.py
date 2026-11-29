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
    p.add_argument("--small-cubic",action="store_true",help="Use the complete G=.001 third-order slow36 field")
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
    gauge=.001 if args.small_cubic else .012
    save(config,dict(homotopy=0.,gauge_design=gauge,q_scale=.012))
    options=json.loads((source/"cold-input.json").read_text())["options"]
    rebind={"source-topic":work/"multistage-source",
        "short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "core-module":S/"resume_f9f458c8_gauge/material_support_factory.py","core-config":config,
        "chart":chart,"profile":profile,"port":port}
    for k,v in rebind.items():
        options[options.index("--"+k)+1]=str(v)
    save(out/"options.json",dict(options=options))
    model=make_model(options)
    if args.small_cubic:
        from geometry_f9f458c8_third_resonant_seed import third_resonant_seed
        from fixed_metric_mode3_bvp import merge_profile_mesh
        x,y,par,scale,description=third_resonant_seed(model,radial_rms_target=1.85e-7)
        base_x=merge_profile_mesh(np.linspace(0.,1.,401),model.chart_breaks)
        positions=np.searchsorted(x,base_x)
        if len(base_x)!=415 or np.any(positions==len(x)) or not np.array_equal(x[positions],base_x):
            raise ValueError("The original 415 knots must be preserved by radial refinement")
        base_y=y[:,positions]
        baseline=out/"original-415"
        baseline.mkdir()
        base_raw=baseline/"unaccepted-415.npz"
        np.savez_compressed(base_raw,x=base_x,y=base_y,p=par,pscale=scale)
        base_check=measure(model,base_x,base_y,par,baseline)
        base_check["raw_sha256"]=sha(base_raw)
        save(baseline/"native-415.json",base_check)
        description["original_415"]=base_check
        physical=np.asarray(description["physical_coefficients"],dtype=float)
        if (par.shape!=(24,) or physical.shape!=(24,) or np.any(par[3:]!=0.)
                or not np.array_equal(par[1:]*scale,physical[1:]) or
                description["physical_G"]!=gauge or model.q!=.012 or model.warp_q!=.012):
            raise ValueError("The third-order physical controls differ")
        description.update(actual_delta=description["physical_delta"],design_base_delta=model.cfg["delta"],
                           physical_positive_gauge=gauge)
        kind="slow36_original_window_native_third_order_G001_seed"
        generator="geometry_f9f458c8_third_resonant_seed.py"
    else:
        x,y,par,scale,description=resonant_seed(model)
        if par.shape!=(24,) or np.any(par[1:]!=0) or description["physical_positive_gauge"]!=gauge:
            raise ValueError("The complete small-positive-G physical controls differ")
        kind="slow36_original_window_native_pure_a1_resonance_seed"
        generator="geometry_f9f458c8_low_g_resonant_seed.py"
    if model.cfg["delta"]!=.0645 or description["actual_delta"]!=model.cfg["delta"]+float(par[0]):
        raise ValueError("The actual design excursion differs")
    raw=out/"unaccepted-resonant.npz"
    np.savez_compressed(raw,x=x,y=y,p=par,pscale=scale)
    actual_port=json.loads(port.read_text())
    report=dict(kind=kind,detail=description,
        raw_sha256=sha(raw),chart_sha256=sha(chart),physical_port_sha256=sha(port),
        actual_port_cut=actual_port["cut"],linear_slopes_24=actual_port["linearSlope"][:24],
        source_sha256={n:sha(S/n) for n in (
            generator,"resume_f9f458c8_slow36_leaves.py",
            "resume_f9f458c8_slow36_resonance.py")})
    report.update(measure(model,x,y,par,out))
    save(out/"native-resonance.json",report)
    print(json.dumps({"native_resonance":report},allow_nan=False),flush=True)
    if not report["finite_native_initial_field"]:
        raise SystemExit(2)


if __name__=="__main__":
    main()
