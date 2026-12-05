"""Continue the compliant outgoing 295-degree K36 shell at its measured membrane-window equilibrium."""
import argparse
from hashlib import sha256
import inspect
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import traceback

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save

MATERIAL=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
OBSERVED=('shell_J','total_potential_J','projected_inf','projected_l2','finger_N','finger_travel_mm',
          'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')


def read_parent(a,q):
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    reg=q['parent'];run,pack=branch_archive(reg,a.grid_dir/'completed512')
    with pack as z:
        check(run['script_sha256']==q['assembly_sha256'] and run['solver_step']=='success' and
              run['job']['args']==q['previous_args'],'Different 512-source producer')
        for name,h in q['registered_members'].items():
            check(run['outputs'][name]['sha256']==h,'Different parent member '+name)
        doc=lambda name:json.loads(member(z,run,name))
        summary=doc('pressure_summary.json');t=doc('field/terminal.json');ptr=doc('field/progress.json')
        spectrum=doc('field/spectrum.json');frame=summary['frame'];obs=t['final']
        check(summary['plan']==q['assembly_plan_sha256'] and summary['producer']==q['assembly_sha256'] and
              summary['stage']==t['stage']=='complete' and summary['terminal_sha256']==run['outputs']['field/terminal.json']['sha256'] and
              ptr['model_contract']==frame and ptr['origin']==t['origin']==summary['anchor'] and
              ptr['observed']==obs==summary['final'] and ptr['file']==t['endpoint'] and
              t['endpoint_sha256']==ptr['state_sha256']==q['endpoint_sha256'] and
              t['origin']['index']==59 and (t['origin']['theta_deg'],t['origin']['h_mm'],t['origin']['direction'])==(295.,.2,'increasing') and
              (frame['physical'],frame['allowed_shell'],frame['spring_coordinates'])==(1935,1929,2) and len(frame['patches'])==4 and
              spectrum['owner']==[obs['x_sha256'],obs['d_sha256'],t['operator']] and
              spectrum['spectrum']['dimension']==len(spectrum['spectrum']['sorted_eigenvalues'])==1931 and
              spectrum['spectrum']['classification']==t['effective_classification']=='resolved_positive' and
              t['spectrum_sha256']==run['outputs']['field/spectrum.json']['sha256'] and
              ptr['rule']==obs['source_rule']=='g5t512' and t['source_axes']['g3t512']['stationary'] and
              not t['source_axes']['g5t256']['stationary'] and t['face']['grid']==[48,512],'Wrong measured terminal state or rule')
        state='field/'+t['endpoint']
        with np.load(BytesIO(member(z,run,state)),allow_pickle=False) as zstate:
            x=zstate['x'].copy();d=zstate['d'].copy();meta=json.loads(zstate['metadata'].item())
        check(x.shape==(1935,) and d.shape==(2,) and np.array_equal(d,obs['finger_travel_mm']) and
              raw(x)==ptr['x_sha256']==q['x_sha256'] and raw(d)==ptr['d_sha256']==q['d_sha256'] and
              meta['observed']==obs and meta['rule']==ptr['rule'] and meta['model_contract']==frame,
              'Different measured coordinates or saved control')
        terms={}
        for key,sh in [('shell_gradient',(1935,)),('contact_gradient',(1935,)),('contact_travel_gradient',(2,)),
                       ('spring_gradient',(2,)),('projected_total',(1931,))]:
            ref=t['gradient_arrays'][key];name='field/'+ref['path']
            check(run['outputs'][name]['sha256']==ref['npz_sha256'],'Different derivative file '+key)
            with np.load(BytesIO(member(z,run,name)),allow_pickle=False) as part:
                g=part['values'].copy()
            check(g.shape==sh and raw(g)==ref['raw_sha256'],'Different measured derivative '+key)
            terms[key]=g
        original=a.grid_dir/'frame512';original.mkdir(parents=True,exist_ok=True)
        for root,keys in [('screen',{'g','gram','source_map'}),('reference',{'cross','small','local','top'})]:
            index=root+'/identity.json';rec=doc(index)
            check(set(rec['arrays'])==keys and rec['owner']['origin']==summary['anchor']['endpoint_sha256'] and
                  rec['owner']['patches']==frame['patches'] and rec['owner']['plan']==q['assembly_plan_sha256'],
                  'Different parent screen or native border')
            for leaf in [index,*[root+'/'+ref['path'] for ref in rec['arrays'].values()]]:
                target=original/leaf;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(member(z,run,leaf))
    return original,x,d,terms,t,frame


def restore(a,owner):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    check(digest(a.resume)==a.resume_sha256,'Different restart registration')
    run,pack=branch_archive(json.loads(a.resume.read_bytes()),a.grid_dir/'restart')
    with pack as z:
        summary=json.loads(member(z,run,'angular_summary.json'))
        check(summary['owner']==owner and run['script_sha256']==digest(Path(__file__)),'Different 1024 continuation')
        for name in run['outputs']:
            path=Path(name)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid archive member')
            if name=='angular_summary.json' or (path.parts[0]=='field' and path.suffix in ('.npz','.json')):
                target=a.out/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(member(z,run,name))


def run(a):
    import contact_H020_K36_membrane_extrema_72_4f20805d as source
    import contact_H020_K36_membrane_stationary_4f20805d as method
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    from contact_held_grid_from_terminal_4f20805d import difference
    from contact_held_peak_material_locations_4f20805d import read_locations
    from contact_held_private_tile_transport_4f20805d import attach
    from contact_measured_force_phase_continue_4f20805d import save_gradient
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different continuation registration')
    q=json.loads(a.plan.read_bytes());original=BASE/q['assembly_plan']
    check(digest(original)==q['assembly_plan_sha256'] and digest(source.__file__)==q['assembly_sha256'] and
          all(digest(BASE/'scripts'/s)==h for s,h in q['implementations'].items()),'Different frozen implementation')
    folder,x,d,terms,t,frame=read_parent(a,q)
    native=method.stationary_field
    body=inspect.getsource(native);source_labels="('g5t512','g5t4096','g5t8192')"
    check(body.count(source_labels)==1,'Different permitted angular source declaration')
    namespace=dict(native.__globals__)
    exec(compile(body.replace(source_labels,"('g5t1024',)"),str(Path(__file__).resolve())+'::same_stationary_field','exec'),namespace)
    solve=namespace['stationary_field']
    owner=[a.plan_sha256,digest(Path(__file__)),t['endpoint_sha256']];restore(a,owner)
    path=a.out/'angular_summary.json'
    out=json.loads(path.read_bytes()) if path.exists() else dict(owner=owner,stage='restored 512 equilibrium')
    check(out['owner']==owner,'Different 1024 continuation owner');save(path,out)
    class PointProcessed(Exception):pass
    def dispatch(old_folder,ctrl,low,old_start,seed,origin,contract,guard,make,earlier_face,axes):
        check(contract==frame and ctrl.operator_identity==t['operator'] and origin==t['origin'] and
              ctrl.W.shape==(1935,1929) and ctrl.p.end=='free' and ctrl.soft and ctrl.stiffness==1 and
              low.name=='g5t512' and axes==[(3,512,16),(5,256,32)] and ctrl.p.penalty==128 and
              all(np.allclose(old_start[2][k],t['initial'][k],rtol=2e-7,atol=2e-8) for k in OBSERVED),
              'Changed assembled original frame, contact or embedded virtual work')
        f=t['final'];before=low.traversals;low.bind_signed(x,1000*f['shell_J'],terms['shell_gradient'],{k:f[k] for k in MATERIAL})
        replay=ctrl.read(low,x,d);_,gc,gd,_,physical=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        check(low.traversals==before and ctrl.allowed(replay[2]) and
              np.allclose(terms['projected_total'],replay[1],rtol=2e-7,atol=2e-8) and
              np.allclose(terms['contact_gradient'],gc,rtol=2e-7,atol=2e-8) and
              np.allclose(terms['contact_travel_gradient'],gd,rtol=2e-7,atol=2e-8) and
              np.array_equal(terms['spring_gradient'],ctrl.stiffness*d) and
              [v['active_nodes'] for v in t['hand']['fingers']]==[v['active_nodes'] for v in physical['fingers']] and
              all(np.allclose(replay[2][k],f[k],rtol=2e-7,atol=2e-8) for k in OBSERVED),
              'Different actual 512 shell gradient, pose, reactions or spring lengths')
        new_contract=dict(parent=contract,source='g5t1024',source_endpoint=t['endpoint_sha256'],prior_operator=t['operator'],plan=a.plan_sha256)
        fresh=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,sha256(json.dumps(new_contract,sort_keys=True).encode()).hexdigest())
        hi=make(5,1024,32,0.);stats=attach(hi.stream,a.grid_dir,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        try:
            # Save the new rule's first source traversal independently of any subsequent accepted trial.
            seed_folder=a.out/'field'/'seed';seed_folder.mkdir(parents=True,exist_ok=True)
            seed_file=seed_folder/('saved_g5_'+raw(x)+'.npz')
            if seed_file.exists():
                with np.load(seed_file,allow_pickle=False) as payload:
                    g=payload['gradient'].copy();m=json.loads(payload['metadata'].item())
                check(m['owner']==fresh.operator_identity and m['x']==raw(x) and raw(g)==m['g'] and g.shape==(1935,),
                      'Different saved initial 1024 source')
                hi.bind_signed(x,m['Nmm'],g,m['material'])
            start=fresh.read(hi,x,d)
            if not seed_file.exists():
                u,g,m=hi.values[raw(x)]
                save_gradient(seed_folder,x,u,g,m,fresh.operator_identity)
            out.update(parent_512=f,original_512_traversals=low.traversals-before,initial_1024=start[2],
                       initial_source_gradient_sha256=raw(hi.values[raw(x)][1]),initial_source_traversals=hi.traversals)
            save(path,out)
            target_origin=dict(origin,source_endpoint=t['endpoint_sha256'],source_operator=t['operator'])
            result=solve(a.out/'field',fresh,hi,start,(x,d),target_origin,new_contract,guard,make,t['face'],[(3,1024,16),(5,2048,32)])
            out.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(a.out/'field/terminal.json'),
                       endpoint=result['endpoint'],endpoint_sha256=result['endpoint_sha256'],
                       held_changes_512_to_1024=compare_values(f,result['final']))
            if 'face' in result:
                out.update(matched_grid=result['face']['grid'],face_changes_512_to_1024=difference(t['face']['envelope'],result['face']['envelope']),
                           independent_sources={k:dict(stationary=v['stationary'],observed=v['actual']) for k,v in result['source_axes'].items()})
                with np.load(a.out/'field'/result['endpoint'],allow_pickle=False) as member:
                    last=member['x'].copy()
                check(raw(last)==result['final']['x_sha256'],'Different material locations endpoint')
                out['material_locations']=read_locations(ctrl.shell,last,result['face']['coordinates'],result['hand']['fingers'],raw(last))
            out['spectrum_head']=result.get('spectrum_head');out['classification']=result.get('effective_classification');save(path,out)
        finally:
            if stats is not None:save(a.out/'kernel_statistics.json',stats)
            hi.stream.close()
        raise PointProcessed()
    old=method.stationary_field;method.stationary_field=dispatch
    args=argparse.Namespace(plan=original,plan_sha256=q['assembly_plan_sha256'],grid_dir=a.grid_dir/'prior_model',
            cache=a.cache,out=folder,tile_rings=a.tile_rings,minutes=a.minutes,kernel_cache_mib=0.,resume=None,resume_sha256=None)
    try:
        try:source.run(args)
        except PointProcessed:pass
        else:raise ValueError('Original source did not restore its material field')
    finally:method.stationary_field=old
    return 0 if out['stage']=='complete' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256');parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.);parser.add_argument('--tile-rings',type=int,default=4)
    params=parser.parse_args()
    if bool(params.resume)!=bool(params.resume_sha256):parser.error('Incomplete restart registration')
    try:status=run(params)
    except Exception as exc:
        params.out.mkdir(parents=True,exist_ok=True)
        save(params.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-4500:]))
        raise
    sys.exit(status)
