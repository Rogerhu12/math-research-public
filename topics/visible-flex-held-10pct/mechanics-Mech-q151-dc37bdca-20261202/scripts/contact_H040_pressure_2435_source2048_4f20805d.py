"""Continue the soft 0.4 mm outgoing 270-degree shell from the completed 1024-angle point."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import traceback

os.environ.update(OPENBLAS_CORETYPE='Zen', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
                  MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1',
                  NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
import numpy as np
from contact_H040_pressure1024_measured_4f20805d import checked, digest


def read_parent(q, rr, archive, assembly):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_path_inputs_4f20805d import member
    checked((rr['run_id'], rr['case'], rr['source_sha'], rr['script_sha256'], rr['solver_step']) ==
            (q['run'], q['case'], q['source_sha'], q['producer_sha256'], 'success') and
            rr['job']['args'] == q['args'], 'Different 1024-angle producer')
    for key, h in q['members'].items():
        checked(rr['outputs'][key]['sha256']==h, 'Different registered member '+key)
    def doc(key):
        return json.loads(member(archive, rr, key))
    terminal=doc('field/terminal.json')
    ptr=doc('field/progress.json')
    prior=doc('angular_summary.json')
    spec=doc('field/spectrum.json')
    state='field/'+ptr['file']
    checked(terminal['stage']==prior['stage']=='complete' and terminal['final']==ptr['observed']==prior['final'] and
            state=='field/'+terminal['endpoint'] and ptr['state_sha256']==terminal['endpoint_sha256']==rr['outputs'][state]['sha256'] and
            prior['terminal_sha256']==rr['outputs']['field/terminal.json']['sha256'] and
            terminal['spectrum_sha256']==rr['outputs']['field/spectrum.json']['sha256'], 'Different terminal state')
    with np.load(BytesIO(member(archive,rr,state)),allow_pickle=False) as data:
        x=data['x'].copy();d=data['d'].copy();meta=json.loads(data['metadata'].item())
    checked(x.shape==(2439,) and d.shape==(2,) and np.array_equal(d,terminal['final']['finger_travel_mm']) and
            meta['rule']==ptr['rule']=='g5t1024' and meta['model_contract']==ptr['model_contract'] and
            meta['origin']==ptr['origin']==terminal['origin'] and meta['observed']==ptr['observed'] and
            terminal['origin']['index']==54 and terminal['origin']['theta_deg']==270 and
            raw(x)==ptr['x_sha256']==q['x_sha256'] and raw(d)==ptr['d_sha256']==q['d_sha256'] and
            spec['owner']==[raw(x),raw(d),terminal['operator']] and
            len(spec['spectrum']['sorted_eigenvalues'])==terminal['full_allowed']==2435 and
            terminal['effective_classification']==q['parent_classification'], 'Different field, control or spectrum')
    def array(key,ref):
        blob=member(archive,rr,key)
        checked(sha256(blob).hexdigest()==ref['npz_sha256'], 'Changed derivative file '+key)
        with np.load(BytesIO(blob),allow_pickle=False) as data:
            value=data['values'].copy()
        checked(list(value.shape)==ref['shape'] and raw(value)==ref['raw_sha256'], 'Changed derivative '+key)
        return value
    terms={k:array('field/'+ref['path'],ref) for k,ref in terminal['gradient_arrays'].items()}
    axis=terminal['source_axes']['g5t2048'];obs=axis['actual'];ref=axis['shell_gradient']
    g=array('field/independent/g5t2048/'+ref['path'],ref)
    checked(raw(g)==q['initial_material_gradient_sha256'] and g.shape==x.shape and
            obs['x_sha256']==raw(x) and obs['d_sha256']==raw(d) and obs['source_rule']=='g5t2048' and
            obs['operator_identity']==terminal['operator'] and obs['projected_inf']==q['initial_projected_inf'],
            'Different independent 2048-angle read')
    # The old entry replays its own 512-point check with this stored source derivative.
    initial=doc('initial1024.json')
    for k in ('initial1024.json','initial/'+initial['material_gradient']['path']):
        dest=assembly/k;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(archive,rr,k))
    return x,d,terms,g,terminal,ptr,prior


def restore(a,owner):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    checked(digest(a.resume)==a.resume_sha256,'Different continuation registration')
    rr,pack=branch_archive(json.loads(a.resume.read_bytes()),a.grid_dir/'restart')
    with pack as archive:
        old=json.loads(member(archive,rr,'angular_summary.json'))
        checked(old['owner']==owner and rr['script_sha256']==digest(Path(__file__)),'Different source continuation')
        for name in rr['outputs']:
            k=Path(name)
            checked(not k.is_absolute() and '..' not in k.parts,'Invalid restart path')
            if name=='angular_summary.json' or (k.parts[0]=='field' and k.suffix in ('.npz','.json')):
                dest=a.out/k;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(archive,rr,name))


def run(a):
    import contact_H040_pressure_2435_source1024_4f20805d as producer
    import contact_H040_pressure1024_correct_4f20805d as old_method
    from contact_H040_pressure2048_correct_4f20805d import stationary_field
    from contact_F15_30deg_fine_4f20805d import raw,save,BASE
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    from contact_held_grid_from_terminal_4f20805d import difference
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    checked(digest(a.plan)==a.plan_sha256,'Different continuation plan')
    q=json.loads(a.plan.read_bytes());reg=q['parent'];oldplan=BASE/q['assembly_plan']
    checked(digest(oldplan)==q['assembly_plan_sha256'],'Original source plan changed')
    for k,h in q['implementations'].items():
        checked(digest(BASE/'scripts'/k)==h,'Changed implementation '+k)
    assembly=a.grid_dir/'source1024_replay';assembly.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    rr,pack=branch_archive(reg,a.grid_dir/'completed1024')
    with pack as archive:
        x,d,terms,source_g,t,ptr,prior=read_parent(reg,rr,archive,assembly)
    owner=[a.plan_sha256,digest(Path(__file__)),t['endpoint_sha256']]
    restore(a,owner);path=a.out/'angular_summary.json'
    report=json.loads(path.read_bytes()) if path.exists() else dict(owner=owner,stage='restored 1024 terminal')
    checked(report['owner']==owner,'Different existing continuation')
    save(path,report)
    def dispatch(old_folder,ctrl,low,original_start,seed,origin,contract,guard,make,earlier_face,axes):
        checked((ctrl.W.shape,ctrl.p.end,ctrl.soft,ctrl.stiffness)==((2439,2433),'free',True,1) and
                ctrl.operator_identity==t['operator'] and contract==ptr['model_contract'] and origin==t['origin'] and
                low.name=='g5t1024' and axes==[(3,1024,16),(5,2048,32)] and
                original_start[2]['x_sha256']==t['initial']['x_sha256'] and original_start[2]['d_sha256']==t['initial']['d_sha256'] and
                original_start[2]['operator_identity']==t['initial']['operator_identity'] and
                all(np.allclose(original_start[2][k],t['initial'][k],rtol=2e-7,atol=2e-8) for k in
                    ('total_potential_J','projected_inf','projected_l2','finger_N')) and prior['owner'][0]==q['assembly_plan_sha256'],
                'Original fixture or 1024 source changed')
        keys=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
        f=t['final']
        low.bind_signed(x,1000*f['shell_J'],terms['shell_gradient'],{k:f[k] for k in keys})
        previous=low.traversals
        v=ctrl.read(low,x,d)
        _,gc,gd,_,st=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        close=lambda aa,bb:np.allclose(aa,bb,rtol=2e-7,atol=2e-8)
        checked(low.traversals==previous and close(v[1],terms['projected_total']) and
                close(gc,terms['contact_gradient']) and close(gd,terms['contact_travel_gradient']) and
                np.array_equal(ctrl.stiffness*d,terms['spring_gradient']) and
                [a['active_nodes'] for a in st['fingers']]==[a['active_nodes'] for a in t['hand']['fingers']] and
                ctrl.allowed(v[2]) and t['face']['grid']==[48,512],'Loaded 1024 equilibrium did not replay')
        contract2048=dict(physical_parent=contract,endpoint=t['endpoint_sha256'],source='g5t2048',
                          registration=a.plan_sha256,old_operator=t['operator'],source_axes=['g3t2048','g5t4096'])
        fresh=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,
                         sha256(json.dumps(contract2048,sort_keys=True).encode()).hexdigest())
        rule=make(5,2048,32,1.)
        stats=attach(rule.stream,a.grid_dir,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        try:
            axis=t['source_axes']['g5t2048']['actual']
            rule.bind_signed(x,1000*axis['shell_J'],source_g,{k:axis[k] for k in keys})
            start=fresh.read(rule,x,d)
            projected=np.r_[ctrl.W.T@(source_g+gc),gd+ctrl.stiffness*d]
            checked(rule.traversals==0 and close(start[1],projected) and
                    all(close(start[2][k],axis[k]) for k in ('projected_inf','projected_l2','total_potential_J',
                         'contact_J','finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm')) and
                    start[2]['proper_pose'] and start[2]['constraint_residual']<1e-7,'Changed 2048 source or control')
            report.update(parent_1024=f,initial_2048=start[2],initial_full_shell_gradient_sha256=raw(source_g),
                          parent_classification=t['effective_classification'],initial_source_traversals=rule.traversals)
            save(path,report)
            neworigin=dict(origin,source_endpoint=t['endpoint_sha256'],source_operator=t['operator'])
            out=stationary_field(a.out/'field',fresh,rule,start,(x,d),neworigin,contract2048,guard,make,
                                 t['face'],[(3,2048,16),(5,4096,32)])
            report.update(stage=out['stage'],terminal_sha256=digest(a.out/'field/terminal.json'),final=out['final'],
                          angular_quantities_1024_to_2048=compare_values(f,out['final']))
            if 'face' in out:
                report.update(angular_face_1024_to_2048=difference(t['face']['envelope'],out['face']['envelope']),
                              matched_grid=out['face']['grid'],new_source_axes={k:dict(stationary=v['stationary'],
                              residual_inf=v['actual']['projected_inf']) for k,v in out['source_axes'].items()})
            report.update(spectrum_head=out.get('spectrum_head'),classification=out.get('effective_classification'))
            save(path,report)
        finally:
            save(a.out/'fixed_tile_stats.json',stats);rule.stream.close()
        old_folder.mkdir(parents=True,exist_ok=True);save(old_folder/'terminal.json',t)
        return t
    old=old_method.stationary_field;old_method.stationary_field=dispatch
    args=argparse.Namespace(plan=oldplan,plan_sha256=q['assembly_plan_sha256'],grid_dir=a.grid_dir/'prior_assembly',
        cache=a.cache,out=assembly,tile_rings=a.tile_rings,minutes=a.minutes,kernel_cache_mib=0.,
        resume=None,resume_sha256=None)
    try:producer.run(args)
    finally:old_method.stationary_field=old
    return 0 if report['stage']=='complete' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256');parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.);parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Incomplete continuation registration')
    try:
        code=run(a)
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        (a.out/'failure_small.json').write_text(json.dumps(dict(type=type(exc).__name__,message=str(exc),
                    traceback=traceback.format_exc()[-4200:]),indent=2)+'\n')
        raise
    finally:
        # The separate 75-degree measurement has its own field provenance and no authority over the 270-degree outcome.
        import subprocess
        import sys
        try:
            checked(digest(a.plan)==a.plan_sha256,'Different companion registration')
            cfg=json.loads(a.plan.read_bytes())['separate_face_read']
            base=Path(__file__).resolve().parents[1]
            script=base/cfg['script'];plan=base/cfg['plan']
            checked(digest(script)==cfg['script_sha256'] and digest(plan)==cfg['plan_sha256'],'Different surface reader')
            dest=a.out/'separate_fixed75_faces';dest.mkdir(exist_ok=True,parents=True)
            child=subprocess.run([sys.executable,str(script),'--plan',str(plan),'--plan-sha256',cfg['plan_sha256'],
                 '--cache',str(a.cache),'--grid-dir',str(a.grid_dir/'separate_fixed75_faces'),'--out',str(dest)],timeout=900)
            side=dict(completed=child.returncode==0,exit_code=child.returncode,plan=cfg['plan_sha256'])
        except Exception as err:
            side=dict(completed=False,error_type=type(err).__name__,message=str(err))
        try:
            (a.out/'separate_fixed75_face_status.json').write_text(json.dumps(side,indent=2)+'\n')
        except OSError:
            pass
    raise SystemExit(code)
