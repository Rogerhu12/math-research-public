"""Continue H040 fixed/free outgoing 75 degrees at its actual K24/M12+12 G5 budget endpoint."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import traceback

# This is the measured dispatch used by the original 16x128 grid and twelve half-step normalizations.
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_saved_secant_source_1245_4f20805d import bind,state_path,write
from contact_fixed_retained_phase_G5_descent_4f20805d import correct
from contact_H020_fixed90_last_G5_secants_4f20805d import native
from contact_K24_retained_geometry_phase_columns_4f20805d import install_material_columns


def restore(reg, folder, work, plan, plan_sha, later=False):
    rr,pack=branch_archive(reg,work)
    src=plan['source']
    with pack as z:
        def read(key):
            return json.loads(member(z,rr,key))
        if later:
            gradient_driver=plan['implementations']['contact_H040_fixed75_M12_after_signed_source_binding_4f20805d.py']
            current_driver=digest(__file__)
            check(reg['producer_sha256'] in (gradient_driver,current_driver) and
                  all(rr['outputs'][n]['sha256']==v for n,v in reg['members'].items()),'Different latest producer or archive')
            expected_optimizer=(digest(correct.__code__.co_filename) if reg['producer_sha256']==gradient_driver
                                else plan['implementations']['contact_H040_free_K24_material_peak_equilibrium_4f20805d.py'])
            prior=read('accepted_source_continuation.json')
            check(rr['script_sha256']==reg['producer_sha256'] and prior['source']==src
                  and prior['plan_sha256']==plan_sha and prior['optimizer_sha256']==expected_optimizer,
                  'Different later material correction')
        else:
            check(rr['script_sha256']==src['producer_sha256'] and rr['solver_step']=='failure' and
                  all(rr['outputs'][key]['sha256']==h for key,h in src['members'].items()) and
                  read('failure_small.json')['type']=='TimeoutError','Different signed M12 budget')
        seq=read('phase_work_summary.json')
        check((seq['plan'],seq['producer'])==(src['original_plan_sha256'],src['producer_sha256']),
              'Different underlying material-frame history')
        for key in rr['outputs']:
            path=Path(key)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid physical archive path')
            if key in ('phase_work_summary.json','phase_frame.json','same_field.json') or (
                    path.parts[0] in ('reference_arrays','field','initial_fine') and path.suffix in ('.npz','.json')):
                dst=folder/path;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(member(z,rr,key))
        ptr=read('field/progress.json')
        actual=read('initial_fine/signed_source.json')
        x0=raw_arrays(z,rr,'initial_fine/'+actual['gradient']['path'])['values']
        check(x0.shape==(1827,) and raw(x0)==actual['gradient']['raw_sha256']==src['initial_source_gradient_sha256']
              and actual['owner']['contract']==ptr['model_contract'],'Wrong measured initial full shell derivative')
        frame=read('phase_frame.json')
        check(all(frame[k]==h for k,h in src['reference_frame'].items()) and
              ptr['model_contract']['frame_sha256']==digest(folder/'phase_frame.json'),
              'Different signed M12 reference or physical operator')
        if not later:
            check('field/'+ptr['file']==src['endpoint'] and ptr['state_sha256']==src['endpoint_sha256']
                  and ptr['x_sha256']==src['x_sha256'] and ptr['d_sha256']==src['d_sha256'] and
                  ptr['observed']['projected_inf']==src['saved_g5_projected_inf']>2e-5,'Wrong actual correction endpoint')
        state=raw_arrays(z,rr,'field/'+ptr['file'])
        x,d=state['x'],state['d'];md=json.loads(state['metadata'].item())
        check(x.shape==(1827,) and d.shape==(2,) and not np.any(d) and raw(x)==ptr['x_sha256']==md['x_sha256']
              and raw(d)==ptr['d_sha256']==md['d_sha256'] and md['observed']==ptr['observed'] and
              md['model_contract']==ptr['model_contract'] and md['origin']==ptr['origin']
              and ptr['rule']==md['rule']=='g5t512','Wrong actual 1827 shell coefficients or fixed pad separation')
        if not later:
            same=read('same_field.json');fail=read('failure_small.json')
            fkeys=('x_sha256','d_sha256','source_rule','projected_inf','projected_l2','membrane_J','bending_J','shell_J',
                   'contact_J','finger_J','total_potential_J','finger_N','finger_travel_mm','amplitude_ratio',
                   'projected_C_mm','projected_S_mm','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
                   'proper_pose','constraint_residual')
            small=lambda ob:{k:ob[k] for k in fkeys}
            check(actual['owner']['x']==same['same_position_real_G5']['x_sha256'] and
                  actual['owner']['d']==same['same_position_real_G5']['d_sha256'] and
                  same['actual_G5_material_archive']==rr['outputs']['initial_fine/signed_source.json']['sha256']
                  and same['model']==ptr['model_contract'] and len(same['new_phase_forces'])==12 and
                  max(abs(k) for k in same['new_phase_forces'])==seq['added_G5_force_inf'],
                  'Different initial G5 material displacement, work or archive')
            save(folder/'budget_received.json',dict(source=src,earlier_G3_at_same_position=small(same['previous_G3']),
                 first_G5_full_chart=small(same['same_position_real_G5']),initial_world_fingers=same['per_finger_world_force'],
                 initial_twelve_material_works=same['new_phase_forces'],last_accepted_G5=small(ptr['observed']),
                 saved_initial_shell_gradient_sha256=raw(x0),frame=src['reference_frame'],previous_pointer=ptr['previous'],
                 archive_members=sorted(z.namelist()),indexed_only_logs=sorted(set(rr['outputs'])-set(z.namelist())),
                 failure=dict(type=fail['type'],message=fail['message']),stationary=ptr['observed']['projected_inf']<=2e-5,
                 endpoint_spectrum_measured='field/spectrum.json' in z.namelist(),new_equilibria=0))
        return dict(last=ptr['state_sha256'],initial_shell_gradient=raw(x0),reference=src['reference_frame'],
                    archived_members=len(z.namelist()),indexed_only_logs=[k for k in rr['outputs'] if k.endswith('.jsonl') and k not in z.namelist()])


def run(a):
    import contact_H040_from_actual_G3_to_enriched_G5_4f20805d as base
    import contact_H040_free_K24_material_peak_equilibrium_4f20805d as finalizer
    from contact_source_fixed_tile_cache_4f20805d import attach
    check(digest(a.plan)==a.plan_sha256,'Different enriched M12 continuation plan')
    plan=json.loads(a.plan.read_bytes());source=plan['source']
    for name,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Different continuation implementation '+name)
    original=BASE/plan['original_plan']
    check(digest(original)==source['original_plan_sha256'] and digest(base.__file__)==source['producer_sha256'],
          'Different original forced shell calculation')
    check(a.resume and digest(a.resume)==a.resume_sha256,'The actual M12 budget registration is required')
    latest=json.loads(a.resume.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    recovered=restore(source,a.out,a.grid_dir/'original-budget',plan,a.plan_sha256)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different later-archive registration')
        recovered=restore(json.loads(a.resume.read_bytes()),a.out,a.grid_dir/'later-budget',plan,a.plan_sha256,True)
    setup=plan['previous_setup'];previous_run=BASE/setup['receipt_path']
    check(digest(previous_run)==setup['receipt_sha256'],'Different retrieved startup failure')
    rr=json.loads(previous_run.read_bytes())
    check(rr['source_sha']==setup['source_sha'] and rr['case']==setup['case'] and rr['solver_step']=='failure'
          and rr['script_sha256']==setup['producer_sha256'] and
          rr['outputs']['failure_small.json']['sha256']==setup['failure_sha256'] and
          rr['outputs']['field/progress.json']['sha256']==source['members']['field/progress.json'] and
          rr['outputs'][source['endpoint']]['sha256']==source['endpoint_sha256'],
          'The setup failure or the accepted pre-existing endpoint changed')
    frame=json.loads((a.out/'phase_frame.json').read_bytes())
    labels,arrays=native(plan['geometry_capture'],a.grid_dir/'capture',a.grid_dir,frame)
    if a.verify_native_only:
        from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
        from free_shell_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        old=FreeShell(a.cache,16,128,24,12,.4,grid_dir=a.grid_dir)
        geom=TiledGeometry(Q151Geometry.from_cache(a.cache));old._geom=geom
        fine=shared_shell(old);install_material_columns(old,fine,geom,labels,arrays)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
        # The original M12 frame retained the parent M8 rows when the extra harmonics were appended.
        # Use its measured 1815-column matrix and the 12 new physical rows, as the original producer did.
        parent=json.loads(original.read_bytes())['partial'];old_run,pack=branch_archive(parent,a.grid_dir/'actual-budget')
        with pack as z:
            old_A=raw_arrays(z,old_run,'reference_arrays/A.npz')['values']
        row_difference=float(np.max(np.linalg.norm(A[:,:1815]-old_A,axis=1)/np.linalg.norm(old_A,axis=1)))
        registered_A=np.column_stack((old_A,A[:,1815:]))
        check(old_A.shape==(6,1815) and raw(old_A)==parent['target_frame_identity']['A_sha256']==frame['owner']['A']
              and row_difference<2e-10 and raw(registered_A)==frame['A']
              and all(raw(getattr(old.grid,k))==h for k,h in frame['owner']['grid'].items())
              and all(raw(fine.enrichment_coeff[k])==h for k,h in frame['owner']['coefficients'].items()),
              'Different material coordinates or original six upper constraints')
        save(a.out/'native_source_replay.json',dict(source=source,geometry_source=plan['geometry_capture'],
             verified=recovered,controls_shape=list(registered_A.shape),A_sha256=raw(registered_A),old_A_sha256=raw(old_A),
             original_cartesian_row_difference=row_difference,current_physical_rows_sha256=raw(A),
             current_physical_1815_prefix_sha256=raw(A[:,:1815]),
             native_chart=frame['owner']['grid'],direct_12_triangles=frame['owner']['coefficients'],
             new_equilibrium_solves=0,new_source_integrations=0))
        return 0
    caches=[]
    patch={}
    def captured(old,fine,geom,progress=None):
        # The physical producer has frozen and verified its six model modules before this chart hook.
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        import inspect
        declared=plan['frozen_model']
        frozen=Path(inspect.getfile(Experiment)).resolve().parent
        proof=loaded_sources(frozen,declared,(FreeShell,Contact,Experiment,Q151Geometry),[])
        check(proof['actual_files_match_signed'] and all('module:'+Path(k).stem in proof['files'] for k in declared),
              'Different live shell after the six-source binding')
        save(a.out/'loaded_frozen_implementations.json',dict(source=plan['frozen_source_commit'],
             recorded_failure=plan['previous_setup'],actual=proof))
        install_material_columns(old,fine,geom,labels,arrays)
        check(not patch,'Unexpected second chart registration')
        previous_init=StreamedShell.__init__
        def use_cache(stream,shell,spec,en,rule,angular,radial,cap,order,folder,cache_mib=0,tile_rings=2,guard=None):
            previous_init(stream,shell,spec,en,rule,angular,radial,cap,order,folder,0,tile_rings,guard)
            if cache_mib>0:
                caches.append(attach(stream,folder,cache_mib,dict(parent=source['endpoint_sha256'],
                    material=frame['owner']['coefficients'],source_order=order,source_angles=angular),stream.guard))
        patch.update(cls=StreamedShell,original=previous_init)
        StreamedShell.__init__=use_cache
        return dict(appended_order=labels[15:])
    base.build=captured
    previous=base.stationary_field;destination=a.out/'accepted_source_continuation.json'
    report=dict(scope='Actual 75-degree fixed/free M12 G5 budget endpoint and original enriched field operator.',
        source=source,producer_sha256=digest(__file__),optimizer_sha256=digest(finalizer.__file__),
        plan_sha256=a.plan_sha256,restored=recovered,geometry_source=plan['geometry_capture'],stage='restored signed actual field')
    save(destination,report)
    def resolve(folder,control,high,start,seed,origin,contract,guard,make_rule,old_face):
        p=json.loads((folder/'progress.json').read_bytes())
        check(contract==p['model_contract'] and p['origin']==origin and p['rule']=='g5t512' and
              (control.p.penalty,control.shell.size,control.W.shape)==(256.,1827,(1827,1821)),'Different accepted operator')
        with np.load(folder/p['file'],allow_pickle=False) as a0:
            x,d=a0['x'].copy(),a0['d'].copy();m=json.loads(a0['metadata'].item())
        check(digest(folder/p['file'])==p['state_sha256'] and raw(x)==p['x_sha256']==m['x_sha256'] and
              raw(d)==p['d_sha256']==m['d_sha256'] and m['origin']==origin and m['model_contract']==contract and
              m['observed']==p['observed'] and not np.any(d),'Different accepted displacement')
        has=bind(folder,control,high,x,d) is not None
        check(has and latest['endpoint_sha256']==p['state_sha256'] and latest['x_sha256']==raw(x) and
              latest['d_sha256']==raw(d) and digest(state_path(folder,x,d))==latest['optimizer_sha256'] and
              raw(high.values[raw(x)][1])==latest['physical_shell_gradient_sha256'],'Different latest physical gradient or state')
        t=high.traversals;actual=control.read(high,x,d);record=p['observed'];obs=actual[2]
        check(high.traversals==t,'Missing actual source energy/gradient at the measured state')
        scalars=('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','amplitude_ratio','projected_C_mm','projected_S_mm')
        check(obs['operator_identity']==record['operator_identity'] and obs['proper_pose'] and obs['constraint_residual']<1e-7 and
              np.allclose([obs[k] for k in scalars],[record[k] for k in scalars],rtol=3e-7,atol=3e-9) and
              np.allclose(obs['finger_N'],record['finger_N'],rtol=2e-7,atol=2e-8) and
              np.isclose(obs['projected_inf'],record['projected_inf'],rtol=2e-7,atol=2e-8) and
              np.isclose(obs['projected_l2'],record['projected_l2'],rtol=2e-7,atol=2e-8),
              'Original G5 quantities, force, or complete residual did not replay at its accepted point')
        report.update(stage='replayed accepted point',start=obs,original_pointer_sha256=digest(folder/'progress.json'),
            restored_optimizer=has,initial_full_G5_traversals=high.traversals-t,saved_initial_shell_gradient_sha256=recovered['initial_shell_gradient'])
        save(destination,report)
        # On this continuation the original solver starts its current tangent at this archived field.
        old_snapshot=finalizer.snapshot
        def trace_snapshot(out,xx,dd,*args):
            if not state_path(out,xx,dd).exists():write(out,control,high,xx,dd,[],4.)
            result=old_snapshot(out,xx,dd,*args)
            report.update(stage="accepted current-tangent G5 field",last=args[-1]);save(destination,report)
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
    try:return base.run(a)
    finally:
        if patch:patch['cls'].__init__=patch['original']
        if caches:save(a.out/'fixed_source_cache.json',dict(caches=caches))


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
