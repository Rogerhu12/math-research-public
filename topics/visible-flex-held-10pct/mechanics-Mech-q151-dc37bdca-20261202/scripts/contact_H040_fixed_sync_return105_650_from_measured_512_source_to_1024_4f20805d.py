"""Check the 1024-angle source and, when necessary, correct the original 650-coordinate return field."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H040_fixed_sync_return105_curvature_directions_at_two_measured_faces_4f20805d as original

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=original.BASE,original.check,original.digest,original.raw,original.save
retained=original.retained
TRANSLATE=original.TRUE_TRANSLATE


def original_data(a,p,folder):
    formal=retained.signed(p['receipt'])
    spec=p['archive']
    check(formal['archive']==spec and formal['physical_dimensions']==[651,657] and formal['allowed_dimensions']==[644,650]
          and formal['source']=='g5t512' and formal['face_grid']==[48,512] and
          formal['fixture']['index']==123,'Different signed field or original source')
    path=a.grid_dir/'accepted_650.zip'
    if not path.exists() or digest(path)!=spec['archive_sha256']:
        retained.received.transfer.archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Different accepted archive')
    with ZipFile(path) as z:
        def member(name):
            r=p['members'][name];data=z.read(name)
            check(len(data)==r['bytes'] and sha256(data).hexdigest()==r['sha256'],'Different original '+name)
            return data
        obs=json.loads(member('actual_105_principal_curvature_comparison.json'))
        t=json.loads(member('peak_field/terminal.json'));ptr=json.loads(member('peak_field/progress.json'))
        check(t['endpoint_sha256']==ptr['state_sha256']==formal['endpoint'] and t['final']==ptr['observed']==obs['current']==formal['current_response']
              and formal['physical_frame']==ptr['model_contract'] and obs['parent']==ptr['model_contract']['parent']
              and t['stage']=='real source field' and t['full_allowed']==650 and t['operator']==formal['operator']
              and obs['current_face']['coordinates']==formal['all_current_face_extrema'],'Different accepted return field')
        for section in ('new_material_work','new_natural_frame'):
            n=section+'/identity.json';body=member(n);doc=json.loads(body)
            check(doc['owner']==obs['parent'],'Different retained work or natural frame')
            dst=folder/section;dst.mkdir(parents=True,exist_ok=True);(dst/'identity.json').write_bytes(body)
            for dat in doc['arrays'].values():
                name=dat['path']
                check(not Path(name).is_absolute() and '..' not in Path(name).parts,'Different material member')
                data=member(section+'/'+name)
                check(sha256(data).hexdigest()==dat['npz_sha256'],'Different frame array')
                target=dst/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        for name in p['members']:
            if name.startswith('peak_field/source_comparisons/'):
                target=folder/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(member(name))
        name='peak_field/'+t['endpoint']
        check(p['members'][name]['sha256']==t['endpoint_sha256'],'Different original checkpoint')
        with np.load(BytesIO(member(name)),allow_pickle=False) as f:x,d=f['x'].copy(),f['d'].copy()
        check(x.shape==(657,) and d.shape==(2,) and not d.any() and
              (raw(x),raw(d))==(formal['x_sha256'],formal['d_sha256']),'Different 650-coordinate source displacement')
        force={}
        for key,ref in t['gradient_arrays'].items():
            name='peak_field/'+ref['path']
            check(p['members'][name]['sha256']==ref['npz_sha256'],'Different accepted force member')
            with np.load(BytesIO(member(name)),allow_pickle=False) as f:g=f['values'].copy()
            check(list(g.shape)==ref['shape'] and raw(g)==ref['raw_sha256'],'Different original force array')
            force[key]=g
    return obs,t,ptr,x,d,force


def signed_curvature(source):
    body=inspect.getsource(original.material_curvature)
    mark="    rows=face['coordinates']"
    check(body.count(mark)==1,'Different curvature construction')
    body=body.split(mark)[0]+"""    w=accepted['sites']
    check(len(old.patches)==4 and face['grid']==[48,512] and
          [face['coordinates'][name] for name in ('exterior_min','interior_max')]==[r['face'] for r in w['signed_sites']] and
          w['new_curvature_windows']==accepted['parent']['material_windows'] and old.patches[2:]==w['retained_surface_windows'],
          'Different measured material peaks')
    local=PrincipalWindows(w['new_curvature_windows'])
    sites=[r['face'] for r in w['signed_sites']]
    q=np.array([v['q'] for v in sites]);u=np.array([v['u_rad'] for v in sites])
    check(np.allclose(local.scalar_jets('shoulder',q,u,-1),w['paired_material_jets'],atol=2e-12,rtol=2e-12),
          'Different measured curvature direction')
    return local,w
"""
    env=dict(original.material_curvature.__globals__,accepted=source)
    exec(compile(body,str(HERE)+'::signed_curvature','exec'),env)
    return env['material_curvature']


def original_corrector():
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    source=inspect.getsource(stationary_field)
    stop="    if terminal['stage']!='accepted source, independent rules and peaks':"
    shape="N==1863 and n==1857 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==8 and ctrl.shell.K==36 and ctrl.shell.h==.8"
    check(source.count(stop)==source.count(shape)==1,'Different original stationary solver')
    body=source.split(stop)[0]+'    return terminal\n'
    check(body.count("'g5t512'")==2,'Different source-checkpoint identity')
    body=body.replace(shape,"N==657 and n==650 and nf==0 and ctrl.p.end=='sync' and ctrl.shell.M==8 and ctrl.shell.K==12 and ctrl.shell.h==.4")
    env=dict(stationary_field.__globals__)
    exec(compile(body.replace("'g5t512'","'g5t1024'"),str(HERE)+'::source_1024','exec'),env)
    return env['stationary_field']


def compare(a,b):
    from contact_H040_strain_peak_material_windows_4f20805d import compare as cmp
    out={k:cmp(a[k],b[k],near_zero=k.endswith('_Nm')) for k in ('membrane_J','bending_J','shell_J','contact_J',
         'finger_J','total_potential_J','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
    out['finger_N']=[cmp(u,v) for u,v in zip(a['finger_N'],b['finger_N'],strict=True)]
    return out


def sample_faces(folder,ctrl,x,d,hand,source):
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_H040_strain_peak_material_windows_4f20805d import compare as cmp
    results={}
    for nt in (512,1024):
        name=folder/('measured_face_'+str(nt)+'.json')
        key=dict(operator=ctrl.operator_identity,x=raw(x),d=raw(d),grid=[48,nt],fingers=hand['fingers'])
        if name.is_file():
            item=json.loads(name.read_bytes())
            check(item['identity']==key,'Different archived face field')
            row=item['face']
        elif nt==512 and raw(x)==source['current']['x_sha256'] and raw(d)==source['current']['d_sha256']:
            row=source['current_face']
        else:
            level=read_level(ctrl.shell,[('loaded',123,{'fingers':hand['fingers']},x,d)],48,nt)[0]
            row=dict(grid=[48,nt],envelope=envelope(level),coordinates=level['extrema'])
        save(name,dict(identity=key,face=row));results[str(nt)]=row
    results['same_field_angular_difference']={k:cmp(results['512']['envelope'][k],results['1024']['envelope'][k])
        for k in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
    results['stationary_fields_common_grid']={k:cmp(source['current_face']['envelope'][k],results['512']['envelope'][k])
        for k in results['same_field_angular_difference']}
    return results


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different 650-coordinate source plan')
    p=retained.signed([str(a.plan),a.plan_sha256])
    check(digest(Path(original.__file__))==p['original_worker'][1],'Different original return-105 evaluator')
    parent=copy(a);parent.plan=BASE/p['original_plan'][0];parent.plan_sha256=p['original_plan'][1]
    parent.out=a.grid_dir/'retained650';parent.grid_dir=a.grid_dir/'retained650_build'
    parent.resume=None;parent.resume_sha256=None
    for path in (a.out,a.grid_dir,parent.out,parent.grid_dir):path.mkdir(exist_ok=True,parents=True)
    report,t,ptr,x0,d0,forces=original_data(a,p,parent.out)
    class Completed(Exception):pass
    stage={}
    def solve(unused_folder,ctrl,old,unused_start,unused_seed,origin,contract,guard,build,old_face):
        from contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d import restore
        from contact_source_fixed_tile_cache_4f20805d import attach
        check(contract==ptr['model_contract'] and raw(ctrl.W)==contract['W'] and raw(ctrl.A)==contract['A']
              and raw(ctrl.shell._reference)==contract['H0'] and ctrl.operator_identity==t['operator'] and
              old.name=='g5t512' and ctrl.W.shape==(657,650) and not ctrl.soft and t['origin']==origin,
              'Different reconstructed 650-coordinate frame or actuator')
        obs=t['final'];old.bind_signed(x0,1000*obs['shell_J'],forces['shell_gradient'],{k:obs[k] for k in original.prior.PARTS})
        check(np.allclose(ctrl.read(old,x0,d0)[1],forces['projected_total'],atol=2e-8,rtol=2e-7),
              'Different retained true force')
        FunctionType(restore.__code__,dict(restore.__globals__,HERE=HERE))(a,p)
        folder=a.out/'peak_field';folder.mkdir(exist_ok=True,parents=True)
        fine=build(5,1024,32,0.)
        check(fine.name=='g5t1024','Different next angular source')
        resultFile=a.out/'actual_650_field_512_to_1024.json'
        try:
            cache_dir=a.grid_dir/'new_angular_cache'
            cache_dir.mkdir(exist_ok=True,parents=True)
            attach(fine.stream,cache_dir,a.kernel_cache_mib,dict(plan=a.plan_sha256,operator=ctrl.operator_identity,
                   rule=fine.name,source_endpoint=t['endpoint_sha256']),guard)
            original_state=folder/'initial_1024_force.npz'
            identity=dict(endpoint=t['endpoint_sha256'],operator=t['operator'],x=raw(x0),d=raw(d0),
                          rule=fine.name,plan=a.plan_sha256)
            if original_state.exists():
                with np.load(original_state,allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());g=f['gradient'].copy()
                check(m['identity']==identity and g.shape==x0.shape and raw(g)==m['gradient'],'Different initial source force')
                fine.bind_signed(x0,m['Nmm'],g,m['parts'])
            first=ctrl.read(fine,x0,d0)
            u,g,parts=fine(x0)
            if not original_state.exists():
                name=original_state.with_suffix('.tmp')
                with name.open('wb') as file:
                    np.savez_compressed(file,gradient=g,metadata=json.dumps(dict(identity=identity,Nmm=u,
                                         parts=parts,gradient=raw(g)),sort_keys=True))
                name.replace(original_state)
            stage.update(stage='source at the accepted 650-coordinate field',parent=t['endpoint_sha256'],
                  input_x=raw(x0),input_d=raw(d0),operator=t['operator'],reference_512=obs,
                  initial_1024=first[2],initial_1024_allowed=bool(ctrl.allowed(first[2])),
                  initial_512_to_1024=compare(obs,first[2]),initial_source_member=digest(original_state))
            save(resultFile,stage)
            source_contract=dict(material=contract,source=fine.name,original_endpoint=t['endpoint_sha256'],rule_plan=a.plan_sha256)
            term=original_corrector()(folder,ctrl,fine,first,(x0,d0),origin,source_contract,guard,build,None)
            stage.update(stage=term['stage'],endpoint=term['endpoint_sha256'],corrected=term['final'])
            save(resultFile,stage)
            if term['stage']=='real source field':
                state=folder/term['endpoint']
                check(digest(state)==term['endpoint_sha256'],'Different corrected field')
                with np.load(state,allow_pickle=False) as f:x,d=f['x'].copy(),f['d'].copy()
                check((raw(x),raw(d))==(term['final']['x_sha256'],term['final']['d_sha256']),
                      'Different physical field for angular checks')
                coarse=ctrl.read(old,x,d)[2]
                faces=sample_faces(folder,ctrl,x,d,term['hand'],report)
                stage.update(stage='angular source and face comparisons received',current_512=coarse,
                    current_512_allowed=bool(ctrl.allowed(coarse)),current_512_to_1024=compare(coarse,term['final']),
                    stationary_fields_512_to_1024=compare(obs,term['final']),faces=faces,
                    material_field_moved=not np.array_equal(x,x0))
                save(resultFile,stage)
        finally:fine.stream.close()
        raise Completed()

    def select(fn,edits,**env):
        return solve if fn is original.retained.CORRECT else TRANSLATE(fn,edits,**env)
    try:
        with patch.object(original,'TRUE_TRANSLATE',select),patch.object(original,'material_curvature',signed_curvature(report)):
            original.run(parent)
    except Completed:pass
    return 0 if stage.get('stage')=='angular source and face comparisons received' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir','cache'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=268.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_return105_1024.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4200:]))
        raise
