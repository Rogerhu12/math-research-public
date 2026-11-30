"""Locate the first R130 58-span prefix domain failure with its original two actual DN responses."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
CONE=HERE.parents[1]/'geometry_605683e0_cone'
sys.path.insert(0,str(CONE))
import couple_recut
from resume import COUPLING,FIXED,digest,once,read,verified,write

PACKETS=['4af9c1f85bacd46901c71aeb6b67a61a95e6e94ffbec73a20771b12957ffd838',
         '71ddde2f576d40a04b6e0a60a85a58ec722e691e16c81cde746d12e3c4a3fe7e']


class RecordedDN:
    def __init__(self,port,live=None):
        self.ready={'parameters':port['parameters']};self.cut=port['cut']
        self.linearD=np.asarray(port['linearSlope']);self.calls=0
        self.root=Path(os.environ['CONE_EVIDENCE_58'])
        self.config=read(self.root/'effective-tail-config.json')
        self.port,self.live,self.native=port,live,None

    def solve(self,height,jacobian=True,audit=False):
        if self.calls>=len(PACKETS):
            if self.native is None:
                last=read(self.root/'response_0002.json.gz')
                if np.array_equal(height,last['request']['height']) and not audit:
                    return last['response']
                if self.live is None:
                    raise RuntimeError('A new height requires an actual native nonlinear DN call')
                from cone_recut58_provider import open_actual
                self.native=open_actual(self.live,last,self.port)
                self.record_prefix=self.native.record_prefix
            before=self.native.calls
            r=self.native.solve(height,jacobian=jacobian,audit=audit)
            self.calls=self.native.calls
            if self.calls>before:
                file=self.record_prefix.with_name(self.record_prefix.name+f'_{self.calls:04d}.json.gz')
                print(json.dumps(dict(event='new_actual_DN',file=file.name,sha256=digest(file))),flush=True)
            return r
        self.calls+=1
        path=self.root/f'response_{self.calls:04d}.json.gz'
        if digest(path)!=PACKETS[self.calls-1]:
            raise ValueError('The recorded physical field changed')
        pkt=read(path);r=pkt['response']
        if (pkt['config']!=self.config or pkt['request']!=dict(height=np.asarray(height).tolist(),jacobian=jacobian,audit=audit)
                or not r['converged'] or not 0<=r['residual']<1e-9 or r['physicalSpans']!=58 or r['originalSpans']!=1152
                or len(r['heightJetJacobian'])!=74*24 or r['checkpoint']['cutHeight']!=pkt['request']['height']):
            raise ValueError('The real response does not belong to this physical request')
        return r

    def close(self):
        if self.native is not None:self.native.close()


def instrument(obj,out):
    import cone_newton_trace
    tr=cone_newton_trace.install(out)
    cone_newton_trace.observe_object(obj,tr)
    event=tr.event
    def observed_event(**row):
        event(**row)
        if row.get('event')=='accepted_original_newton_step':
            path=tr.dest/row['field']
            print(json.dumps(dict(event='actual_prefix_newton_step',file=path.name,sha256=digest(path),iteration=row['iteration'],alpha=row['alpha'])),flush=True)
    tr.event=observed_event
    if os.environ.get('CONE_CHECK_NEXT_MESH')=='1':
        from cone_next_mesh_domain import install
        install(tr,int(os.environ['CONE_ORIGINAL_MAX_NODES']))
    block=int(os.environ.get('CONE_JAC_RADIAL_BLOCK','0'))
    if block:
        owner=obj.fun_jac
        def split(x,y,p):
            if len(x)<=block:return owner(x,y,p)
            group=[owner(x[k:k+block],y[:,k:k+block],p) for k in range(0,len(x),block)]
            return tuple(np.concatenate([v[j] for v in group],axis=2) for j in range(2))
        obj.fun_jac=split


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for k in ('terminal','archive','tensor','cauchy','recovered','work','resume'):
        a.add_argument('--'+k,type=Path,required=k!='resume')
    a.add_argument('--resume-sha256')
    a.add_argument('--guard-adaptive-trials',action='store_true')
    a.add_argument('--direct-refined-warm',action='store_true')
    a.add_argument('--preflight-only',action='store_true')
    a.add_argument('--transport',type=Path,help='Open the true 58-span DN for new heights after the first inner solve')
    a.add_argument('--jac-radial-block',type=int,default=0)
    arg=a.parse_args();t,archive,tensor,cut,dest,native=[getattr(arg,k).resolve() for k in ('terminal','archive','tensor','cauchy','work','recovered')]
    if not 0<=arg.jac_radial_block<=64 or bool(arg.resume)!=bool(arg.resume_sha256):
        raise ValueError('Invalid diagnostic request')
    if dest.is_relative_to(HERE.parents[4]) or any(dest.is_relative_to(x) for x in (t,archive,native)):
        raise ValueError('Independent diagnostic output is required')
    if arg.resume and arg.direct_refined_warm:raise ValueError('Choose one nodal initializer')
    if arg.preflight_only and not arg.direct_refined_warm:raise ValueError('The preflight checks the new direct refined warm')
    if arg.resume and digest(arg.resume)!=arg.resume_sha256:raise ValueError('Different previous Newton field')
    q20,_=verified(archive)
    evidence=t/'actual';s=read(evidence/'summary.json')
    args=s['arguments']
    if any(args[k]!=q20['arguments'][k] for k in ('amplitude','warp_reference','modes','angular','audit_angular','max_nodes','tol','bc_tol','physical_bc_tol')):
        raise ValueError('Different original prefix equations or thresholds')
    if not args['fixed'] or args['nodes']!=161 or 'Adaptive Frenet domain failure' not in s['error']:
        raise ValueError('Not the original interrupted fixed-metric 58-span problem')
    dest.mkdir(parents=True,exist_ok=False)
    src=native/'bundle/topics/visible-flexible-closed-surface';comp=native/'bundle/topics/visible-flex-larger-amplitude/computations'
    runner=dest/'couple-prefix-diagnostic.py'
    couple_recut.make_runner(runner);code=runner.read_text()
    code=once(code,"tail=client.WeightedTailPort(config_path,source/'repro/source-root',a.out/'response',node_heap=a.node_heap);obj.tail=tail",
              "from cone_58_replay import RecordedDN;tail=RecordedDN(port);obj.tail=tail")
    code=once(code,"install();print(json.dumps(dict(event='start_coupled'", """install();from cone_58_replay import instrument
        instrument(obj,a.out/'Newton-diagnostic')
        print(json.dumps(dict(event='start_coupled'""")
    if arg.direct_refined_warm:
        code=once(code,'import recut_prefix\n        recut_prefix.install(short)','import recut_prefix\n        from cone_regrid_warm import install as install_refined_warm\n        install_refined_warm();recut_prefix.install(short)')
        marker="    (a.out/'physical-warm.json').write_text"
        code=once(code,marker,"    from cone_regrid_warm import preflight\n    preflight(obj,x,y,par,a.out)\n    "+("return\n    " if arg.preflight_only else "")+marker.lstrip())
    if arg.resume:
        code=once(code,"z=original_solve_bvp(*args,","""if not inner_count:
            with np.load(os.environ['CONE_RECENT_58'],allow_pickle=False) as src:
                xn,yn,pn=[src[k] for k in ('x','y','p')]
            if xn.ndim!=1 or not np.all(np.diff(xn)>0) or xn[0]!=0 or xn[-1]!=1 or yn.shape!=(args[3].shape[0],len(xn)) or pn.shape!=args[4].shape:
                raise ValueError('Incomplete resumed nodal mesh')
            args=(*args[:2],xn,yn,pn)
        z=original_solve_bvp(*args,""")
    code=once(code,"summary['error']=repr(error);","import traceback;traceback.print_exc();summary['error']=repr(error);")
    runner.write_text(code);compile(code,str(runner),'exec')
    env=dict(os.environ,CONE_WARM_ONLY='0',CONE_EVIDENCE_58=str(evidence),CONE_TENSOR=str(tensor),CONE_CAUCHY=str(cut),
             Q20_FULL_HEIGHT=str(cut.with_name('H-0p24.json')),CONE_JAC_RADIAL_BLOCK=str(arg.jac_radial_block),CONE_CHECK_NEXT_MESH='1' if arg.guard_adaptive_trials else '0',
             CONE_ORIGINAL_MAX_NODES=str(args['max_nodes']),
             CONE_RECENT_58=str(arg.resume.resolve()) if arg.resume else '',PYTHONPATH=os.pathsep.join([str(CONE),str(HERE),str(HERE.parent/'q20')]),
             OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    actual=dest/'actual'
    worker=src/'scripts/78718-prefix-tail-tangent-fourier-worker.mjs';config=t/'config.json'
    if arg.transport:
        from cone_recut58_provider import prepare
        worker,config=prepare(archive,t,arg.transport.resolve(),src,dest,env)
        live="RecordedDN(port,lambda:client.WeightedTailPort(config_path,source/'repro/source-root',a.out/'actual-dn',node_heap=a.node_heap))"
        code=once(code,'RecordedDN(port);obj.tail=tail',live+';obj.tail=tail')
        runner.write_text(code);compile(code,str(runner),'exec')
    cmd=[sys.executable,'-u',runner,'--source-topic',src,'--prefix-driver',comp/'numerical-m2-prefix.py',
         '--coupler-source',COUPLING/'db6f-prefix-coupled.py','--worker',worker,
         '--profile',t/'profile.json','--chart',t/'chart.json','--port',t/'physical-port.json','--tail-config',config,
         '--restart',archive/FIXED,'--out',actual,'--fixed','--warmup-kind','full-vector','--warmup-scales','1']
    for k in ('amplitude','warp_reference','modes','angular','audit_angular','nodes','max_nodes','tol','bc_tol','physical_bc_tol','inner_verbose','node_heap'):
        cmd.extend(['--'+k.replace('_','-'),str(args[k])])
    subprocess.run(cmd,env=env,check=True)
    if arg.preflight_only:return
    summary=read(actual/'summary.json')
    print('Original first inner BVP diagnostic:',summary.get('error') or summary.get('solver_success'),flush=True)
    if arg.transport:
        if not summary.get('solver_success') or summary.get('error'):
            raise SystemExit(2)
        cp=read(actual/'prefix.json.gz');seam=cp['tail_seam']
        record=read(actual/seam['tail_record']);resp=record['response'];hist=cp['actual_outer_checks']
        if (not cp['config']['fixed_metric'] or cp['frozen_profile']!=read(t/'profile.json')
                or cp['chart']!=read(t/'chart.json') or not resp['converged'] or resp['physicalSpans']!=58
                or resp['originalSpans']!=1152 or resp['originalFarReached'] is not False
                or len(resp['heightJetJacobian'])!=74*24 or not record['request']['audit'] or not hist):
            raise ValueError('Missing real finite prefix and restricted DN return')
        finite=(cp['max_rms_collocation_residual']<=args['tol'] and hist[-1]['actual_boundary_residual']<=args['bc_tol']
                and seam['nonmean_first_mismatch']<=args['physical_bc_tol'] and 0<=resp['residual']<1e-9)
        geometry=dict(finite_prefix_metric=cp['summary']['metric_l1'],finite_tail_metric=resp['audit']['actualMetric'])
        write(dest/'return.json',dict(scope='Actual 58/1152 spans with temporary inner Robin graph and a frozen cone prefix',
              finite_BVP_pass=finite,original_far_reached=False,original_thresholds={k:args[k] for k in ('tol','bc_tol','physical_bc_tol')},
              raw=geometry,sampled_metric_pass=all(0<=v<=1e-6 for v in geometry.values()),actual_outer=hist,seam=seam,
              prefix_sha256=digest(actual/'prefix.json.gz'),final_tail_sha256=digest(actual/seam['tail_record']),
              full_cartesian_seam_certified=False,closed_surface_certified=False))
        if not finite:raise SystemExit(2)


if __name__=='__main__':
    main()
