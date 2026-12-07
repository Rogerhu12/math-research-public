"""Read two measured five-degree changes of the same fixed-gap synchronous 270-degree field."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]
REPORT='neighbor_270_measured_fixed_sync_response.json'
DIMS=dict(shell_gradient=639,contact_gradient=639,contact_travel_gradient=2,fixed_gap_travel=2,projected_total=632)


def check(ok,reason):
    if not ok:raise ValueError(reason)


def digest(b):return sha256(b).hexdigest()


def raw(a):return digest(np.ascontiguousarray(a).tobytes())


def signed(pair):
    b=(BASE/pair[0]).read_bytes()
    check(digest(b)==pair[1],'Different '+pair[0])
    return json.loads(b)


def save(out,data):
    out.write_text(json.dumps(data,allow_nan=False,separators=(',',':'))+'\n')


def opened(spec,path):
    transport.archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path.read_bytes())==spec['archive_sha256'],
          'Different measured material bundle')
    return ZipFile(path)


def owner(contract,theta,matrices):
    model=digest(json.dumps(contract,sort_keys=True).encode())
    identity=dict(signed_model=model,theta_radians=float(np.deg2rad(float(theta))).hex(),A=matrices['A_sync'],
                  W=matrices['W_sync'],gap='fixed',end='sync',penalty=256.,finger_stiffness=None)
    return digest(json.dumps(identity,sort_keys=True,separators=(',',':')).encode())


def receive_field(z,expected_origin,expected_owner,actual_model=None):
    entries={}
    check(len(z.namelist())==len(set(z.namelist())),'Duplicate measured member')
    def member(name):
        path=Path(name)
        check(not path.is_absolute() and '..' not in path.parts,'Invalid field member')
        b=z.read(name);entries[name]=dict(bytes=len(b),sha256=digest(b));return b
    t=json.loads(member('field/terminal.json'))
    ptr=json.loads(member('field/progress.json'))
    f=t['final'];xkey=ptr['x_sha256'];dkey=ptr['d_sha256']
    check(t['final']==ptr['observed'] and t['origin']==ptr['origin']==expected_origin and
          t['operator']==f['operator_identity'] and (expected_owner is None or t['operator']==expected_owner) and
          t['endpoint']==ptr['file'] and t['endpoint_sha256']==ptr['state_sha256'] and
          (actual_model is None or ptr['model_contract']==actual_model) and
          f['source_rule']==ptr['rule']=='g5t512','Different signed material field or path')
    ep='field/'+ptr['file']
    with np.load(BytesIO(member(ep)),allow_pickle=False) as n:
        x,d=n['x'].copy(),n['d'].copy();meta=json.loads(n['metadata'].item())
    check(x.shape==(639,) and d.shape==(2,) and np.isfinite(x).all() and np.array_equal(d,np.zeros(2))
          and entries[ep]['sha256']==ptr['state_sha256'] and (raw(x),raw(d))==(xkey,dkey)==(f['x_sha256'],f['d_sha256'])
          and all(meta[k]==ptr[k] for k in ('origin','model_contract','observed','rule','x_sha256','d_sha256')),
          'Different archived endpoint, source digest or fixed travel')
    forces={}
    if 'gradient_arrays' in t:
        check(set(t['gradient_arrays'])==set(DIMS) and t['full_allowed']==632,'Different allowed force or dimensions')
        for k,r in t['gradient_arrays'].items():
            name='field/'+r['path']
            with np.load(BytesIO(member(name)),allow_pickle=False) as n:
                v=n['values'].copy()
            check(v.shape==(DIMS[k],)==tuple(r['shape']) and np.isfinite(v).all() and
                  entries[name]['sha256']==r['npz_sha256'] and raw(v)==r['raw_sha256'],'Different '+k)
            forces[k]=v
        check(np.array_equal(forces['fixed_gap_travel'],d) and
              np.isclose(max(abs(forces['projected_total'])),f['projected_inf'],rtol=2e-7,atol=2e-8) and
              np.allclose(-forces['contact_travel_gradient'],f['finger_N'],rtol=2e-7,atol=2e-8),
              'Different measured opening forces or projected residual')
    allowed=lambda o:bool(o['proper_pose'] and o['constraint_residual']<1e-7 and o['projected_inf']<=2e-5)
    axes={}
    for k,rec in t.get('source_axes',{}).items():
        o=rec['actual']
        check(k in ('g3t512','g5t256') and (o['x_sha256'],o['d_sha256'],o['operator_identity'],o['source_rule'])==
              (xkey,dkey,t['operator'],k) and rec['stationary']==allowed(o),'Different independent material rule')
        axes[k]=rec
    if t['stage'] in ('complete','accepted source, independent rules and peaks'):
        check(allowed(f) and set(forces)==set(DIMS) and len(axes)==2 and t['face']['grid']==[48,512],
              'Incomplete measured state, five force arrays or face grid')
    return t,ptr,dict(origin=expected_origin,endpoint_sha256=t['endpoint_sha256'],stage=t['stage'],
                      primary_stationary=allowed(f),actual=f,independent_sources=axes,
                      face=t.get('face'),actual_pad_fingers=t.get('hand',{}).get('fingers'),
                      gradient_arrays=t.get('gradient_arrays'),member_sources=entries)


def read(a):
    plan=signed([str(a.plan),a.plan_sha256])
    check(digest((BASE/plan['producer'][0]).read_bytes())==plan['producer'][1],'Different local neighbor producer')
    requests=[signed(case['request']) for case in plan['cases']]
    check([q['target_degree'] for q in requests]==[275,265] and
          all({k:v for k,v in q.items() if k!='target_degree'}=={k:v for k,v in requests[0].items() if k!='target_degree'}
              for q in requests),'Different parent definitions for the neighbors')
    req=requests[0];proof=signed(req['fine_270']);reg=signed(req['original_plan'])
    check(reg['fixture']=='H020-fixed-sync' and proof['artifact']['id']==req['archive']['archive_id'] and
          proof['artifact']['zip_sha256']==req['archive']['archive_sha256'] and
          (proof['shape_coordinates'],proof['active_polar_constraints'],proof['allowed_shape_dimension'],proof['spring_coordinates'])==
          (639,7,632,0) and proof['penalty_N_per_mm3']==[128,256] and reg['penalty_N_per_mm3']==[128,256],'Different original measured 270-degree fixture')
    out=a.out/'H020_fixed_sync_270_and_its_outgoing_275_and_local_unloading_265.json'
    result=dict(fine_270_receipt=req['fine_270'],producer=plan['producer'],cases={},new_integrations=0,
                new_equilibria=0,new_main_cycle_controls=0)
    errors={}
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        with opened(req['archive'],Path(tmp)/'incoming.zip') as z:
            t,parent,central=receive_field(z,proof['origin'],None)
        matrices=reg['geometry_checks']
        check(t['stage']=='complete' and t['endpoint_sha256']==proof['current_endpoint'] and
              t['gradient_arrays']==proof['current_gradient_members'] and t['final']==proof['current_equilibrium'] and
              t['operator']==owner(parent['model_contract'],270,matrices),'Different original 270 owner or measured state')
        for ref in proof['members']:
            if ref['member'] in central['member_sources']:
                check(central['member_sources'][ref['member']]==dict(bytes=ref['bytes'],sha256=ref['sha256']),
                      'Different original registered terminal or progress')
        central.update(original_archive=req['archive'],force_vectors=proof['current_vectors']);result['outgoing_270']=central
        save(out,result)
        for case,q in zip(plan['cases'],requests,strict=True):
            deg=q['target_degree'];tag=str(deg)
            try:
                job=signed(case['job'])
                check(job['script']==Path(plan['producer'][0]).name and job['args'][:4]==['--plan','{task}/'+case['request'][0],
                      '--plan-sha256',case['request'][1]] and case['archive']['archive_name']==
                      'q151-extension-'+str(case['archive']['run_id'])+'-1-'+job['name'],'Different fixed-grip producer request')
                mode='advance from outgoing 270 to 275' if deg==275 else 'local unloading from outgoing 270 to 265'
                origin=dict(index=deg//5,theta_deg=deg,source_270=t['origin'],source_endpoint=t['endpoint_sha256'],path=mode)
                op=owner(parent['model_contract'],deg,matrices)
                control=dict(degrees=deg,path=mode,parent_endpoint=t['endpoint_sha256'],parent_x=t['final']['x_sha256'],
                             parent_d=t['final']['d_sha256'],parent_operator=t['operator'],neighbor_operator=op,material_source='g5t512')
                with opened(case['archive'],Path(tmp)/(tag+'.zip')) as z:
                    body=z.read(REPORT);report=json.loads(body)
                    term,ptr,rec=receive_field(z,origin,op,control)
                    rec['member_sources'][REPORT]=dict(bytes=len(body),sha256=digest(body))
                    gpath='field/saved_g5_'+ptr['x_sha256']+'.npz'
                    b=z.read(gpath);rec['member_sources'][gpath]=dict(bytes=len(b),sha256=digest(b))
                    with np.load(BytesIO(b),allow_pickle=False) as n:
                        g=n['gradient'].copy();m=json.loads(n['metadata'].item())
                    check(g.shape==(639,) and raw(g)==m['g'] and (m['x'],m['owner'])==(ptr['x_sha256'],op) and
                          abs(m['Nmm']/1000-term['final']['shell_J'])<2e-11 and
                          ('gradient_arrays' not in term or raw(g)==term['gradient_arrays']['shell_gradient']['raw_sha256']),
                          'Different same-field retained material work')
                check(report['origin']==origin and report['physical_contract']==control and report['old_270']==t['final'] and
                      report['current']==term['final'] and report['endpoint']==term['endpoint_sha256'] and report['stage']==term['stage']
                      and report['initial']['x_sha256']==t['final']['x_sha256'] and report['initial']['operator_identity']==op
                      and report['original_same_fixture_cycle_sha256']==q['coarse_cycle_sha256'] and
                      report['independent_sources']==rec['independent_sources'] and report.get('face')==rec['face'],
                      'Different neighbor state, original control or independent sources')
                rec.update(archive=case['archive'],request=case['request'],job=case['job'],path=mode,
                           coarse_comparison=report.get('comparison_at_same_angle'),force_vectors=report.get('vectors'))
                coarse=report['coarse_same_angle_states']
                check(result.get('coarse_same_angle_states',coarse)==coarse,'Different original coarse cycle')
                result['coarse_same_angle_states']=coarse
                result['cases'][tag]=rec
            except Exception as exc:
                errors[tag]=dict(type=type(exc).__name__,error=str(exc))
            save(out,result)
    keys=('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','finger_N','finger_travel_mm','finger_area_mm2',
          'amplitude_ratio','membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','projected_inf')
    result['three_controls']=[dict(angle=deg,path=row.get('path','original outgoing 270'),
        primary_stationary=row['primary_stationary'],independent_stationarity={k:v['stationary'] for k,v in row['independent_sources'].items()},
        **{k:row['actual'][k] for k in keys}) for deg,row in [(270,central)]+[(n,result['cases'][str(n)]) for n in (275,265)
            if str(n) in result['cases']]]
    if errors:result['read_errors']=errors
    save(out,result)
    if errors:raise ValueError('Unverified neighbor: '+','.join(errors))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','plan'):p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True);a=p.parse_args()
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    read(a)
