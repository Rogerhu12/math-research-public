#!/usr/bin/env python3
"""Resume the official 16x4 nonlinear .01 q20 field and immediately continue the full-height ladder and coupled prefix."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from resume import (COUPLING,HERE,SCRIPTS,FIXED,WORKER_HASH,digest,installed_coupler,
                    matching_node_path,once,read,verified,write)

FINE_SHA="0bba09f2ecc7b9a75d03c7c258f9e721056946dd14dbbadc32d97d2e2dab54e1"
NORM=4.063023479999366e-11


def fine_worker(scripts):
    source=scripts/"78718-prefix-tail-tangent-fourier-worker.mjs"
    if digest(source)!=WORKER_HASH:raise ValueError("Different native worker")
    c=once(source.read_text(),"let tangentPredictor=null;","import assert from 'node:assert/strict'; let exactFine=null,tangentPredictor=null;")
    c=once(c,"const embedded=geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);",
           """assert.equal(createHash('sha256').update(raw).digest('hex'),'"""+FINE_SHA+"""');
 const runtime=new Set(['initialCheckpoint','maxIterations','traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile']);
 const scientific=v=>Object.fromEntries(Object.entries(JSON.parse(JSON.stringify(v))).filter(([k])=>!runtime.has(k)));
 assert.deepEqual(scientific(old),scientific(now));assert.equal(old.maxIterations,3);
 assert.equal(old.shootingParts,16);assert.equal(old.steps,4);assert.equal(old.modes,24);
 assert.equal(old.solveTolerance,1e-9);assert.equal(now.solveTolerance,1e-9);
 assert.deepEqual(prior.rawNode,dn.tail.rawNode);assert.equal(prior.rawNode.length,9);
 assert.equal(prior.states.length,1153);assert.ok(prior.states.every(r=>r.length===48&&r.every(Number.isFinite)));
 assert.deepEqual(prior.rawStates,prior.rawNode.map(i=>prior.states[i]));assert.deepEqual(record.request.height,prior.cutHeight);
 assert.equal(record.response.converged,true);assert.equal(record.response.residual,4.063023479999366e-11);
 exactFine=prior;
 const embedded={states:prior.states,diagnostics:{exact_accepted_fine_field:true}};""")
    c=once(c,"let initial,predicted=false;","""let initial,predicted=false;
  if(call===1){assert.deepEqual(req.height,exactFine.cutHeight);initial=exactFine.states;predicted=true;exactFine=null;}""")
    c=once(c,"progress:(row,states)=>{if(states)","""progress:(row,states)=>{
   if(call===1&&row.iteration===0&&states){
     assert.equal(row.norm,4.063023479999366e-11);assert.equal(states.length*states[0].length,55344);
     const v={event:'exact_accepted_fine_FJ',norm:row.norm,rows:55344,minA:row.minA,minD:row.minD};
     fs.writeFileSync(process.env.Q20_LITERAL_GATE,JSON.stringify(v)+'\\n',{flag:'wx'});console.error(JSON.stringify(v));
     if(process.env.Q20_GATE_ONLY==='1')process.exit(0);
   }
   if(states)""")
    c=once(c,"console.log(JSON.stringify({converged:sol.converged,residual:sol.normalizedResidual,jets:sol.jets",
           "console.log(JSON.stringify({converged:sol.converged,residual:sol.normalizedResidual,meanHeightToCut:sol.meanHeightToCut,minA:sol.minA,minD:sol.minD,jets:sol.jets")
    dest=scripts/"held10-q20-original-fine-resume.mjs";dest.write_text(c)
    subprocess.run(["node","--check",dest],check=True)
    return dest


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("repo","archive","fine","work"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--native-root",type=Path)
    p.add_argument("--gate-only",action="store_true")
    p.add_argument("--iterations",type=int,default=32)
    a=p.parse_args();repo,archive,fdir,work=map(Path.resolve,(a.repo,a.archive,a.fine,a.work))
    if any(work.is_relative_to(k) for k in (repo,archive,fdir)) or a.iterations<1:
        p.error("Use a separate scratch output and a positive physical solve budget")
    summary,full=verified(archive)
    candidates=list(fdir.rglob("fine-response.json.gz"))
    if len(candidates)!=1 or digest(candidates[0])!=FINE_SHA:raise ValueError("Wrong original fine response")
    field=candidates[0];packet=read(field);cfg=dict(packet["config"]);cp=packet["response"]["checkpoint"]
    if not(packet["response"]["converged"] and packet["response"]["residual"]==NORM and
           packet["request"]["height"]==cp["cutHeight"]==[.01*x for x in full] and
           cfg["solveTolerance"]==1e-9 and cfg["shootingParts"]==16 and cfg["steps"]==4):
        raise ValueError("Wrong full-height fine field")
    work.mkdir(parents=True,exist_ok=False)
    recovered=a.native_root.resolve() if a.native_root else work/"recovered"
    if not a.native_root:
        if not a.gate_only:
            subprocess.run([sys.executable,SCRIPTS/"recover_prefix.py","--repo",repo,"--dest",recovered,"--endpoints"],check=True)
        subprocess.run([sys.executable,COUPLING/"recover_sources.py","--repo",repo,"--output",recovered],check=True)
    source=recovered/"bundle/topics/visible-flexible-closed-surface";scripts=source/"scripts"
    comp=recovered/"bundle/topics/visible-flex-larger-amplitude/computations"
    worker=fine_worker(scripts)
    for k in ("traceFile","iterationCheckpointFile","trialDiagnosticFile","trialStatePrefix"):cfg.pop(k,None)
    cfg.update(initialCheckpoint=str(field),maxIterations=a.iterations)
    write(work/"config.json",cfg);write(work/"original-worker-height.json",full)
    gate=work/"literal-first-FJ.json";src_root=source/"repro/source-root"
    env=dict(os.environ,PATH=matching_node_path(work,cp["parameters"]),Q20_LITERAL_GATE=str(gate),
             Q20_FULL_HEIGHT=str(work/"original-worker-height.json"),Q20_GATE_ONLY="1" if a.gate_only else "0",
             VISIBLE_FLEX_SOURCE_ROOT=str(src_root),CLOSING_TAIL_CACHE=str(src_root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="tangent",
             PYTHONPATH=os.pathsep.join((str(HERE),os.environ.get("PYTHONPATH",""))))
    if a.gate_only:
        with (work/"worker-ready.jsonl").open("w") as out:
            subprocess.run(["node",worker,work/"config.json"],input=json.dumps(packet["request"])+"\n",text=True,env=env,stdout=out,check=True)
        if not gate.exists():raise ValueError("Original fine 55344-row first F/J was not verified")
        return
    fixed=read(archive/FIXED);write(work/"profile.json",fixed["frozen_profile"]);write(work/"chart.json",fixed["chart"])
    runner=work/"couple-fine.py";installed_coupler(runner)
    args=summary["arguments"];schedule=[s for s in args["warmup_scales"] if s>=.01]
    assert schedule[0]==.01 and schedule[-1]==1 and args["warmup_kind"]=="full-vector"
    actual=work/"actual"
    cmd=[sys.executable,"-u",runner,"--source-topic",source,"--prefix-driver",comp/"numerical-m2-prefix.py",
         "--coupler-source",COUPLING/"db6f-prefix-coupled.py","--worker",worker,"--profile",work/"profile.json",
         "--chart",work/"chart.json","--port",comp/"numerical-m2-tail-smallcut-30-port32-r2048.json",
         "--tail-config",work/"config.json","--restart",archive/FIXED,"--out",actual,"--fixed"]
    for key in ("amplitude","warp_reference","modes","angular","audit_angular","nodes","max_nodes","tol","bc_tol","physical_bc_tol","inner_verbose","node_heap"):
        cmd.extend(["--"+key.replace("_","-"),str(args[key])])
    cmd.extend(["--warmup-kind","full-vector","--warmup-scales",*map(str,schedule)])
    subprocess.run(cmd,env=env,check=True)
    s=read(actual/"summary.json");seam=s.get("tail_seam",{})
    if not(gate.exists() and s.get("solver_success") and s.get("frozen_profile")==fixed["frozen_profile"]
           and s.get("config",{}).get("actual_nonlinear_tail") and seam.get("tail_converged")):raise SystemExit(2)
    final=actual/seam["tail_record"];ret=read(final)["response"]
    if not(ret["converged"] and ret["residual"]<1e-9 and ret["audit"] and len(ret["heightJetJacobian"])==74*24):
        raise ValueError("Missing actual full-height nonlinear audit or DN tangent")
    native=(scripts/"78718-prefix-tail-tangent-fourier-worker.mjs").read_text()
    mark="let last=null,call=0,"
    if native.count(mark)!=1:raise ValueError("Wrong native bootstrap")
    contract=scripts/"q20-fine-final-contract.mjs"
    contract.write_text(native[:native.index(mark)]+"\nimport {run} from "+json.dumps((HERE/"finer.mjs").as_uri())+
                        ";\nrun(dn,zero,cfg,'contract',process.argv[3],process.argv[4],0);\n")
    coarse=cfg.copy();coarse.update(shootingParts=4,steps=16);coarse.pop("initialCheckpoint")
    cdir=work/"original-grid-check";cdir.mkdir();write(cdir/"config.json",coarse)
    subprocess.run(["node",contract,cdir/"config.json",final,cdir],check=True,env=env)
    subprocess.run([sys.executable,SCRIPTS/"smallcut_endpoint.py","--recovery",recovered,"--checkpoint",actual/"prefix.json.gz",
                    "--port",comp/"numerical-m2-tail-smallcut-30-port32-r2048.json","--output",actual/"prefix-endpoint",
                    "--angular",str(args["angular"])],check=True,env=env)


if __name__=="__main__":
    main()
