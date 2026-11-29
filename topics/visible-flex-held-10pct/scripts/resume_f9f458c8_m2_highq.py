#!/usr/bin/env python3
"""Rebuild one fixed high-amplitude mode-two prefix and solve its physical nonlinear tail."""
import argparse
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parent
TAIL = SCRIPTS / "nonlinear_tail"
COUPLING = TAIL / "adaptive_coupled_seed_deliverable"


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    Path(path).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def record(path):
    with gzip.open(path, "rt") as stream:
        return json.load(stream)


def run(*command):
    args = [str(v) for v in command]
    print(json.dumps({"command": args}), flush=True)
    subprocess.run(args, check=True)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--target", choices=["q20", "q22"], default="q20")
    parser.add_argument("--fixed-checkpoint", type=Path, help="Use an existing fixed field with all referenced coefficient shards")
    parser.add_argument("--tail-recovery", type=Path,
                        help="Resume the physical DN from a recorded nonconverged full-vector response")
    parser.add_argument("--parts4-prepared", type=Path, help="Verified native 145-to-289 node transfer")
    parser.add_argument("--parts4-response", type=Path, help="Original complete native response used for the transfer")
    parser.add_argument("--full-post60",type=Path,help="Resume the complete original q20 fine-height vector after its measured 60 coarse iterations")
    args = parser.parse_args()
    if args.full_post60 and (args.tail_recovery or args.parts4_prepared or args.target!="q20" or not args.fixed_checkpoint):
        parser.error("Use the post60 state on its original M24 q20 fixed field and grid")
    if bool(args.parts4_prepared) != bool(args.parts4_response):
        parser.error("Both parts4 options are required together")
    if args.parts4_prepared and (args.tail_recovery or args.target != "q20" or not args.fixed_checkpoint):
        parser.error("Use parts4 with the original q20 fixed field")
    if args.tail_recovery and (args.target != "q20" or not args.fixed_checkpoint):
        parser.error("--tail-recovery requires the original q20 fixed checkpoint")
    work, repo = args.work.resolve(), args.repo.resolve()
    if work.is_relative_to(repo):
        raise ValueError("Numerical fields must be outside the checkout")
    work.mkdir(parents=True, exist_ok=True)
    recovered = work / "recovered"
    run(sys.executable, SCRIPTS / "recover_prefix.py", "--repo", repo, "--dest", recovered, "--endpoints")
    run(sys.executable, COUPLING / "recover_sources.py", "--repo", repo, "--output", recovered)
    source = recovered / "bundle/topics/visible-flexible-closed-surface"
    comp = recovered / "bundle/topics/visible-flex-larger-amplitude/computations"
    driver = comp / "numerical-m2-prefix.py"
    port = comp / "numerical-m2-tail-smallcut-30-port32-r2048.json"
    physical = read(port)
    manifest = read(SCRIPTS / "smallcut_delivery_manifest.json")
    q22_profile = read(SCRIPTS / "smallcut_q22_fixed_completed_manifest.json")["profile"]
    case = args.target
    gauge, modes = (0.20, 24) if case == "q20" else (0.22, 32)
    frozen = manifest["frozen_q20_profile"] if case == "q20" else q22_profile
    profile = work / (case + "-physical-profile.json")
    chart = work / (case + "-frozen-chart.json")
    write(profile, frozen)
    design = work / "design"
    secant = work / "secant"
    secant.mkdir(exist_ok=True)

    def stage(name, checkpoint):
        if checkpoint.exists() and record(checkpoint).get("solver_success") is True:
            return
        command = [v.format(repo=repo, work=work, recovery=recovered) for v in manifest["commands"][name]]
        run(sys.executable, SCRIPTS / command[1], *command[2:])
        if not checkpoint.is_file() or not record(checkpoint).get("solver_success"):
            raise RuntimeError("Published continuation did not return " + name)

    def fixed(name, seed, count, amplitude, settings):
        dest = work / name
        dest.mkdir(exist_ok=True)
        checkpoint = dest / "fixed.json.gz"
        if checkpoint.is_file():
            r = record(checkpoint)
            if r.get("solver_success") and r["frozen_profile"] == settings:
                return checkpoint
        seed_data = record(seed)
        write(dest / "profile.json", settings)
        write(dest / "chart.json", seed_data["chart"])
        run(sys.executable, "-u", driver, "--source-topic", source, "--profile", dest / "profile.json",
            "--chart", dest / "chart.json", "--port", port, "--out-prefix", dest / "fixed",
            "--amplitude", amplitude, "--warp-reference", amplitude, "--modes", count,
            "--angular", 32 * count, "--audit-angular", 64 * count,
            "--nodes", 701, "--max-nodes", 7000 if count == 32 else 6500,
            "--tol", "2e-8", "--bc-tol", "1e-8", "--physical-bc-tol", "1e-10",
            "--restart", seed, "--fixed")
        if not record(checkpoint).get("solver_success"):
            raise RuntimeError("Original fixed solve did not return " + name)
        return checkpoint

    if args.fixed_checkpoint:
        checkpoint = args.fixed_checkpoint.resolve()
    else:
        stage("design_through_q16", design / "q160-m14.json.gz")
        for amplitude, count in [(17, 16), (18, 16), (19, 18), (20, 20)]:
            stage("q%d_secant" % amplitude, secant / ("q%d0-m%d.json.gz" % (amplitude, count)))
        q20 = fixed("fixed-q20-m24", secant / "q200-m20.json.gz", 24, 0.20, manifest["frozen_q20_profile"])
        checkpoint = q20
        if case == "q22":
            q18 = fixed("fixed-q18-m20", secant / "q180-m16.json.gz", 20, 0.18, manifest["frozen_q18_profile"])
            previous, earlier = q20, q18
            for amplitude, count in [(21, 26), (22, 28)]:
                prefix = secant / ("q%d0-m%d" % (amplitude, count))
                checkpoint = prefix.with_suffix(".json.gz")
                if not checkpoint.exists() or not record(checkpoint).get("solver_success"):
                    run(sys.executable, "-u", SCRIPTS / "smallcut_secant_launcher.py", "--numerical-script", driver,
                        "--source-topic", source, "--profile", design / "profile.json", "--chart", design / "chart.json",
                        "--port", port, "--out-prefix", prefix, "--amplitude", amplitude / 100,
                        "--warp-reference", amplitude / 100, "--modes", count, "--angular", 32 * count,
                        "--audit-angular", 64 * count, "--nodes", 401, "--max-nodes", 7000,
                        "--tol", "5e-6", "--bc-tol", "1e-7", "--physical-bc-tol", "2e-9",
                        "--restart", previous, "--restart-second", earlier)
                if not record(checkpoint).get("solver_success"):
                    raise RuntimeError("Second secant continuation did not converge")
                previous, earlier = checkpoint, previous
            checkpoint = fixed("fixed-q22-m32", previous, 32, gauge, frozen)

    r = record(checkpoint)
    cfg = r["config"]
    expected_cut = dict(physical["cut"], _prefix_bridge=frozen["prefix_bridge"])
    if not (r.get("solver_success") is True and r["frozen_profile"] == frozen
            and r["gauge_amplitude"] == r["warp_reference_q"] == gauge
            and cfg["modes"] == modes and cfg["base_mode"] == 2 and cfg["fixed_metric"] is True
            and r["physical_tail_parameters"] == physical["parameters"] and r["physical_tail_cut"] == expected_cut):
        raise ValueError("Checkpoint differs from the published mode-two fixed physical problem")
    write(chart, r["chart"])
    hfile = work / (case + "-H.json")
    run(sys.executable, TAIL / "extract_H.py", checkpoint, "--source-topic", source, "--output", hfile)
    trace = read(hfile)
    if trace["modes"] != list(range(2, 2*modes+1, 2)) or len(trace["H"]) != modes or trace["sigma"] != -1:
        raise ValueError("Incomplete physical cut trace")
    outcome = dict(target=case, modes=modes, delta=frozen["delta"], actual_q=r["actual_primary_amplitude"],
                   linear_port_fixed_prefix=str(checkpoint), prefix_sha256=digest(checkpoint),
                   height_sha256=digest(hfile), stage="linear_port_prefix", true_coupled=False)
    receipt = work / "result.json"
    write(receipt, outcome)
    tail_cfg = read(TAIL / "smallcut_original_m8_config.json")
    tail_cfg.pop("valleyControlsPadTo")
    tail_cfg.update(physical["parameters"], modes=modes, quadrature=16*modes, linearSteps=2048)
    scales = [0.0001, 0.0003, 0.001, 0.003, 0.01, 0.02, 0.03, 0.04,
              0.045, 0.05, 0.055, 0.06, 0.0625, 0.065, 0.0675, 0.07, 0.075, 0.08,
              0.1, 0.15, 0.20, 0.30, 0.45, 0.6, 0.75, 0.9, 1]
    kind = "full-vector"
    recovery_file=args.full_post60 or args.tail_recovery
    if recovery_file:
        import numpy as np
        if args.full_post60 and digest(recovery_file)!="470631f2e416e1e8a3c3b92a0d5628b7ed0ac0342946b89c5e9992625c42e1f6":
            raise ValueError("Wrong full-vector post60 packet")
        packet = record(recovery_file)
        previous = packet["response"]
        settings = packet["config"]
        history = previous["history"]
        cp = previous["checkpoint"]
        requested = np.array(packet["request"]["height"])
        old_summary = read(recovery_file.parent / "summary.json")
        if old_summary["prefix_checkpoint_sha256"]!=digest(checkpoint):
            raise ValueError("Original fixed field changed")
        saved = np.asarray(old_summary["initial_worker_height"])
        for key, val in tail_cfg.items():
            expected=40 if args.full_post60 and key=="maxIterations" else val
            if settings.get(key) != expected:
                raise ValueError("Previous tail changes original parameter " + key)
        state = np.asarray(cp["states"])
        if not (previous["converged"] is False and previous.get("failed") is None
                and np.isfinite(previous["residual"]) and previous["residual"] >= tail_cfg["solveTolerance"]
                and saved.shape == requested.shape == (modes,)
                and np.array_equal(requested, saved * scales[0])
                and np.array_equal(requested, cp["cutHeight"])
                and cp["parameters"]["modes"] == modes and cp["parameters"]["spacing"] == 2
                and state.ndim == 2 and state.shape[1] == 2*modes and np.isfinite(state).all()
                and len(history) == settings["maxIterations"]
                and len(cp["rawStates"]) == len(cp["rawNode"])
                and np.array_equal(state[cp["rawNode"]], np.asarray(cp["rawStates"]))):
            raise ValueError("Incomplete or inconsistent old full-vector Newton return")
        old_stage = args.fixed_checkpoint.parent
        raw_hash = {}
        for shard in sorted(old_stage.glob("fixed_coeff_*.npy.gz")):
            with gzip.open(shard, "rb") as stream:
                raw_hash[shard.name] = hashlib.file_digest(stream, "sha256").hexdigest()
        if len(raw_hash) != 2:
            raise ValueError("Expected both coefficient shards of the restored M24 field")
        summary = dict(previous_response_sha256=digest(recovery_file), previous_iterations=len(history),
                       source_run="46275715895" if args.full_post60 else "46270725167", original_iteration_limit=settings["maxIterations"],
                       residual=previous["residual"], solve_tolerance=tail_cfg["solveTolerance"],
                       iterations=[{k:row.get(k) for k in ("iteration","norm","step","minA","minD","chartCondition")}
                                   for row in history], uncompressed_npy_sha256=raw_hash,
                       old_r11_uncompressed_hash_identity_verified=False,
                       old_field_used_as="full original q20 M24 fixed prefix",
                       old_tail_used_as="initial guess only")
        outcome["recovery"] = summary
        write(receipt, outcome)
        print(json.dumps(dict(event="verified_full_state_recovery", **summary)), flush=True)
        tail_cfg["initialCheckpoint"] = str(recovery_file.resolve())
        tail_cfg["maxIterations"] = 64 if args.full_post60 else 40
    if args.parts4_prepared:
        import numpy as np
        directory = args.parts4_prepared.resolve()
        old_packet = record(args.parts4_response)
        transfer = read(directory / "transfer.json")
        transferred = directory / "initial-tail.json.gz"
        prepared = read(directory / "next-tail-config.json")
        parent = read(args.parts4_response.parent / "summary.json")
        old_config = old_packet["config"]
        old_response = old_packet["response"]
        expected_rows = (145 * 48, 289 * 48)
        source_eval, target_eval = transfer["source_residual"], transfer["target_residual"]
        original_trace = np.asarray(parent["initial_worker_height"])
        input_height = np.asarray(old_packet["request"]["height"])
        if not (parent["prefix_checkpoint_sha256"] == digest(checkpoint)
                and transfer["source_sha256"] == digest(args.parts4_response)
                and transfer["target_sha256"] == digest(transferred)
                and transfer["direction"] == "parts2_to_parts4"
                and transfer["nonlinear_updates"] == 0 and transfer["accepted"] is False
                and transfer["physical_trace_preserved"] and transfer["old_nodes_retained_exactly"]
                and (source_eval["full_row_count"], target_eval["full_row_count"]) == expected_rows
                and source_eval["weighted_residual"] == old_response["residual"]
                and np.array_equal(input_height, old_response["checkpoint"]["cutHeight"])
                and original_trace.shape == input_height.shape == (24,)):
            raise ValueError("The measured subdivision does not match this exact q20 field and packet")
        for key, value in tail_cfg.items():
            if old_config[key] != value or (key not in ("shootingParts", "steps") and prepared[key] != value):
                raise ValueError("Subdivision changed original setting " + key)
        if (prepared["shootingParts"], prepared["steps"], prepared["solveTolerance"]) != (4, 16, 1e-9):
            raise ValueError("Unexpected refined integration or tolerance")
        for scale in scales:
            if np.array_equal(input_height, original_trace * scale):
                break
        else:
            raise ValueError("Original response is not a recorded full physical warmup scale")
        scales = [s for s in scales if s >= scale]
        tail_cfg = {**prepared, "initialCheckpoint": str(transferred), "maxIterations": 60}
        outcome["subdivision_transfer"] = transfer
        outcome["first_full_vector_scale"] = scale
        write(receipt, outcome)
        print(json.dumps(dict(event="verified_original_and_refined_residual", transfer=transfer)), flush=True)
    coupled = work / (case + "-actual-coupled")
    worker = source / "scripts/78718-prefix-tail-tangent-fourier-worker.mjs"

    if args.full_post60:
        original=worker.read_text()
        if digest(worker)!="36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a":
            raise ValueError("Wrong original native worker")
        substitutions={
            "let tangentPredictor=null;":"let tangentPredictor=null,firstExactState=null;",
            "const embedded=geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);":
                """const volatile=new Set(['maxIterations','initialCheckpoint','traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile']);
                 const canonical=v=>Array.isArray(v)?v.map(canonical):v!==null&&typeof v==='object'?
                   Object.fromEntries(Object.keys(v).sort().map(k=>[k,canonical(v[k])])):v;
                 const before=JSON.parse(JSON.stringify(old)),after=JSON.parse(JSON.stringify(now));
                 const keys=[...new Set([...Object.keys(before),...Object.keys(after)])].sort();
                 const changes=keys.filter(k=>JSON.stringify(canonical(before[k]))!==JSON.stringify(canonical(after[k])))
                    .map(k=>({key:k,allowed:volatile.has(k),old_present:Object.hasOwn(before,k),new_present:Object.hasOwn(after,k),
                      old_value:before[k]??null,new_value:after[k]??null}));
                 const differences={event:'literal_post60_parameter_comparison',allowed_nonphysical_keys:[...volatile].sort(),
                    serialized_parameter_count:keys.length,changes};
                 trace(differences);console.error(JSON.stringify(differences));
                 if(old.maxIterations!==40||now.maxIterations!==64||old.solveTolerance!==1e-9||now.solveTolerance!==1e-9
                   ||changes.some(c=>!c.allowed)||JSON.stringify(prior.rawNode)!==JSON.stringify(dn.tail.rawNode)
                   ||prior.states.length!==dn.tail.cells.length+1||!prior.states.every(r=>r.length===2*M&&r.every(Number.isFinite))
                   ||JSON.stringify(prior.rawStates)!==JSON.stringify(prior.rawNode.map(n=>prior.states[n])))
                   throw Error('Different literal native grid, geometry or full states');
                 firstExactState={height:prior.cutHeight,states:prior.states};
                 const embedded={states:prior.states,diagnostics:{literal_same_grid_restart:true}};""",
            "let initial,predicted=false;":
                """let initial,predicted=false;
                 if(call===1&&firstExactState){
                   if(JSON.stringify(req.height)!==JSON.stringify(firstExactState.height))
                     throw Error('First request changes the physical trace');
                   initial=firstExactState.states;predicted=true;firstExactState=null;
                 }""",
            "progress:(row,states)=>{if(states)":
                "progress:(row,states)=>{if(call===1&&row.iteration===0&&row.norm!==3.2978235210784488e-9)throw Error('The full original post60 initial residual changed: '+row.norm);if(states)",
        }
        for anchor,replacement in substitutions.items():
            if original.count(anchor)!=1:
                raise ValueError("Unexpected native restart source")
            original=original.replace(anchor,replacement)
        worker=source/"scripts/held10-exact-grid-q20-post60.mjs"
        worker.write_text(original)
        outcome["literal_post60_restart"]=dict(newton_start_sha256=digest(recovery_file),worker_sha256=digest(worker),
            physical_trace_scale=scales[0],expected_original_first_residual=3.2978235210784488e-9,
            additional_iteration_budget=64,original_worker_sha256="36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a")
        write(receipt,outcome)

    def attempt(directory, settings, warmup_kind, schedule):
        config = work / (directory.name + "-config.json")
        write(config, settings)
        run(sys.executable, "-u", COUPLING / "couple_smallcut.py", "--source-topic", source,
            "--prefix-driver", driver, "--coupler-source", COUPLING / "db6f-prefix-coupled.py",
            "--worker", worker, "--profile", profile, "--chart", chart, "--port", port,
            "--tail-config", config, "--restart", checkpoint, "--out", directory, "--amplitude", gauge,
            "--warp-reference", gauge, "--modes", modes, "--angular", 32*modes, "--audit-angular", 64*modes,
            "--nodes", len(r["mesh"]), "--max-nodes", 7000, "--fixed", "--tol", "2e-8", "--bc-tol", "1e-8",
            "--physical-bc-tol", "1e-10", "--inner-verbose", 1,
            "--warmup-kind", warmup_kind, "--warmup-scales", *schedule)

    attempt(coupled, tail_cfg, kind, scales)
    if args.tail_recovery or args.parts4_prepared:
        first = read(coupled / "summary.json")
        if (not first.get("solver_success") and not first.get("warmups") and first.get("tail_calls") == 1
                and "Weighted finite DN trial failed" in first.get("error","")):
            snapshot = work / (case + "-first-recovery-attempt")
            coupled.rename(snapshot)
            outcome["first_recovery_attempt"] = dict(error=first["error"], summary_sha256=digest(snapshot/"summary.json"))
            write(receipt, outcome)
            tail_cfg.pop("initialCheckpoint")
            # At scale 1 all physical Fourier coefficients equal the original trace exactly.
            # Keep successive first-mode ratios below the worker's geometric warm-start limit of four.
            alternative = [0.0001, 0.0003, 0.0009, 0.0027, 0.0081, 0.0243, 0.05, 0.1, 0.18,
                           0.30, 0.45, 0.60, 0.75, 0.9, 1]
            attempt(coupled, tail_cfg, "mode-powers", alternative)
    result = read(coupled / "summary.json")
    seam = result.get("tail_seam", {})
    ok = (result.get("solver_success") is True and seam.get("tail_converged") is True
          and result.get("frozen_profile") == frozen and result["config"].get("actual_nonlinear_tail") is True)
    outcome.update(stage="finite_nonlinear_coupled_return" if ok else "nonlinear_attempt",
                   true_coupled=ok, accepted_tail_scales=[a["scale"] for a in result.get("warmups", [])],
                   last_error=result.get("error"), coupled_summary_sha256=digest(coupled / "summary.json"))
    write(receipt, outcome)
    print(json.dumps(outcome, sort_keys=True), flush=True)
    if not ok:
        raise SystemExit(2)
    run(sys.executable, SCRIPTS / "smallcut_endpoint.py", "--recovery", recovered,
        "--checkpoint", coupled / "prefix.json.gz", "--port", port, "--output", coupled / "prefix-endpoint",
        "--angular", 32*modes)
    if args.parts4_prepared:
        import numpy as np
        name = seam["tail_record"]
        if Path(name).name != name:
            raise ValueError("Invalid final tail packet path")
        final = coupled / name
        packet = record(final)
        response = packet["response"]
        if not (response["converged"] and response["residual"] < 1e-9
                and response["audit"] is not None and np.asarray(response["heightJetJacobian"]).size == 74 * 24
                and packet["config"]["shootingParts"] == 4 and packet["config"]["steps"] == 16):
            raise ValueError("Final refined full-height/jets packet is incomplete")
        comparison = work / "q20-final-coarse-check"
        run("node", SCRIPTS / "resume_f9f458c8_q20_transfer.mjs", "--source-topic", source,
            "--packet", final, "--sha256", digest(final), "--outdir", comparison)
        coarse = read(comparison / "transfer.json")
        if coarse["source_residual"]["weighted_residual"] != response["residual"]:
            raise ValueError("Independent final native residual did not reproduce")
        outcome["final_coarse_comparison"] = coarse
        write(receipt, outcome)
        print(json.dumps(dict(event="refined_accepted_and_original_coarse_residual", comparison=coarse)), flush=True)


if __name__ == "__main__":
    main()
