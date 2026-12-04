"""Refine the shell source angles at the measured spring-held H040 270-degree field."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import traceback

os.environ.update(OPENBLAS_CORETYPE='Zen',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',
                  MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1',
                  NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
import numpy as np
from contact_H040_pressure1024_measured_4f20805d import receive,checked,digest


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
            if name in ('angular_summary.json','initial1024.json') or (
                    k.parts[0] in ('field','initial') and k.suffix in ('.json','.npz')):
                out=a.out/k;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(member(archive,run,name))


def run(a):
    import contact_H040_M16_pressure_footprint_correct_4f20805d as producer
    import contact_pressure_phase_stationary_4f20805d as original
    from contact_H040_pressure1024_correct_4f20805d import stationary_field
    from contact_F15_30deg_fine_4f20805d import BASE,raw,save
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    checked(digest(a.plan)==a.plan_sha256,'Wrong angular continuation')
    q=json.loads(a.plan.read_bytes());parent=q['parent']
    for k,h in q['implementations'].items():checked(digest(BASE/'scripts'/k)==h,'Different implementation '+k)
    native=BASE/q['assembly_plan']
    checked(digest(native)==q['assembly_plan_sha256'],'Different pressure or phase registration')
    assembly=a.grid_dir/'pressure_assembly';assembly.mkdir(exist_ok=True,parents=True)
    a.out.mkdir(exist_ok=True,parents=True)
    rr,archive=branch_archive(parent,a.grid_dir/'source146')
    with archive as z:doc,x,d,fields,t,p,s=receive(parent,rr,z,assembly)
    save(a.out/'previous_measured_512.json',doc)
    checked(s['plan']==q['assembly_plan_sha256'] and s['producer']==digest(Path(producer.__file__)),
            'Different source of the 512 terminal')
    owner=[a.plan_sha256,digest(Path(__file__)),t['endpoint_sha256']]
    restore(a,owner)
    path=a.out/'angular_summary.json';report=json.loads(path.read_bytes()) if path.exists() else dict(owner=owner,stage='verified 512 endpoint')
    checked(report['owner']==owner,'Different existing numerical record');save(path,report)
    def dispatch(old_folder,ctrl,old,embedded,seed,origin,contract,guard,make_rule,prior_face,old_axes):
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        checked(ctrl.W.shape==(2439,2433) and ctrl.soft and ctrl.stiffness==1 and contract==p['model_contract'] and
                old.name=='g5t512' and origin==t['origin'] and ctrl.operator_identity==t['operator'] and
                old_axes==[(3,512,16),(5,256,32)],'Changed fixture or original 2435-coordinate frame')
        f=t['final'];details=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
        old.bind_signed(x,1000*f['shell_J'],fields['shell_gradient'],{k:f[k] for k in details})
        reads=old.traversals;v=ctrl.read(old,x,d)
        checked(old.traversals==reads and np.allclose(v[1],fields['projected_total'],rtol=2e-7,atol=2e-8) and
                all(np.allclose(v[2][k],f[k],rtol=2e-7,atol=2e-8) for k in ('finger_N','contact_J','finger_J',
                    'total_potential_J','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','projected_inf','projected_l2')),
                'The measured gradient, energy or two-finger state did not replay')
        target=dict(physical_parent=contract,endpoint=t['endpoint_sha256'],source='g5t1024',registration=a.plan_sha256,
                    old_operator=t['operator'],source_axes=['g3t1024','g5t2048'])
        fresh=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,
                        sha256(json.dumps(target,sort_keys=True).encode()).hexdigest())
        high=make_rule(5,1024,32,1.)
        stats=attach(high.stream,a.grid_dir,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        initial=a.out/'initial1024.json';idir=a.out/'initial';idir.mkdir(exist_ok=True)
        try:
            if initial.exists():
                iv=json.loads(initial.read_bytes());ref=iv['material_gradient'];gpath=idir/ref['path'];ob=iv['measured']
                checked(iv['owner']==target and ob['x_sha256']==raw(x) and ob['d_sha256']==raw(d) and
                        digest(gpath)==ref['npz_sha256'],'Different saved 1024 seed')
                with np.load(gpath,allow_pickle=False) as z:g=z['values'].copy()
                checked(g.shape==x.shape and raw(g)==ref['raw_sha256'],'Different saved material gradient')
                high.bind_signed(x,1000*ob['shell_J'],g,{k:ob[k] for k in details})
            start=fresh.read(high,x,d);ob=start[2]
            checked(np.allclose(ob['finger_N'],f['finger_N'],rtol=2e-7,atol=2e-8) and ob['proper_pose'] and
                    ob['constraint_residual']<1e-7,'Unexpected change in the pose or finger contact')
            if not initial.exists():
                arrays=preserve_arrays(idir,dict(shell_gradient=high(x)[1]))
                save(initial,dict(owner=target,measured=ob,material_gradient=arrays['shell_gradient']))
            report.update(initial_1024=ob,initial_pass=fresh.allowed(ob),parent_512=f,actual_origin=origin,
                          old_256_residual=t['source_axes']['g5t256']['actual']['projected_inf']);save(path,report)
            new_origin=dict(origin,source_endpoint=t['endpoint_sha256'],source_operator=t['operator'])
            result=stationary_field(a.out/'field',fresh,high,start,(x,d),new_origin,target,guard,make_rule,
                                    t['face'],[(3,1024,16),(5,2048,32)])
            report.update(stage=result['stage'],terminal_sha256=digest(a.out/'field/terminal.json'),final=result['final'],
                          same_xd=(result['final']['x_sha256']==raw(x) and result['final']['d_sha256']==raw(d)),
                          angular_quantities_512_to_1024=compare_values(f,result['final']))
            if 'face' in result:
                report.update(angular_face_512_to_1024=difference(t['face']['envelope'],result['face']['envelope']),
                              matched_grid=result['face']['grid'],new_source_axes={k:dict(stationary=v['stationary'],
                              residual_inf=v['actual']['projected_inf']) for k,v in result['source_axes'].items()})
            report.update(spectrum_head=result.get('spectrum_head'),classification=result.get('effective_classification'));save(path,report)
        finally:
            save(a.out/'fixed_tile_stats.json',stats);high.stream.close()
        # The producer's scratch directory preserves its original 512-terminal ownership.
        old_folder.mkdir(parents=True,exist_ok=True);save(old_folder/'terminal.json',t)
        return t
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
