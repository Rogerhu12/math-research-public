"""Recover the measured H020 K24/M8+12 outgoing-90 point after its original G5 material budget."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import traceback
from types import MethodType

# This is the measured dispatch used by the original 16x128 grid and eleven half-step normalizations.
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_saved_secant_source_1245_4f20805d import bind,correct,state_path,write


def restore(reg,folder,work,plan,plan_sha,own):
    rr,pack=branch_archive(reg,work)
    with pack as z:
        def doc(k):return json.loads(member(z,rr,k))
        current=doc('field/progress.json');summary=doc('phase_work_summary.json')
        check(summary['producer']==plan['source']['producer_sha256'] and summary['plan']==plan['source']['original_plan_sha256'],
              'Different original solver or hand')
        if own:
            argv=rr['job']['args']
            check(argv[argv.index('--plan-sha256')+1]==plan_sha,'Wrong continuation physical registration')
            receipt=doc('accepted_source_continuation.json')
            check(receipt['plan_sha256']==plan_sha and receipt['source']==plan['source'] and receipt['optimizer_sha256']==digest(Path(__file__).with_name(
                  'contact_saved_secant_source_1245_4f20805d.py')) and rr['script_sha256']==digest(__file__),
                  'Different successor source data or optimizer')
        else:
            check(rr['script_sha256']==reg['producer_sha256'] and doc('failure_small.json')['type']=='TimeoutError' and
                  rr['outputs']['field/progress.json']['sha256']==reg['pointer_sha256'] and
                  current['x_sha256']==reg['accepted_x_sha256'] and current['d_sha256']==reg['accepted_d_sha256'] and
                  'field/'+current['file']==reg['endpoint'] and current['state_sha256']==reg['endpoint_sha256'] and
                  rr['outputs']['phase_frame.json']['sha256']==reg['source_frame_sha256'] and
                  rr['outputs']['same_field.json']['sha256']==reg['initial_sha256'] and
                  summary['added_work_inf']==reg['added_work_inf'],'Different interrupted original equilibrium')
        names={'phase_work_summary.json','same_field.json','phase_frame.json','material_work.npz'}
        names.update(v['path'] for v in doc('phase_frame.json')['arrays'].values())
        names.update(k for k in rr['outputs'] if k.startswith('field/') and Path(k).suffix in ('.json','.npz'))
        if own:names.add('accepted_source_continuation.json')
        for k in names:
            dest=Path(k);check(not dest.is_absolute() and '..' not in dest.parts,'Unsafe source path')
            target=folder/dest;target.parent.mkdir(exist_ok=True,parents=True)
            payload=member(z,rr,k)
            if not own and target.exists():
                check(k.startswith('field/') or k=='phase_work_summary.json' or digest(target)==rr['outputs'][k]['sha256'],
                      'Local invariant source files differ')
                continue
            target.write_bytes(payload)
        return dict(indexed_only_diagnostics=[k for k in rr['outputs'] if k not in z.namelist() and k.endswith('.jsonl')],
                    previous_state_sha256=current['state_sha256'],source=reg['source_sha'])


def native(reg,work,destination,frame):
    """Install geometric material arrays only. All K24 frame data come from the H020 calculation."""
    rr,pack=archive(reg,work)
    with pack as z:
        cap=json.loads(member(z,rr,'captured_native/capture.json'))
        check(rr['outputs']['captured_native/capture.json']['sha256']==reg['capture_sha256'] and
              cap['owner']['coordinates']==frame['owner']['grid'] and
              cap['owner']['phase']['native_coefficients']==frame['owner']['coefficients'] and
              cap['owner']['source_geometry']==frame['owner']['material_geometry'],'Different signed geometric chart')
        arrays={}
        for k,v in cap['arrays'].items():
            if not k.startswith(('grid_','extra_','triangle_')) and k not in ('centroid','centered','weights',
                'natural_observables','rings','registration_weights','registration_template','gauge','observables'):continue
            val=raw_arrays(z,rr,v['path'])['values']
            check(raw(val)==v['raw_sha256'] and val.shape==tuple(v['shape']) and val.dtype.str==v['dtype'] and
                  rr['outputs'][v['path']]['sha256']==v['npz_sha256'],'Changed captured physical array '+k)
            arrays[k]=val
    grid={k[5:]:v for k,v in arrays.items() if k.startswith('grid_')}
    check(len(grid)==15 and grid['y0'].shape==(6,168,128,3),'Different native material quadrature')
    file=destination/'ritzgrid6_16_128_0.05000_2.npz'
    if file.exists():
        with np.load(file,allow_pickle=False) as zz:
            check(set(zz.files)==set(grid) and all(raw(zz[k])==raw(v) for k,v in grid.items()),'Different local grid')
    else:
        tmp=file.with_suffix('.new')
        with tmp.open('wb') as fp:np.savez(fp,**grid)
        tmp.replace(file)
    return cap['enrichment_order'],arrays


def build_from_capture(old,fine,geom,labels,arrays):
    from contact_F15_append_direct_midphases_4f20805d import physical_delta
    check((old.K,old.M,old.h,old.size,fine.size)==(24,8,.2,1239,1239) and
          old.enrichment==labels[:15] and labels[15:]==['phase_'+format(a,'g') for a in np.arange(7.5,180.,15.)],
          'Different old Ritz modes or signed actual direct phases')
    for shell in (old,fine):
        for key in ('weights','centroid','centered','rings','registration_weights','registration_template','natural_observables'):
            setattr(shell,key,arrays[key])
        shell.area=float(shell.weights.sum());shell.s.weights=shell.weights
        shell.natural_C=float(shell.natural_observables[0])
    for shell,stop in ((old,15),(fine,27)):
        shell.enrichment=list(labels[:stop]);shell.enrichment_coeff={k:arrays['triangle_'+k] for k in labels[:stop]}
        shell.basis.extra=[arrays['extra_'+str(j)] for j in range(stop)]
        # K24 contributes 1224 Cartesian modes. Only the phase-column values of the linear functionals are geometric.
        shell.gauge=np.column_stack((shell.gauge[:,:1224],arrays['gauge'][:,612:612+stop]))
        shell.observables=np.column_stack((shell.observables[:,:1224],arrays['observables'][:,612:612+stop]))
    fine.size=1251;fine.s.size=fine.size+2;fine.angles=tuple(np.arange(7.5,180.,7.5));fine._geom=geom
    def sample(this,chart,q,u,side):
        field=old.sample(chart,q,u,side)
        natural=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*(this.scale*150/geom.height)
        for label in labels[15:]:
            value=physical_delta(this,geom,chart,q,u,side,float(label[6:]),natural)
            co=this.enrichment_coeff[label]
            for i,col in enumerate(field.basis.extra):value-=co[i]*col
            field.basis.extra.append(value/co[-1])
        field.size=this.size
        return field
    fine.sample=MethodType(sample,fine)
    return dict(appended_order=labels[15:])


def run(a):
    import contact_H020_fixed_free_90_material_phase_4f20805d as base
    import contact_H020_fixed_free_90_phase_stationary_4f20805d as finalizer
    check(digest(a.plan)==a.plan_sha256,'Different registered continuation')
    plan=json.loads(a.plan.read_bytes())
    import contact_saved_secant_source_1245_4f20805d as local_optimizer
    active=(__file__,base.__file__,finalizer.__file__,local_optimizer.__file__)
    check({Path(path).name:digest(path) for path in active}==plan['implementations'],'Different actual continuation source files')
    source=plan['source'];original=BASE/plan['original_plan']
    check(digest(original)==source['original_plan_sha256'] and digest(base.__file__)==source['producer_sha256'],
          'Different original source request')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    recovered=restore(source,a.out,a.grid_dir/'original-budget',plan,a.plan_sha256,False)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different later accepted input registration')
        recovered=restore(json.loads(a.resume.read_bytes()),a.out,a.grid_dir/'later-budget',plan,a.plan_sha256,True)
    frame=json.loads((a.out/'phase_frame.json').read_bytes())
    labels,arrays=native(plan['geometry_capture'],a.grid_dir/'capture',a.grid_dir,frame)
    if a.verify_native_only:
        from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
        from free_shell_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        old=FreeShell(a.cache,16,128,24,8,.2,grid_dir=a.grid_dir)
        old._geom=TiledGeometry(Q151Geometry.from_cache(a.cache))
        fine=shared_shell(old)
        build_from_capture(old,fine,old._geom,labels,arrays)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
        e=np.sin(.827*(1+np.arange(1239)));e/=np.linalg.norm(e)
        with np.load(a.out/'material_work.npz',allow_pickle=False) as bank:
            data=json.loads(bank['metadata'].item())
        check(raw(A)==frame['A'] and raw(A[:,:1239])==frame['owner']['A'] and
              data['identity']['direction']==raw(e) and data['done']==data['identity']['tile_count'] and
              all(raw(getattr(old.grid,k))==v for k,v in frame['owner']['grid'].items()) and
              all(raw(fine.enrichment_coeff[k])==v for k,v in frame['owner']['coefficients'].items()),
              'Original phase-work bank, material coefficients or physical frame did not replay')
        save(a.out/'native_source_replay.json',dict(source=source,geometry_source=plan['geometry_capture'],
             received=recovered,checked_source_tiles_in_original_bank=len(data['checks']),work_tiles=data['done'],direction_sha256=raw(e),
             controls_shape=list(A.shape),A_sha256=raw(A),old_A_sha256=raw(A[:,:1239]),
             native_chart=frame['owner']['grid'],direct_12_triangles=frame['owner']['coefficients'],
             new_equilibrium_solves=0,material_work_recomputed=0))
        return 0
    base.build=lambda old,fine,geom,progress=None:build_from_capture(old,fine,geom,labels,arrays)
    old_work=base.missing_shell_work
    work_info={}
    def recover_work(*args,**kwargs):
        values,evidence=old_work(*args,**kwargs)
        check(evidence['computed_tiles']==0 and evidence['restored_tiles']>0,
              'The complete original material-work bank did not restore')
        work_info.update(restored_tiles=evidence['restored_tiles'],computed_tiles=evidence['computed_tiles'])
        return values,evidence
    base.missing_shell_work=recover_work
    previous=base.stationary_field;destination=a.out/'accepted_source_continuation.json'
    report=dict(scope='Original source operator and completed material-work bank; this solve uses its own registered descent implementation.',
        source=source,producer_sha256=digest(__file__),optimizer_sha256=plan['implementations']['contact_saved_secant_source_1245_4f20805d.py'],
        plan_sha256=a.plan_sha256,restored=recovered,geometry_source=plan['geometry_capture'],stage='restored signed actual field')
    save(destination,report)
    def resolve(folder,control,high,start,seed,origin,contract,guard,make_rule,old_face):
        p=json.loads((folder/'progress.json').read_bytes())
        check(contract==p['model_contract'] and p['origin']==origin and p['rule']=='g5t512' and
              (control.p.penalty,control.shell.size,control.W.shape)==(256.,1251,(1251,1245)),'Different accepted operator')
        with np.load(folder/p['file'],allow_pickle=False) as a0:
            x,d=a0['x'].copy(),a0['d'].copy();m=json.loads(a0['metadata'].item())
        check(digest(folder/p['file'])==p['state_sha256'] and raw(x)==p['x_sha256']==m['x_sha256'] and
              raw(d)==p['d_sha256']==m['d_sha256'] and m['origin']==origin and m['model_contract']==contract and
              m['observed']==p['observed'] and not np.any(d),'Different accepted displacement')
        has=bind(folder,control,high,x,d) is not None
        t=high.traversals;actual=control.read(high,x,d);record=p['observed'];obs=actual[2]
        scalars=('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','amplitude_ratio','projected_C_mm','projected_S_mm')
        check(obs['operator_identity']==record['operator_identity'] and obs['proper_pose'] and obs['constraint_residual']<1e-7 and
              np.allclose([obs[k] for k in scalars],[record[k] for k in scalars],rtol=3e-7,atol=3e-9) and
              np.allclose(obs['finger_N'],record['finger_N'],rtol=2e-7,atol=2e-8) and
              np.isclose(obs['projected_inf'],record['projected_inf'],rtol=2e-7,atol=2e-8) and
              np.isclose(obs['projected_l2'],record['projected_l2'],rtol=2e-7,atol=2e-8),
              'Original G5 quantities, force, or complete residual did not replay at its accepted point')
        report.update(stage='replayed accepted point',start=obs,original_pointer_sha256=digest(folder/'progress.json'),
            restored_optimizer=has,initial_full_G5_traversals=high.traversals-t,original_phase_material_work=work_info.copy())
        save(destination,report)
        def keep(xx,dd,ob):
            snapshot(folder,xx,dd,origin,contract,'g5t512',ob)
            report.update(stage='accepted G5 descent',last=ob);save(destination,report)
        def emit(v):
            with (folder/'optimizer_events.jsonl').open('a',encoding='utf8') as fp:
                fp.write(json.dumps(v,allow_nan=False,separators=(',',':'))+'\n')
        terminal=folder/'terminal.json'
        completed=terminal.is_file() and json.loads(terminal.read_bytes())['stage'] in (
            'real source field','accepted source, independent rules and peaks','complete')
        if not completed and not control.allowed(obs):
            x,d,actual=correct(folder,control,high,x,d,actual,keep,emit,guard)
        # The original current-tangent fallback is kept; retain its latest true gradient, too.
        old_snapshot=finalizer.snapshot
        def trace_snapshot(out,xx,dd,*args):
            if not state_path(out,xx,dd).exists():write(out,control,high,xx,dd,[],4.)
            result=old_snapshot(out,xx,dd,*args)
            for old in out.glob('optimizer_*.npz'):
                if old!=state_path(out,xx,dd):old.unlink()
            return result
        finalizer.snapshot=trace_snapshot
        try:result=previous(folder,control,high,start,seed,origin,contract,guard,make_rule,old_face)
        finally:finalizer.snapshot=old_snapshot
        report.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(folder/'terminal.json'),
                      source_axes=result.get('source_axes',{}),spectrum_head=result.get('spectrum_head'))
        save(destination,report)
        return result
    base.stationary_field=resolve
    # The original endpoint/frame producer identity remains the authority for the underlying historical calculation.
    a.plan=original;a.plan_sha256=source['original_plan_sha256'];a.resume=None;a.resume_sha256=None
    return base.run(a)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','plan','out'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--verify-native-only',action='store_true');ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--tile-rings',type=int,default=4);ap.add_argument('--minutes',type=float,default=270.)
    a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Incomplete later continuation')
    try:sys.exit(run(a))
    except Exception as e:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_small.json',dict(type=type(e).__name__,message=str(e),traceback=traceback.format_exc()[-3400:]))
        raise
