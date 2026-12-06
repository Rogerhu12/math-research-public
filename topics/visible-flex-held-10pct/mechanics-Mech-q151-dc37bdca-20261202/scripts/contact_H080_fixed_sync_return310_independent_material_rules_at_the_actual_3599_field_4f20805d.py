"""Evaluate independent material rules at the measured 0.8 mm fixed/synchronous return-310 field."""
import argparse
import ast
from copy import copy
from hashlib import sha256
import inspect
from io import BytesIO
import json
from pathlib import Path
from textwrap import dedent
from types import MethodType
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import contact_H080_fixed_sync_return310_half_radius_from_signed_four_peak_windows_4f20805d as original

half = original.half
BASE, checked, digest, raw, save = half.BASE, half.check, half.digest, half.raw, half.save
HERE = Path(__file__).resolve()
STREAM = '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
SCALAR = '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'
PARTS = half.PARTS


def document(entry):
    name, signature = entry
    path = BASE/name
    checked(digest(path) == signature, 'Different registered document '+name)
    return json.loads(path.read_bytes())


def checkpoint(folder, ctrl, terminal, rule):
    path = HERE.with_name('contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py')
    checked(digest(path) == SCALAR and rule.name in ('g5t4096','g3t2048'), 'Different scalar quadrature implementation or rule')
    content = path.read_text()
    found = [node for node in ast.parse(content).body if isinstance(node, ast.FunctionDef) and node.name == 'accumulator']
    checked(len(found)==1, 'Original scalar accumulator missing')
    code = ast.get_source_segment(content, found[0])
    changes = (
        ('stream.size == 2439 and ctrl.W.shape == (2439,2433)', 'stream.size == 3606 and ctrl.W.shape == (3606,3599)'),
        ('len(stream.u) == 8192', 'len(stream.u) == angular_count'),
        ("folder/'independent/g5t8192'", "folder/'independent'/rule_name"))
    for old, new in changes:
        checked(code.count(old)==1, 'Original scalar integration guard changed')
        code = code.replace(old,new)
    cap, nt, order = (32,4096,5) if rule.name=='g5t4096' else (16,2048,3)
    checked((rule.stream.rule['order'],rule.stream.rule['nt'],rule.stream.rule['cap_panels'])==(order,nt,cap),
            'Different registered radial and angular material nodes')
    scope = dict(globals(), ENDPOINT=terminal['endpoint_sha256'], rule_name=rule.name, angular_count=nt)
    exec(compile(code, str(HERE)+'::same_field_material_cursor','exec'),scope)
    scope['accumulator'](folder,ctrl,terminal,rule.stream)


def fixture(a,p,replay):
    spec=p['archive']
    report=document(p['report'])
    proof=document(p['field_receipt'])
    checked(proof['archive']==spec and proof['producer']==p['worker'] and
            proof['job']['args'][:4]==['--plan','{task}/'+p['original_plan'][0],'--plan-sha256',p['original_plan'][1]] and
            proof['stage']==report['stage']=='adjacent displacement space measured' and
            report['allowed_dimensions']==[3596,3599] and report['physical_dimensions']==[3603,3606] and
            proof['source']==report['source'] and proof['source']['plan']==p['original_plan'][1],
            'Different signed return-310 archive or previous local space')
    target=a.grid_dir/'actual_3599.zip'
    if not target.is_file() or target.stat().st_size!=spec['archive_bytes'] or digest(target)!=spec['archive_sha256']:
        half.retained.transport.archive_download(spec,target)
    checked(target.stat().st_size==spec['archive_bytes'] and digest(target)==spec['archive_sha256'],
            'Different complete half-radius archive')
    with ZipFile(target) as z:
        checked(len(z.namelist())==len(set(z.namelist())), 'Duplicate measured source member')
        def get(name):
            ref=proof['signed_members'][name]
            body=z.read(name)
            checked(len(body)==ref['bytes'] and sha256(body).hexdigest()==ref['sha256'], 'Different original member '+name)
            return body
        original_result='return310_common_face_peak_half_radius_comparison.json'
        checked(sha256(get(original_result)).hexdigest()==p['report'][1], 'Different numerical comparison')
        t=json.loads(get('peak_field/terminal.json'))
        ptr=json.loads(get('peak_field/progress.json'))
        frame=ptr['model_contract']
        checked(t['stage']=='real source field' and t['full_allowed']==3599 and t['endpoint']==ptr['file'] and
                t['endpoint_sha256']==ptr['state_sha256']==report['endpoint']==proof['actual_field']['sha256'] and
                t['final']==ptr['observed']==report['current'] and t['operator']==report['operator'] and
                t['origin']==ptr['origin'] and t['origin']['index']==82 and t['origin']['theta_deg']==310 and
                ptr['rule']==frame['source']=='g5t2048' and frame['parent']==report['source'] and
                t['gradient_arrays']==proof['gradient_arrays'], 'Different original physical field or source')
        with np.load(BytesIO(get('peak_field/'+t['endpoint'])),allow_pickle=False) as data:
            x,d=data['x'].copy(),data['d'].copy()
            meta=json.loads(data['metadata'].item())
        checked(x.shape==(3606,) and np.array_equal(d,np.zeros(2)) and
                (raw(x),raw(d))==(t['final']['x_sha256'],t['final']['d_sha256']) and
                all(meta[k]==ptr[k] for k in ('origin','model_contract','x_sha256','d_sha256','observed','rule')),
                'Different fixed-gap 310-degree state or metadata')
        arrays={}
        for key,ref in t['gradient_arrays'].items():
            with np.load(BytesIO(get('peak_field/'+ref['path'])),allow_pickle=False) as data:
                values=data['values'].copy()
            checked(list(values.shape)==ref['shape'] and raw(values)==ref['raw_sha256'], 'Different saved gradient '+key)
            arrays[key]=values
        for folder,keys in {'new_material_work':{'g','gram','source_map'},
                             'new_natural_frame':{'cross','top','local','small'}}.items():
            index=folder+'/identity.json'
            data=z.read(index)
            rec=json.loads(data)
            checked(rec['owner']==frame['parent'] and set(rec['arrays'])==keys, 'Different original 3-column material block')
            out=replay/folder
            out.mkdir(exist_ok=True,parents=True)
            (out/'identity.json').write_bytes(data)
            for ref in rec['arrays'].values():
                relative=Path(ref['path'])
                checked(len(relative.parts)==2 and relative.parts[0]=='reference_arrays' and relative.suffix=='.npz',
                        'Unexpected source block member path')
                body=z.read(folder+'/'+relative.as_posix())
                checked(sha256(body).hexdigest()==ref['npz_sha256'], 'Different original natural or source array')
                dest=out/relative
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes(body)
    return t,ptr,x,d,arrays,report


def restore(a,p):
    if a.resume is None:
        return
    checked(digest(a.resume)==a.resume_sha256,'Different material cursor registration')
    reg=json.loads(a.resume.read_bytes())
    checked(reg['entry_sha256']==digest(HERE) and reg['plan_sha256']==a.plan_sha256 and
            reg['endpoint']==p['endpoint_sha256'],'Different return-310 source continuation')
    target=a.grid_dir/'material_source_restart.zip'
    half.retained.transport.archive_download(reg['archive'],target)
    with ZipFile(target) as z:
        checked(len(z.namelist())==len(set(z.namelist())), 'Duplicate source restart member')
        for key,ref in reg['members'].items():
            checked(key in ('independent/g5t4096/current_source_partial.npz','independent/g3t2048/current_source_partial.npz'),
                    'Different material cursor name')
            body=z.read(key)
            checked(len(body)==ref['bytes'] and sha256(body).hexdigest()==ref['sha256'], 'Different partial material source')
            out=a.out/key
            out.parent.mkdir(exist_ok=True,parents=True)
            out.write_bytes(body)


def observables(row):
    q=row['quadrature_strain_extrema']
    v={k:row[k] for k in ('membrane_J','bending_J','shell_J')}
    v.update({k+'_max_abs_strain':max(abs(q[k+'_min']),abs(q[k+'_max'])) for k in ('middle','exterior','interior')})
    return v


def run(a):
    checked(digest(a.plan)==a.plan_sha256, 'Different return-310 independent source plan')
    p=json.loads(a.plan.read_bytes())
    checked(digest(BASE/p['worker'][0])==p['worker'][1]==digest(Path(original.__file__)), 'Different source owner')
    document(p['original_plan'])
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    prior=copy(a)
    prior.out=a.grid_dir/'replay_3599'
    prior.out.mkdir(exist_ok=True)
    prior.grid_dir=a.grid_dir/'replay_grid'
    prior.plan,prior.plan_sha256=BASE/p['original_plan'][0],p['original_plan'][1]
    prior.resume=None
    prior.resume_sha256=None
    prior.kernel_cache_mib=0.
    t,ptr,x,d,arrays,report=fixture(a,p,prior.out)
    checked(t['endpoint_sha256']==p['endpoint_sha256'],'Different 3599-coordinate source state')
    restore(a,p)
    output=a.out/'actual_return310_same_3599_field_independent_material_rules.json'
    result=dict(origin=t['origin'],operator=t['operator'],endpoint=t['endpoint_sha256'],x=raw(x),d=raw(d),
                face_grid=report['current_face']['grid'],actual_2048=t['final'],original_archive=p['archive'],
                sources={},new_stationary_points=0)
    save(output,result)
    peak=half.common_peak

    def exact_support(bulk,foot,face):
        measured,hits=peak(bulk,foot,face)
        signed=ptr['model_contract']['parent']['added_windows']
        checked(len(signed)==len(measured.patches)==1 and measured.size==3 and
                all(signed[0][k]==measured.patches[0][k] for k in
                    ('source_peak','label','sigma0','u0','radius_to_equivalent_active_disk')) and
                np.isclose(signed[0]['radius_mm'],measured.patches[0]['radius_mm'],rtol=2e-12,atol=0.),
                'Different measured shoulder or physical support radius')
        return type(measured)(signed),hits

    class Finished(Exception):
        pass

    def measure(folder,ctrl,high,start,seed,origin,model,guard,make_rule,old_face,axes):
        f=t['final']
        checked(ctrl.operator_identity==t['operator']==f['operator_identity'] and model==ptr['model_contract'] and
                (raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference))==(model['A'],model['W'],model['H0']) and
                ctrl.A.shape==(7,3606) and ctrl.W.shape==(3606,3599) and high.name=='g5t2048' and
                not ctrl.soft and ctrl.p.end=='sync' and ctrl.p.h==.8 and origin==t['origin'] and axes==[],
                'Different restored 3599-direction held operator')
        high.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],{k:f[k] for k in PARTS})
        before=high.traversals
        baseline=ctrl.read(high,x,d)
        checked(high.traversals==before and ctrl.allowed(baseline[2]) and
                np.allclose(baseline[1],arrays['projected_total'],rtol=2e-7,atol=2e-8) and
                all(np.allclose(baseline[2][k],f[k],rtol=2e-7,atol=2e-8) for k in
                    ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','total_potential_J','amplitude_ratio')),
                'Different accepted 2048-point material source; new integral withheld')
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        for order,nt,cap in ((5,4096,32),(3,2048,16)):
            other=make_rule(order,nt,cap,0.)
            try:
                checkpoint(a.out,ctrl,t,other)
                _,projected,row=ctrl.read(other,x,d)
                checked(row['x_sha256']==raw(x) and row['d_sha256']==raw(d) and row['operator_identity']==t['operator']
                        and row['source_rule']==other.name and other.traversals==1 and
                        np.isfinite(projected).all() and np.array_equal(np.asarray(row['finger_travel_mm']),d),
                        'Different actual independent material response')
                v=observables(row)
                changes={k:compare(observables(f)[k],value) for k,value in v.items()}
                reactions={k:compare(f[k],row[k],near_zero=True) for k in
                           ('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm')}
                record=dict(actual=row,relative_to_2048=changes,reactions=reactions,projected_sha256=raw(projected),
                            projected_inf=row['projected_inf'],stationary=ctrl.allowed(row),
                            six_within_two_percent=all(change['within_two_percent'] for change in changes.values()))
                where=a.out/'independent'/other.name
                record['complete_gradient_arrays']=preserve_arrays(where,dict(shell_gradient=other(x)[1],projected_total=projected))
                result['sources'][other.name]=record
                save(output,result)
                if not (record['stationary'] and record['six_within_two_percent']):
                    break
            finally:
                other.stream.close()
        result['stage']='same-field material sources measured'
        save(output,result)
        raise Finished()

    try:
        with patch.object(half,'common_peak',exact_support),patch.object(half,'current_solver',lambda method:measure):
            original.run(prior)
    except Finished:
        return 0
    raise ValueError('Did not reconstruct the measured 3599-direction field')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path)
    cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_return310_independent_source.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
