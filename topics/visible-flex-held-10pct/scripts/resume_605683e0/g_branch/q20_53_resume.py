"""Resume the original 53-span coupled q20, using its paid full-height DN response and exact stored-J blocks."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'q20'))
from resume import COUPLING,COUPLER_HASH,FIXED,digest,matching_node_path,once,read,verified,write
from couple_spatial import worker_for

SEED='f89b074e95188aebea5b1b2785ad86ae4bc9abe568a43d33ec8761891453e042'
DN='b089fd7d0776bfbc4b79d02e3a342e2336964e040bee3f5eaee21a361cda1d4e'
SUMMARY='5cb7a4eda35341284b4d39e0bc85c9a82f5ea24b6df8e189ef7b0e167e321824'
GATE='122db4a71650d79492049be608e2586284d284a8ab0071c9060a76dc3011c90a'
IO={'initialCheckpoint','traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile'}


def same_config(first,second):
    return {k:v for k,v in first.items() if k not in IO}=={k:v for k,v in second.items() if k not in IO}


def restore(terminal,archive):
    summary,H=verified(archive);w=terminal/'q20-next'; s=terminal/'spatial-start/seed.json.gz'
    f=w/'actual/response_0001.json.gz'; source=w/'actual/summary.json'
    if any(digest(p)!=v for p,v in [(s,SEED),(f,DN),(source,SUMMARY),(w/'literal-first-FJ.json',GATE)]):
        raise ValueError('Different actual terminal archive')
    packet=read(f); old=read(source);seed=read(s);cp=packet['response']['checkpoint'];r=packet['response']
    if not (seed['source_height_scale']==1 and seed['H']==H==cp['cutHeight']==old['initial_worker_height']
            and packet['request']==dict(height=H,jacobian=True,audit=True) and seed['states']==cp['states']
            and seed['rawNode']==cp['rawNode']==[0] and seed['rawStates']==cp['rawStates']==[cp['states'][0]]
            and len(cp['states'])==54 and all(len(row)==48 for row in cp['states']) and len(r['heightJetJacobian'])==74*24
            and r['physicalSpans']==53 and r['originalSpans']==1152 and r['originalFarReached'] is False
            and r['audit'] and r['converged'] and r['residual']==seed['normalizedResidual']<1e-9
            and same_config(read(w/'config.json'),packet['config']) and packet['config']==old['tail_config']
            and old['error']=='MemoryError()' and old['tail_calls']==1 and old['prefix_checkpoint_sha256']==digest(archive/FIXED)):
        raise ValueError('The physical q20 seed, audit, fixed metric or native DN1 differs')
    fixed=read(archive/FIXED)
    if fixed['frozen_profile']!=read(w/'profile.json') or fixed['chart']!=read(w/'chart.json'):
        raise ValueError('Frozen profile or angle chart changed')
    return old,H


def warm_packet(tail):
    import numpy as np
    f=Path(os.environ['Q20_53_DN']);pkt=read(f);r=pkt['response'];h=pkt['request']['height']
    if digest(f)!=DN or not same_config(read(tail.config),pkt['config']):raise ValueError('Initial physical DN changed')
    real=tail.solve
    def solve(height,jacobian=True,audit=False):
        if tail.calls==0:
            if not (np.array_equal(height,h) and jacobian and audit):raise ValueError('Changed first physical height')
            tail.calls=1;tail.cache_key=np.array(h);tail.cache_value=r
            shutil.copyfile(f,tail.record_prefix.with_name('response_0001.json.gz'))
            print(json.dumps(dict(event='paid_DN1_restored',sha256=DN,shape=[54,48],boundary_J=[74,24])),flush=True)
            return r
        before=tail.calls
        value=real(height,jacobian=jacobian,audit=audit)
        if tail.calls>before:
            file=tail.record_prefix.with_name(f'response_{tail.calls:04d}.json.gz')
            print(json.dumps(dict(event='new_actual_DN',file=file.name,sha256=digest(file))),flush=True)
        return value
    tail.solve=solve


def inner_return(sol,out,index):
    import numpy as np
    name=f'inner-{index:02d}.npz';f=out/name
    with f.open('xb') as stream:
        np.savez_compressed(stream,x=sol.x,y=sol.y,p=sol.p,cubic_c=sol.sol.c,cubic_x=sol.sol.x,rms=sol.rms_residuals)
    print(json.dumps(dict(event='actual_inner_return',file=name,sha256=digest(f),nodes=len(sol.x),
                          inner_success=bool(sol.success),maximum_rms=float(np.max(sol.rms_residuals)))),flush=True)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('archive','terminal','recovered','work'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--verify-only',action='store_true')
    a=ap.parse_args();archive,terminal,native,out=[getattr(a,k).resolve() for k in ('archive','terminal','recovered','work')]
    old,H=restore(terminal,archive);src=terminal/'q20-next';out.mkdir(exist_ok=False)
    profile,chart=src/'profile.json',src/'chart.json'
    topic=native/'bundle/topics/visible-flexible-closed-surface';comp=native/'bundle/topics/visible-flex-larger-amplitude/computations'
    original=worker_for(topic)
    if digest(original)!=old['worker_sha256']:raise ValueError('Different original 53-span worker')
    source=once(original.read_text(),'if(pending){assert.deepEqual(req.height,seed.H);initial=pending;pending=null;predicted=true;}',
                'if(pending){initial=pending;pending=null;predicted=false;}')
    source=once(source,'if(call===1&&row.iteration===0&&states){',
                'if(call===1&&row.iteration===0&&states&&req.height.every((v,j)=>v===seed.H[j])){')
    worker=topic/'scripts/q20-memory53-native-worker.mjs';worker.write_text(source)
    subprocess.run(['node','--check',worker],check=True)
    cfg=read(src/'config.json');cfg['initialCheckpoint']=str(terminal/'spatial-start/seed.json.gz');write(out/'config.json',cfg)
    # The original native warm fallback adds the complete finite linear correction for a new Dirichlet input.
    # All ensuing iterations, Jacobian, trials, actual DN and terminal audit use the native nonlinear operator.
    base=COUPLING/'couple_smallcut.py'
    if digest(base)!=COUPLER_HASH:raise ValueError('Different actual prefix owner')
    c=base.read_text()
    c=once(c,"target=H*scale if a.warmup_kind=='full-vector' else H*scale**np.arange(1,obj.M+1)",
           "assert scale==1 and a.warmup_kind=='full-vector'\n            target=np.asarray(json.loads(Path(os.environ['Q20_FULL_HEIGHT']).read_text()))\n            if not np.array_equal(H,target):raise ValueError('Changed material endpoint')")
    c=once(c,'tail.solve(target,jacobian=False,audit=False)','tail.solve(target,jacobian=True,audit=True)')
    c=once(c,";obj.tail=tail\n        for key,value", ";obj.tail=tail\n        warm_packet(tail)\n        for key,value")
    c=once(c,"install();print(json.dumps(dict(event='start_coupled'", "install();storage_install(obj,a.out);print(json.dumps(dict(event='start_coupled'")
    c=once(c,"original_solve_bvp=coupling.solve_bvp\n    coupling.solve_bvp=lambda *args,**kwargs:original_solve_bvp(*args,**{**kwargs,'verbose':a.inner_verbose})",
           """original_solve_bvp=coupling.solve_bvp
    inner=[0]
    def solve_inner(*args,**kwargs):
        result=original_solve_bvp(*args,**{**kwargs,'verbose':a.inner_verbose})
        inner_return(result,a.out,inner[0]);inner[0]+=1
        return result
    coupling.solve_bvp=solve_inner""")
    c=once(c,"summary['error']=repr(error);","summary['traceback']=traceback.format_exc();summary['error']=repr(error);")
    c=once(c,'x,y,par=obj.restart(a.restart)',"""x,y,par=obj.restart(a.restart)
    if len(x)!=1725 or y.shape!=(73,1725) or par.shape!=(24,):raise ValueError('Changed complete q20 original field')
    if os.environ.get('Q20_53_VERIFY_ONLY')=='1':
        evidence=independent_check(obj,x,y,par,coupling,read(Path(os.environ['Q20_53_DN'])),a.out)
        print(json.dumps(evidence),flush=True);(a.out/'equivalence.json').write_text(json.dumps(evidence,indent=2)+'\\n')
        return""")
    c=once(c,'if __name__==\'__main__\':main()',"""from q20_53_storage import independent_check,install as storage_install
from q20_53_resume import warm_packet,inner_return,read
import traceback
if __name__=='__main__':main()""")
    runner=out/'prefix-owner.py';runner.write_text(c);compile(c,str(runner),'exec')
    parent=read(archive/'q20-actual-coupled/response_0005.json.gz')['response']['checkpoint']['parameters']
    env=dict(os.environ,PATH=matching_node_path(out,parent),PYTHONPATH=str(HERE)+os.pathsep+os.environ.get('PYTHONPATH',''),
             Q20_SPATIAL_DEPTH='53',Q20_SPATIAL_SHA=SEED,Q20_53_DN=str(src/'actual/response_0001.json.gz'),
             Q20_53_VERIFY_ONLY='1' if a.verify_only else '0',Q20_LITERAL_GATE=str(out/'new-identical-height-FJ.json'),
             Q20_FULL_HEIGHT=str(src/'original-worker-height.json'),VISIBLE_FLEX_SOURCE_ROOT=str(topic/'repro/source-root'),
             CLOSING_TAIL_CACHE=str(topic/'repro/source-root/topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    cmd=[sys.executable,'-u',runner,'--source-topic',topic,'--prefix-driver',comp/'numerical-m2-prefix.py',
         '--coupler-source',COUPLING/'db6f-prefix-coupled.py','--worker',worker,'--profile',profile,
         '--chart',chart,'--port',comp/'numerical-m2-tail-smallcut-30-port32-r2048.json','--tail-config',out/'config.json',
         '--restart',archive/FIXED,'--out',out/'actual','--fixed','--warmup-kind','full-vector','--warmup-scales','1']
    for k in ('amplitude','warp_reference','modes','angular','audit_angular','nodes','max_nodes','tol','bc_tol','physical_bc_tol','inner_verbose','node_heap'):
        cmd.extend(['--'+k.replace('_','-'),str(old['arguments'][k])])
    subprocess.run(cmd,env=env,check=True)
    if a.verify_only:return
    aout=out/'actual';s=read(aout/'summary.json')
    if not s.get('solver_success') or s.get('error') or not s.get('actual_outer_checks'):raise SystemExit(2)
    import math
    import numpy as np
    from scipy.interpolate import PPoly
    pp=read(aout/'prefix.json.gz');seam=s['tail_seam'];final=read(aout/seam['tail_record']);r=final['response']
    field=np.asarray(pp['pp_coefficients']);mesh=np.asarray(pp['mesh'])
    if field.shape!=(6,len(mesh)-1,73) or not np.isfinite(field).all() or not np.all(np.diff(mesh)>0):
        raise ValueError('Incomplete physical quintic readback')
    poly=PPoly.construct_fast(field,mesh,extrapolate=False,axis=1)
    end=pp['meridian_length'];q=pp['gauge_amplitude'];jets=r['jets']
    cut_H=(-q*poly(end)[-24:]).tolist()
    readback_first=float(np.max(np.abs(q*poly(end,1)[-24:]-np.asarray(jets['slope'])/math.sqrt(jets['E']))))
    M=np.asarray(r['heightJetJacobian']);states=np.asarray(r['checkpoint']['states'])
    if not (pp['frozen_profile']==read(profile) and pp['chart']==read(chart) and seam['tail_converged'] and
            pp['max_rms_collocation_residual']<=old['arguments']['tol'] and pp['tail_seam']==seam and
            s['actual_outer_checks'][-1]['actual_boundary_residual']<=old['arguments']['bc_tol'] and
            0<=readback_first==seam['nonmean_first_mismatch']<=old['arguments']['physical_bc_tol'] and
            cut_H==final['request']['height']==r['checkpoint']['cutHeight'] and
            final['request']['jacobian'] is True and final['request']['audit'] is True and
            same_config(final['config'],old['tail_config']) and r['converged'] and 0<=r['residual']<1e-9 and
            r['audit'] and r['physicalSpans']==53 and r['originalSpans']==1152 and r['originalFarReached'] is False and
            M.shape==(74*24,) and np.isfinite(M).all() and states.shape==(54,48) and np.isfinite(states).all() and
            r['checkpoint']['rawNode']==[0] and r['checkpoint']['rawStates']==[states[0].tolist()]):
        raise ValueError('Incomplete 53-span physical return or exported cut first jet exceeds the physical tolerance')
    write(out/'finite-return.json',dict(spans=53,full_spans=1152,temporary_inner_graph=True,
          fixed_profile=pp['frozen_profile'],rms=pp['max_rms_collocation_residual'],prefix_audit=pp['summary'],
          true_boundary=s['actual_outer_checks'][-1],tail_audit=r['audit'],actual_tail_seam=seam,
          exported_physical_first_mismatch=readback_first,source_prefix_sha256=digest(aout/'prefix.json.gz'),tail_sha256=digest(aout/seam['tail_record'])))


if __name__=='__main__':main()
