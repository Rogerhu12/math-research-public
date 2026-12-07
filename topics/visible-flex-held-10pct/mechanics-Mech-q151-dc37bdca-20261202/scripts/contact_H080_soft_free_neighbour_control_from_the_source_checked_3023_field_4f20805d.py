"""Measure loading to 275 degrees or local unloading to 265 degrees from one accepted 270-degree field."""
import argparse
import csv
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

# Select the measured 16x128 material coordinates before NumPy dispatch is initialized.
DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    e=os.environ.copy();e.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],e)


from copy import copy
from hashlib import sha256
from io import BytesIO
import json
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d as parent

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=parent.BASE,parent.check,parent.digest,parent.raw,parent.save
import contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d as checked_sources
import contact_H080_soft_free270_G5_8192_angular_source_at_the_accepted_3023_field_4f20805d as angular_source

NEIGHBOUR_RULES=((3,4096,16),(5,8192,32))
NEXT=parent.next_space
TRANSLATE=parent.translated


def read_parent(a,p,target):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    source=p['physical_archive']
    job=parent.read_signed(p['archive_job'])
    check(job['script']==Path(p['archive_worker'][0]).name and p['archive_request'][1] in job['args']
          and source['archive_name']=='q151-extension-'+str(source['run_id'])+'-1-'+job['name'],
          'Different producing job or registered 270-degree physical plan')
    location=a.grid_dir/'completed_270.zip'
    transport.archive_download(source,location)
    check(location.stat().st_size==source['archive_bytes'] and digest(location)==source['archive_sha256'],
          'Different accepted 3023 field archive')
    with ZipFile(location) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate numerical archive member')
        def member(name):
            ref=p['members'][name]
            data=z.read(name)
            check(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'],'Different signed member '+name)
            return data
        report=json.loads(member('measured_free270_six_surface_curvature_directions.json'))
        terminal=json.loads(member('peak_field/terminal.json'))
        pointer=json.loads(member('peak_field/progress.json'))
        contract=pointer['model_contract']
        owner=contract['parent']
        check(report['stage']=='adjacent displacement space measured' and terminal['stage']=='real source field'
              and (report['allowed_dimensions'],report['physical_dimensions'])==([3017,3023],[3021,3027])
              and report['source']==owner and owner['plan']==p['parent_plan'][1]
              and contract['source']==owner['source']=='g5t4096' and report['current']==terminal['final']==pointer['observed']
              and report['endpoint']==terminal['endpoint_sha256']==pointer['state_sha256']
              and report['operator']==terminal['operator']==terminal['final']['operator_identity']
              and terminal['origin']['index']==54 and terminal['final']['projected_inf']<=2e-5,
              'Different accepted 270-degree equilibrium or frame')
        for key in ('new_material_work','new_natural_frame'):
            name=key+'/identity.json'
            data=member(name)
            identity=json.loads(data)
            check(identity['owner']==owner,'Different measured curvature frame')
            (target/key).mkdir(exist_ok=True,parents=True)
            (target/name).write_bytes(data)
            for spec in identity['arrays'].values():
                path=Path(spec['path'])
                check(not path.is_absolute() and '..' not in path.parts,'Unexpected local-frame path')
                data=member(key+'/'+path.as_posix())
                check(sha256(data).hexdigest()==spec['npz_sha256'],'Different natural or virtual-work block')
                dest=target/key/path
                dest.parent.mkdir(exist_ok=True,parents=True)
                dest.write_bytes(data)
        data=member('peak_field/'+terminal['endpoint'])
        check(sha256(data).hexdigest()==terminal['endpoint_sha256'],'Different parent state')
        with np.load(BytesIO(data),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
        obs=terminal['final']
        check(x.shape==(3027,) and d.shape==(2,) and (raw(x),raw(d))==(obs['x_sha256'],obs['d_sha256']),
              'Different two spring displacements or shell coefficients')
        forces={}
        dimensions={'shell_gradient':3027,'contact_gradient':3027,'projected_total':3023,
                    'spring_gradient':2,'contact_travel_gradient':2}
        check(set(terminal['gradient_arrays'])==set(dimensions),'Incomplete 270-degree force decomposition')
        for name,size in dimensions.items():
            ref=terminal['gradient_arrays'][name]
            data=member('peak_field/'+ref['path'])
            check(sha256(data).hexdigest()==ref['npz_sha256'],'Different force member')
            with np.load(BytesIO(data),allow_pickle=False) as f:
                v=f['values'].copy()
            check(v.shape==(size,) and np.isfinite(v).all() and raw(v)==ref['raw_sha256'],'Different archived force')
            forces[name]=v
    return report,terminal,contract,x,d,forces


def chronological_reference(a,p):
    path=BASE/p['coarse_csv'][0]
    check(digest(path)==p['coarse_csv'][1],'Changed original 145-state soft/free cycle')
    with path.open(encoding='utf-8',newline='') as stream:
        rows=list(csv.DictReader(stream))
    check(len(rows)==145 and len(p['coarse_endpoints'])==6,'Different original coarse cycle')
    selected={}
    for key,endpoint in p['coarse_endpoints'].items():
        i=int(key);row=rows[i]
        theta=5*(i if i<=72 else 144-i)
        check(float(row['index'])==i and float(row['theta_deg'])==theta and row['endpoint_sha256']==endpoint,
              'Changed original coarse control or endpoint')
        selected[key]=dict(index=i,theta_deg=theta,endpoint_sha256=endpoint,
            leg='loading' if i<72 else 'unloading after 360 degrees',
            observed=dict(finger_N=[float(row[k]) for k in ('opening_0_N','opening_1_N')]),
            **{k:float(row[k]) for k in ('upper_Nm','lower_Nm','total_Nm','amplitude_ratio',
               'membrane_J','bending_J','total_potential_J','middle_abs','exterior_abs','interior_abs')})
    return selected


def certified_parent(a,plan):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    check(plan['source_check_receipt'] is not None and plan['source_check_archive'] is not None,
          'The measured terminal sources and face grids have not been registered')
    prior=parent.read_signed(plan['actual_3023'])
    verification=parent.read_signed(plan['source_check_receipt'])
    cur=prior['last_current'];terminal=prior['terminal'];frame=cur['frame']
    primary=terminal['final'];face=prior['same_field_faces']['current_face']
    angular_request=parent.read_signed(plan['source_check_plan'])
    previous=parent.read_signed(angular_request['measured_terminal'])
    gate=parent.read_signed(plan['source_check_job'])
    arc=plan['source_check_archive']
    check(arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+gate['name'] and
          arc['run_id']==plan['source_check_run'] and arc['source_commit']==plan['source_check_commit'] and
          gate['script']==Path(plan['source_check_worker'][0]).name and
          gate['args'][:4]==['--plan','{task}/'+plan['source_check_plan'][0],'--plan-sha256',plan['source_check_plan'][1]] and
          (BASE/plan['source_check_worker'][0]).resolve()==Path(angular_source.__file__).resolve() and
          digest(Path(angular_source.__file__))==plan['source_check_worker'][1] and
          (BASE/angular_request['original_worker'][0]).resolve()==Path(checked_sources.__file__).resolve() and
          digest(Path(checked_sources.__file__))==angular_request['original_worker'][1] and
          parent.read_signed(angular_request['original_request'])['receipt']==plan['actual_3023'],
          'Different independent material and face-grid job')
    coarse=previous['independent_sources']['g5t2048']
    check(verification['previous_material_document']==angular_request['measured_terminal'] and
          verification['previous_g5t2048']==coarse and coarse['stationary'] is False and
          coarse['actual']['projected_inf']>2.e-5 and previous['archive']==prior['archive'] and
          verification['independent_sources']['g3t4096']==previous['independent_sources']['g3t4096'] and
          verification['face_grids']==previous['face_grids'], 'Different measured 2048 result, retained radial source or face grids')
    check(prior['stationarity'] and terminal['stage']=='real source field' and
          prior['entry']==plan['archive_worker'] and prior['request']==plan['archive_request'] and
          verification['archive']==prior['archive'] and verification['new_equilibria']==0 and
          verification['primary']==primary and verification['primary_force_arrays']==terminal['gradient_arrays'] and
          (verification['x'],verification['d'],verification['endpoint'],verification['operator'])==
          (cur['x'],cur['d'],cur['state_sha256'],primary['operator_identity']) and
          verification['face_grids']['48x512']==face and verification['all_sources_stationary'] is True and
          verification['primary_stationary'] is True and verification['new_controls']==0 and
          verification['new_rule']=='g5t8192' and verification['angular_pair']==['g5t4096','g5t8192'] and
          set(verification['independent_sources'])=={'g3t4096','g5t8192'},'Different accepted parent or independent-source evidence')
    location=a.grid_dir/'independent_270.zip'
    transport.archive_download(arc,location)
    check(location.stat().st_size==arc['archive_bytes'] and digest(location)==arc['archive_sha256'],
          'Different terminal-source archive')
    layers=('middle','exterior','interior')
    with ZipFile(location) as z:
        check(len(set(z.namelist()))==len(z.infolist()),'Duplicate source archive member')
        body=z.read(angular_source.REPORT)
        check(sha256(body).hexdigest()==plan['source_check_receipt'][1] and json.loads(body)==verification,
              'Different original terminal source result')
        for tag,record in verification['independent_sources'].items():
            obs=record['actual'];folder='peak_field/source_comparisons/'+tag+'/'
            check(record['stationary'] is True and record['completed']==record['tiles'] and
                  (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (cur['x'],cur['d'],primary['operator_identity'],tag) and
                  obs['proper_pose'] and obs['projected_inf']<=2.e-5 and obs['constraint_residual']<1.e-7 and
                  all(v['within_two_percent'] for v in record['comparison']['finger_N']),
                  'Unresolved parent force or changed independent material field')
            for quantity in ('membrane_J','bending_J','shell_J','contact_J','finger_J',
                             'total_potential_J','amplitude_ratio'):
                delta=record['comparison'][quantity]
                check(delta['parent']==primary[quantity] and delta['current']==obs[quantity] and
                      delta['within_two_percent'] is True, 'Unresolved parent material comparison: '+quantity)
            for name,size in (('shell_gradient',3027),('projected_total',3023)):
                ref=record['gradient_arrays'][name];data=z.read(folder+ref['path'])
                check(sha256(data).hexdigest()==ref['npz_sha256'],'Different independent force file')
                with np.load(BytesIO(data),allow_pickle=False) as bank:v=bank['values'].copy()
                check(v.shape==(size,) and raw(v)==ref['raw_sha256'],'Different parent force array')
            for layer in layers:
                def maximum(row):
                    extrema=row['quadrature_strain_extrema']
                    return max(abs(extrema[layer+'_'+k]) for k in ('min','max'))
                check(abs(maximum(primary)-maximum(obs))<=.02*maximum(obs),'Unresolved parent surface source')
        for grid in ('96x512','48x1024'):
            rec=verification['face_grids'][grid]
            source=json.loads(z.read('terminal_face_grids/'+grid+'.json'))
            check(all(rec[k]==v for k,v in source.items()) and
                  rec['identity']['endpoint']==cur['state_sha256'] and
                  all(rec['versus_48x512'][k+'_max_abs_strain']['within_two_percent'] for k in layers),
                  'Unresolved original face grid')
    return dict(plan,physical_archive=prior['archive'],previous_270_g5t2048=dict(
        document=angular_request['measured_terminal'],stationary=coarse['stationary'],projected_inf=coarse['actual']['projected_inf']),members={n:dict(bytes=b,sha256=s) for n,b,s in prior['source_members']})


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different local contact request')
    p=json.loads(a.plan.read_bytes())
    check(digest(parent.__file__)==p['parent_worker'][1] and digest(BASE/p['parent_plan'][0])==p['parent_plan'][1]
          and p['target_degree'] in (265,275),'Different local contact operator or neighboring angle')
    degree=p['target_degree']
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    p=certified_parent(a,p)
    old=copy(a)
    old.plan=BASE/p['parent_plan'][0];old.plan_sha256=p['parent_plan'][1]
    old.out=a.grid_dir/'retained_3023';old.grid_dir=a.grid_dir/'original_material_frame'
    old.resume=None;old.resume_sha256=None
    old.out.mkdir(parents=True,exist_ok=True)
    report,t,contract,x,d,forces=read_parent(a,p,old.out)
    owner=contract['parent']
    class Finished(Exception):pass
    result={}
    def exact_sites(computed,stored):
        check(len(computed.patches)==len(stored),'Different number of retained 270-degree windows')
        for c,q in zip(computed.patches,stored,strict=True):
            check(c.keys()==q.keys() and all(c[k]==q[k] for k in ('label','source_peak','sigma0','u0')),'Different signed material sites')
            for key in c.keys()-{'label','source_peak','sigma0','u0'}:
                lhs,rhs=c[key],q[key]
                if key in ('g_sigma_sigma','g_sigma_u','g_u_u'):
                    scale=max(1.,abs(q['g_sigma_sigma']),abs(q['g_u_u']))
                    check(abs(lhs-rhs)<=128*np.finfo(float).eps*scale,'Different reference metric')
                elif isinstance(lhs,str) or isinstance(lhs,dict):
                    check(lhs==rhs,'Different original material window: '+key)
                else:
                    check(np.allclose(lhs,rhs,rtol=2e-12,atol=2e-14),'Different original local metric or curvature: '+key)
        return type(computed)(stored)
    def prepare(*args):
        # All shell implementations are imported after the original frozen-model checks.
        import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
        import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        coarse=chronological_reference(a,p)
        restore=TRANSLATE(restart.restore,[
            ("('new_material_work','new_natural_frame','peak_field')",
             "('new_material_work','new_natural_frame','peak_field','terminal_face_grids')")],HERE=HERE)
        restore(a,dict(p,plan_path=a.plan.resolve().relative_to(BASE.resolve()).as_posix()))
        def original_windows(shell,field,previous,face):
            windows,proof=parent.material_curvature(shell,field,previous,face)
            saved=owner['new_windows']
            check(len(windows.patches)==len(saved)==2 and previous.patches==owner['existing'],'Different 270-degree basis')
            return exact_sites(windows,saved),proof
        saved_blocks=blocks.saved
        def load_blocks(folder,identity,compute):
            if folder in (old.out/'new_material_work',old.out/'new_natural_frame'):
                check(identity==owner,'Different signed 3023-coordinate frame')
                def absent():raise ValueError('Expected original curvature block was not restored')
                return saved_blocks(folder,identity,absent)
            return saved_blocks(folder,identity,compute)
        def translate(fn,edits,**names):
            if fn is parent.MEASURE:
                solver=names['material_solver']
                def at_field(folder,ctrl,high,start,seed,origin,identity,guard,build,face,axes):
                    check(identity==contract and ctrl.operator_identity==t['operator'] and origin==t['origin']
                          and ctrl.W.shape==(3027,3021) and ctrl.A.shape==(6,3027) and ctrl.soft and ctrl.stiffness==1.
                          and ctrl.theta==np.deg2rad(270.) and ctrl.p.end=='free' and high.name=='g5t4096'
                          and [raw(v) for v in (ctrl.W,ctrl.A,ctrl.shell._reference)]==[contract[k] for k in ('W','A','H0')],
                          'Different source, actuator or natural frame')
                    parts={k:t['final'][k] for k in parent.retained.PARTS}
                    high.bind_signed(x,1000*t['final']['shell_J'],forces['shell_gradient'],parts)
                    before=high.traversals
                    _,g,obs=ctrl.read(high,x,d)
                    check(high.traversals==before and ctrl.allowed(obs) and np.allclose(g,forces['projected_total'],rtol=2e-7,atol=2e-8)
                          and np.allclose(obs['finger_N'],t['final']['finger_N'],rtol=2e-7,atol=2e-8),'Different retained 270-degree balance')
                    stable=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
                    new=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,np.deg2rad(float(degree)),stable)
                    local=dict(parent=t['endpoint_sha256'],parent_x=raw(x),parent_d=raw(d),degrees=degree,
                               parent_control=ctrl.operator_identity,local_control=new.operator_identity,material_frame=contract)
                    direct=new.read(high,x,d)
                    check(high.traversals==before and new.operator_identity!=ctrl.operator_identity,'Different same-field initial material force')
                    mode='five-degree continuation from outgoing 270' if degree==275 else 'five-degree local unloading from outgoing 270'
                    reference_indices=('55','89') if degree==275 else ('53','91')
                    at=dict(parent_endpoint=t['endpoint_sha256'],parent_index=54,index=degree//5,
                            theta_deg=degree,path_description=mode)
                    result.update(stage='actual neighboring control started',source_archive=p['physical_archive'],
                        control=local,parent_270=t['final'],initial=direct[2],coarse_cycle=coarse,target_degree=degree,
                        path_description=mode,verified_270_sources=p['source_check_receipt'],
                        parent_angular_pair=['g5t4096','g5t8192'],previous_270_g5t2048=p['previous_270_g5t2048'],
                        completed_high_order_cycle=False,new_main_cycle_controls=0)
                    dest=a.out/'neighboring_fine_and_coarse_grip_response.json'
                    save(dest,result)
                    end=solver()(a.out/'peak_field',new,high,direct,(x.copy(),d.copy()),at,local,guard,build,report['current_face'],[])
                    result.update(stage=end['stage'],measured=end['final'],endpoint=end['endpoint_sha256'])
                    if end['stage']=='real source field':
                        filename=a.out/'peak_field'/end['endpoint']
                        check(digest(filename)==end['endpoint_sha256'] and new.allowed(end['final']), 'Different local equilibrium')
                        with np.load(filename,allow_pickle=False) as n:
                            xx,dd=n['x'].copy(),n['d'].copy()
                        check((raw(xx),raw(dd))==(end['final']['x_sha256'],end['final']['d_sha256']),'Different neighboring field')
                        grid=report['current_face']['grid']
                        check(grid==[48,512],'Different neighboring reference face grid')
                        reference=a.out/'terminal_face_grids'/'48x512.json'
                        face_identity=dict(endpoint=end['endpoint_sha256'],operator=new.operator_identity,x=raw(xx),d=raw(dd),grid=grid)
                        if reference.is_file():
                            stored=json.loads(reference.read_bytes())
                            check(stored['identity']==face_identity,'Different saved neighboring reference face grid')
                            face=stored['face']
                        else:
                            level=read_level(new.shell,[('loaded',at['index'],{'fingers':end['hand']['fingers']},xx,dd)],*grid)[0]
                            face=dict(grid=grid,envelope=envelope(level),coordinates=level['extrema'])
                            checked_sources.save(reference,dict(identity=face_identity,face=face))
                        result.update(face=face,
                            parent_to_neighbor_finger_N=[compare(v,w) for v,w in zip(t['final']['finger_N'],end['final']['finger_N'],strict=True)],
                            coarse_force_references={key:dict(index=int(key),leg=coarse[key]['leg'],
                                relation=('outgoing continuation' if degree==275 and key=='55' else 'same-angle historical reference'),
                                finger_N=coarse[key]['observed']['finger_N'],absolute_difference_N=[
                                  abs(v-w) for v,w in zip(coarse[key]['observed']['finger_N'],end['final']['finger_N'],strict=True)])
                                for key in reference_indices},x=raw(xx),d=raw(dd),face_grids={},independent_sources={})
                        save(dest,result)
                        checked_sources.face_checks(a,new,xx,dd,end,guard,result['face'],result,dest)
                        for order,nt,cap in NEIGHBOUR_RULES:
                            tag='g%dt%d'%(order,nt)
                            single=TRANSLATE(parent.measured_sources,[
                                ('for order,nt,cap in ((3,4096,16),(5,2048,32)):','for order,nt,cap in selection:')],
                                selection=((order,nt,cap),))
                            single(a.out/'peak_field',new,xx,dd,end,build)
                            loc=a.out/'peak_field'/'source_comparisons'/tag
                            response=json.loads((loc/'response.json').read_bytes())
                            other=response['actual']
                            with np.load(loc/'current_source_partial.npz',allow_pickle=False) as bank:
                                meta=json.loads(bank['metadata'].item());who=json.loads(meta['identity'])
                                hashes=[raw(bank[k]) for k in ('sums','gradient','peaks')]
                            check((other['x_sha256'],other['d_sha256'],other['operator_identity'],other['source_rule'])==
                                  (raw(xx),raw(dd),new.operator_identity,tag) and who['origin']==at and
                                  who['endpoint']==end['endpoint_sha256'] and who['tiles']==meta['next_tile'] and
                                  who['operator']==new.operator_identity and who['W']==raw(new.W) and who['A']==raw(new.A) and
                                  meta['payload']==hashes and response['gradient_sha256']==hashes[1] and
                                  response['stationary']==bool(new.allowed(other)), 'Different neighbouring material response')
                            result['independent_sources'][tag]=dict(response,tiles=who['tiles'],schedule=who['schedule'])
                            save(dest,result)
                    save(dest,result)
                    raise Finished()
                names.update(material_solver=lambda:at_field,material_curvature=original_windows)
            return TRANSLATE(fn,edits,**names)
        with patch.object(parent,'translated',translate),patch.object(blocks,'saved',load_blocks):
            return NEXT(*args)
    try:
        with patch.object(parent,'next_space',prepare):parent.run(old)
    except Finished:
        return 0 if result['stage']=='real source field' else 2
    raise RuntimeError('Original material frame did not reach its measured field')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=2)
    cli.add_argument('--kernel-cache-mib',type=float,default=14000.)
    opts=cli.parse_args()
    try:raise SystemExit(run(opts))
    except Exception as exc:
        opts.out.mkdir(parents=True,exist_ok=True)
        save(opts.out/'failure_neighbor.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
