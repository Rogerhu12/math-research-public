"""Evaluate complete shell gradients with positive Gauss integration on the six measured return-105 windows."""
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

import numpy as np
import contact_H040_fixed_sync_return105_650_from_measured_512_source_to_1024_4f20805d as owner
import read_H040_fixed_sync_return105_650_actual_1024_source_and_two_face_grids_4f20805d as readback

HERE=Path(__file__).resolve()
BASE,checked,digest,raw,save=owner.BASE,owner.check,owner.digest,owner.raw,owner.save
STREAM='20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
SCALAR='800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'
PARTS=owner.original.prior.PARTS


def signed(pair):
    return readback.signed(BASE/pair[0],pair[1])


def load_source(a,p):
    accepted=signed(p['published_source'])
    registration=signed(p['reader_plan'])
    old=signed(registration['previous_512'])
    spec=registration['physical_archive']
    filename=a.grid_dir/'accepted_return105_1024.zip'
    readback.transport.archive_download(spec,filename)
    with ZipFile(filename) as z:
        checked(digest(filename)==spec['archive_sha256'] and filename.stat().st_size==spec['archive_bytes'],
                'Different original 1024 source archive')
        source=readback.receive(z,old,registration)
        checked(all(source[key]==accepted[key] for key in source) and accepted['source_archive']==spec,
                'Different published 1024 field, original components or angular face files')
        t=json.loads(z.read('peak_field/terminal.json'))
        ptr=json.loads(z.read('peak_field/progress.json'))
        with np.load(BytesIO(z.read('peak_field/'+t['endpoint'])),allow_pickle=False) as vec:
            x,d=vec['x'].copy(),vec['d'].copy()
        arrays={}
        for k,ref in t['gradient_arrays'].items():
            with np.load(BytesIO(z.read('peak_field/'+ref['path'])),allow_pickle=False) as data:
                value=data['values'].copy()
            checked(raw(value)==ref['raw_sha256'] and list(value.shape)==ref['shape'],'Different stored source force')
            arrays[k]=value
    checked(t['endpoint_sha256']==p['endpoint'] and t['final']['x_sha256']==raw(x) and raw(d)==t['final']['d_sha256']
            and t['origin']['index']==123 and (t['origin']['theta_deg']-105.)**2<1e-20 and t['full_allowed']==650
            and accepted['measured']['current_512_allowed'] is False and t['final']['projected_inf']<=2e-5,
            'Different same-field angular discrepancy')
    return accepted,t,ptr,x,d,arrays


def radial_cursor(folder,ctrl,terminal,stream):
    path=HERE.with_name('contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py')
    checked(digest(path)==SCALAR,'Different source tile accumulator')
    code=path.read_text()
    nodes=[n for n in ast.parse(code).body if isinstance(n,ast.FunctionDef) and n.name=='accumulator']
    checked(len(nodes)==1,'Different scalar integration procedure')
    body=ast.get_source_segment(code,nodes[0])
    for before,after in (
        ('stream.size == 2439 and ctrl.W.shape == (2439,2433)','stream.size == 657 and ctrl.W.shape == (657,650)'),
        ('len(stream.u) == 8192','len(stream.u) == 1024'),("folder/'independent/g5t8192'","folder/'independent/g3t1024'")):
        checked(body.count(before)==1,'Different scalar checkpoint implementation')
        body=body.replace(before,after)
    scope=dict(globals(),ENDPOINT=terminal['endpoint_sha256'])
    exec(compile(body,str(HERE)+'::radial_G3_cursor','exec'),scope)
    scope['accumulator'](folder,ctrl,terminal,stream)


def restore(a,p):
    if a.resume is None:return
    reg=readback.signed(a.resume,a.resume_sha256)
    checked(reg['worker']==digest(HERE) and reg['plan']==a.plan_sha256 and reg['endpoint']==p['endpoint'],
            'Different split-quadrature continuation')
    filename=a.grid_dir/'split_source_restart.zip'
    readback.transport.archive_download(reg['archive'],filename)
    allowed={'g5t1024/angular_window_cells.npz','g3t1024/angular_window_cells.npz',
             'independent/g3t1024/current_source_partial.npz'}
    with ZipFile(filename) as z:
        checked(len(z.namelist())==len(set(z.namelist())) and set(reg['members'])<=allowed,'Different restart member set')
        for name,ref in reg['members'].items():
            b=z.read(name)
            checked(len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'],'Different original numerical cursor')
            target=a.out/name
            target.parent.mkdir(exist_ok=True,parents=True)
            target.write_bytes(b)


def run(a):
    p=readback.signed(a.plan,a.plan_sha256)
    registration=signed(p['reader_plan'])
    physical=signed(registration['physical_plan'])
    checked(digest(Path(owner.__file__))==registration['physical_worker'][1] and
            digest(Path(readback.__file__))==p['reader_sha256'],'Different original solver or field reader')
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    real,t,ptr,x,d,arrays=load_source(a,p)
    restore(a,p)
    old=copy(a);old.plan=BASE/physical['original_plan'][0];old.plan_sha256=physical['original_plan'][1]
    old.out=a.grid_dir/'material_650';old.grid_dir=a.grid_dir/'material_source_replay'
    old.resume=None;old.resume_sha256=None;old.kernel_cache_mib=0.
    old.out.mkdir(exist_ok=True);old.grid_dir.mkdir(exist_ok=True)
    previous,base,raw_ptr,unused_x,unused_d,unused_f=owner.original_data(a,physical,old.out)
    m=real['measured']
    result=dict(origin=t['origin'],endpoint=p['endpoint'],x=raw(x),d=raw(d),operator=t['operator'],
                original_archive=registration['physical_archive'],original_1024=t['final'],original_512=m['current_512'],
                material=t['full_allowed'],independent_face_grids={str(i):m['faces'][str(i)]['envelope'] for i in (512,1024)},
                same_field_face_comparison=m['faces']['same_field_angular_difference'],sources={},
                new_equilibria=0,new_held_cycle_controls=0)
    dest=a.out/'return105_six_window_positive_quadratures_at_actual_650_field.json'
    save(dest,result)
    class Finished(Exception):pass
    def evaluate(unused_folder,ctrl,rule,unused_start,unused_seed,origin,contract,guard,make_rule,old_face):
        from contact_H040_six_window_angular_panel_source_integrals_4f20805d import integrate
        import contact_H040_six_window_angular_panel_source_integrals_4f20805d as kernel
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        checked(digest(Path(kernel.__file__))==p['panel_kernel_sha256'] and origin==t['origin'] and
                contract==ptr['model_contract']['material']==raw_ptr['model_contract'] and ctrl.operator_identity==t['operator']
                and ctrl.W.shape==(657,650) and ctrl.A.shape==(7,657) and not ctrl.soft and
                [raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference)]==[contract[k] for k in ('A','W','H0')],
                'Different restored material basis or seven control rows')
        uniform=t['final']
        for order,cap in ((5,32),(3,16)):
            source=make_rule(order,1024,cap,0.)
            try:
                stream=source.stream
                checked(stream.rule['order']==order and stream.rule['nt']==1024 and stream.rule['cap_panels']==cap
                        and len(stream.foot.old.old.patches)==len(stream.foot.old.added.patches)==len(stream.foot.added.patches)==2
                        and stream.foot.added.patches==contract['parent']['material_windows']
                        and stream.foot.old.added.patches==previous['sites']['retained_surface_windows']
                        and stream.foot.patches==stream.foot.old.old.patches+stream.foot.old.added.patches+stream.foot.added.patches,
                        'Different actual G3/G5 source or retained two pressure, two surface and two curvature windows')
                if order==5:
                    source.bind_signed(x,1000*uniform['shell_J'],arrays['shell_gradient'],{k:uniform[k] for k in PARTS})
                else:
                    radial_cursor(a.out,ctrl,t,stream)
                _,projected,row=ctrl.read(source,x,d)
                checked(row['x_sha256']==raw(x) and row['d_sha256']==raw(d) and row['operator_identity']==t['operator']
                        and source.traversals==(0 if order==5 else 1), 'Different uniform background source field')
                _,gradient,details=source(x)
                if order==5:
                    checked(ctrl.allowed(row) and np.allclose(projected,arrays['projected_total'],rtol=2e-7,atol=2e-8),
                            'Different original 1024 projected gradient')
                record=integrate(a.out,ctrl,source,x,d,row,gradient,stream.foot.patches,guard)
                record['background']=row
                if order==3:
                    record['background_gradient_arrays']=preserve_arrays(a.out/'independent/g3t1024',
                        dict(shell_gradient=gradient,projected_total=projected))
                result['sources'][source.name]=record
                save(dest,result)
            finally:
                source.stream.close()
        rows=result['sources']
        high=rows['g5t1024']['local_rules']['8']['actual']
        low=rows['g3t1024']['local_rules']['8']['actual']
        fields=('membrane_J','bending_J','shell_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        result['radial_G3_G5_at_angular_order8']={k:compare(low[k],high[k],near_zero=k.endswith('_Nm')) for k in fields}
        gradients=[]
        for key in ('g3t1024','g5t1024'):
            ref=rows[key]['local_rules']['8']['gradient_arrays']['projected_total']
            path=a.out/key/(key+'_split_8')/ref['path']
            checked(digest(path)==ref['npz_sha256'],'Different independently measured projected source')
            with np.load(path,allow_pickle=False) as data:g=data['values'].copy()
            checked(raw(g)==ref['raw_sha256'] and list(g.shape)==ref['shape']==[650],'Different full material projection')
            gradients.append(g)
        result['radial_projected_gradient_difference_inf']=float(np.max(abs(gradients[0]-gradients[1])))
        result['stage']='measured angular and radial source integrals on the same fixed material field'
        save(dest,result)
        raise Finished()
    def select(fn,edits,**kw):
        return evaluate if fn is owner.original.retained.CORRECT else owner.TRANSLATE(fn,edits,**kw)
    try:
        with patch.object(owner.original,'TRUE_TRANSLATE',select),patch.object(owner.original,'material_curvature',owner.signed_curvature(previous)):
            owner.original.run(old)
    except Finished:return 0
    raise ValueError('Did not reach the 650-coordinate material operator')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir','cache'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--kernel-cache-mib',type=float,default=0.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=268.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_return105_positive_quadrature.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
