#!/usr/bin/env python3
"""Continue on shooting depth at fixed full q20 height and the native linear far graph."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from resume import COUPLING, HERE, TERMINAL, WORKER_HASH, digest, matching_node_path, once, read, verified, write


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("repo","archive","work"):
        ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--native-root",type=Path)
    ap.add_argument("--parts",type=int,choices=(4,8,16,32),default=16)
    ap.add_argument("--limit",type=int,help="Number of true outward shooting spans, up to 72 times --parts")
    ap.add_argument("--iterations",type=int,default=12)
    ap.add_argument("--attach-first",action="store_true",help="Start by attaching the next span through forcing; do not retry its failed unforced guess")
    ap.add_argument("--append-homotopy",action="store_true",help="Attach a new span from the exact zero nonmean field using an additive residual that vanishes at its endpoint")
    ap.add_argument("--root-path",action="store_true",help="On a native inner-domain failure, continue the exact finite root from zero at fixed geometry")
    ap.add_argument("--restart",type=Path,help="Exact complete accepted state at a shorter depth on this grid")
    ap.add_argument("--restart-sha256",help="SHA from the preceding complete return")
    a=ap.parse_args()
    if a.attach_first and not (a.restart and a.append_homotopy):
        ap.error("A direct first offset attachment needs an accepted anchor and --append-homotopy")
    if bool(a.restart)!=bool(a.restart_sha256):
        ap.error("Both literal restart options are required together")
    repo,archive,work=map(Path.resolve,(a.repo,a.archive,a.work))
    if work.is_relative_to(repo) or work.is_relative_to(archive):
        ap.error("Use an independent scratch output")
    _,H=verified(archive)
    work.mkdir(parents=True,exist_ok=False)
    recovered=a.native_root.resolve() if a.native_root else work/"recovered"
    if not a.native_root:
        subprocess.run([sys.executable,COUPLING/"recover_sources.py","--repo",repo,"--output",recovered],check=True)
    src=recovered/"bundle/topics/visible-flexible-closed-surface"
    scripts=src/"scripts";orig=scripts/"78718-prefix-tail-tangent-fourier-worker.mjs"
    core=scripts/"78718-tail-tangent-core.mjs";split=scripts/"78718-tail-tangent-split.mjs"
    for f,pin in [(orig,WORKER_HASH),(core,"ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3"),
                  (split,"bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089")]:
        if digest(f)!=pin:raise ValueError("Different native source "+f.name)
    corecode=once(core.read_text(),"options.shootingParts??1),depth=stages.cells.length;",
                  "options.shootingParts??1); let depth=stages.cells.length;")
    corecode=once(corecode,"return {solve,initial,evaluate,cells",
              """function atPhysicalTruncation(n,body){
       if(!Number.isInteger(n)||n<1||n>stages.cells.length)throw Error('Invalid physical truncation');
       const full=depth;depth=n;try{return body();}finally{depth=full;}
     }
     return {atPhysicalTruncation,solve,initial,evaluate,cells""")
    if a.append_homotopy:
        corecode=once(corecode,"function evaluate(states,target,withJac,scales){",
                       """let tempNode=-1,tempVector=null;
            function withTemporaryOffset(n,v,body){const old=tempNode,oldv=tempVector;tempNode=n;tempVector=v;
              try{return body();}finally{tempNode=old;tempVector=oldv;}}
            function evaluate(states,target,withJac,scales){""")
        corecode=once(corecode,"const r=Float64Array.from(f.out,(v,j)=>v-states[n][j]);",
                        """const r=Float64Array.from(f.out,(v,j)=>v-states[n][j]);
           if(tempVector&&n===tempNode)for(let j=0;j<K;j++)r[j]+=tempVector[j];""")
        corecode=once(corecode,"return {atPhysicalTruncation,solve,initial,","return {withTemporaryOffset,atPhysicalTruncation,solve,initial,")
    (scripts/"q20-spatial-core.mjs").write_text(corecode)
    (scripts/"q20-spatial-split.mjs").write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'","'./q20-spatial-core.mjs'"))
    worker=scripts/"q20-spatial-worker.mjs"
    code=once(orig.read_text(),"'./78718-tail-tangent-split.mjs'","'./q20-spatial-split.mjs'")
    if a.root_path:
        source_import="import {pathEngine} from "+json.dumps((HERE/"root_path.mjs").as_uri())+";"
        code=source_import+"\n"+code
        code=once(code,"const original={...cell.engine};",
                  """const original=pathEngine({...cell.engine},row=>{
             const stats=globalThis.q20RootStats??={recovered:0,rejected:0,max_rel:0};
             const key=row.event==='recovered_inner_root'?'recovered':'rejected';
             stats[key]++;if(row.relative)stats.max_rel=Math.max(stats.max_rel,row.relative);
             if(stats[key]<=4||stats[key]%500===0)fs.appendFileSync(process.env.Q20_ROOT_EVENTS,JSON.stringify({...row,counts:stats})+'\\n');
           });""")
    mark="let last=null,call=0,"
    if code.count(mark)!=1:raise ValueError("Unexpected native worker")
    code=code[:code.index(mark)]+"\nimport {runSpatial} from "+json.dumps((HERE/"spatial_depth.mjs").as_uri())+";\n"
    if a.append_homotopy:
        code+="import {attachSpan} from "+json.dumps((HERE/"span_offset.mjs").as_uri())+";\n"
        code+="dn.tail.tryAttach=(target,field,budget,report,save)=>attachSpan(dn.tail,target,field,budget,report,save);\n"
    worker.write_text(code+"runSpatial(dn,zero,cfg,JSON.parse(fs.readFileSync(process.argv[3])),Number(process.argv[4]),process.argv[5],Number(process.argv[6]),process.argv[7],process.argv[8]);\n")
    packet=read(archive/TERMINAL);cfg=dict(packet["config"])
    for k in ("traceFile","iterationCheckpointFile","trialDiagnosticFile","trialStatePrefix","initialCheckpoint"):
        cfg.pop(k,None)
    cfg.update(shootingParts=a.parts,steps=64//a.parts,maxIterations=a.iterations)
    write(work/"config.json",cfg);write(work/"H.json",H)
    src_root=src/"repro/source-root"
    env=dict(os.environ,PATH=matching_node_path(work,packet["response"]["checkpoint"]["parameters"]),
             VISIBLE_FLEX_SOURCE_ROOT=str(src_root),CLOSING_TAIL_CACHE=str(src_root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="linear")
    env["Q20_ATTACH_FIRST"]="1" if a.attach_first else "0"
    env["Q20_APPEND_OFFSET"]="1" if a.append_homotopy else "0"
    env["Q20_ROOT_EVENTS"]=str(work/"inner-root-events.jsonl")
    cmd=["node",worker,work/"config.json",work/"H.json",str(a.limit or 72*a.parts),work,str(a.iterations)]
    if a.restart:
        cmd.extend([a.restart.resolve(),a.restart_sha256])
    subprocess.run(cmd,env=env,check=True)


if __name__=="__main__":
    main()
