"""Evaluate the registered held field on positive two-dimensional support rules and correct its original control when requested."""
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_positive_two_dimensional_material_quadrature_on_local_shoulder_windows_4f20805d as panels

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
def check(ok,reason):
    if not ok:raise ValueError(reason)
def digest(path):return sha256(Path(path).read_bytes()).hexdigest()
def raw(value):return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()
def save(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,allow_nan=False,separators=(',',':'))+'\n')
def download(spec,destination):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    transport.archive_download(spec,destination)
def signed(pair):
    path=BASE/pair[0]
    check(digest(path)==pair[1],'Different registered numerical source '+str(path))
    return json.loads(path.read_bytes())

def replace(fn,old,new,**names):
    body=inspect.getsource(fn)
    check(body.count(old)==1,'Different numerical entry '+fn.__name__)
    env=dict(fn.__globals__,**names)
    exec(compile(body.replace(old,new),str(HERE)+'::'+fn.__name__,'exec'),env)
    return env[fn.__name__]

def extract(z,folder,name,ref):
    member=Path(name)
    check(not member.is_absolute() and '..' not in member.parts,'Invalid material record')
    b=z.read(name)
    check(sha256(b).hexdigest()==ref,'Different stored numerical material: '+name)
    if folder is not None:
        f=folder/member;f.parent.mkdir(exist_ok=True,parents=True);f.write_bytes(b)
    return b

def radial(folder,ctrl,x,d,rule,origin):
    from contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d import accumulator
    import contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d as scalar
    check(digest(Path(scalar.__file__))=='800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f',
          'Different reference radial tile integral')
    body=inspect.getsource(accumulator)
    for old,new in [('stream.size == 2439 and ctrl.W.shape == (2439,2433)','stream.size == expected_size and ctrl.W.shape==expected_shape'),
        ('len(stream.u) == 8192','len(stream.u) == expected_nt'),("folder/'independent/g5t8192'","folder/'original_uniform_tiles'")]:
        check(body.count(old)==1,'Different native material cursor')
        body=body.replace(old,new)
    env=dict(accumulator.__globals__,HERE=HERE,ENDPOINT=raw(x),expected_size=len(x),expected_shape=ctrl.W.shape,expected_nt=len(rule.stream.u))
    exec(compile(body,str(HERE)+'::current_material_integral','exec'),env)
    t=dict(final=dict(x_sha256=raw(x),d_sha256=raw(d)),operator=ctrl.operator_identity,origin=origin)
    env['accumulator'](folder,ctrl,t,rule.stream)

def array(folder,ref,size):
    fn=folder/ref['path']
    check(digest(fn)==ref['npz_sha256'],'Different archived numerical force')
    with np.load(fn,allow_pickle=False) as f: value=f['values'].copy()
    check(raw(value)==ref['raw_sha256'] and tuple(ref['shape'])==value.shape==(size,) and np.isfinite(value).all(),
          'Different material force component')
    return value

def after(a,p,ctrl,make,x0,d0,original_row,original_g,origin,contract,guard,stored):
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    check(ctrl.operator_identity==p['operator']==original_row['operator_identity'] and
          (raw(x0),raw(d0))==(p['x'],p['d'])==(original_row['x_sha256'],original_row['d_sha256']) and
          list(ctrl.W.shape)==p['W_shape'] and list(ctrl.A.shape)==p['A_shape'] and
          (raw(ctrl.W),raw(ctrl.A),raw(ctrl.shell._reference))==(contract['W'],contract['A'],contract['H0']) and
          (ctrl.p.h,ctrl.p.gap,ctrl.p.end,origin['index'])==tuple(p['fixture']) and ctrl.p.gtol==2.e-5,
          'Different held material field, signed controls, operator or stationarity tolerance')
    output=a.out/'positive_material_rules_and_measured_held_field.json'
    result=dict(origin=origin,operator=ctrl.operator_identity,original=original_row,original_x=raw(x0),
                original_d=raw(d0),original_field=p['endpoint'],case=p['case'],new_path_controls=0,accepted_updates=[])
    save(output,result)
    def measure(x,d,order):
        where=a.out/'material_fields'/(raw(x)+'_'+raw(d))
        where.mkdir(parents=True,exist_ok=True)
        nt=p['angular_background']
        rule=make(order,nt,32 if order==5 else 16,0.)
        try:
            check(rule.name=='g%dt%d'%(order,nt) and rule.stream.foot.patches==p['sites'] and
                  rule.stream.size==len(x),'Different compact shoulder directions or scalar material source')
            rec=where/(rule.name+'_measured.json')
            folder=where/rule.name
            if rec.exists():
                data=json.loads(rec.read_bytes())
                check(data['orders']['8']['actual']['operator_identity']==ctrl.operator_identity and
                      (data['orders']['8']['actual']['x_sha256'],data['orders']['8']['actual']['d_sha256'])==(raw(x),raw(d)),
                      'Different saved material evaluation')
            else:
                if raw(x)==raw(x0) and order==5:
                    f,grad=original_row,original_g
                    rule.bind_signed(x,1000*f['shell_J'],grad,{k:f[k] for k in ('membrane_J','bending_J','shell_J')})
                elif raw(x)==raw(x0) and order in stored:
                    f,grad=stored[order]
                    rule.bind_signed(x,1000*f['shell_J'],grad,{k:f[k] for k in ('membrane_J','bending_J','shell_J')})
                else:radial(folder,ctrl,x,d,rule,origin)
                _,_,f=ctrl.read(rule,x,d)
                grad=rule(x)[1]
                data=panels.integrate(where,ctrl,rule,x,d,f,grad,p['sites'],guard)
                data['uniform']=f
                save(rec,data)
            def forces(n):
                section=data['orders'][str(n)]
                deps=section['arrays'];loc=folder/('order_'+str(n))
                return (section['actual']['total_potential_J']*1000,
                        array(loc,deps['projected_total'],ctrl.W.shape[1]+(2 if ctrl.soft else 0)),
                        section['actual'],array(loc,deps['shell_gradient'],len(x)))
            return data,forces(8)
        finally:rule.stream.close()
    x,d=x0.copy(),d0.copy()
    field=a.out/'accepted_material_field.npz'
    baseHs=ctrl.W.T@ctrl.shell._reference@ctrl.W
    Hs=(baseHs+baseHs.T)/2
    radius=2.
    if field.exists():
        with np.load(field,allow_pickle=False) as f:
            m=json.loads(f['metadata'].item());x,d=f['x'].copy(),f['d'].copy()
            steps=f['secant_s'].copy();ys=f['secant_y'].copy()
        check(m['origin']==p['endpoint'] and m['plan']==a.plan_sha256 and m['payload']==[raw(v) for v in (x,d,steps,ys)],
              'Different last accepted physical update')
        result['accepted_updates']=m['history'];radius=m['radius']
    else:steps=np.empty((0,ctrl.W.shape[1]));ys=steps.copy()
    def update(H,s,y):
        hs=H@s;q=float(s@hs);wy=float(s@y)
        if q>0 and wy>1e-9*np.linalg.norm(s)*np.linalg.norm(y):
            return H+np.outer(y,y)/wy-np.outer(hs,hs)/q
        return H
    for s,y in zip(steps,ys,strict=True):Hs=update(Hs,s,y)
    data,v=measure(x,d,5)
    result.update(stage='original positive material rules measured',current=v[2],primary=data)
    save(output,result)
    if p['correct']:
        for it in range(len(result['accepted_updates']),80):
            if ctrl.allowed(v[2]):break
            guard()
            hc,_,_,active=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=ctrl.stiffness,guard=guard)
            n=ctrl.W.shape[1]
            hc[:n,:n]+=Hs
            delta,shift=direction(hc,v[1],radius)
            slope=float(delta@v[1])
            check(np.isfinite(slope) and slope<0,'No descent direction on the measured high rule')
            accepted=False
            for j in range(13):
                guard();alpha=2.**(-j)
                nx,nd=ctrl.trial(x,d,alpha*delta)
                pose=ctrl.ex.pose_branch(nx,ctrl.p.end=='sync')
                if not pose['proper_pose'] or np.max(abs(ctrl.rows@nx))>=1.e-7:continue
                try:trial,other=measure(nx,nd,5)
                except ValueError as exc:
                    if str(exc) not in ('Degenerate or nonfinite fine-rule field','Invalid deformed material shoulder',
                                        'Invalid material shell evaluation','Invalid original material rectangle'):raise
                    continue
                ok=bool(other[2]['proper_pose'] and other[2]['constraint_residual']<1.e-7 and np.isfinite(other[1]).all()
                    and other[0]<=v[0]+1.e-4*alpha*slope)
                with (a.out/'positive_source_trials.jsonl').open('a') as f:
                    f.write(json.dumps(dict(i=it,alpha=alpha,slope=slope,x=raw(nx),d=raw(nd),energy_J=other[0]/1000,
                        residual=other[2]['projected_inf'],accepted=ok),separators=(',',':'))+'\n')
                if not ok:continue
                dx=alpha*delta[:n];yg=ctrl.W.T@(other[3]-v[3])
                Hs=update(Hs,dx,yg)
                steps=np.vstack((steps,dx));ys=np.vstack((ys,yg))
                x,d=nx,nd;data,v=trial,other
                if alpha<.5:radius=max(1e-8,radius*.5)
                elif alpha==1 and np.linalg.norm(delta)>=.65*radius:radius=min(100.,2*radius)
                result['accepted_updates'].append(dict(i=it,x=raw(x),d=raw(d),alpha=alpha,residual=v[2]['projected_inf'],shift=shift))
                m=dict(origin=p['endpoint'],plan=a.plan_sha256,payload=[raw(arr) for arr in (x,d,steps,ys)],
                       history=result['accepted_updates'],radius=radius)
                tmp=field.with_suffix('.tmp')
                with tmp.open('wb') as f:np.savez(f,metadata=np.array(json.dumps(m)),x=x,d=d,secant_s=steps,secant_y=ys)
                tmp.replace(field)
                result.update(stage='accepted positive material correction',current=v[2],primary=data)
                save(output,result);accepted=True
                break
            if not accepted:
                result['step_stop']='None of the thirteen original Armijo trial lengths reduced the measured high-rule potential'
                break
    lower,_=measure(x,d,3)
    check(data['orders']['8']['actual']['x_sha256']==lower['orders']['8']['actual']['x_sha256']==raw(x),'Different radial comparison field')
    result['radial_comparison']=lower
    keys=('membrane_J','bending_J','shell_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
    result['adjacent_material_outputs']={k:compare(lower['orders']['8']['actual'][k],v[2][k],near_zero=k.endswith('_Nm')) for k in keys}
    result['projected_differences']={}
    for label,z in [('G5',data),('G3',lower)]:
        result['projected_differences'][label+'_4_to_8']=z['projected_difference_inf']
    result['positive_source_stationarity']={tag+str(n):m['orders'][str(n)]['allowed']
        for tag,m in [('G3',lower),('G5',data)] for n in (4,8)}
    if ctrl.allowed(v[2]):
        stats=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)[-1]
        result['faces']={}
        for nr,nt in p['face_grids']:
            guard()
            row=read_level(ctrl.shell,[('loaded',origin['index'],stats,x,d)],nr,nt)[0]
            result['faces'][str(nr)+'x'+str(nt)]=dict(envelope=envelope(row),coordinates=row['extrema'])
    result.update(stage='actual positive rules at the retained material field',current=v[2],endpoint_x=raw(x),endpoint_d=raw(d))
    save(output,result)
    return result

def archive_fields(a,p,report):
    dest=a.grid_dir/'previous_source.zip'
    download(p['source_archive'],dest)
    check(digest(dest)==p['source_archive']['archive_sha256'] and dest.stat().st_size==p['source_archive']['archive_bytes'],
          'Different original material archive')
    with ZipFile(dest) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate numerical member')
        check(json.loads(extract(z,None,p['report_member'],p['received'][1]))==report,'Different real original report')
        if p['case']=='fixed_free75':
            rec=report['sources']['g3t512']
            gradient=rec['complete_gradient_arrays']['shell_gradient'];f=rec['actual']
            folder='independent/g3t512/'
        else:
            rec=report['sources']['g3t1024']
            gradient=rec['background_gradient_arrays']['shell_gradient'];f=rec['background']
            folder='independent/g3t1024/'
        b=extract(z,None,folder+gradient['path'],gradient['npz_sha256'])
        with np.load(BytesIO(b),allow_pickle=False) as nf:g=nf['values'].copy()
        check(raw(g)==gradient['raw_sha256'] and list(g.shape)==gradient['shape']==[p['W_shape'][0]]
              and (f['x_sha256'],f['d_sha256'],f['operator_identity'])==(p['x'],p['d'],p['operator']),
              'Different independent material field or complete stored gradient')
    return {3:(f,g)}

def original_args(a,p):
    import importlib
    source=BASE/p['producer'][0]
    check(digest(source)==p['producer'][1],'Different physical owner for the material operator')
    op=importlib.import_module(source.stem)
    child=copy(a)
    child.out=a.grid_dir/'held_material_replay';child.out.mkdir(exist_ok=True)
    child.grid_dir=a.grid_dir/'original_frames';child.grid_dir.mkdir(exist_ok=True)
    child.plan=BASE/p['physical_plan'][0];child.plan_sha256=p['physical_plan'][1]
    child.resume=None;child.resume_sha256=None;child.kernel_cache_mib=0.
    return child,op

def fixed(a,p,report):
    data=archive_fields(a,p,report)
    signed(p['physical_plan'])
    child,op=original_args(a,p)
    if p['case']=='fixed_free75':
        anchor='        for order,nt,cap in ((3,512,16),(5,256,32)):'
        call="        after(ctrl,make,x,d,base,arrays['shell_gradient'],origin,contract,guard)\n        raise Finished()\n"
    else:
        anchor='                record=integrate(a.out,ctrl,source,x,d,row,gradient,stream.foot.patches,guard)'
        call="                after(ctrl,make_rule,x,d,row,gradient,origin,contract,guard)\n                raise Finished()\n"
    def actual(ctrl,make,x,d,base,g,origin,contract,guard):
        check(report['actual_512' if p['case']=='fixed_free75' else 'original_1024']['x_sha256']==raw(x),
              'Different original measured fixed field')
        return after(a,p,ctrl,make,x,d,base,g,origin,contract,guard,data)
    replay=replace(op.run,anchor,call+anchor,after=actual)
    return replay(child)

def compliant(a,p,report):
    import importlib
    signed(p['physical_plan'])
    child,op=original_args(a,p)
    reader=importlib.import_module((BASE/p['reader'][0]).stem)
    check(digest(Path(reader.__file__))==p['reader'][1],'Different material field reader')
    registration=signed(p['reader_plan'])
    check(registration['archive']==p['source_archive'] and registration['worker']==p['producer']
          and registration['physical_plan']==p['physical_plan'],'Different original source registration')
    job=signed(registration['job'])
    check(job['script']==Path(op.__file__).name,'Different original 90-degree numerical entry')
    for key in ('registration','resume','segment'):
        i=job['args'].index('--'+key)
        path=job['args'][i+1]
        check(path.startswith('{task}/') and job['args'][i+2]=='--'+key+'-sha256','Different material reconstruction request')
        ref=[path[7:],job['args'][i+3]]
        signed(ref);setattr(child,key,BASE/ref[0]);setattr(child,key+'_sha256',ref[1])
    child.segment_resume=child.segment_resume_sha256=child.material_resume=child.material_resume_sha256=None
    child.through_index=144
    zpath=a.grid_dir/'original_90_free_springs.zip'
    download(p['source_archive'],zpath)
    with ZipFile(zpath) as z:
        check(reader.measurements(z,registration,signed(p['physical_plan']))==report
              and report['terminal_stage']=='accepted source, independent rules and peaks' and
              report['independent_sources']['g3t512']['stationary'] and not report['independent_sources']['g5t256']['stationary'],
              'Different original 90-degree interval or spring-held stationary field')
        terminal=json.loads(extract(z,None,'peak_field/terminal.json',report['source_members']['peak_field/terminal.json']['sha256']))
        ptr=json.loads(extract(z,None,'peak_field/progress.json',report['source_members']['peak_field/progress.json']['sha256']))
        b=extract(z,None,'peak_field/'+terminal['endpoint'],p['endpoint'])
        with np.load(BytesIO(b),allow_pickle=False) as f:x,d=f['x'].copy(),f['d'].copy()
        vectors={}
        for name,rec in terminal['gradient_arrays'].items():
            b=extract(z,None,'peak_field/'+rec['path'],rec['npz_sha256'])
            with np.load(BytesIO(b),allow_pickle=False) as f:vectors[name]=f['values'].copy()
            check(raw(vectors[name])==rec['raw_sha256'] and list(vectors[name].shape)==rec['shape'],'Different physical force')
        for directory,rec in report['retained_frame_members'].items():
            identity=json.loads(extract(z,child.out,directory+'/identity.json',rec['identity']['sha256']))
            check(identity['owner']==ptr['model_contract']['parent'],'Different saved 90-degree material owner')
            for item in identity['arrays'].values():
                extract(z,child.out,directory+'/'+item['path'],item['npz_sha256'])
    class Finished(Exception):pass
    def measured(folder,ctrl,high,unused_start,unused_seed,origin,contract,guard,make,face):
        f=terminal['final']
        check(origin==terminal['origin'] and contract==ptr['model_contract'] and ctrl.soft and ctrl.stiffness==1. and
              np.array_equal(vectors['spring_gradient'],d),'Different spring-held operator and actual travel')
        high.bind_signed(x,1000*f['shell_J'],vectors['shell_gradient'],{k:f[k] for k in op.PARTS})
        _,g,row=ctrl.read(high,x,d)
        check(np.allclose(g,vectors['projected_total'],rtol=2e-7,atol=2e-8) and ctrl.allowed(row),'Different high-rule held balance')
        after(a,p,ctrl,make,x,d,row,vectors['shell_gradient'],origin,contract,guard,{})
        raise Finished()
    try:
        with patch.object(op,'correct',measured):op.run(child)
    except Finished:return 0
    raise ValueError('Original 90-degree operator was not reached')

def run(a):
    p=json.loads(a.plan.read_bytes())
    check(digest(a.plan)==a.plan_sha256 and digest(Path(panels.__file__))==p['panel_kernel_sha256'],'Different signed material request')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    report=signed(p['received'])
    if p['case']=='soft_sync90':return compliant(a,p,report)
    check(p['case'] in ('fixed_free75','fixed_sync105'),'Unknown measured held field')
    return fixed(a,p,report)

if __name__=='__main__':
    import argparse
    import traceback
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'actual_positive_material_source_stop.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
