"""Read independent G3/512 and G5/256 source gradients on the measured 0.4 mm fixed/free 75 degree field."""
import argparse
import ast
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from textwrap import dedent
import traceback
from types import MethodType
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free75_curvature_at_measured_inner_tensile_maximum_4f20805d as original
import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE,checked,digest,raw,save=original.BASE,original.check,original.digest,original.raw,original.save
HERE=Path(__file__).resolve()
PARTS=original.PARTS
STREAM = '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
SCALAR = '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'


def checkpoint(folder, ctrl, terminal, rule):
    path = HERE.with_name('contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py')
    checked(digest(path) == SCALAR and rule.name in ('g3t512','g5t256'), 'Different scalar quadrature implementation or rule')
    content = path.read_text()
    found = [node for node in ast.parse(content).body if isinstance(node, ast.FunctionDef) and node.name == 'accumulator']
    checked(len(found)==1, 'Original scalar accumulator missing')
    code = ast.get_source_segment(content, found[0])
    changes = (
        ('stream.size == 2439 and ctrl.W.shape == (2439,2433)', 'stream.size == 1830 and ctrl.W.shape == (1830,1824)'),
        ('len(stream.u) == 8192', 'len(stream.u) == angular_count'),
        ("folder/'independent/g5t8192'", "folder/'independent'/rule_name"))
    for old, new in changes:
        checked(code.count(old)==1, 'Original scalar integration guard changed')
        code = code.replace(old,new)
    cap, nt, order = (16,512,3) if rule.name=='g3t512' else (32,256,5)
    checked((rule.stream.rule['order'],rule.stream.rule['nt'],rule.stream.rule['cap_panels'])==(order,nt,cap),
            'Different registered radial and angular material nodes')
    scope = dict(globals(), ENDPOINT=terminal['endpoint_sha256'], rule_name=rule.name, angular_count=nt)
    exec(compile(code, str(HERE)+'::same_field_material_cursor','exec'),scope)
    scope['accumulator'](folder,ctrl,terminal,rule.stream)


def restore(a,p):
    if a.resume is None:
        return
    checked(digest(a.resume)==a.resume_sha256,'Different material cursor registration')
    reg=json.loads(a.resume.read_bytes())
    checked(reg['entry_sha256']==digest(HERE) and reg['plan_sha256']==a.plan_sha256 and
            reg['endpoint']==p['endpoint_sha256'],'Different outgoing-75 source continuation')
    target=a.grid_dir/'material_source_restart.zip'
    transport.archive_download(reg['archive'],target)
    with ZipFile(target) as z:
        checked(len(z.namelist())==len(set(z.namelist())), 'Duplicate source restart member')
        for key,ref in reg['members'].items():
            checked(key in ('independent/g5t256/current_source_partial.npz','independent/g3t512/current_source_partial.npz'),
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


def actual_field(a,p,previous):
    manifest=original.signed(p['manifest'])
    spec=p['archive']
    old_rules=original.signed(p['parent_source_axes'])
    checked(manifest['source_sha']==spec['source_commit'] and int(manifest['run_id'])==spec['run_id']
            and manifest['solver_step']=='success' and manifest['script_sha256']==digest(Path(original.__file__))
            and manifest['job']['args'][:4]==['--plan','{task}/'+p['original_plan'][0],'--plan-sha256',p['original_plan'][1]]
            and manifest['case']=='extension-1-'+manifest['job']['name'] and spec['archive_name']==
            'q151-extension-'+str(spec['run_id'])+'-1-'+manifest['job']['name'], 'Different original 75 degree solver or archive')
    checked(set(old_rules['source_axes'])=={'g3t512','g5t256'} and old_rules['full_allowed']==1821 and
            old_rules['origin']['index']==15 and old_rules['origin']['theta_deg']==75 and
            all(v['stationary'] and v['actual']['x_sha256']==old_rules['final']['x_sha256'] for v in old_rules['source_axes'].values()),
            'Different previously measured independent axes')
    target=a.grid_dir/'accepted_1824_source.zip'
    if not target.is_file() or target.stat().st_size!=spec['archive_bytes'] or digest(target)!=spec['archive_sha256']:
        transport.archive_download(spec,target)
    checked(digest(target)==spec['archive_sha256'] and target.stat().st_size==spec['archive_bytes'], 'Different original source archive')
    with ZipFile(target) as z:
        checked(len(z.namelist())==len(set(z.namelist())), 'Duplicate measured field member')
        def get(name):
            ref=manifest['outputs'][name]
            data=z.read(name)
            checked(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'], 'Different archived member '+name)
            return data
        report=json.loads(get('out75_inner_face_adjacent_material.json'))
        t=json.loads(get('peak_field/terminal.json'))
        ptr=json.loads(get('peak_field/progress.json'))
        owner=ptr['model_contract']['parent']
        checked(report['stage']=='measured adjacent 75-degree field' and report['physical_dimensions']==[1827,1830]
                and report['allowed_dimensions']==[1821,1824] and report['current']==t['final']==ptr['observed']
                and t['stage']=='real source field' and t['endpoint_sha256']==ptr['state_sha256']==report['endpoint']==p['endpoint_sha256']
                and t['endpoint']==ptr['file'] and t['full_allowed']==1824 and t['origin']==ptr['origin']==old_rules['origin']
                and ptr['rule']==t['final']['source_rule']=='g5t512' and report['parent']==owner
                and owner['operator']==old_rules['operator'] and owner['endpoint']==old_rules['endpoint_sha256']
                and owner['site']==report['actual_site']['window'] and report['old_faces']['96']['coordinates']['interior_max']==report['actual_site']['peak']
                and report['original']==old_rules['final'], 'Different held field, strain extremum or parent source')
        with np.load(BytesIO(get('peak_field/'+t['endpoint'])),allow_pickle=False) as state:
            x,d=state['x'].copy(),state['d'].copy()
            meta=json.loads(state['metadata'].item())
        checked(x.shape==(1830,) and np.array_equal(d,np.zeros(2)) and
                (raw(x),raw(d))==(t['final']['x_sha256'],t['final']['d_sha256']) and
                all(meta[k]==ptr[k] for k in ('origin','model_contract','x_sha256','d_sha256','observed','rule')),
                'Different actual material field')
        arrays={}
        for key,ref in t['gradient_arrays'].items():
            nm='peak_field/'+ref['path']
            with np.load(BytesIO(get(nm)),allow_pickle=False) as st:
                values=st['values'].copy()
            checked(ref['npz_sha256']==manifest['outputs'][nm]['sha256'] and list(values.shape)==ref['shape']
                    and raw(values)==ref['raw_sha256'], 'Different archived material force '+key)
            arrays[key]=values
        for sub,keys in [('new_material_work',{'g','gram','source_map'}),('new_natural_frame',{'cross','small','local','top'})]:
            out=previous/sub
            out.mkdir(exist_ok=True,parents=True)
            data=get(sub+'/identity.json')
            reg=json.loads(data)
            checked(reg['owner']==owner and set(reg['arrays'])==keys, 'Different three-direction material block')
            (out/'identity.json').write_bytes(data)
            for ref in reg['arrays'].values():
                name=Path(ref['path'])
                checked(len(name.parts)==2 and name.parts[0]=='reference_arrays' and name.suffix=='.npz','Unexpected block member')
                member=sub+'/'+name.as_posix()
                checked(ref['npz_sha256']==manifest['outputs'][member]['sha256'], 'Different basis array')
                dest=out/name
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes(get(member))
    return t,ptr,x,d,arrays,report


def run(a):
    checked(digest(a.plan)==a.plan_sha256, 'Different 75 degree source comparison request')
    p=json.loads(a.plan.read_bytes())
    original.signed(p['original_plan'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    old=copy(a)
    old.plan,old.plan_sha256=BASE/p['original_plan'][0],p['original_plan'][1]
    old.out=a.grid_dir/'actual_1824'
    old.grid_dir=a.grid_dir/'reconstructed_sources'
    old.resume=None
    old.resume_sha256=None
    old.kernel_cache_mib=0.
    old.out.mkdir(exist_ok=True)
    t,ptr,x,d,arrays,report=actual_field(a,p,old.out)
    restore(a,p)
    out=a.out/'outgoing75_1824_independent_sources_at_same_field.json'
    result=dict(endpoint=t['endpoint_sha256'],operator=t['operator'],origin=t['origin'],actual_512=t['final'],
        original_archive=p['archive'],signed_inner_peak=report['inner_tensile_comparison'],sources={},new_held_cycle_nodes=0)
    save(out,result)
    build=original.curvature_window

    def signed_window(shell,parent_x,terminal,site):
        window,record=build(shell,parent_x,terminal,site)
        signed=ptr['model_contract']['parent']['site']
        now=record['window']
        checked(len(window.patches)==1 and window.size==3 and site==report['actual_site']['peak'] and now.keys()==signed.keys()
                and all(now[k]==signed[k] for k in ('label','source_peak','sigma0','u0','radius_to_equivalent_active_disk'))
                and all(np.allclose(now[k],signed[k],rtol=2e-9,atol=2e-10) for k in now.keys()-{'label','source_peak'}),
                'Different principal-curvature support or direction')
        return type(window)([signed]),dict(record,window=signed)

    class Finished(Exception):
        pass

    def measure(folder,ctrl,high,start,seed,origin,contract,guard,make):
        f=t['final']
        checked(ctrl.operator_identity==t['operator']==f['operator_identity'] and contract==ptr['model_contract']
                and [raw(i) for i in (ctrl.A,ctrl.W,ctrl.shell._reference)]==[contract[k] for k in ('A','W','H0')]
                and ctrl.A.shape==(6,1830) and ctrl.W.shape==(1830,1824) and not ctrl.soft and ctrl.p.end=='free'
                and high.name=='g5t512' and origin==t['origin'] and ctrl.theta==np.deg2rad(75.),
                'Different fixed/free 1824-direction material or fixture')
        high.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],{k:f[k] for k in PARTS})
        before=high.traversals
        _,g512,base=ctrl.read(high,x,d)
        checked(high.traversals==before and ctrl.allowed(base) and np.allclose(g512,arrays['projected_total'],rtol=2e-7,atol=2e-8)
                and all(np.allclose(f[k],base[k],rtol=2e-7,atol=2e-8) for k in
                    ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','total_potential_J','amplitude_ratio')),
                'Different retained 512-angle full gradient and components')
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        for order,nt,cap in ((3,512,16),(5,256,32)):
            rule=make(order,nt,cap,0.)
            try:
                checkpoint(a.out,ctrl,t,rule)
                _,g,row=ctrl.read(rule,x,d)
                checked(row['x_sha256']==raw(x) and row['d_sha256']==raw(d) and row['operator_identity']==t['operator']
                        and row['source_rule']==rule.name and rule.traversals==1 and np.isfinite(g).all(),
                        'Different complete independent 75-degree gradient')
                vals=observables(row)
                comparison={k:compare(observables(f)[k],v) for k,v in vals.items()}
                reactions={k:compare(f[k],row[k],near_zero=True) for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
                where=a.out/'independent'/rule.name
                record=dict(actual=row,compared_to_512=comparison,torques=reactions,six_within_2pct=all(v['within_two_percent'] for v in comparison.values()),
                    stationary=ctrl.allowed(row),complete_gradient_arrays=preserve_arrays(where,{'shell_gradient':rule(x)[1],'projected_total':g}))
                result['sources'][rule.name]=record
                save(out,result)
            finally:
                rule.stream.close()
        result['stage']='both independent sources measured'
        save(out,result)
        raise Finished()

    try:
        with patch.object(original,'curvature_window',signed_window),patch.object(original,'correct',measure):
            original.run(old)
    except Finished:
        return 0
    raise ValueError('Source observer did not receive the registered 1824-coordinate operator')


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
        save(a.out/'failure_out75_independent_source.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
