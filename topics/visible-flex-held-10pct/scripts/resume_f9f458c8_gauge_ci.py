#!/usr/bin/env python3
"""Continue the full portable plain-support design at fixed signed odd sum."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


def read(p):
    return json.loads(p.read_text())


def write(p,v):
    tmp=p.with_suffix(".tmp")
    tmp.write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
    tmp.replace(p)


def cold(infile):
    import numpy as np
    from resume_f9f458c8_newton import make_model
    cfg=read(infile)
    model=make_model(cfg["options"])
    coeff=np.asarray(cfg["physical"],dtype=float)
    before=model.initial
    calls=0
    def first_with_controls(p):
        nonlocal calls
        if calls==0:
            p[1:]=coeff[1:]/model.pscale
        calls+=1
        return before(p)
    model.initial=first_with_controls
    # The original backward-line profile, mesh, angular projection and inlet
    # taper run with the prescribed physical controls before the first core call.
    x,y,p=model.seed(401)
    model.initial=before
    if not calls or not np.array_equal(p[1:],coeff[1:]/model.pscale):
        raise ValueError("The complete original seed did not receive its physical controls")
    summary=model._core.summary()
    bc=model.bc(y[:,0],y[:,-1],p)
    np.savez_compressed(cfg["output"],x=x,y=y,p=p,pscale=model.pscale)
    write(infile.with_name("cold-seed-result.json"),dict(nodes=len(x),angular=model.nt,
          modes=model.M,physical_a1=summary["coefficients"][0],gauge=summary["gauge_current"],
          maximum_control_roundoff=float(np.max(abs(np.asarray(summary["coefficients"])[1:]-coeff[1:]))),
          state_scale=model.q,initial_bc_max=float(abs(bc).max()),initial_evaluations=calls,accepted=False))


def preserve_linear_solve_history(stage,destination):
    """Collect the original per-factor solve rows before regenerable factors are retired."""
    logs=sorted(Path(stage).glob("linear-[0-9]*/linear-solves.jsonl"),
                key=lambda p:int(p.parent.name[7:]))
    if not logs:
        return
    temporary=destination.with_suffix(".jsonl.next")
    count=0
    with temporary.open("w") as out:
        for log in logs:
            number=int(log.parent.name[7:])
            with log.open() as src:
                for line in src:
                    if line.endswith("\n"):
                        row=json.loads(line)
                        row["jacobian_ordinal"]=number
                        out.write(json.dumps(row,allow_nan=False)+"\n")
                        count+=1
    if count:
        temporary.replace(destination)
    else:
        temporary.unlink()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path)
    parser.add_argument("--work",type=Path)
    parser.add_argument("--save",type=Path)
    parser.add_argument("--cold-input",type=Path)
    parser.add_argument("--original-leaf",type=Path,help="Original-window complete physical initial field and native-leaf.json directory")
    parser.add_argument("--leaf-chart",type=Path,help="Exact saved coordinate chart of the complete leaf field")
    parser.add_argument("--resonant-input",type=Path,help="Complete native small-positive-G seed and its exact chart")
    parser.add_argument("--small-cubic",action="store_true",help="Continue the separately computed physical G=.001 cubic field")
    parser.add_argument("--accepted-pair",type=Path,help="The recovered strict G=.001 and G=.012 field directories")
    parser.add_argument("--resume-slow36-terminal",type=Path,help="Strict G=.018477 archive with the full pending G=.020719 pre-J field")
    parser.add_argument("--resume-mixed64",type=Path,help="Original mixed15 post-Newton M64 complete field")
    parser.add_argument("--mixed64-port",type=Path,help="Hash-identical archived complete M64 port")
    parser.add_argument("--mixed15-anchor",type=Path,help="First accepted mixed15 complete original solver return")
    parser.add_argument("--mixed15-source-head",help="Exact Git revision of the adopted mixed15 source")
    parser.add_argument("--plain64-restart",type=Path,help="Original unaccepted M64 pre-J14 complete nodal artifact")
    parser.add_argument("--plain64-inspect-only",action="store_true")
    parser.add_argument("--plain64-diagnostic",type=Path,help="Native pre-J14 finite residual receipt from the preceding job")
    parser.add_argument("--slow36",action="store_true",help="Use the slow36 radial profile and the R119-B physical nucleus")
    args=parser.parse_args()
    if args.cold_input:
        try:
            return cold(args.cold_input)
        except Exception as exc:
            write(args.cold_input.with_name("cold-seed-error.json"),
                  dict(error_type=type(exc).__name__,error=str(exc),accepted=False))
            raise
    import numpy as np
    from scipy.interpolate import PPoly
    from resume_f9f458c8_gauge.accepted import accepted_gauge,digest
    repo,work,save=[p.resolve() for p in (args.repo,args.work,args.save)]
    topic=repo/"topics/visible-flex-held-10pct"
    scripts=topic/"scripts"
    design=scripts/"resume_20261128/design"
    if repo in work.parents or repo in save.parents:
        raise ValueError("Keep generated states outside Git")
    save.mkdir(exist_ok=True)
    state={"source_commit":subprocess.check_output(["git","-C",repo,"rev-parse","HEAD"],text=True).strip(),
           "attempts":[],"accepted":[],"closed_surface":False}
    def phase(name):
        state["phase"]=name
        write(save/"receipt.json",state)
        print(json.dumps({"phase":name,"accepted":len(state["accepted"])}),flush=True)
    def run(label,script,*opts,required=True):
        cmd=[sys.executable,"-u",str(script),*map(str,opts)]
        log=work/(label+".log")
        print(json.dumps({"launch":label}),flush=True)
        env={k:v for k,v in os.environ.items() if not any(q in k.upper() for q in ("TOKEN","SECRET","PASSWORD"))}
        with log.open("wb") as stream:
            ret=subprocess.run(cmd,cwd=repo,env=env,stdout=stream,stderr=subprocess.STDOUT)
        with log.open("rb") as stream:
            stream.seek(max(0,log.stat().st_size-4096))
            tail=stream.read()
        (save/(label+"-tail.txt")).write_bytes(tail)
        print(json.dumps({"returned":label,"rc":ret.returncode}),flush=True)
        if required and ret.returncode:
            raise RuntimeError(label+" "+tail.decode(errors="replace"))
        return ret.returncode
    bootstrap=read(work/"recovery-setup.json")
    for name,expected in bootstrap["generated"].items():
        if digest(work/name)!=expected:
            raise ValueError("Changed native bootstrap "+name)
    warm=read(topic/"notes/2026-11-29-f9f458c8-math-plain-gap-warm.json")
    if args.slow36:
        cores_path=topic/"notes/2026-11-29-f9f458c8-math-compact-gap-cores.json"
        cores=read(cores_path)["exact_inputs"]
        [aim]=[item for item in cores if item["name"]=="near_G_M24"]
    else:
        aim=read(topic/"notes/2026-11-29-f9f458c8-math-cap-held-q1235.json")
    numerators=list(map(int,aim["integer_normal_support_numerators"]))
    den=int(aim["common_denominator"])
    target=sum(numerators[::2])/den
    target_coeff=np.asarray(numerators,dtype=float)/den
    initialG=max((r for r in warm["levels"] if r["mode_count"]==48),key=lambda r:r["nodes"])["odd_sum"]
    if args.small_cubic and not args.resonant_input:
        raise ValueError("The G=.001 branch requires its complete native seed")
    if args.resonant_input:
        if not args.slow36 or args.original_leaf:
            raise ValueError("The resonance seed belongs to the slow36 low-G branch")
        initialG=.001 if args.small_cubic else .012
    if args.accepted_pair:
        if not args.slow36 or args.small_cubic or args.resonant_input or args.original_leaf:
            raise ValueError("The accepted pair belongs to the slow36 M24 design")
        initialG=.012
    terminal=args.resume_slow36_terminal
    if terminal:
        if not args.slow36 or any((args.accepted_pair,args.resonant_input,args.original_leaf,
                                   args.small_cubic,args.mixed15_anchor,args.plain64_restart)):
            parser.error("A slow36 terminal archive requires only --slow36")
        initialG=.018477190624999997
    m64=args.resume_mixed64
    if bool(m64)!=bool(args.mixed64_port):
        parser.error("The mixed M64 restart requires its complete archived port")
    if m64 and (not args.slow36 or any((args.accepted_pair, args.resonant_input,args.original_leaf,
                                        args.small_cubic,args.mixed15_anchor,args.plain64_restart,terminal))):
        parser.error("The mixed M64 archive is a distinct slow36 profile")
    mixed=args.mixed15_anchor is not None or bool(m64)
    if args.mixed15_anchor:
        if (not args.slow36 or args.resonant_input or args.accepted_pair or args.original_leaf or
                not args.mixed15_source_head):
            raise ValueError("The mixed15 continuation requires its distinct accepted physical anchor")
        initialG=.0002
    if m64:
        initialG=.007669671549324115
    resume64=args.plain64_restart is not None
    if resume64:
        if args.slow36 or mixed or args.small_cubic or args.accepted_pair or args.original_leaf or args.resonant_input:
            raise ValueError("The original M64 plain-gauge return has its own fixed physical profile")
        if args.plain64_inspect_only == bool(args.plain64_diagnostic):
            raise ValueError("Choose the native diagnostic or supply its successful original return")
        from resume_f9f458c8_plain64_prej14 import archived,bind,diagnose,G,TARGET
        folder=args.plain64_restart.resolve()
        saved_cold,prej14=archived(folder,repo)
        if initialG!=G or target!=TARGET:
            raise ValueError("The original plain-gauge continuation endpoints changed")
    scaled_branch=args.small_cubic or args.accepted_pair is not None or mixed or terminal is not None
    live_stages=scaled_branch or resume64
    state.update(start_gauge=initialG,target_gauge=target,bootstrap_sha256=digest(work/"recovery-setup.json"))
    if args.slow36:
        source_profile=scripts/("resume_f9f458c8_gauge/mixed15-profile.json" if mixed else
                                "geometry_f9f458c8_cap_slow36_profile.json")
        profile=read(source_profile)
        if (target!=.1422 or len(numerators)!=24 or numerators[0]/den!=.1238 or
                profile["delta"]!=.0645 or profile["vu"]!=.36):
            raise ValueError("The slow36 radial profile or the R119-B nucleus changed")
        state.update(case="fixed_mixed15" if mixed else "slow36_near_G_M24",profile_sha256=digest(source_profile),
                     target_coefficients_sha256=digest(cores_path),direct_target_first=not bool(args.resonant_input or args.accepted_pair or mixed or terminal))
    else:
        original_profile=read(topic/"notes/2026-11-28-design-single-gentle-linear-root-observed.json")
        profile=original_profile["actual_linear_seed_profile"]["parameters"].copy()
        profile["delta"]=warm["seed_frozen_delta"]
    profile_path=work/"gauge-profile.json"
    write(profile_path,profile)
    chart=work/"inputs/reference/chart.json"
    if resume64:
        if digest(profile_path)!=digest(saved_cold/"gauge-profile.json"):
            raise ValueError("The old M64 physical profile differs")
        chart=saved_cold/"chart.json"
    if args.original_leaf:
        if args.leaf_chart is None:
            raise ValueError("An adopted leaf requires its saved coordinate chart")
        inherited=read(args.original_leaf.resolve()/"native-leaf.json")
        chart_source=args.leaf_chart.resolve()
        if digest(chart_source)!=inherited["source_chart_sha256"]:
            raise ValueError("Saved chart differs from the chart of the actual initial field")
        state["regenerated_reference_chart_sha256"]=digest(chart)
        chart=work/"adopted-leaf-chart.json"
        shutil.copyfile(chart_source,chart)
        state["active_leaf_chart_sha256"]=digest(chart)
    elif args.resonant_input:
        resonance=read(args.resonant_input/"native-resonance.json")
        if args.small_cubic and resonance["kind"]!="slow36_original_window_native_third_order_G001_seed":
            raise ValueError("The adopted original field is not the G=.001 cubic seed")
        saved_chart=args.resonant_input/"chart.json"
        if digest(saved_chart)!=resonance["chart_sha256"]:
            raise ValueError("The physical coordinate chart of the resonance seed changed")
        state["regenerated_reference_chart_sha256"]=digest(chart)
        chart=work/"resonant-reference-chart.json"
        shutil.copyfile(saved_chart,chart)
    bridge=work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py"
    port=work/"m24-linear-port.json"
    if args.accepted_pair:
        from resume_f9f458c8_g012_pair import accepted_pair
        pair,chart,state["original_accepted_pair"]=accepted_pair(args.accepted_pair,profile,port,repo,work)
        print(json.dumps({"consumed_original_accepted_pair":state["original_accepted_pair"]}),flush=True)
    if args.mixed15_anchor:
        from resume_f9f458c8_mixed15_transport import accepted_anchor,predict
        adopted,chart,mixed_source,state["original_mixed15_anchor"]=accepted_anchor(
            args.mixed15_anchor,profile,port,repo,work,args.mixed15_source_head)
        print(json.dumps({"consumed_mixed15_anchor":state["original_mixed15_anchor"]}),flush=True)
    pending_field=None
    if terminal:
        port=terminal.resolve()/"accepted/m24-linear-port.json"
        from resume_605683e0.g_branch.restore import restore
        saved_anchor,pending_field,pending_g,chart,state["original_terminal"]=restore(
            "g",terminal,repo,work=work,port=port,profile=profile)
    if m64:
        from resume_605683e0.g_branch.mixed64_restart import restore_mixed64
        port=args.mixed64_port.resolve()
        initialG,pending_field,chart,state["original_mixed64"]=restore_mixed64(
            m64,repo,work,port,profile)
    baseline=work/"m24-tail-settings.json"
    factory=scripts/"resume_f9f458c8_gauge/material_support_factory.py"
    prior=None
    accepted_path=None
    strictG=None
    def artifact(label,paths):
        out=save/label
        temp=save/(label+".next")
        temp.mkdir()
        manifest={}
        for path in paths:
            if path and path.is_file():
                shutil.copyfile(path,temp/path.name)
                manifest[path.name]=digest(path)
        write(temp/"manifest.json",manifest)
        previous=save/(label+".previous")
        if out.exists():
            out.rename(previous)
        temp.rename(out)
        if previous.exists():
            shutil.rmtree(previous)
    for modes in ((64,) if resume64 or m64 else (24,48,64)):
        if modes!=24:
            config=read(work/"m24-tail-settings.json")
            config["modes"]=modes
            while config["quadrature"]<=4*modes*config["spacing"]:
                config["quadrature"]*=2
            baseline=work/f"gauge-M{modes}-tail.json"
            write(baseline,config)
            if m64:
                port=args.mixed64_port.resolve()
            elif resume64:
                # The original physical 64-mode port was saved alongside its chart and fields.
                port=saved_cold/"linear-port.json"
            else:
                portdir=work/f"gauge-M{modes}-port"
                run(f"port-M{modes}",design/"export_bounded_point_cache_port.py",
                    "--source-topic",work/"shared-source","--config",baseline,"--baseline-port",port,"--outdir",portdir)
                port=portdir/"linear-port.json"
        goal=np.pad(target_coeff,(0,modes-len(target_coeff)))
        direct=args.slow36 and not (args.resonant_input or args.accepted_pair or mixed or terminal) and modes==24 and prior is None
        if args.original_leaf and not args.slow36:
            raise ValueError("The recovered leaf belongs to the slow36 physical input")
        if prior is not None:
            lam,source_run=prior
            lifted=work/f"gauge-M{modes}-lift"
            run(f"lift-M{modes}",scripts/"resume_m3/prepare_lifted_mode_restart.py",
                "--source-run",source_run,"--port",port,"--modes",modes,"--angular",32*modes,
                "--check-angular",32*(3*modes+1),"--outdir",lifted)
            initial=lifted/"initial.npz"
        else:
            lam=target if direct else initialG
            initial=None
        anchor=None
        older=None
        step=.0004 if args.small_cubic else .002
        if mixed:
            step=.0005 if m64 else (.0001 if modes==24 else min(.002,.35*lam))
            if modes==24:
                anchor=adopted
                strictG,accepted_path=anchor[:2]
                prior=(strictG,accepted_path)
                lam=anchor[0]+step
        if args.accepted_pair and modes==24:
            earlier,anchor=pair
            older=(earlier[0],earlier[2])
            strictG,accepted_path=anchor[:2]
            prior=(strictG,accepted_path)
            lam=anchor[0]+step
        if terminal and modes==24:
            anchor=saved_anchor
            strictG,accepted_path=anchor[:2]
            prior=(strictG,accepted_path)
            lam=pending_g
            step=lam-strictG
        while True:
            ordinal=len(state["attempts"])
            directory=work/f"gauge-{ordinal:03d}-M{modes}-G{lam:.10f}"
            directory.mkdir()
            config=directory/"core.json"
            write(config,dict(homotopy=0.,gauge_design=lam,q_scale=.012))
            keyval={"source-topic":work/"multistage-source","short-bridge":bridge,"profile":profile_path,
                    "chart":chart,"port":port,"core-module":factory,"core-config":config,
                    "amplitude":.012,"warp-reference":.012,"modes":modes,"angular":32*modes,
                    "audit-angular":16*(3*modes+1),"nodes":401,"max-nodes":12000 if m64 else 6000,"tol":"2e-7",
                    "bc-tol":"1e-7","physical-bc-tol":"2e-9","rhs-block":8}
            options=[y for key,value in keyval.items() for y in ("--"+key,str(value))]
            if pending_field is not None:
                initial=pending_field
                pending_field=None
            elif anchor is not None:
                anchorG,anchor_run,z=anchor
                weight=(lam-anchorG)/(target-anchorG)
                x,y,p,scale=[z[k].copy() for k in ("x","y","p","pscale")]
                coeff=p[1:]*scale
                if mixed and not older:
                    if modes==24 and anchor_run==adopted[1]:
                        y,p=predict(run,directory,anchor_run,z,mixed_source,options)
                    else:
                        # First prediction after an accepted same-G mode lift.
                        ratio=lam/anchorG
                        y*=ratio
                        for j,degree in ((2,2),(3,1),(4,2),(5,3),(6,2),(7,3),(9,3)):
                            p[j-1]*=ratio**degree
                        p[0]-=.04519621*(lam**2-anchorG**2)
                elif scaled_branch and not older:
                    # The fixed warp mixes angular coefficients of the first-order state.
                    # The physical support coefficients have their own harmonic orders.
                    ratio=lam/anchorG
                    y*=ratio
                    p[1:]*=ratio**np.arange(2,modes+1)
                    p[0]+=.013722317822239278*(lam**2-anchorG**2)
                elif not scaled_branch:
                    p[1:]=(coeff+weight*(goal[1:]-coeff))/scale
                if older:
                    oldG,old=older
                    ratio=(lam-anchorG)/(anchorG-oldG)
                    spline=PPoly.construct_fast(old["cubic_c"],old["cubic_x"],axis=1,extrapolate=False)
                    y+=ratio*(y-spline(x))
                    if scaled_branch:
                        p+=ratio*(p-old["p"])
                    else:
                        p[0]+=ratio*(p[0]-old["p"][0])
                initial=directory/"initial.npz"
                np.savez_compressed(initial,x=x,y=y,p=p,pscale=scale)
            elif args.resonant_input and modes==24 and initial is None:
                source=args.resonant_input/"unaccepted-resonant.npz"
                if (lam!=initialG or resonance["finite_native_initial_field"] is not True or
                        resonance["detail"]["design_base_delta"]!=profile["delta"] or
                        resonance["detail"]["physical_positive_gauge"]!=lam or
                        resonance["physical_port_sha256"]!=digest(port) or
                        resonance["raw_sha256"]!=digest(source)):
                    raise ValueError("The saved complete resonance input differs")
                with np.load(source,allow_pickle=False) as z:
                    if (z["p"].shape!=(24,) or z["p"][0]!=resonance["detail"]["additive_delta"] or
                            z["y"].shape!=(73,len(z["x"]))):
                        raise ValueError("The complete resonance field or physical controls changed")
                    if args.small_cubic:
                        coeff=np.asarray(resonance["detail"]["physical_coefficients"])
                        if coeff.shape!=(24,) or not np.array_equal(z["p"][1:]*z["pscale"],coeff[1:]):
                            raise ValueError("The complete third-order physical controls changed")
                    elif np.any(z["p"][1:]!=0):
                        raise ValueError("The pure first-order controls changed")
                initial=directory/"initial.npz"
                shutil.copyfile(source,initial)
                artifact("adopted-resonance",[initial,args.resonant_input/"native-resonance.json",
                                              config,profile_path,chart,port,baseline])
                state["complete_resonance_seed"]={"raw_sha256":digest(initial),"gauge":lam,
                        "physical_delta":resonance["detail"]["actual_delta"],
                        "full_rms":resonance["full"]["full_rms_max"]}
                state["direct_target_first"]=False
                print(json.dumps(state["complete_resonance_seed"]),flush=True)
            elif direct and args.original_leaf:
                folder=args.original_leaf.resolve()
                leaf=read(folder/"native-leaf.json")
                source=folder/"unaccepted-leaf.npz"
                if (leaf["unchanged_original_lift"] is not True or leaf["reference_window"]!=[.5,.9]
                        or leaf["finite_native_initial_field"] is not True or not leaf["full"]["all_evaluated"]
                        or leaf["source_chart_sha256"]!=digest(chart) or leaf["source_port_sha256"]!=digest(port)
                        or leaf["raw_sha256"]!=digest(source) or lam!=.1422 or modes!=24):
                    raise ValueError("Original native field, reference, physical port or chart differs")
                with np.load(source,allow_pickle=False) as data:
                    p,scale=data["p"],data["pscale"]
                    if (p.shape!=(modes,) or scale.shape!=(modes-1,) or
                            data["y"].shape!=(3*modes+1,len(data["x"])) or
                            p[0]!=0. or not np.allclose(p[1:]*scale,goal[1:],rtol=1e-15,atol=0)):
                        raise ValueError("The raw leaf does not carry the complete R119-B controls")
                    inlet=(.012*data["y"][:,0]).tolist()
                initial=directory/"initial.npz"
                shutil.copyfile(source,initial)
                shutil.copyfile(folder/"native-leaf.json",directory/"native-leaf.json")
                artifact("adopted-initial",[initial,directory/"native-leaf.json",config,profile_path,chart,port,baseline])
                state["complete_initial_leaf"]=dict(label=leaf["label"],raw_sha256=digest(initial),
                    previous_full_rms=leaf["full"]["full_rms_max"],physical_inlet_modes=inlet,
                    actual_port_cut=read(port)["cut"],
                    record_sha256=digest(folder/"native-leaf.json"))
                print(json.dumps({"original_full_field":state["complete_initial_leaf"]}),flush=True)
            elif resume64 and ordinal==0:
                initial=directory/"initial.npz"
                shutil.copyfile(prej14,initial)
                identity=bind(folder,repo,options,initial)
                state["original_pre_J14_state"]=identity
                if args.plain64_inspect_only:
                    phase("evaluate all original M64 endpoint and Lobatto rows before J14")
                    diagnose(options,initial,identity,save/"plain64-diagnostic.json")
                    return
                inspected=read(args.plain64_diagnostic)
                if (inspected["identity"]!=identity or not inspected["passed_domain_and_finite_rows"]
                        or inspected["complete_cell_count"]!=3726 or inspected["newton_updates"]!=0):
                    raise ValueError("The native diagnostic belongs to another state or left cells unpaid")
                shutil.copyfile(args.plain64_diagnostic,save/"plain64-diagnostic.json")
                print(json.dumps({"original_pre_J14_field":identity["field_sha256"],
                                  "original_pre_J14_rms":inspected["full_rms_max"],
                                  "restart_without_saved_factors":True}),flush=True)
            elif initial is None:
                high=np.asarray(warm["physical_normal_support_coefficients"])
                physical=goal.copy() if direct else np.pad(high[:modes],(0,max(0,modes-len(high))))
                initial=directory/"initial.npz"
                request=directory/"cold-input.json"
                write(request,dict(options=options,physical=physical.tolist(),output=str(initial)))
                label=f"cold-{ordinal:03d}-M{modes}" if args.slow36 else f"cold-M{modes}"
                cold_rc=run(label,Path(__file__),"--cold-input",request,required=False)
                if cold_rc:
                    error_file=directory/"cold-seed-error.json"
                    detail=read(error_file) if error_file.is_file() else {"error_type":"process_exit"}
                    state["attempts"].append(dict(stage=directory.name,gauge=lam,modes=modes,
                          accepted=False,phase="original cold seed",returncode=cold_rc,detail=detail))
                    artifact("cold-failed-"+directory.name,[request,error_file,profile_path,chart,port,config])
                    phase("original cold seed returned "+directory.name)
                    if direct and detail["error_type"] in ("FloatingPointError","ValueError","ArithmeticError","OverflowError"):
                        direct=False
                        lam,initial=initialG,None
                        continue
                    raise RuntimeError(label+" "+str(detail))
                label="cold-seed-"+directory.name if args.slow36 else "cold-seed"
                artifact(label,[initial,request,directory/"cold-seed-result.json",profile_path,chart,port,config])
            command=directory/"command.json"
            write(command,dict(kind="new_plain_gauge_scientific_options",command=options,raw_sha256=digest(initial)))
            local=directory/"solve"
            row=dict(gauge=lam,modes=modes,initial_sha256=digest(initial),stage=directory.name,accepted=False)
            state["attempts"].append(row)
            phase("full original BVP "+directory.name)
            rc=run(f"solve-{ordinal:03d}",scripts/"resume_f9f458c8_gauge_run.py",command,initial,local,required=False)
            out=local/"original-prefix"
            runfile=out/"run.json"
            r=read(runfile) if runfile.is_file() else {}
            if live_stages:
                scalar_dir=save/"stage-returns"/directory.name
                scalar_dir.mkdir(parents=True)
                for proof in (runfile,command,config,local/"linear-solves.jsonl",local/"linear-events.jsonl",
                              out/"accepted-newton-nodal-checkpoints.jsonl",out/"gauge-first-boundary.json"):
                    if proof.is_file():
                        shutil.copyfile(proof,scalar_dir/proof.name)
                preserve_linear_solve_history(local,scalar_dir/"linear-solves.jsonl")
            raw=r.get("raw_return") or {}
            b=r.get("prefix_audit") or {}
            field=(out/raw["file"]) if raw.get("file") else None
            row.update(rc=rc,error=r.get("error"),rms=raw.get("rms"),physical_bc=b.get("physical_bc_max"),
                       metric=b.get("metric_l1"),nodes=raw.get("nodes"),solver_success=r.get("solver_success"))
            if (r.get("solver_success") is True and not r.get("error") and field and field.is_file()
                    and (out/"physical.npz").is_file()):
                prior=(lam,runfile)
            from material_design_continue import original_finite_checks
            finite=bool(r and original_finite_checks(r)["solver_and_boundary_pass"])
            if rc==0 and finite and isinstance(row["metric"],(int,float)) and 0<=row["metric"]<=1e-6:
                checked,z=accepted_gauge(runfile,repo,lam)
                row.update(accepted=True,run_sha256=digest(runfile),raw_sha256=digest(field),
                           physical_delta=checked["frozen_profile"]["delta"],
                           physical_a1=checked["odd_support_coordinates"]["physical_a1"],
                           actual_sum=checked["odd_support_coordinates"]["signed_odd_support_sum"],
                           maximum_target_coefficient_distance=float(np.max(abs(np.asarray(
                               checked["odd_support_coordinates"]["physical_normal_support_coefficients"])-goal))))
                state["accepted"].append(dict(row))
                strictG,accepted_path=lam,runfile
                older=(anchor[0],anchor[2]) if anchor else None
                anchor=(lam,runfile,z)
                prior=(lam,runfile)
                if (mixed or resume64) and (save/"accepted").is_dir():
                    previous=save/"previous-accepted"
                    if previous.is_dir():
                        shutil.rmtree(previous)
                    shutil.copytree(save/"accepted",previous)
                artifact("accepted",[runfile,field,out/"physical.npz",out/"gauge-first-boundary.json",
                                      initial,config,profile_path,chart,port,baseline,command])
                if live_stages:
                    if mixed:
                        row["physical_a9_share"]=checked["odd_support_coordinates"]["physical_normal_support_coefficients"][2]/lam
                        state["accepted"][-1]["physical_a9_share"]=row["physical_a9_share"]
                    full=dict(row,physical_coefficients=checked["odd_support_coordinates"]["physical_normal_support_coefficients"],
                              parameters=raw["parameters"],pscale=z["pscale"].tolist(),
                              physical_sha256=digest(out/"physical.npz"),gates=checked["gates"])
                    write(scalar_dir/"acceptance.json",full)
                    if len(state["accepted"])==1:
                        shutil.copytree(save/"accepted",save/"first-accepted")
                    else:
                        shutil.copytree(save/"accepted",scalar_dir/"complete-field",copy_function=os.link)
                    print(json.dumps(dict(live_accepted=directory.name,ordinal=ordinal,gauge=lam,
                                          delta=row["physical_delta"],rms=row["rms"],metric=row["metric"],
                                          physical_bc=row["physical_bc"],nodes=row["nodes"],modes=modes,
                                          first=len(state["accepted"])==1,source_sha256=row["run_sha256"],
                                          raw_sha256=row["raw_sha256"],**({"physical_a9_share":row["physical_a9_share"]} if mixed else {}))),flush=True)
            else:
                fail_label="direct-target-unaccepted" if direct else "last-unaccepted"
                pointer=out/"latest-unaccepted-nodal-checkpoint.json"
                fallback=out/"latest-unaccepted-newton-nodal.json"
                if not pointer.is_file():
                    pointer=fallback
                latest=out/read(pointer)["file"] if pointer.is_file() else None
                artifact(fail_label,[runfile,field,latest,pointer,out/"gauge-first-boundary.json",config,command])
            print(json.dumps(row,allow_nan=False),flush=True)
            phase("returned "+directory.name)
            # All complete fields, checksums and real logs survive. Retire only
            # this completed invocation's regenerable large Jacobian workspace.
            for tmp in local.glob("linear-[0-9][0-9][0-9]"):
                if tmp.is_dir():
                    shutil.rmtree(tmp)
            numerical_error=(row["error"] or "").startswith(("FloatingPointError(","MemoryError(","ArithmeticError(","OverflowError("))
            if ((rc not in (0,-9,137) and not numerical_error) or
                    (row["error"] and not numerical_error)):
                raise RuntimeError("Original process or provider error at "+directory.name+": "+str(row["error"]))
            if row["accepted"] and lam==target:
                phase("accepted target G; attach the actual nonlinear tail and solve its design delta")
                dn=work/"plain-gauge-actual-dn"
                actual_name="mixed15_actual.py" if mixed else "slow36_actual.py"
                family_entry=scripts/"resume_f9f458c8_gauge"/actual_name
                design_entry=family_entry if args.slow36 else scripts/"resume_f9f458c8_gauge/continue_plain_actual_dn.py"
                dn_rc=run("actual-nonlinear-dn",design_entry,
                    "--repo",repo,"--work",work,"--source-run",runfile,"--tail-config",baseline,"--outdir",dn,required=False)
                summary=read(dn/"summary.json")
                files=[dn/"summary.json",dn/"plain-gauge-frozen-design.json",baseline,port]
                manifest=(summary.get("native") or {}).get("manifest")
                native_path=manifest.get("path") if isinstance(manifest,dict) else manifest
                if native_path:
                    files.append(Path(native_path))
                result=summary.get("result") or {}
                for key in ("run","raw","physical","full_height_packet","full_height_binding","frozen_design"):
                    item=result.get(key)
                    where=item.get("path") if isinstance(item,dict) else item
                    if where:
                        files.append(Path(where))
                artifact("actual-dn",files)
                state["actual_dn"]=summary.get("status")
                phase("actual nonlinear DN returned")
                if (dn_rc or state["actual_dn"]!="original_finite_true_dn_gates_passed" or
                        result.get("accepted") is not True):
                    raise RuntimeError("Full actual nonlinear DN did not pass")
                phase("freeze the returned nonlinear-DN metric and launch the first fixed-metric solve")
                fixed=work/"plain-gauge-first-fixed"
                fixed_entry=family_entry if args.slow36 else scripts/"resume_f9f458c8_gauge/first_fixed_actual.py"
                fixed_rc=run("first-fixed-metric",fixed_entry,
                    "--repo",repo,"--work",work,"--coupling-summary",dn/"summary.json",
                    "--outdir",fixed,"--tol","1e-7","--radial-refine",2,required=False)
                fixed_files=sorted(fixed.rglob("run.json"))
                preserve=[fixed/"summary.json",fixed/"actual-process.json"]
                for result_file in fixed_files:
                    result_record=read(result_file)
                    result_raw=result_record.get("raw_return") or {}
                    preserve.append(result_file)
                    preserve.append(result_file.parent/"physical.npz")
                    if result_raw.get("file"):
                        preserve.append(result_file.parent/result_raw["file"])
                artifact("first-fixed-metric",preserve)
                returned=fixed/"fixed-actual/run.json"
                observed=read(returned) if returned.is_file() else {}
                passed=(fixed_rc==0 and observed.get("finite_actual_dn_candidate_pass") is True and
                        (observed.get("result") or {}).get("original_nonlinear_DN_accepted") is True)
                state["first_fixed_metric"]={"run_sha256":digest(returned) if returned.is_file() else None,
                    "process_returncode":fixed_rc,"accepted":passed}
                phase("first fixed-metric solve returned")
                if not passed:
                    raise RuntimeError("The full same-metric fixed nonlinear DN gate did not pass")
                return
            if row["accepted"]:
                step=min(.012,1.35*step) if older else step
                lam=min(target,lam+step)
                continue
            if finite and isinstance(row["metric"],(int,float)) and row["metric"]>1e-6:
                break
            if direct and args.original_leaf:
                phase("complete adopted original field returned without passing this target")
                raise SystemExit(2)
            if direct:
                direct=False
                lam,initial,prior=initialG,None,None
                continue
            if anchor is None:
                if args.resonant_input and prior is None:
                    phase("native low-G resonance field returned without passing")
                    raise SystemExit(2)
                break
            step=(lam-anchor[0])/2
            if step<1e-5:
                prior=(anchor[0],anchor[1])
                break
            lam=anchor[0]+step
        if prior is None and accepted_path is not None:
            prior=(strictG,accepted_path)
    phase("no accepted target at the returned resolutions")
    raise SystemExit(2)


if __name__=="__main__":
    if "--cold-input" not in sys.argv:
        from pathlib import Path
        sys.path.insert(0,str(Path(__file__).resolve().parent/"resume_20261126"))
    main()
