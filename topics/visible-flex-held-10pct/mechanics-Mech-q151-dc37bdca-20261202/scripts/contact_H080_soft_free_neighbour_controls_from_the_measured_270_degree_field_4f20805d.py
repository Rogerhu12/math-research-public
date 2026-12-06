"""Measure loading to 275 degrees or local unloading to 265 degrees from one accepted 270-degree field."""
import argparse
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
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d as parent

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=parent.BASE,parent.check,parent.digest,parent.raw,parent.save
NEXT=parent.next_space
TRANSLATE=parent.translated


def read_parent(a,p,target):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    source=p['physical_archive']
    job=parent.read_signed(p['parent_job'])
    check(job['script']==Path(p['parent_worker'][0]).name and p['parent_plan'][1] in job['args']
          and source['archive_name']=='q151-extension-'+str(source['run_id'])+'-1-'+job['name'],
          'Different producing job or registered 270-degree physical plan')
    location=a.grid_dir/'completed_270.zip'
    transport.archive_download(source,location)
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
    import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as history
    spec=history.signed(p['coarse_registration'])
    check(spec['archive']['archive_id']==15980361006 and spec['case']=='contact-H080-soft-free-from-signed-230-field-to-first-return',
          'Different original soft/free cycle')
    path=a.grid_dir/'original_639_cycle.zip'
    history.held.archive.archive_download(spec['archive'],path)
    output={}
    read=history.full_schedule_reader()
    with ZipFile(path) as z:
        h=json.loads(z.read('source_path_progress.json'))
        model=h['physical_model']
        check(len(h['nodes'])==145 and model['fixture']=='H080-compliant-free' and model['shape_dimension']==639
              and model['allowed_shell']==633 and model['spring_coordinates']==2 and model['pad']==[96,3072,128,1]
              and h['request_sha256']==spec['registration'][1],'Different coarse grip coordinates')
        owner=sha256(json.dumps(model,sort_keys=True).encode()).hexdigest()
        for first in (52,88):
            last=None
            for i in range(first,first+4):
                row=read(z,h,i,last,owner)
                last=row
                if i>first:
                    obs=json.loads(z.read('source_step_%03d.json'%i))['actual']
                    output[str(i)]=dict(row,leg='loading' if i<72 else 'unloading after 360 degrees',
                        amplitude_ratio=obs['amplitude_ratio'],membrane_J=obs['membrane_J'],bending_J=obs['bending_J'],
                        total_potential_J=obs['total_potential_J'],projected_inf=obs['projected_inf'],
                        source_quadrature_peaks=obs['quadrature_strain_extrema'])
    return output


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different local contact request')
    p=json.loads(a.plan.read_bytes())
    check(digest(parent.__file__)==p['parent_worker'][1] and digest(BASE/p['parent_plan'][0])==p['parent_plan'][1]
          and p['target_degree'] in (265,275),'Different local contact operator or neighboring angle')
    degree=p['target_degree']
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    old=copy(a)
    old.plan=BASE/p['parent_plan'][0];old.plan_sha256=p['parent_plan'][1]
    old.out=a.grid_dir/'retained_3023';old.grid_dir=a.grid_dir/'original_material_frame'
    old.resume=None;old.resume_sha256=None
    old.out.mkdir(parents=True,exist_ok=True)
    report,t,contract,x,d,forces=read_parent(a,p,old.out)
    owner=contract['parent']
    class Finished(Exception):pass
    result={}
    def prepare(*args):
        # All shell implementations are imported after the original frozen-model checks.
        import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
        import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope
        coarse=chronological_reference(a,p)
        FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)
        def original_windows(shell,field,previous,face):
            windows,proof=parent.material_curvature(shell,field,previous,face)
            saved=owner['new_windows']
            check(len(windows.patches)==len(saved)==2 and previous.patches==owner['existing'],'Different 270-degree basis')
            for observed,recorded in zip(windows.patches,saved,strict=True):
                check(observed.keys()==recorded.keys() and all(observed[k]==recorded[k] for k in
                    ('source_peak','label','radius_mm','sigma0','u0')), 'Different measured principal-curvature sites')
                for k in ('g_sigma_sigma','g_sigma_u','g_u_u','principal_quadratic_coefficients'):
                    check(np.allclose(observed[k],recorded[k],rtol=2e-12,atol=2e-14),'Different measured curvature or metric')
            return type(windows)(saved),proof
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
                    at=dict(parent_endpoint=t['endpoint_sha256'],parent_index=54,index=degree//5,
                            theta_deg=degree,path_description=mode)
                    result.update(stage='actual neighboring control started',source_archive=p['physical_archive'],
                        control=local,parent_270=t['final'],initial=direct[2],coarse_cycle=coarse,target_degree=degree,
                        path_description=mode,completed_high_order_cycle=False,new_main_cycle_controls=0)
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
                        level=read_level(new.shell,[('loaded',at['index'],{'fingers':end['hand']['fingers']},xx,dd)],*report['current_face']['grid'])[0]
                        result.update(face=dict(grid=report['current_face']['grid'],envelope=envelope(level),coordinates=level['extrema']),
                            change_from_270_finger_N=[w-v for v,w in zip(t['final']['finger_N'],end['final']['finger_N'],strict=True)])
                        same_angle=(53,91) if degree==265 else (55,89)
                        result['coarse_same_angle_readings']={}
                        for index in same_angle:
                            row=coarse[str(index)]
                            result['coarse_same_angle_readings'][str(index)]=dict(leg=row['leg'],
                                finger_N=row['observed']['finger_N'],
                                current_minus_coarse_N=[w-v for v,w in zip(row['observed']['finger_N'],end['final']['finger_N'],strict=True)])
                        if degree==275:
                            result['outgoing_270_to_275_coarse_index']=55
                            result['outgoing_space_comparison_finger_N']=[compare(v,w) for v,w in
                                zip(coarse['55']['observed']['finger_N'],end['final']['finger_N'],strict=True)]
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
