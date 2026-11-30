#!/usr/bin/env python3
"""Resume the actual q20 full 4x16 terminal state and continue the fixed-metric coupling."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import shutil
import shlex
import sys


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
COUPLING = SCRIPTS / "nonlinear_tail/adaptive_coupled_seed_deliverable"
PRODUCER = "2026-11-29-f9f458c8-mode2-run-46289401719-attempt-1.json"
WORKER_HASH = "36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a"
COUPLER_HASH = "29545185becc88b1bae05d579258ffca04c186e992d9b17fbc21a5049a2f3629"
TERMINAL = "q20-actual-coupled/response_0005.json.gz"
ACCEPTED = "q20-actual-coupled/response_0004.json.gz"
FIXED = "fixed-q20-m24/fixed.json.gz"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    if path.suffix == ".gz":
        with gzip.open(path, "rt") as stream:
            return json.load(stream)
    return json.loads(path.read_text())


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")


def once(src, anchor, replacement):
    if src.count(anchor) != 1:
        raise ValueError(f"Changed upstream source near {anchor!r}")
    return src.replace(anchor, replacement)


def verified(archive):
    receipt = read(SCRIPTS.parent / "notes" / PRODUCER)
    if receipt["run_id"] != "46289401719" or receipt["attempt"] != "1":
        raise ValueError("Different original producer")
    entries = read(archive / "files.json")
    if entries != receipt["checkpoint_files"]:
        raise ValueError("Different original artifact inventory")
    for row in entries:
        path = (archive / row["path"]).resolve()
        if not path.is_relative_to(archive) or path.stat().st_size != row["size"] or digest(path) != row["sha256"]:
            raise ValueError(f"Original artifact mismatch at {row['path']}")
    summary = read(archive / "q20-actual-coupled/summary.json")
    full = summary["initial_worker_height"]
    if len(full) != 24 or summary["prefix_checkpoint_sha256"] != digest(archive / FIXED):
        raise ValueError("Wrong prefix or full physical height")
    for name, scale in [(ACCEPTED, .003), (TERMINAL, .01)]:
        pkt = read(archive / name)
        if pkt["request"]["height"] != [x * scale for x in full]:
            raise ValueError(f"Different original full height at {scale}")
    return summary, full


def installed_worker(source):
    scripts = source / "scripts"
    original = scripts / "78718-prefix-tail-tangent-fourier-worker.mjs"
    if digest(original) != WORKER_HASH:
        raise ValueError("Unexpected native worker")
    code = original.read_text()
    code = once(code, "let tangentPredictor=null;", f"""import {{restart,requestedStart,expectedResidual}} from {json.dumps((HERE/"literal.mjs").as_uri())};
let tangentPredictor=null, originalPair=null;""")
    code = once(code, "const embedded=geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);",
                """originalPair=restart(dn,cfg);
 const embedded={states:originalPair.accepted.states,diagnostics:{signed_original_fields:true}};""")
    code = once(code, "height[j]=prior.cutHeight[j]", "height[j]=originalPair.accepted.cutHeight[j]")
    code = once(code, "let initial,predicted=false;",
                """let initial=originalPair?requestedStart(originalPair,req,call):null,predicted=!!initial;""")
    code = once(code, "last=sol;tangentPredictor=null;", "last=sol;tangentPredictor=null;originalPair=null;")
    code = once(code, "progress:(row,states)=>{if(states)", """progress:(row,states)=>{
     if(call===1&&row.iteration===0&&states){
       if(row.norm!==expectedResidual)throw Error('Original 13872-row first residual changed: '+row.norm);
       const gate={event:'literal_4x16_first_native_FJ',norm:row.norm,rows:states.length*states[0].length,
         physical_nodes:dn.tail.rawNode.length,minA:row.minA,minD:row.minD};
       fs.writeFileSync(process.env.Q20_LITERAL_GATE,JSON.stringify(gate)+'\\n',{flag:'wx'});
       console.error(JSON.stringify(gate));
       if(process.env.Q20_GATE_ONLY==='1')process.exit(0);
     }
     if(states)""")
    worker = scripts / "held10-q20-4x16-literal.mjs"
    worker.write_text(code)
    subprocess.run(["node", "--check", worker], check=True)
    return worker


def installed_coupler(dest):
    old = COUPLING / "couple_smallcut.py"
    if digest(old) != COUPLER_HASH:
        raise ValueError("Unexpected original full coupling driver")
    code = old.read_text()
    start = code.index("        for scale in a.warmup_scales:")
    end = code.index("        if a.probe_only:", start)
    code = code[:start] + """        from continuation import advance
        original_H=np.asarray(json.loads(Path(os.environ['Q20_FULL_HEIGHT']).read_text()),dtype=float)
        summary['warmup_reference']='original published literal worker height'
        summary['fresh_fixed_prefix_worker_height_max_abs_difference']=float(np.max(np.abs(H-original_H)))
        summary['literal_gate_file']=os.environ['Q20_LITERAL_GATE']
        advance(tail,original_H,a.warmup_scales,summary,save_summary)
""" + code[end:]
    dest.write_text(code)
    compile(code,str(dest),"exec")


def matching_node_path(work, parameters):
    # V8 versions differ on fdlibm vs host std::pow. Reproduce the actual
    # calibration arithmetic before launching the independently checked full F/J.
    executable = shutil.which("node")
    p = parameters
    expr = f"{p['wCut']}*{p['oldCut']}**7/(2*{p['delta0']})**{p['a']}"
    for flags in ([], ["--no-use-std-math-pow"]):
        test = subprocess.run([executable,*flags,"-p",expr],text=True,capture_output=True)
        if test.returncode or float(test.stdout) != p["epsilonScale"]:
            continue
        write(work/"node-arithmetic.json",dict(node=executable,version=subprocess.check_output([executable,"-v"],text=True).strip(),
                                               flags=flags,computed=float(test.stdout),expected=p["epsilonScale"]))
        if not flags:
            return os.environ["PATH"]
        wrapper = work/"bin"
        wrapper.mkdir()
        node = wrapper/"node"
        node.write_text("#!/bin/sh\nexec "+shlex.join([executable,*flags])+" \"$@\"\n")
        node.chmod(0o755)
        return str(wrapper)+os.pathsep+os.environ["PATH"]
    raise ValueError("No available Node power arithmetic reproduced the archived physical calibration")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("repo", "archive", "work"):
        ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--native-root",type=Path,help="Use an existing recovered source directory")
    ap.add_argument("--gate-only",action="store_true",help="Exit after reproducing the original native full F/J at iteration zero")
    ap.add_argument("--iterations",type=int,default=128)
    args = ap.parse_args()
    if args.iterations < 1:
        ap.error("A positive Newton budget is required")
    repo, archive, work = map(Path.resolve, (args.repo, args.archive, args.work))
    if work.is_relative_to(repo) or work.is_relative_to(archive):
        ap.error("Use a separate scratch directory for generated scientific fields")
    summary, full = verified(archive)
    work.mkdir(parents=True,exist_ok=False)
    recovered = args.native_root.resolve() if args.native_root else work/"recovered"
    if not args.native_root:
        if not args.gate_only:
            subprocess.run([sys.executable,SCRIPTS/"recover_prefix.py","--repo",repo,"--dest",recovered,"--endpoints"],check=True)
        subprocess.run([sys.executable,COUPLING/"recover_sources.py","--repo",repo,"--output",recovered],check=True)
    source = recovered / "bundle/topics/visible-flexible-closed-surface"
    comp = recovered / "bundle/topics/visible-flex-larger-amplitude/computations"
    worker = installed_worker(source)
    packet = read(archive / TERMINAL)
    cfg = dict(packet["config"])
    for key in ("traceFile", "iterationCheckpointFile", "trialDiagnosticFile", "trialStatePrefix"):
        cfg.pop(key,None)
    cfg.update(maxIterations=args.iterations,initialCheckpoint=str(archive/TERMINAL))
    write(work/"config.json",cfg)
    write(work/"original-worker-height.json",full)
    gate = work/"literal-first-FJ.json"
    src_root = source/"repro/source-root"
    env=dict(os.environ,PATH=matching_node_path(work,packet["response"]["checkpoint"]["parameters"]),Q20_ORIGINAL_ACCEPTED=str(archive/ACCEPTED),Q20_LITERAL_GATE=str(gate),
             Q20_FULL_HEIGHT=str(work/"original-worker-height.json"),Q20_GATE_ONLY="1" if args.gate_only else "0",
             VISIBLE_FLEX_SOURCE_ROOT=str(src_root),CLOSING_TAIL_CACHE=str(src_root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="tangent",
             PYTHONPATH=os.pathsep.join((str(HERE),os.environ.get("PYTHONPATH",""))))
    if args.gate_only:
        with (work/"worker-ready.jsonl").open("w") as ready:
            subprocess.run(["node",worker,work/"config.json"],input=json.dumps(packet["request"])+"\n",
                           text=True,env=env,stdout=ready,check=True)
        if not gate.is_file():
            raise RuntimeError("Original first residual not recovered")
        return
    fixed = read(archive/FIXED)
    write(work/"profile.json",fixed["frozen_profile"])
    write(work/"chart.json",fixed["chart"])
    new_coupler=work/"couple_q20.py"
    installed_coupler(new_coupler)
    a=summary["arguments"]
    schedule=[s for s in a["warmup_scales"] if s>=.01]
    if schedule[0]!=.01 or schedule[-1]!=1 or a["warmup_kind"]!="full-vector":
        raise ValueError("Unexpected original continuation schedule")
    cmd=[sys.executable,"-u",new_coupler,"--source-topic",source,"--prefix-driver",comp/"numerical-m2-prefix.py",
         "--coupler-source",COUPLING/"db6f-prefix-coupled.py","--worker",worker,"--profile",work/"profile.json",
         "--chart",work/"chart.json","--port",comp/"numerical-m2-tail-smallcut-30-port32-r2048.json",
         "--tail-config",work/"config.json","--restart",archive/FIXED,"--out",work/"actual","--fixed"]
    for key in ("amplitude","warp_reference","modes","angular","audit_angular","nodes","max_nodes","tol","bc_tol","physical_bc_tol","inner_verbose","node_heap"):
        cmd.extend(["--"+key.replace("_","-"),str(a[key])])
    cmd.extend(["--warmup-kind","full-vector","--warmup-scales",*map(str,schedule)])
    subprocess.run(cmd,env=env,check=True)
    out=read(work/"actual/summary.json")
    seam=out.get("tail_seam",{})
    if not (gate.is_file() and out.get("solver_success") and out.get("frozen_profile")==fixed["frozen_profile"]
            and out.get("config",{}).get("actual_nonlinear_tail") and seam.get("tail_converged")):
        raise SystemExit(2)
    final=read(work/"actual"/seam["tail_record"])
    if (not final["response"]["audit"] or not final["response"]["residual"]<1e-9
            or len(final["response"]["heightJetJacobian"])!=74*24):
        raise ValueError("Incomplete true full-height response or jets")
    subprocess.run(["node",SCRIPTS/"resume_f9f458c8_q20_transfer.mjs","--source-topic",source,
                    "--packet",work/"actual"/seam["tail_record"],"--sha256",digest(work/"actual"/seam["tail_record"]),
                    "--outdir",work/"original-grid-check"],check=True,env=env)
    subprocess.run([sys.executable,SCRIPTS/"smallcut_endpoint.py","--recovery",recovered,"--checkpoint",
                    work/"actual/prefix.json.gz","--port",comp/"numerical-m2-tail-smallcut-30-port32-r2048.json",
                    "--output",work/"actual/prefix-endpoint","--angular",str(a["angular"])],check=True,env=env)


if __name__=="__main__":
    main()
