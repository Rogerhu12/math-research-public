"""Audit the exact q20 .06375 M24 field and genuinely solve its physical M32 lift."""
import argparse
from collections import deque
import gzip
import json
import math
import os
from pathlib import Path
import subprocess
import sys

from resume import COUPLING, HERE, WORKER_HASH, digest, matching_node_path, once, read, verified, write
from metric_384 import import_metric_384

PACKET_SHA='2a28cb5299c4e237f519ce28578efb36ca94dd3938641a3e8af6065fbe578241'
OLD_NORM=3.788888681429953e-10
OLD_SCALE=.06375


def install(scripts, source_modes=24, source_norm=OLD_NORM, target_modes=(24,32), target_quadrature=384):
    native=scripts/'78718-prefix-tail-tangent-fourier-worker.mjs'
    core=scripts/'78718-tail-tangent-core.mjs'
    split=scripts/'78718-tail-tangent-split.mjs'
    for p,sha in [(native,WORKER_HASH),(core,'ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3'),
                  (split,'bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089')]:
        if digest(p)!=sha:raise ValueError('Different immutable native source '+p.name)
    c=import_metric_384(scripts,core.read_text())
    c=once(c,'const ev=evaluate(states,target,true,scales);last=ev;',
           'const ev=evaluate(states,target,true,scales);globalThis.q20FrequencyFirst?.(ev,states,target,scales,graphs[depth]);last=ev;')
    (scripts/'q20-frequency-core.mjs').write_text(c)
    (scripts/'q20-frequency-split.mjs').write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'","'./q20-frequency-core.mjs'"))
    c=once(native.read_text(),"'./78718-tail-tangent-split.mjs'","'./q20-frequency-split.mjs'")
    # The previously verified packed cache retains all ten binary64 geometry values.
    manifest=read(COUPLING/'sources_manifest.json')['files']
    pins={Path(x['target']).name:x['sha256'] for x in manifest}
    base=scripts/'closing_recalibrated_tail.mjs';weighted=scripts/'closing_weighted_tail.mjs'
    for p in (base,weighted):
        if digest(p)!=pins[p.name]:raise ValueError('Different native geometry source')
    b=once(base.read_text(),'const cache=new Map();entry.point=x=>','const cache=new PackedPointCache();entry.point=x=>')
    (scripts/'q20-frequency-base.mjs').write_text('import {PackedPointCache} from '+json.dumps((HERE/'packed_cache.mjs').as_uri())+';\n'+b)
    (scripts/'q20-frequency-weighted.mjs').write_text(once(weighted.read_text(),"'./closing_recalibrated_tail.mjs';\nexport","'./q20-frequency-base.mjs';\nexport"))
    c=once(c,"from './closing_weighted_tail.mjs';","from './q20-frequency-weighted.mjs';")
    c=once(c,'let tangentPredictor=null;',"""import assert from 'node:assert/strict';
import {fingerprint} from """+json.dumps((HERE/'frequency_fingerprint.mjs').as_uri())+""";
let pending=null,firstStates=null,firstHeight=null,gateWritten=false,tangentPredictor=null;
globalThis.q20FrequencyFirst=(ev,states,target,scales,far)=>{
  if(call!==1||gateWritten)return;
  assert.equal(states.length,1153);assert.equal(target.length,M);
  for(let i=0;i<1153;i++)for(let j=0;j<2*M;j++)assert.ok(Object.is(states[i][j],firstStates[i][j]));
  if(M===24)assert.equal(ev.norm,"""+repr(source_norm)+""");
  const row={event:'original_full_frequency_FJ',modes:M,quadrature:cfg.quadrature,
    norm:ev.norm,minA:ev.minA,minD:ev.minD,...fingerprint(ev,states,target,scales,far)};
  fs.writeFileSync(process.env.Q20_FREQUENCY_GATE,JSON.stringify(row,null,2)+'\\n',{flag:'wx'});
  console.error(JSON.stringify(row));gateWritten=true;
};""")
    c=once(c,'const embedded=geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);',"""assert.equal(createHash('sha256').update(raw).digest('hex'),process.env.Q20_FREQUENCY_SOURCE_SHA);
 assert.equal(record.response.converged,true);assert.equal(record.response.residual,"""+repr(source_norm)+""");
 assert.equal(old.modes,"""+str(source_modes)+""");assert.equal(old.quadrature,384);assert.equal(old.shootingParts,16);assert.equal(old.steps,4);
 assert.deepEqual(prior.rawNode,[0,144,288,432,576,720,864,1008,1152]);
 assert.equal(prior.states.length,1153);assert.ok(prior.states.every(r=>r.length===2*old.modes&&r.every(Number.isFinite)));
 assert.deepEqual(prior.rawStates,prior.rawNode.map(i=>prior.states[i]));
 assert.deepEqual(record.request.height,prior.cutHeight);assert.deepEqual(prior.rawNode,dn.tail.rawNode);
 const change=new Set(['modes','quadrature','maxIterations','initialCheckpoint','traceFile','trialDiagnosticFile','iterationCheckpointFile','trialStatePrefix']);
 const fixed=p=>Object.fromEntries(Object.entries(JSON.parse(JSON.stringify(p))).filter(([k])=>!change.has(k)));
 assert.deepEqual(fixed(old),fixed(now));
 assert.ok("""+json.dumps(list(target_modes))+""".includes(M));assert.equal(cfg.quadrature,"""+str(target_quadrature)+""");
 const embedded=M===24?{states:prior.states,diagnostics:{method:'exact-original-accepted-field'}}:
   geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);""")
    c=once(c,'const states=embedded.states;warmEmbeddingDiagnostics=embedded.diagnostics;',"""const states=embedded.states;warmEmbeddingDiagnostics=embedded.diagnostics;
 pending=states;firstStates=states.map(r=>Array.from(r));
 firstHeight=[...prior.cutHeight,...Array(M-oldM).fill(0)];
 const initial={scope:'Original accepted M24 field or physical Q/L M32 initial guess, not a new accepted field.',
   source_sha256:process.env.Q20_FREQUENCY_SOURCE_SHA,config:cfg,request:{height:firstHeight},
   diagnostics:embedded.diagnostics,checkpoint:{parameters:dn.tail.parameters,states,
   rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(i=>states[i]),cutHeight:firstHeight}};
 fs.writeFileSync(process.env.Q20_FREQUENCY_INITIAL,zlib.gzipSync(JSON.stringify(initial)+'\\n'),{flag:'wx'});""")
    c=once(c,'let initial,predicted=false;',"""let initial,predicted=false;
  if(pending){assert.deepEqual(req.height,firstHeight);initial=pending;pending=null;predicted=true;}""")
    c=once(c,'converged:sol.converged,residual:sol.normalizedResidual,jets:',
           'converged:sol.converged,residual:sol.normalizedResidual,minA:sol.minA,minD:sol.minD,meanHeightToCut:sol.meanHeightToCut,jets:')
    path=scripts/'q20-frequency-worker.mjs';path.write_text(c)
    subprocess.run(['node','--check',path],check=True)
    return path


def run_frequency(repo,archive,packet,work,native_root,modes,install_only,*,source_sha=PACKET_SHA,
                  source_modes=24,source_norm=OLD_NORM,quadrature=384):
    _,full=verified(archive)
    if digest(packet)!=source_sha:raise ValueError('Different complete original .06375 packet')
    old=read(packet);cp=old['response']['checkpoint']
    if not(old['response']['converged'] and old['response']['residual']==source_norm and
           old['request']['height']==cp['cutHeight']==[OLD_SCALE*h for h in full]+[0.]*(source_modes-24)):
        raise ValueError('Wrong original fixed physical boundary')
    if any(work.is_relative_to(p) for p in (repo,archive,packet.parent)):raise ValueError('Independent output required')
    work.mkdir(parents=True,exist_ok=False)
    recovered=native_root.resolve() if native_root else work/'recovered'
    if not native_root:
        subprocess.run([sys.executable,COUPLING/'recover_sources.py','--repo',repo,'--output',recovered],check=True)
    native=recovered/'bundle/topics/visible-flexible-closed-surface';worker=install(native/'scripts',source_modes,source_norm,(modes,),quadrature)
    if install_only:return
    cfg=dict(old['config'])
    for key in ('traceFile','trialDiagnosticFile','iterationCheckpointFile','trialStatePrefix','initialCheckpoint'):cfg.pop(key,None)
    cfg.update(modes=modes,quadrature=quadrature,maxIterations=32,initialCheckpoint=str(packet),
               traceFile=str(work/'trace.jsonl'),trialDiagnosticFile=str(work/'trials.jsonl'),
               iterationCheckpointFile=str(work/'last-iteration.json.gz'))
    write(work/'config.json',cfg);write(work/'full-H.json',full)
    gate=work/'first-FJ.json';initial=work/'initial.json.gz';root=native/'repro/source-root'
    env=dict(os.environ,PATH=matching_node_path(work,cp['parameters']),VISIBLE_FLEX_SOURCE_ROOT=str(root),
             CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent',
             Q20_FREQUENCY_SOURCE_SHA=source_sha,Q20_FREQUENCY_GATE=str(gate),Q20_FREQUENCY_INITIAL=str(initial))
    with subprocess.Popen(['node',worker,work/'config.json'],env=env,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
        ready=json.loads(proc.stdout.readline());write(work/'ready.json',ready)
        if ready.get('event')!='ready' or ready['parameters']['modes']!=modes:raise ValueError('Wrong physical worker')
        print(json.dumps(dict(event='q20_frequency_packet',kind='initial',file=initial.name,sha256=digest(initial),modes=modes)),flush=True)
        schedule=[OLD_SCALE]+([] if modes==24 else [.065,.0675,.07,.075,.08,.1,.15,.2,.3,.45,.6,.75,.9,1.])
        queue=deque(schedule);last=None;call=0
        while queue:
            scale=queue.popleft();call+=1;audited=call==1 or scale==1.
            H=([*cp['cutHeight'],*([0.]*(modes-source_modes))] if call==1 else [scale*h for h in full]+[0.]*(modes-24))
            request=dict(height=H,jacobian=audited,audit=audited)
            proc.stdin.write(json.dumps(request)+'\n');proc.stdin.flush()
            response=json.loads(proc.stdout.readline());accepted=bool(response.get('converged'))
            if accepted:
                q=response['checkpoint']
                if not(0<=response['residual']<1e-9 and response['minA']>0 and response['minD']>0 and
                       q['cutHeight']==H and len(q['states'])==1153 and q['rawNode']==list(range(0,1153,144)) and
                       q['rawStates']==[q['states'][i] for i in q['rawNode']] and
                       all(len(v)==2*modes and all(map(math.isfinite,v)) for v in q['states'])):
                    raise ValueError('Incomplete original finite acceptance')
                jets=response['jets']
                if not(all(len(jets[k])==modes and all(isinstance(v,(int,float)) and math.isfinite(v) for v in jets[k])
                           for k in ('height','slope','second')) and
                       all(isinstance(jets[k],(int,float)) and math.isfinite(jets[k])
                           for k in ('meanSlope','meanSecond','meanSlopeCorrection','meanSecondCorrection'))):
                    raise ValueError('Incomplete finite physical jets')
                if audited:
                    audit=response['audit'];jac=response['heightJetJacobian']
                    if not(audit and all(isinstance(v,(int,float)) and math.isfinite(v) for v in audit.values()) and
                           len(jac)==(3*modes+2)*modes and
                           all(isinstance(v,(int,float)) and math.isfinite(v) for v in jac)):
                        raise ValueError('Missing complete finite original DN and audit')
            file=work/f'packet-{call:04d}.json.gz'
            record=dict(config=cfg,request=request,response=response,source_sha256=source_sha,worker_sha256=digest(worker))
            file.write_bytes(gzip.compress((json.dumps(record,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
            row=dict(event='q20_frequency_packet',kind='accepted' if accepted else 'rejected',file=file.name,
                     sha256=digest(file),modes=modes,call=call,scale=scale,source_scale=last,
                     rows=1153*2*modes,physical_spans=1152,audited=audited,norm=response.get('residual'),
                     audit=response.get('audit'),minA=response.get('minA'),minD=response.get('minD'),failed=response.get('failed'))
            with (work/'returns.jsonl').open('a') as log:log.write(json.dumps(row)+'\n')
            print(json.dumps(row),flush=True)
            if call==1 and not gate.exists():raise ValueError('No actual first complete F/J')
            if accepted:last=scale;continue
            if last is None:raise RuntimeError(f'Physical M{modes} initial solve has not accepted; retained full iterate')
            mid=(last+scale)/2
            if mid in (last,scale):raise RuntimeError('Floating-point continuation interval exhausted')
            queue.extendleft([scale,mid])
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Native worker exited unsuccessfully')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('repo','archive','source','work'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--native-root',type=Path)
    parser.add_argument('--modes',type=int,choices=[24,32],required=True)
    parser.add_argument('--install-only',action='store_true')
    a=parser.parse_args();repo,archive,source,work=map(Path.resolve,(a.repo,a.archive,a.source,a.work))
    run_frequency(repo,archive,source/'response_0011.json.gz',work,a.native_root,a.modes,a.install_only)


if __name__=='__main__':main()
