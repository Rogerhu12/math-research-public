#!/usr/bin/env python3
"""Generate a new two-arm R346/M15 field and refine its single frozen global metric."""
import argparse
import contextlib
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import os
import platform
from pathlib import Path
import subprocess
import sys

for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"

import mpmath
import numpy as np
import scipy

ROOT=Path(__file__).resolve().parent


def module(stem):
    path=ROOT/(stem+".py")
    spec=importlib.util.spec_from_file_location(stem,path)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


P=module("3f95_strong_r346_fields")
S=module("3f95_strong_r346_fit")
B=module("3f95_strong_r346_bridge_certificate")


def command(folder,label,argv):
    path=folder/(label+".log")
    with path.open("w") as f:
        p=subprocess.run(list(map(str,argv)),stdout=f,stderr=subprocess.STDOUT)
    if p.returncode:
        print(json.dumps({"stage":label,"returncode":p.returncode,"tail":path.read_text()[-1800:]}),flush=True)
        raise RuntimeError(label)


def disk(folder):
    provider=ROOT/"3f95_r329_m15_port_replay.py"
    if P.digest(provider)!="56c3c2b71bdd079c515c8ca41dfb626147857edb7babf5c01341cbde454fa825":
        raise ValueError("Use the complete candidate M15/R330/R332 provider")
    with (folder/"disk.log").open("w") as f,contextlib.redirect_stdout(f):
        d=module("3f95_r329_m15_port_replay").provide_disk(folder/"disk",scripts=ROOT,new_candidate=True)
    cert=d["R332_R330_candidate_certificate"]
    gram=d["printed_port"]["certificate"]
    if not cert["Gram_certified_less_than_2e_9"] or cert["full_disk_reach_strict_lower"]!=.1329:
        raise ArithmeticError("New disk lacks its own strict continuous certificate")
    # Positive first derivative bounds in the port record were rendered to
    # nearest. One outward ulp recovers an upper bound on each exact rational.
    upper=lambda v:Q(float(np.nextafter(float(v),np.inf)))
    vr=upper(gram["derivative"][2])
    vu=upper(gram["angular_over_radius"][2])
    if Q(".002")+Q("1e-7")+vr+vu>=Q(".002001"):
        raise ArithmeticError("Full new disk is too steep for the indicated reach argument")
    # Exact Hermite lifting of the true endpoint discrepancy. The right
    # three basis polynomials have integer/rational coefficients.
    a=np.asarray(cert["true_minus_printed_mouth_upper"])
    basis=[[Q(0),0,0,10,-15,6],[Q(0),0,0,-4,7,-3],[Q(0),0,0,Q(1,2),-1,Q(1,2)]]
    L=Q(P.LENGTH);repair=Q(0)
    for j in range(3):
        for u in range(3-j):
            val=sum(sum(abs(c) for c in v)*L**(k-j)*upper(a[k,u]) for k,v in enumerate(basis))
            repair=max(repair,val)
        basis=[[i*c for i,c in enumerate(v) if i] for v in basis]
    # The mean-height translation has a separate possible binary subtraction
    # and addition in the printed numerical formula. Exact scalar glue uses
    # the requested height and the true analytic macro/feedback two-jet.
    repair+=Q("4e-13")
    if repair>=Q("5e-10"):raise ArithmeticError("Analytic donor repair exceeds interval budget")
    ans=dict(**d["identity"],repairPeakAtActualLength=float(np.nextafter(float(repair),np.inf)),
             proofSHA=P.digest(d["certificate_path"]),fullDiskReach=.1329,fullDiskGram=2e-9,
             axisSupportLower=.755,diameterRadiusUpper=1.70)
    print(json.dumps({"stage":"new-full-M15-donor",**ans}),flush=True)
    return d["port"],ans


def common_grid(folder,port,records,target):
    b,ends=P.endpoints(folder,port)
    kern=S.banded_operator()
    # These physical sample points are identical at every refinement level.
    radial=np.unique(np.r_[np.linspace(0,1,325),.095,(np.arange(384)+.431)/384,
                           [1e-4/3,1e-4,1-1e-4,1-1e-4/3]])
    u=np.unique(np.r_[(np.arange(379)+.317)*2*np.pi/379,
                      np.arange(7)*np.pi/3,np.linspace(0,np.pi/3,137)])
    out=[]
    for r in records:
        if r["design"]:continue
        dest=folder/(r["stage"]+".npz")
        with np.load(dest) as z:
            x=z["x"].copy();n=int(z["spans"]);m=int(z["modes"])
            if str(z["frozenSHA"])!=target.sha:raise ValueError("Changed common target")
        worst={}
        for ts in np.array_split(radial,30):
            model=b.Field(ends,ts,u,n,m,P.LENGTH,operator=False)
            obs=S.summary(kern,model,x,target.evaluate(ts))
            for k,v in obs.items():
                if k=="rms":continue
                worst[k]=(min if k.startswith("min") else max)(v,worst.get(k,v))
        row=dict(state=r["stage"],stateSHA=P.digest(dest),targetSHA=target.sha,**worst)
        out.append(row)
        print(json.dumps({"stage":"same-fixed-g-common-whole-circle-grid","radialSamples":len(radial),
                          "angleSamples":len(u),**row}),flush=True)
    return out


def main(o):
    if not __debug__:raise ValueError("This run requires ordinary Python assertions")
    w=o.work.resolve()
    w.mkdir(parents=True,exist_ok=True)
    if any(w.iterdir()):raise ValueError("A new empty runner directory is required")
    print(json.dumps(dict(stage="runtime",python=sys.version,numpy=np.__version__,
          scipy=scipy.__version__,mpmath=mpmath.__version__,machine=platform.machine(),
          run=os.getenv("GITHUB_RUN_ID"),commit=os.getenv("GITHUB_SHA"),pilot=o.pilot)),flush=True)
    # Cheapest source-change checks first. All scientific files stay on this runner.
    S.banded_operator()
    port,donor=disk(w)
    ph=P.generate(w,o.angles,o.spans,o.substeps)
    records,target=S.optimize(w,port,o.pilot)
    common=common_grid(w,port,records,target)
    winner=min(common,key=lambda z:z["gram"] if S.admissible(z) else z["gram"]+1000.)
    src=w/(winner["state"]+".npz")
    failures=[];cap=None;coasts=None
    try:
        f=w/"frenet.json"
        command(w,"true-frenet",["node",ROOT/"3f95_strong_material_frenet.cjs",f])
        cap=B.bridge(w,port,src,f,donor,radial=o.radial_boxes,angles=o.angular_boxes,modes=o.inlet_modes)
    except Exception as e:
        import traceback
        traceback.print_exc()
        failures.append(["bridge",repr(e)])
    try:
        t=w/"tangent.json";p=w/"position.json"
        command(w,"true-tangent",["node",ROOT/"3f95_r327_tangent_enclosure.cjs","--nodes",16384,
                                  "--panels",4096,"--out",t])
        command(w,"true-position",["node",ROOT/"3f95_r327_position_enclosure.cjs","--nodes",16384,
                                   "--grid","circle","--panels",8192,"--out",p])
        coasts=module("3f95_strong_r346_sleeve_certificate").prove(w,t,p)
    except Exception as e:
        import traceback
        traceback.print_exc()
        failures.append(["sleeve",repr(e)])
    if failures:
        print(json.dumps({"stage":"incomplete-independent-observers","errors":failures}),flush=True)
        raise RuntimeError("One or more continuous observers did not complete")
    assert cap["collarSHA"]==ph["terminalSHA"] and cap["seedSHA"]==winner["stateSHA"]
    assert coasts[0]["fieldSHA"]==ph["quarticSHA"] and coasts[1]["fieldSHA"]==ph["coastSHA"]
    geometry=all(r["unresolved"]==0 for r in [cap,*coasts])
    bound=max([float(donor["fullDiskGram"]),cap["gramBound"],*[r["relativeGram"] for r in coasts]])
    result=dict(stage="R346-closed-production-summary",fieldSHA=winner["stateSHA"],
                metricSHA=target.sha,diskProofSHA=donor["proofSHA"],
                continuousPiecesChecked=True,geometryAllBoxesPassed=geometry,
                supportAndCurvatureReachRatioIfGeometryPassed=.113/3.759,
                fixedCommonGrid=[r["gram"] for r in common],wholeRelativeBound=bound,
                numericalMetricThresholdPassed=bound<=1e-6,exactInfiniteDimensionalExistence=False,
                closedStrongCompletionClaim=False)
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--angles",type=int,default=3072)
    p.add_argument("--spans",type=int,default=256)
    p.add_argument("--substeps",type=int,default=12)
    p.add_argument("--radial-boxes",type=int,default=1536)
    p.add_argument("--angular-boxes",type=int,default=256)
    p.add_argument("--inlet-modes",type=int,default=480)
    p.add_argument("--pilot",action="store_true",help="Shorter XYZ ladder; both continuous observers still run")
    main(p.parse_args())
