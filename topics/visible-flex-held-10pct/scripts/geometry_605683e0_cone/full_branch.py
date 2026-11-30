"""Continue the R130 physical tail on all 1152 shooting spans using its own height vector."""
import argparse
from collections import deque
import gzip
import json
import math
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"resume_605683e0/q20"))
from resume import COUPLING, TERMINAL, WORKER_HASH, digest, matching_node_path, once, read, verified, write
from physical_worker import PREFIX, materialize
from metric_384 import import_metric_384


def install(scripts):
    native=scripts/"78718-prefix-tail-tangent-fourier-worker.mjs"
    if digest(native)!=WORKER_HASH:raise ValueError("Different original nonlinear solver")
    core=scripts/"78718-tail-tangent-core.mjs";split=scripts/"78718-tail-tangent-split.mjs"
    if digest(core)!="ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3" or digest(split)!="bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089":
        raise ValueError("Different full native tail and audit source")
    (scripts/(PREFIX+"all-core.mjs")).write_text(import_metric_384(scripts,core.read_text()))
    (scripts/(PREFIX+"all-split.mjs")).write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'","'./"+PREFIX+"all-core.mjs'"))
    code=once(native.read_text(),"./closing_weighted_tail.mjs","./"+PREFIX+"weighted.mjs")
    code=once(code,"'./78718-tail-tangent-split.mjs'","'./"+PREFIX+"all-split.mjs'")
    start=code.index("if(cfg.initialCheckpoint){");end=code.index("const D=[];",start)
    code=code[:start]+"""import assert from 'node:assert/strict';
assert.equal(dn.tail.cells.length,1152);assert.deepEqual(dn.tail.rawNode,[0,144,288,432,576,720,864,1008,1152]);
let pending=null,previousNorm=null,previousH=null;
if(cfg.initialCheckpoint){
 const bytes=fs.readFileSync(cfg.initialCheckpoint),v=JSON.parse(zlib.gunzipSync(bytes));
 assert.equal(createHash('sha256').update(bytes).digest('hex'),process.env.CONE_PACKET_SHA256);
 const r=v.response,cp=r.checkpoint;
 assert.equal(r.converged,true);assert.ok(r.residual<1e-9);
 assert.deepEqual(cp.rawNode,dn.tail.rawNode);assert.deepEqual(cp.rawStates,cp.rawNode.map(n=>cp.states[n]));
 const outputPaths=['initialCheckpoint','traceFile','trialDiagnosticFile','iterationCheckpointFile','trialStatePrefix'];
 const sameSettings=p=>Object.fromEntries(Object.entries(p).filter(([k])=>!outputPaths.includes(k)));
 assert.deepEqual(sameSettings(cp.parameters),sameSettings(dn.tail.parameters));assert.equal(cp.states.length,1153);
 assert.deepEqual(cp.cutHeight,v.request.height);
 pending=cp.states;previousNorm=r.residual;previousH=cp.cutHeight;
}
"""+code[end:]
    code=once(code,"let initial,predicted=false;","""let initial,predicted=false;
  if(pending){assert.deepEqual(req.height,previousH);initial=pending;pending=null;predicted=true;}""")
    code=once(code,"progress:(row,states)=>{if(states)", """progress:(row,states)=>{
    if(call===1&&row.iteration===0&&previousNorm!==null){
      assert.equal(row.norm,previousNorm);console.error(JSON.stringify({event:'new_cone_literal_full_FJ',rows:1153*48,norm:row.norm}));
    }
    if(states)""")
    code=once(code,"const checkpoint={parameters:sol.parameters", """let blocks=null;
  if(sol.converged){
    const target=Float64Array.from(req.height,h=>h/zero.radius**4);
    const scales=[Math.max(1e-250,...target.map(Math.abs))];
    for(const g of dn.tail.gains)scales.push(scales.at(-1)/Math.abs(g[0]));
    const test=dn.tail.evaluate(sol.states.map(r=>Float64Array.from(r)),target,false,scales);
    blocks={cut:0,shooting:0,far:0};
    for(let j=0;j<M;j++){
      blocks.cut=Math.max(blocks.cut,Math.abs(sol.states[0][j]-target[j])/scales[0]);
      blocks.far=Math.max(blocks.far,Math.abs(test.end[j])/scales.at(-1));
    }
    for(let n=0;n<1152;n++)for(const v of test.residuals[n])blocks.shooting=Math.max(blocks.shooting,Math.abs(v)/scales[n]);
    assert.equal(Math.max(...Object.values(blocks)),test.norm);assert.equal(test.norm,sol.normalizedResidual);
  }
  const checkpoint={parameters:sol.parameters""")
    code=once(code,"converged:sol.converged,residual:sol.normalizedResidual,jets:",
              "converged:sol.converged,residual:sol.normalizedResidual,blocks,minA:sol.minA,minD:sol.minD,meanHeightToCut:sol.meanHeightToCut,jets:")
    path=scripts/(PREFIX+"all-spans-worker.mjs");path.write_text(code)
    subprocess.run(["node","--check",path],check=True);return path


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for flag in ("repo","archive","port","work","recovered","restart"):
        a.add_argument("--"+flag,type=Path,required=flag!="restart")
    arg=a.parse_args();repo,archive,port,work,native=[getattr(arg,k).resolve() for k in ("repo","archive","port","work","recovered")]
    if work.is_relative_to(repo) or work.is_relative_to(archive):raise ValueError("Use independent output")
    verified(archive);work.mkdir(parents=True,exist_ok=False)
    if not native.exists():
        subprocess.run([sys.executable,COUPLING/"recover_sources.py","--repo",repo,"--output",native],check=True)
    src=native/"bundle/topics/visible-flexible-closed-surface";s=src/"scripts"
    original=port/"config-0p24.json";Hfile=port/"port/H-0p24.json";receipt=read(port/"source.json")
    if digest(original)!=receipt["config_sha256"] or digest(Hfile)!=receipt["H_json_sha256"] or receipt["H_json_sha256"]!="d7312dfe9b898cb5ccd82ee98bd6e7ff580b27041ac83c83ff1692561366cd2f":
        raise ValueError("Wrong complete R130 physical field")
    materialize(s,original,work/"rematerialized",[.24])
    if read(work/"rematerialized/config-0p24.json")!=read(original) or digest(s/(PREFIX+"base.mjs"))!=receipt["base_sha256"] or digest(s/(PREFIX+"weighted.mjs"))!=receipt["weighted_sha256"]:
        raise ValueError("New parameterization differs from R130")
    worker=install(s);H=read(Hfile);cfg=read(original)
    cfg.update(maxIterations=32,traceFile=str(work/"worker-trace.jsonl"),iterationCheckpointFile=str(work/"iteration-recovery.json.gz"),
               trialDiagnosticFile=str(work/"trials.jsonl"))
    root=src/"repro/source-root";old=read(archive/TERMINAL)
    env=dict(os.environ,PATH=matching_node_path(work,old["response"]["checkpoint"]["parameters"]),
             VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="tangent")
    last=0.;restart_first=False
    if arg.restart:
        anchor=read(arg.restart/"return.json");packet=arg.restart/"packet.json.gz"
        if not anchor["accepted"] or digest(packet)!=anchor["sha256"]:raise ValueError("Different complete native restart")
        last=anchor["scale"];restart_first=True;cfg["initialCheckpoint"]=str(packet.resolve());env["CONE_PACKET_SHA256"]=digest(packet)
        v=read(packet)
        if v["request"]["height"]!=[h*last for h in H]:raise ValueError("Restart is for another full physical height")
    config=work/"config.json";write(config,cfg);write(work/"H.json",H);write(work/"source.json",receipt)
    queue=deque(([last] if restart_first else [])+[b for b in (.01,.025,.05,.1,.2,.4,.7,1.) if b>last])
    with subprocess.Popen(["node",worker,config],env=env,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
        ready=json.loads(proc.stdout.readline());write(work/"ready.json",ready)
        if not (ready["event"]=="ready" and ready["parameters"]["constructor"]=="cone_605683e0_v1" and ready["cut"]["backgroundSecond"]==0):
            raise ValueError("Different complete physical worker")
        call=0
        while queue:
            scale=queue.popleft();call+=1
            req=dict(height=[h*scale for h in H],jacobian=scale==1.,audit=scale==1.)
            proc.stdin.write(json.dumps(req)+"\n");proc.stdin.flush()
            r=json.loads(proc.stdout.readline());cp=r.get("checkpoint")
            accepted=bool(r.get("converged"))
            if accepted:
                if not(0<=r["residual"]<1e-9 and max(r["blocks"].values())==r["residual"] and r["minA"]>0 and r["minD"]>0
                        and cp["cutHeight"]==req["height"] and len(cp["states"])==1153 and cp["rawNode"]==list(range(0,1153,144))
                        and all(len(z)==48 and all(map(math.isfinite,z)) for z in cp["states"]) and cp["rawStates"]==[cp["states"][i] for i in cp["rawNode"]]):
                    raise ValueError("Incomplete original finite boundary acceptance")
                if scale==1. and not (r["audit"] and len(r["heightJetJacobian"])==74*24):
                    raise ValueError("Full-height accept missing its physical audit")
            file=work/f"response-{call:04d}.json.gz"
            record=dict(config=cfg,request=req,response=r,worker_sha256=digest(worker))
            file.write_bytes(gzip.compress((json.dumps(record,separators=(",",":"),allow_nan=False)+"\n").encode(),mtime=0))
            row=dict(event="new_cone_full_span_return",call=call,accepted=accepted,scale=scale,source_scale=last,
                     rows=1153*48,physical_spans=1152,raw_nodes=9,norm=r.get("residual"),blocks=r.get("blocks"),
                     minA=r.get("minA"),minD=r.get("minD"),failed=r.get("failed"),file=file.name,sha256=digest(file))
            with (work/"returns.jsonl").open("a") as log:log.write(json.dumps(row)+"\n")
            print(json.dumps(row),flush=True)
            if accepted:last=scale;restart_first=False;continue
            if restart_first:raise ValueError("Literal previous full-field F/J did not reaccept")
            mid=(last+scale)/2
            if mid in (last,scale):raise RuntimeError("Floating-point interval exhausted")
            queue.extendleft([scale,mid])
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError("Original full worker failed")
    write(work/"result.json",dict(accepted_full_height=True,scale=last,physical_spans=1152,rows=1153*48,final_packet_sha256=row["sha256"]))


if __name__=="__main__":main()
