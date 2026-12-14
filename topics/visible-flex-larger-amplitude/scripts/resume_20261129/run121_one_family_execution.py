"""Execute one independent Run121 family on its public runner.

The physical solver, all parameter bytes, the parent selection rule and the
original stage numbers are inherited from common_roll_interval_shell_phase.
Only the three independent initial conditions in this family overlap in time.
"""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261129_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261129_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from common_roll_interval_shell_phase import (
    HERE, event, exception, field, jj, point, probe, refine, sha, stage,
    terminal, write,
)


def source_identity(params, prm):
    return _material_formulas_v2.source_identity(HERE, jj, sha, params, prm)


def coarse_initial_condition(job, prm, family, index):
    sp = prm["levels"][0]
    d = index
    design=prm["starts"][d];par=None
    rng=np.random.default_rng(design["seed"]);shape=field.previous.size(sp)
    z=np.zeros(field.size(sp))
    z[:,:-field.extra(sp)]=rng.normal(size=shape)*design["noise"]/np.sqrt(np.prod(shape[1:4]))
    for side in range(2):
        z[side,-3:-1,0,0,0]=design["initial_optional_words_by_lip"][side]
        z[side,-1,0,0,0]=design["initial_roll_by_lip"][side]
        sign=1.-2*side
        z[side,0,2,1,0]+=.85*sign*design["initial_shear"]
        z[side,0,1,0,0]-=.30*design["initial_shear"]
        z[side,1,2,0,0]+=.35*sign*design["initial_shear"]
        z[side,3,3,1,0]+=.25*sign*design["initial_shear"]
        z[side,4,1,0,0]-=.16*design["initial_shear"]
        z[side,field.control.NC,2,0,0]+=sign*design["initial_shear"]
        z[side,field.control.NC+1,1,1,0]-=sign*1.2*design["initial_shear"]
        z[side,field.control.NC,3,2,0]+=.65*design["initial_shear"]
    number = prm["families"].index(family) * len(prm["starts"]) + index
    event(dict(stage=number, family=family, level=0, pid=os.getpid(), starting=True))
    short, _ = stage(job, family, prm, sp, design, z, par, number)
    event(short)


def read_original_return(out, number, family, level, seed):
    return _material_formulas_v2.read_original_return(json, sha, out, number, family, level, seed)


def original_selected_point(job, prm, family, index, short):
    return _material_formulas_v2.original_selected_point(file_digest, json, np, os, point, job, prm, family, index, short)


def publish_progress(out, summary, workers):
    return _material_formulas_v2.publish_progress(os, write, out, summary, workers)


def compute_coarse(params, job, prm, family, summary):
    return _routine_formulas_v4.compute_coarse(Path, ThreadPoolExecutor, __file__, as_completed, event, exception, original_selected_point, publish_progress, read_original_return, subprocess, sys, params, job, prm, family, summary)


def finish_family(out, prm, f, cur, summary):
    return _material_formulas_v2.finish_family(event, exception, field, np, probe, refine, terminal, write, out, prm, f, cur, summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params", type=Path, required=True)
    parser.add_argument("--family", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--coarse-index", type=int)
    args = parser.parse_args()
    prm = json.loads(args.params.read_bytes())
    families = prm["families"]
    if args.family not in families:
        parser.error("family must belong to the original design")
    ids, ss = source_identity(args.params, prm)
    out = args.out
    out.mkdir(exist_ok=True, parents=True)
    job = dict(out=out, source_set=ss)
    if args.coarse_index is not None:
        if not 0 <= args.coarse_index < len(prm["starts"]):
            parser.error("coarse index is outside the original design")
        coarse_initial_condition(job, prm, args.family, args.coarse_index)
        return
    summary=dict(mechanism="One finite axial rotation of every true curve interval paid by four positive anchors, and two independent straight-interval changes preserving net length and spatial displacement, every original R942 physical turn and validation metric response, true six-jets on the current material interval, the actual own phase-zero metric, and complete signed-flow and full-width transport.",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["Run121 R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and R924 true shared Cauchy nodes, R922 half-surplus continuation and fixed R910 physical interfaces and same-field quintic collars, global central endpoint moments; physical five-arc positive moment continuation, original six-waypoint alternative, actual C2 torus/true initial G0, R881/R876/R872 complete tests",ss]))
    summary.update(matrix_family=args.family, coordinator_pid=os.getpid(),
                   status="coarse-workers-starting", finished=False)
    publish_progress(out, summary, [])
    try:
        cur = compute_coarse(args.params, job, prm, args.family, summary)
        k = families.index(args.family)
        for lv in (1,2,3):
            num = len(families)*len(prm["starts"]) + (lv-1)*len(families) + k
            sp = prm["levels"][lv]
            z = field.lift(cur["z"], sp)
            event(dict(stage=num, family=args.family, level=lv, pid=os.getpid(), starting=True))
            short, cur = stage(job, args.family, prm, sp, cur["design"], z, cur, num)
            summary["stages"].append(short)
            write(out / "summary.json", summary)
            event(short)
        finish_family(out, prm, args.family, cur, summary)
    except Exception as err:
        summary["matrix_family_exception"] = exception(err)
        write(out / "summary.json", summary)
        raise
    summary["finished"] = True
    summary["status"] = "family-return"
    write(out / "summary.json", summary)
    event(dict(finished=True, family=args.family, stages=len(summary["stages"]),
               original_family_terminal=summary["terminals"][args.family]))


if __name__ == "__main__":
    main()
