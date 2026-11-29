"""Execute one independent Run123 family on its public runner.

The physical solver, all parameter bytes, the parent selection rule and the
original stage numbers are inherited from strong_end_affine_shell_phase.
Only the three independent initial conditions in this family overlap in time.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from strong_end_affine_shell_phase import (
    HERE, event, exception, field, jj, point, probe, refine, sha, stage,
    terminal, write,
)


def source_identity(params, prm):
    paths = [params, *(HERE.parent / path for path in prm["physical_source_files"])]
    ids = {f.name: dict(bytes=f.stat().st_size, sha256=sha(f.read_bytes())) for f in paths}
    return ids, sha(jj(ids))


def coarse_initial_condition(job, prm, family, index):
    sp = prm["levels"][0]
    d = index
    design=prm["starts"][d];par=None
    rng=np.random.default_rng(design["seed"]);shape=field.previous.size(sp)
    z=np.zeros(field.size(sp))
    z[:,:-field.extra(sp)]=rng.normal(size=shape)*design["noise"]/np.sqrt(np.prod(shape[1:4]))
    for side in range(2):
        z[side,-field.EXTRA-field.CURVE_WORDS-3:-field.EXTRA-field.CURVE_WORDS-1,0,0,0]=design["initial_optional_words_by_lip"][side]
        z[side,-field.EXTRA-field.CURVE_WORDS-1,0,0,0]=design["initial_roll_by_lip"][side]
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
    path = out / ("stage-%02d-return.json" % number)
    body = path.read_bytes()
    result = json.loads(body)
    if (result["stage"], result["family"], result["level"], result["design"]) != (
            number, family, level, "seed-%s" % seed):
        raise ValueError("Original stage return identifies a different initial condition")
    short = {k: result[k] for k in ("stage", "level", "family", "design", "status",
        "error", "score", "extrema", "point_shape", "point_sha256",
        "closed_point_sha256", "parent")}
    short["report"] = dict(path=path.name, bytes=len(body), sha256=sha(body))
    return short


def original_selected_point(job, prm, family, index, short):
    number = short["stage"]
    out = job["out"]
    record = json.loads((out / ("stage-%02d-return.json" % number)).read_bytes())
    state_path = out / ("stage-%02d-field.npz" % number)
    with state_path.open("rb") as stream:
        if (os.fstat(stream.fileno()).st_size, file_digest(stream, "sha256").hexdigest()) != (
                record["field_npz_bytes"], record["field_npz_sha256"]):
            raise ValueError("Selected stage field differs from its own complete original report")
    with np.load(state_path, allow_pickle=False) as arrays:
        z = arrays["static_and_temporal_words"]
        flow = arrays["shared_world_rotating_coefficients"]
    sp, design = prm["levels"][0], prm["starts"][index]
    pk, identity = point(job, family, sp, design, z, flow)
    if pk != record["closed_point_sha256"] or identity != record["identity"]:
        raise ValueError("Recovered original coarse words or original rotation identify a different field")
    return dict(point=pk, z=z, flow=flow, spec=sp, design=design,
                score=record["score"], identity=identity)


def publish_progress(out, summary, workers):
    write(out / "matrix-coarse-workers.json", dict(family=summary["matrix_family"],
          coordinator_pid=os.getpid(), workers=workers))
    write(out / "summary.json", summary)


def compute_coarse(params, job, prm, family, summary):
    index = prm["families"].index(family)
    starts = prm["starts"]
    out = job["out"]
    processes = {}
    infos = []
    shorts = {}
    errors = {}
    try:
        for d, design in enumerate(starts):
            number = index * len(starts) + d
            args = [sys.executable, "-u", str(Path(__file__).resolve()), "--params",
                    str(params), "--family", family, "--coarse-index", str(d),
                    "--out", str(out)]
            info = dict(stage=number, seed=design["seed"], pid=None, exit=None)
            infos.append(info)
            try:
                processes[d] = subprocess.Popen(args)
                info["pid"] = processes[d].pid
            except OSError as err:
                errors[d] = info["error"] = exception(err)
            publish_progress(out, summary, infos)
        with ThreadPoolExecutor(max_workers=len(starts)) as waiting:
            by_future = {waiting.submit(child.wait): d for d, child in processes.items()}
            for completed in as_completed(by_future):
                d = by_future[completed]
                info = infos[d]
                info["exit"] = completed.result()
                if info["exit"] == 0:
                    try:
                        shorts[d] = read_original_return(out, info["stage"], family, 0, info["seed"])
                    except (OSError, ValueError, KeyError) as err:
                        errors[d] = exception(err)
                else:
                    errors[d] = dict(type="CoarseChildExit", message="original worker exit %s" % info["exit"])
                if d in errors:
                    info["error"] = errors[d]
                summary["stages"] = [shorts[k] for k in sorted(shorts)]
                publish_progress(out, summary, infos)
                event(dict(family=family, original_coarse_worker=info))
    finally:
        for proc in processes.values():
            if proc.poll() is None:
                proc.terminate()
        for proc in processes.values():
            proc.wait()
    if errors:
        raise RuntimeError("The original three-score parent comparison is unavailable: "+str(errors))
    best = 0
    for d in range(1, len(starts)):
        if shorts[d]["score"] < shorts[best]["score"]:
            best = d
    summary["selected_original_coarse_stage"] = shorts[best]["stage"]
    summary["status"] = "promoting-original-coarse-parent"
    publish_progress(out, summary, infos)
    return original_selected_point(job, prm, family, best, shorts[best])


def finish_family(out, prm, f, cur, summary):
    fam = prm["families"]
    cfg = prm["terminal"]
    mesh = np.linspace(0, 1, cfg["mesh_intervals"]+1)
    phases = np.unique(np.r_[np.linspace(0,1,cfg["phase_intervals"]+1), mesh])
    dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True)
    world,ref=refine(cur,f,dest,cfg)
    try:
        if world is None:raise ArithmeticError("final fixed double-core field unavailable")
        result=terminal.export(dest,cur["point"],phases,mesh,world.read,lambda x,q:world.read(x,q,0.),
             progress=lambda v:event(dict(terminal=f,measurement=v)),hold_patch=(0.,1.,.001,.015),
             material_witness=(1.,float(world.donor.psi_at_longitude(1.98,0.))),chart_read=world.chart,
             section_extra=np.unique(np.r_[1+field.control.extra_local(world.edge),3+field.control.extra_local(world.edge)]))
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
              details=[],complete_requested_meshes=False,all_phase_measurements_returned=False,errors=[dict(where="complete double-lip closed body",**exception(e))],finite_extrema={})
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        bounds=probe.certificate(world)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        bounds=dict(error=exception(e),actual_continuous_reach_verified=False)
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        final_flow=probe.measure_flow(world,phases,cfg["fixed_radial"][-1],cfg["fixed_angles"][-1],
                                      cfg["terminal_flow_offsets"])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        final_flow=dict(error=exception(e),requested_phases=len(phases),
                        coefficient_identity=probe.identity(cur["flow"]),continuous_whole_reach_verified=False)
    try:
        if world is None:raise ArithmeticError("no final represented physical surface")
        final_moment=probe.endpoint_moment_domain(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        final_moment=dict(error=exception(e),requested_phases=len(phases))
    try:
        if world is None:raise ArithmeticError("no physical terminal field")
        widths=probe.whole_shoulder_domain(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        widths=dict(error=exception(e),requested_phases=len(phases))
    try:
        if world is None:raise ArithmeticError("no final physical surface for the interval comparison")
        three=probe.three_sites(world,phases,cfg["fixed_angles"][-1])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        three=dict(error=exception(err),requested_phases=len(phases))
    result["curved_interval_three_material_labels"]=write(dest/"curved-interval-three-label-terminal.json",three)
    result["whole_matching_width"]=write(dest/"prescribed-exit-shoulders-terminal.json",widths)
    moment_file=write(dest/"positive-endpoint-terminal.json",final_moment)
    result["positive_endpoint_domain"]=moment_file
    try:
        if world is None:raise ArithmeticError("the physical terminal world was not constructed")
        core=dict(probe.material.core_enclosure(world.donor.divisions),expanded_annuli=probe.certify(world.donor.divisions))
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        core=dict(error=exception(e),core_reach_lower=None,full_shell_reach=None)
    result["corrected_finite_core"]=write(dest/"corrected-finite-core-terminal.json",core)
    flow_file=write(dest/"shared-world-flow-terminal.json",final_flow)
    result["shared_world_flow"]=flow_file
    macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
    result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
    ix=write(dest/"closed-geometry-index.json",result)
    summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
             curved_interval_three_material_labels=result["curved_interval_three_material_labels"],
             whole_matching_width=result["whole_matching_width"],corrected_finite_core=result["corrected_finite_core"],errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,shared_world_flow=flow_file,positive_endpoint_domain=moment_file,
             frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
    write(out/"summary.json",summary)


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
    summary=dict(mechanism="Two strong orthogonal end profiles with exact compensation, four widened affine shoulders, six curved intervals with their physical arclength, four solved anchors, three Gram coefficients and two slopes on material triples. One finite axial rotation of every true curve interval paid by four positive anchors, and two independent straight-interval changes preserving net length and spatial displacement, every original R942 physical turn and validation metric response, true six-jets on the current material interval, the actual own phase-zero metric, and complete signed-flow and full-width transport.",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["Run123 R991 full fixed affine annuli and two strongly folded orthogonal end intervals on R974 physical triples and material slopes with R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and two translated affine annuli on the same finite director, R922 half-surplus continuation and fixed R910 physical interfaces and same-field affine extensions with the R910 radial clock, global central endpoint moments; physical five-arc positive moment continuation, original six-waypoint alternative, actual C2 torus/true initial G0, R881/R876/R872 complete tests",ss]))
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
