"""Audit the recovered full M32 field using the stock F/J and continue from its real DN response."""
import argparse
from collections import deque
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys

from frequency_refine import install, OLD_SCALE
from resume import COUPLING, HERE, digest, matching_node_path, once, read, verified, write


def worker_for(scripts, norm):
    generated=install(scripts,source_modes=32,source_norm=norm,target_modes=(32,),target_quadrature=384)
    source=generated.read_text()
    source=once(source,'if(M===24)assert.equal(ev.norm,','assert.equal(M,32);assert.equal(ev.norm,')
    source=once(source,f'assert.equal(record.response.converged,true);assert.equal(record.response.residual,{norm!r});',
                "assert.equal(createHash('sha256').update(zlib.gunzipSync(raw)).digest('hex'),process.env.Q20_REPAIR_BODY_SHA);")
    source=once(source,'assert.deepEqual(record.request.height,prior.cutHeight);',
                'assert.deepEqual(prior.cutHeight,JSON.parse(process.env.Q20_REPAIR_HEIGHT));')
    source=once(source,"const embedded=M===24?{states:prior.states,diagnostics:{method:'exact-original-accepted-field'}}:\n   geometricWarmRemesh(prior,dn,createFastSplitFluxMomentumTailEngine);",
                "const embedded={states:prior.states,diagnostics:{method:'same-mesh-physical-feedback-from-original-iterate-12'}};")
    source=once(source,'Original accepted M24 field or physical Q/L M32 initial guess, not a new accepted field.',
                'Complete literal M32 iterate after physical matching feedback; full original evaluation follows.')
    output=scripts/'q20-repaired-m32-worker.mjs'
    output.write_text(source)
    subprocess.run(['node','--check',output],check=True)
    return output


def accepts(response, height, audited):
    if not response.get('converged'):
        return False
    cp=response['checkpoint'];states=cp['states'];indices=cp['rawNode']
    assert 0 <= response['residual'] < 1e-9 and min(response['minA'],response['minD'])>0
    assert len(states)==1153 and all(len(s)==64 and all(map(math.isfinite,s)) for s in states)
    assert indices==list(range(0,1153,144)) and cp['rawStates']==[states[i] for i in indices]
    assert cp['cutHeight']==height
    jets=response['jets']
    assert all(len(jets[k])==32 and all(map(math.isfinite,jets[k])) for k in ('height','slope','second'))
    assert all(math.isfinite(jets[k]) for k in ('meanSlope','meanSecond','meanSlopeCorrection','meanSecondCorrection'))
    if audited:
        assert len(response['heightJetJacobian'])==98*32 and all(map(math.isfinite,response['heightJetJacobian']))
        assert response['audit'] and all(map(math.isfinite,response['audit'].values()))
    return True


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ['repo','archive','source','work']:
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--native-root',type=Path)
    ap.add_argument('--install-only',action='store_true')
    ap.add_argument('--base-only',action='store_true',help='Audit only the exact 0.06375 field')
    ap.add_argument('--candidate',type=Path,help='Already-recovered literal original field; verified by uncompressed hash')
    args=ap.parse_args()
    repo,archive,source,work=map(Path.resolve,(args.repo,args.archive,args.source,args.work))
    original_sha='96dd1d1336f87eca41301eb384a91536e66ab1fd42e9599f93497383e592054f'
    candidate_body='f65c9e4247cd9ee0100b6ca5274bdb96253769c9452d9be69dbee5159bb92710'
    base_files=list(source.rglob('last-iteration.json.gz'))
    assert len(base_files)==1 and digest(base_files[0])==original_sha
    directory=base_files[0].parent;cfg=read(directory/'config.json')
    _,full=verified(archive);assert full==read(directory/'full-H.json')
    assertions=read(base_files[0])['checkpoint'];H=[OLD_SCALE*h for h in full]+[0.]*8
    assert H==assertions['cutHeight'] and cfg['solveTolerance']==1e-9
    assert cfg['depth']==8 and cfg['shootingParts']==16 and cfg['steps']==4 and cfg['modes']==32 and cfg['quadrature']==384
    norm=6.498983797962399e-10
    assert not any(work.is_relative_to(p) for p in (repo,archive,source))
    work.mkdir(parents=True,exist_ok=False)
    recovered=args.native_root.resolve() if args.native_root else work/'recovered'
    if not args.native_root:
        subprocess.run([sys.executable,COUPLING/'recover_sources.py','--repo',repo,'--output',recovered],check=True)
    native=recovered/'bundle/topics/visible-flexible-closed-surface'
    worker=worker_for(native/'scripts',norm)
    native_env=dict(os.environ,PATH=matching_node_path(work,assertions['parameters']))
    if args.candidate:
        field=args.candidate.resolve()
    else:
        baseline=work/'reference';repaired=work/'control'
        common=['node',HERE/'m32_plateau.mjs',recovered,directory,baseline]
        subprocess.run(common,env=native_env,check=True)
        subprocess.run(['node',HERE/'m32_sweep.mjs',recovered,directory,baseline,repaired],env=native_env,check=True)
        field=repaired/'candidate.json.gz'
    assert hashlib.sha256(gzip.decompress(field.read_bytes())).hexdigest()==candidate_body
    extras=['initialCheckpoint','traceFile','trialDiagnosticFile','iterationCheckpointFile','trialStatePrefix']
    cfg={k:v for k,v in cfg.items() if k not in extras}
    cfg.update(initialCheckpoint=str(field),traceFile=str(work/'trace.jsonl'),trialDiagnosticFile=str(work/'trials.jsonl'),
               iterationCheckpointFile=str(work/'last-iteration.json.gz'),maxIterations=32)
    write(work/'config.json',cfg);write(work/'full-H.json',full)
    if args.install_only:return
    root=native/'repro/source-root';gate=work/'first-FJ.json';initial=work/'initial.json.gz'
    env=dict(native_env,VISIBLE_FLEX_SOURCE_ROOT=str(root),
             CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent',
             Q20_FREQUENCY_SOURCE_SHA=digest(field),Q20_REPAIR_BODY_SHA=candidate_body,
             Q20_REPAIR_HEIGHT=json.dumps(H),Q20_FREQUENCY_GATE=str(gate),Q20_FREQUENCY_INITIAL=str(initial))
    schedule=deque([OLD_SCALE,.064,.064375,.065,.0675,.07,.075,.08,.1,.15,.2,.3,.45,.6,.75,.9,1.])
    if args.base_only:schedule=deque([OLD_SCALE])
    with subprocess.Popen(['node',worker,work/'config.json'],env=env,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
        ready=json.loads(proc.stdout.readline());assert ready['event']=='ready' and ready['parameters']['modes']==32
        write(work/'ready.json',ready)
        print(json.dumps(dict(event='q20_frequency_packet',kind='initial',modes=32,file=initial.name,sha256=digest(initial))),flush=True)
        last=None;call=0
        while schedule:
            scale=schedule.popleft();call+=1;audited=call==1 or scale==1.
            height=[scale*h for h in full]+[0.]*8
            request=dict(height=height,jacobian=audited,audit=audited)
            proc.stdin.write(json.dumps(request)+'\n');proc.stdin.flush()
            response=json.loads(proc.stdout.readline());accepted=accepts(response,height,audited)
            file=work/f'packet-{call:04d}.json.gz'
            payload=dict(config=cfg,request=request,response=response,source_sha256=digest(field),
                         source_iterate_sha256=original_sha,worker_sha256=digest(worker))
            file.write_bytes(gzip.compress((json.dumps(payload,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
            row=dict(event='q20_frequency_packet',kind='accepted' if accepted else 'rejected',file=file.name,
                     sha256=digest(file),modes=32,call=call,scale=scale,source_scale=last,rows=73792,physical_spans=1152,
                     audited=audited,norm=response.get('residual'),minA=response.get('minA'),minD=response.get('minD'),
                     audit=response.get('audit'),failed=response.get('failed'))
            with (work/'returns.jsonl').open('a') as log:log.write(json.dumps(row)+'\n')
            print(json.dumps(row),flush=True)
            if call==1:
                assert gate.exists() and read(gate)['norm']==norm
                if not accepted:raise RuntimeError('Original M32 DN and audit did not return on the recovered full field')
                assert response['residual']==norm
            if accepted:last=scale;continue
            mid=(last+scale)/2
            if mid in (last,scale):raise RuntimeError('No distinct binary64 subdivision remains')
            schedule.extendleft([scale,mid])
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.stdin.close()
        assert proc.wait()==0


if __name__=='__main__':
    main()
