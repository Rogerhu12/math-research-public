"""Measure a five-degree neighbor of the retained 270-degree fixed synchronous H020 equilibrium."""
import argparse
from hashlib import sha256
import inspect
import io
import json
from pathlib import Path
import traceback
from zipfile import ZipFile

import contact_H020_fixed_270_H040_soft_115_same_fine_penalty_4f20805d as producer
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]


def check(ok, message):
    if not ok:raise ValueError(message)


def signed(path, sha):
    b=path.read_bytes()
    check(sha256(b).hexdigest()==sha,'Changed '+str(path))
    return json.loads(b)


def retained(a,p,proof):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw,digest
    archive=p['archive']
    name=a.grid_dir/'actual_penalty256_270.zip'
    if not name.is_file() or name.stat().st_size!=archive['archive_bytes'] or digest(name)!=archive['archive_sha256']:
        transport.archive_download(archive,name)
    check(digest(name)==proof['artifact']['zip_sha256']==archive['archive_sha256'] and
          proof['artifact']['id']==archive['archive_id'] and name.stat().st_size==proof['artifact']['bytes'],
          'Different retained fixed synchronous equilibrium')
    with ZipFile(name) as z:
        def get(path,sig):
            b=z.read(path)
            check(sha256(b).hexdigest()==sig,'Different retained member '+path)
            return b
        spec=next(r for r in proof['members'] if r['member']=='field/terminal.json')
        t=json.loads(get(spec['member'],spec['sha256']))
        check(t['endpoint_sha256']==proof['current_endpoint'] and t['stage']=='complete' and t['full_allowed']==632
              and t['gradient_arrays']==proof['current_gradient_members'] and t['final']==proof['current_equilibrium']
              and t['origin']['index']==54 and t['origin']['theta_deg']==270. and t['origin']['direction']=='increasing',
              'Different actual 270-degree endpoint')
        with np.load(io.BytesIO(get('field/'+t['endpoint'],t['endpoint_sha256'])),allow_pickle=False) as n:
            x,d=n['x'].copy(),n['d'].copy()
        check(x.shape==(639,) and d.shape==(2,) and not np.any(d) and
              (raw(x),raw(d))==(t['final']['x_sha256'],t['final']['d_sha256']),'Different 270-degree field or grip')
        values={}
        for key,rec in t['gradient_arrays'].items():
            with np.load(io.BytesIO(get('field/'+rec['path'],rec['npz_sha256'])),allow_pickle=False) as n:
                v=n['values'].copy()
            check(raw(v)==rec['raw_sha256'] and list(v.shape)==rec['shape'],'Different retained '+key)
            values[key]=v
        return t,x,d,values


def local(a,p,ctrl,high,contract,guard,rule,cycle,stationary_field):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw,digest,save
    from contact_measured_force_phase_continue_4f20805d import save_gradient
    from contact_held_finger_vector_4f20805d import finger_vectors
    proof=signed(BASE/p['fine_270'][0],p['fine_270'][1])
    t,x,d,values=retained(a,p,proof)
    f=t['final']
    check(ctrl.A.shape==(7,639) and ctrl.W.shape==(639,632) and
          ctrl.p.penalty==256. and ctrl.p.h==.2 and ctrl.p.gap=='fixed' and ctrl.p.end=='sync'
          and ctrl.operator_identity==t['operator'] and ctrl.theta==np.deg2rad(270.) and high.name=='g5t512',
          'Different original H020 synchronous frame or fingers')
    before=high.traversals
    parts={k:f[k] for k in ('shell_J','membrane_J','bending_J','min_area_ratio','quadrature_strain_extrema')}
    high.bind_signed(x,1000*f['shell_J'],values['shell_gradient'],parts)
    replay=ctrl.read(high,x,d)
    _,gc,gd,_,_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    close=lambda a,b:np.allclose(a,b,rtol=2e-7,atol=2e-8)
    check(high.traversals==before and ctrl.allowed(replay[2]) and
          all(close(a,values[k]) for k,a in [('contact_gradient',gc),('contact_travel_gradient',gd),
              ('fixed_gap_travel',d),('projected_total',replay[1])]) and
          all(close(replay[2][k],f[k]) for k in ('finger_N','membrane_J','bending_J','total_potential_J',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')),
          'The original fixed-grip 270-degree equilibrium changed')
    degree=p['target_degree'];idx=degree//5
    check(degree in (265,275) and len(cycle['states'])==145 and cycle['states'][54]['direction']=='increasing',
          'Different original chronological comparison')
    original={str(i):cycle['states'][i] for i in (53,54,55,89,90,91)}
    for i,obs in original.items():
        j=int(i)
        check(abs(obs['theta_deg']-5*min(j,144-j))<1e-9,'Different archived sequence')
    owner=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    new=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,np.deg2rad(float(degree)),owner)
    new.refine_contact_switch=True
    start=new.read(high,x,d)
    check(high.traversals==before and new.operator_identity!=ctrl.operator_identity,'Different neighboring actuator')
    mode='advance from outgoing 270 to 275' if degree==275 else 'local unloading from outgoing 270 to 265'
    arrival=dict(degrees=degree,path=mode,parent_endpoint=t['endpoint_sha256'],parent_x=raw(x),parent_d=raw(d),
                 parent_operator=ctrl.operator_identity,neighbor_operator=new.operator_identity,material_source='g5t512')
    origin=dict(index=idx,theta_deg=degree,source_270=t['origin'],source_endpoint=t['endpoint_sha256'],path=mode)
    out=a.out/'neighbor_270_measured_fixed_sync_response.json'
    report=dict(stage='initial neighbor control',origin=origin,old_270=f,initial=start[2],physical_contract=arrival,
                original_same_fixture_cycle_sha256=p['coarse_cycle_sha256'],coarse_same_angle_states={
                    key:{k:row[k] for k in ('theta_deg','direction','stationary','fingers',
                      'projected_amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','total_potential_J')}
                    for key,row in original.items()},new_main_cycle_controls=0)
    save(out,report)
    check(digest(inspect.getsourcefile(stationary_field))==p['solver_sha256'],'Different 639-coordinate field corrector')
    source=inspect.getsource(stationary_field)
    end="    spec,cal=ctrl.spectrum(high,x,d,guard)"
    check(source.count(end)==1,'Different end of independent material and face measurements')
    original_snapshot=stationary_field.__globals__['snapshot']
    def snapshot(folder,cx,cd,where,model,tag,obs):
        q=raw(cx)
        check(obs['operator_identity']==new.operator_identity,'Different accepted neighboring control')
        if q not in high.values:
            # Rejected trial points can evict the last accepted material state from the live rule.
            with np.load(folder/('saved_g5_'+q+'.npz'),allow_pickle=False) as record:
                stored=record['gradient'].copy()
                meta=json.loads(record['metadata'].item())
            check((meta['owner'],meta['x'],meta['g'])==(new.operator_identity,q,raw(stored))
                  and stored.shape==(639,) and np.isfinite(stored).all()
                  and abs(meta['Nmm']/1000-obs['shell_J'])<=2e-11,'Different saved shell force at this accepted point')
            high.bind_signed(cx,meta['Nmm'],stored,meta['material'])
        e,g,terms=high.values[q];save_gradient(folder,cx,e,g,terms,new.operator_identity)
        return original_snapshot(folder,cx,cd,where,model,tag,obs)
    env=dict(stationary_field.__globals__,snapshot=snapshot)
    exec(compile(source[:source.index(end)]+'    return terminal\n',str(HERE)+'::neighbor_correct','exec'),env)
    folder=a.out/'field'
    finish=env['stationary_field'](folder,new,high,start,(x.copy(),d.copy()),origin,arrival,guard,rule,None)
    report.update(stage=finish['stage'],endpoint=finish['endpoint_sha256'],current=finish['final'],
                  independent_sources=finish.get('source_axes',{}),face=finish.get('face'))
    if finish['stage']=='accepted source, independent rules and peaks':
        with np.load(folder/finish['endpoint'],allow_pickle=False) as bundle:xx,dd=bundle['x'].copy(),bundle['d'].copy()
        check(digest(folder/finish['endpoint'])==finish['endpoint_sha256'] and new.allowed(finish['final'])
              and (raw(xx),raw(dd))==(finish['final']['x_sha256'],finish['final']['d_sha256']),'Different neighboring outcome')
        st=ctrl.cp.value(xx,new.theta,dd,new.p.penalty)[-1]
        report.update(hand=finish['hand'],vectors=finger_vectors(ctrl.cp,xx,new.theta,dd,new.p.penalty,st,guard),
                      opening_change_N=[w-v for v,w in zip(f['finger_N'],finish['final']['finger_N'],strict=True)])
        row=original[str(idx)]
        entries={'drive_torque_Nm':row['drive_torque_Nm'],'upper_drive_torque_Nm':row['upper_drive_torque_Nm'],
                 'lower_drive_torque_Nm':row['lower_drive_torque_Nm'],'amplitude_ratio':row['projected_amplitude_ratio'],
                 'total_potential_J':row['total_potential_J']}
        coarse_fingers=[v['outward_center_force_N'] for v in row['fingers']]
        def compare(v,w):
            scale=max(abs(v),abs(w))
            return dict(coarse=v,local=w,signed_difference=w-v,relative_absolute_difference=abs(w-v)/scale if scale>1e-12 else None)
        report['comparison_at_same_angle']=dict(index=idx,control_history=(
            'same outgoing step near 270' if degree==275 else 'earlier outward control compared with local unloading'),
            scalar={k:compare(v,finish['final'][k]) for k,v in entries.items()},
            finger_N=[compare(v,w) for v,w in zip(coarse_fingers,finish['final']['finger_N'],strict=True)])
    save(out,report)
    return 0 if finish['stage']=='accepted source, independent rules and peaks' else 2


def run(a):
    from contact_F15_30deg_fine_4f20805d import digest
    p=signed(a.plan,a.plan_sha256)
    a.registration=BASE/p['original_plan'][0];a.registration_sha256=p['original_plan'][1]
    a.weight_source=BASE/p['weight_source'][0];a.weight_source_sha256=p['weight_source'][1]
    a.stage='execute';a.profile='registered_arrays'
    reg=signed(a.registration,a.registration_sha256)
    frame=signed(BASE/reg['frame_plan'],reg['frame_plan_sha256'])
    check(digest(producer.__file__)==p['producer'][1] and Path(producer.__file__).name==Path(p['producer'][0]).name
          and digest(a.weight_source)==a.weight_source_sha256 and frame['native_cycle_sha256']==p['coarse_cycle_sha256']
          and reg['fixture']=='H020-fixed-sync','Different original fixed synchronous assembly')
    old=inspect.getsource(producer.execute)
    line="            report=dict(stage='same-field penalty replay'"
    check(old.count(line)==1,'Different original 256-penalty control')
    pre=old[:old.index(line)]+"""            return local(a,neighbour_request,ctrl,high,contract,guard,rule,cycle,stationary_field)
        finally:
            high.stream.close()
"""
    env=dict(producer.execute.__globals__,local=local,neighbour_request=p)
    exec(compile(pre,str(HERE)+'::accepted_270_assembly','exec'),env)
    dispatch=producer.run
    from types import FunctionType
    return FunctionType(dispatch.__code__,dict(dispatch.__globals__,execute=env['execute']),dispatch.__name__,dispatch.__defaults__,dispatch.__closure__)(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    try:
        raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        (a.out/'failure_neighbor.json').write_text(json.dumps(dict(type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-5000:]),allow_nan=False)+'\n')
        raise
