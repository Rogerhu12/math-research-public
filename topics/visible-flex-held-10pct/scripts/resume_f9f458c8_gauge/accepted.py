"""Read a complete, audited portable prefix in the signed odd-support coordinates."""
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np


def digest(path):
    with Path(path).open("rb") as src:
        return hashlib.file_digest(src,"sha256").hexdigest()


def accepted_gauge(run,repo,target):
    run,repo=Path(run).resolve(),Path(repo).resolve()
    scripts=repo/"topics/visible-flex-held-10pct/scripts"
    sys.path.insert(0,str(scripts/"resume_20261126"))
    from material_design_continue import complete_initializer,original_finite_checks
    rec=json.loads(run.read_text())
    raw=rec["raw_return"]
    audit=rec["prefix_audit"]
    if (rec.get("fixed_metric_refinement") is not False or rec.get("actual_tail_requested") is not False or
            not original_finite_checks(rec)["solver_and_boundary_pass"] or rec["gates"]["tol"]>2e-7 or
            not 0<=audit["metric_l1"]<=1e-6 or not complete_initializer(run,rec)):
        raise ValueError("Incomplete or unaccepted original prefix")
    for group in ("source_hashes","inputs"):
        if not rec[group] or any(digest(k)!=v for k,v in rec[group].items()):
            raise ValueError("Source or scientific input changed")
    command=rec["command"]
    option=lambda key: command[command.index("--"+key)+1]
    portable=scripts/"resume_m3/portable_prefix_continue.py"
    provider=scripts/"resume_f9f458c8_gauge/material_support_factory.py"
    if (Path(command[1]).resolve()!=portable or rec["source_hashes"].get(str(portable))!=digest(portable) or
            Path(option("core-module")).resolve()!=provider or rec["inputs"].get(str(provider))!=digest(provider) or
            any(flag in command for flag in ("--tail-config","--skip-audit","--probe-only"))):
        raise ValueError("Expected the audited original portable solver and plain gauge provider")
    read_option=lambda key: json.loads(Path(option(key)).read_text())
    cfg=read_option("core-config")
    profile,chart,port=[read_option(key) for key in ("profile","chart","port")]
    m=int(rec["modes"])
    if (cfg!=rec["core_settings"] or cfg["homotopy"]!=0 or cfg["gauge_design"]!=target or
            cfg["q_scale"]!=.012 or rec["gauge_q"]!=.012 or rec["warp_reference"]!=.012 or
            profile!=rec["physical_profile"] or chart!=rec["angular_chart"] or
            port["parameters"]!=rec["physical_tail_parameters"] or
            dict(port["cut"],_prefix_bridge=profile["prefix_bridge"])!=rec["physical_tail_cut"] or
            int(option("modes"))!=m or port["modes"]!=[3*(i+1) for i in range(m)] or
            len(port["linearSlope"])!=m or rec["angular"]!=32*m or audit["samples_psi"]<16*(3*m+1)):
        raise ValueError("The original physical input, resolution or gauge changed")
    with np.load(run.parent/raw["file"]) as z:
        arrays={key:z[key].copy() for key in ("x","y","p","pscale","cubic_x","cubic_c","rms")}
    x,y,p,scale=(arrays[key] for key in ("x","y","p","pscale"))
    if (x.ndim!=1 or not 2<=len(x)<=rec["gates"]["max_nodes"] or x[0]!=0 or x[-1]!=1 or
            np.any(np.diff(x)<=0) or y.shape!=(3*m+1,len(x)) or p.shape!=(m,) or scale.shape!=(m-1,) or
            np.any(scale<=0) or not np.array_equal(scale,rec["parameter_scales"]) or
            not np.array_equal(p,raw["parameters"]) or raw["nodes"]!=len(x) or
            arrays["rms"].shape!=(len(x)-1,) or np.min(arrays["rms"])<0 or np.max(arrays["rms"])!=raw["rms"] or
            arrays["cubic_c"].shape!=(4,len(x)-1,3*m+1) or not np.array_equal(arrays["cubic_x"],x) or
            not all(np.isfinite(z).all() for z in arrays.values())):
        raise ValueError("Original full nodal, cubic, RMS or parameter return differs")
    with np.load(run.parent/"physical.npz") as z:
        if (z["x"].shape!=x.shape or np.any(np.diff(z["x"])<=0) or z["c"].shape!=(6,len(x)-1,3*m+1) or
                not np.array_equal(z["p"],p) or not all(np.isfinite(z[key]).all() for key in ("x","c","p"))):
            raise ValueError("Original complete physical quintic differs")
    phys=raw["core_summary"]
    coeff=np.asarray(phys["coefficients"])
    if (phys["core_kind"]!="plain_planar_support_in_odd_sum_gauge" or phys["gauge_argument"]!=cfg["q_scale"] or
            phys["gauge_current"]!=target or not np.array_equal(coeff[1:],p[1:]*scale) or
            abs(math.fsum(coeff[::2])-target)>8*np.spacing(abs(target)) or
            not 1e-7<coeff[0]<.124 or rec["actual_primary_amplitude"]!=coeff[0] or audit["support_amplitude"]!=coeff[0] or
            rec["frozen_profile"]!=dict(profile,delta=profile["delta"]+float(p[0]))):
        raise ValueError("The physical coefficients, signed sum or returned delta differ")
    return rec,arrays
