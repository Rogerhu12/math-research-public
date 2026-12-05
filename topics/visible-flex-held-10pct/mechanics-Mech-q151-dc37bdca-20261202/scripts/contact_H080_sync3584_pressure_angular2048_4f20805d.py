"""Refine the shell source angles at the measured fixed synchronous H080 returning 310-degree field."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import traceback

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_H080_sync3584_pressure_measured_4f20805d import receive,checked,digest


def restore(a,owner):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    checked(digest(a.resume)==a.resume_sha256,'Different continuation registration')
    run,pack=branch_archive(json.loads(a.resume.read_bytes()),a.grid_dir/'later')
    with pack as archive:
        old=json.loads(member(archive,run,'angular_summary.json'))
        checked(old['owner']==owner and run['script_sha256']==digest(Path(__file__)),'Different angular checkpoint')
        for name in run['outputs']:
            k=Path(name)
            checked(not k.is_absolute() and '..' not in k.parts,'Invalid angular checkpoint path')
            if name in ('angular_summary.json','initial2048.json') or (
                    k.parts[0] in ('field','initial') and k.suffix in ('.json','.npz')):
                out=a.out/k;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(member(archive,run,name))


def run(a):
    import contact_H080_sync_return310_M24_pressure36_4f20805d as producer
    import contact_H080_sync_pressure36_stationary_4f20805d as original
    from contact_H080_sync3584_pressure_angular2048_correct_4f20805d import stationary_field
    from contact_H080_sync3584_source1024_measured_4f20805d import measured
    from contact_F15_30deg_fine_4f20805d import BASE,raw,save
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    checked(digest(a.plan)==a.plan_sha256,'Wrong angular continuation')
    q=json.loads(a.plan.read_bytes());parent=q['frame_parent']
    for k,h in q['implementations'].items():checked(digest(BASE/'scripts'/k)==h,'Different implementation '+k)
    native=BASE/q['assembly_plan']
    checked(digest(native)==q['assembly_plan_sha256'],'Different pressure or phase registration')
    assembly=a.grid_dir/'pressure_assembly';assembly.mkdir(exist_ok=True,parents=True)
    a.out.mkdir(exist_ok=True,parents=True)
    rr,archive=branch_archive(parent,a.grid_dir/'source158')
    with archive as z:doc,_,_,_,frame_t,frame_p,s=receive(parent,rr,z,assembly)
    r2,z2=branch_archive(q['angular_parent'],a.grid_dir/'source168')
    with z2:x,d,fields,t,p,g2048,obs2048=measured(q['angular_parent'],r2,z2)
    checked(p['model_contract']['physical_parent']==frame_p['model_contract'] and
            p['model_contract']['old_operator']==frame_t['operator'] and p['model_contract']['endpoint']==frame_t['endpoint_sha256'],
            'Different retained pressure frame or original 512 endpoint')
    checked(s['plan']==q['assembly_plan_sha256'] and s['producer']==digest(Path(producer.__file__)),
            'Different source of the 512 terminal')
    owner=[a.plan_sha256,digest(Path(__file__)),t['endpoint_sha256']]
    restore(a,owner)
    path=a.out/'angular_summary.json';report=json.loads(path.read_bytes()) if path.exists() else dict(owner=owner,stage='verified 1024 endpoint')
    checked(report['owner']==owner,'Different existing numerical record');save(path,report)
    def dispatch(old_folder,ctrl,old,embedded,seed,origin,contract,guard,make_rule,prior_face,old_axes):
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        checked(ctrl.W.shape==(3591,3584) and ctrl.A.shape==(7,3591) and not ctrl.soft and ctrl.p.end=='sync' and not np.any(d) and contract==frame_p['model_contract'] and
                old.name=='g5t512' and origin==frame_t['origin'] and ctrl.operator_identity==frame_t['operator'] and
                old_axes==[(3,512,16),(5,256,32)],'Changed fixture or original seven-control 3584-coordinate frame')
        f=t['final'];details=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
        previous_ctrl=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,
                            sha256(json.dumps(p['model_contract'],sort_keys=True).encode()).hexdigest())
        checked(previous_ctrl.operator_identity==t['operator'], 'Different 1024 held operator')
        previous_rule=make_rule(5,1024,32,0.)
        try:
            previous_rule.bind_signed(x,1000*f['shell_J'],fields['shell_gradient'],{k:f[k] for k in details})
            before=previous_rule.traversals
            v=previous_ctrl.read(previous_rule,x,d)
            checked(previous_rule.traversals==before and np.allclose(v[1],fields['projected_total'],rtol=2e-7,atol=2e-8) and
                    all(np.allclose(v[2][k],f[k],rtol=2e-7,atol=2e-8) for k in ('finger_N','contact_J','finger_J',
                       'total_potential_J','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','projected_inf','projected_l2')),
                    'Different actual 1024 field or two-pad load')
        finally:
            previous_rule.stream.close()
        target=dict(physical_parent=contract,endpoint=t['endpoint_sha256'],source='g5t2048',registration=a.plan_sha256,
                    old_operator=t['operator'],source_axes=['g3t2048','g5t4096'])
        fresh=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,
                        sha256(json.dumps(target,sort_keys=True).encode()).hexdigest())
        fresh.refine_contact_switch=True
        high=make_rule(5,2048,32,1.)
        stats=attach(high.stream,a.grid_dir,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        initial=a.out/'initial2048.json';idir=a.out/'initial';idir.mkdir(exist_ok=True)
        try:
            high.bind_signed(x,1000*obs2048['shell_J'],g2048,{k:obs2048[k] for k in details})
            before=high.traversals
            start=fresh.read(high,x,d);ob=start[2]
            expected=fresh.W.T@(g2048+fields['contact_gradient'])
            checked(high.traversals==before and np.allclose(start[1],expected,rtol=2e-7,atol=2e-8) and
                    all(np.allclose(ob[k],obs2048[k],rtol=2e-7,atol=2e-8) for k in ('finger_N','contact_J',
                       'upper_drive_torque_Nm','lower_drive_torque_Nm','total_potential_J','projected_inf','projected_l2'))
                    and ob['proper_pose'] and ob['constraint_residual']<1e-7,'Different original 2048 derivative or pad reaction')
            if not initial.exists():
                arrays=preserve_arrays(idir,dict(shell_gradient=high(x)[1]))
                save(initial,dict(owner=target,measured=ob,material_gradient=arrays['shell_gradient']))
            report.update(initial_2048=ob,initial_pass=fresh.allowed(ob),parent_1024=f,actual_origin=origin,
                          old_2048_residual=obs2048['projected_inf']);save(path,report)
            new_origin=dict(t['origin'],source_endpoint=t['endpoint_sha256'],source_operator=t['operator'])
            result=stationary_field(a.out/'field',fresh,high,start,(x,d),new_origin,target,guard,make_rule,
                                    t['face'],[(3,2048,16),(5,4096,32)])
            report.update(stage=result['stage'],terminal_sha256=digest(a.out/'field/terminal.json'),final=result['final'],
                          same_xd=(result['final']['x_sha256']==raw(x) and result['final']['d_sha256']==raw(d)),
                          angular_quantities_1024_to_2048=compare_values(f,result['final']))
            if 'face' in result:
                report.update(angular_face_1024_to_2048=difference(t['face']['envelope'],result['face']['envelope']),
                              matched_grid=result['face']['grid'],new_source_axes={k:dict(stationary=v['stationary'],
                              residual_inf=v['actual']['projected_inf']) for k,v in result['source_axes'].items()})
            report.update(spectrum_head=result.get('spectrum_head'),classification=result.get('effective_classification'));save(path,report)
        finally:
            save(a.out/'fixed_tile_stats.json',stats);high.stream.close()
        # The producer's scratch directory preserves its original 512-terminal ownership.
        old_folder.mkdir(parents=True,exist_ok=True);save(old_folder/'terminal.json',frame_t)
        return frame_t
    previous=original.stationary_field;original.stationary_field=dispatch
    args=argparse.Namespace(plan=native,plan_sha256=q['assembly_plan_sha256'],read_parent_only=False,
        grid_dir=a.grid_dir,cache=a.cache,out=assembly,tile_rings=a.tile_rings,minutes=a.minutes,
        kernel_cache_mib=0.,resume=None,resume_sha256=None)
    try:producer.run(args)
    finally:original.stationary_field=previous
    return 0 if report['stage']=='complete' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256');parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.);parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Incomplete continuation registration')
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        (a.out/'failure_small.json').write_text(json.dumps(dict(type=type(exc).__name__,message=str(exc),
                    traceback=traceback.format_exc()[-4200:]),indent=2)+'\n')
        raise
