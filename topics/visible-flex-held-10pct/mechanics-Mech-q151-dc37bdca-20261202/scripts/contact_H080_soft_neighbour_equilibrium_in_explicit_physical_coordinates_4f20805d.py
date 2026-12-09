"""Equilibrate a retained neighbouring H080 field with explicit search coordinates and the original residual scale."""
import argparse
from hashlib import sha256
import inspect
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def raw(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def input_point(p,path):
    receipt=io.doc(p['current'])
    case=receipt.get('actual',receipt)
    cur=case['current']
    io.require(case['degree']==p['degree'] and case['frame']==io.doc(p['inventory'])['curvature6']['final_frame']
               and case['origin']['theta_deg']==p['degree'] and case['origin']['parent_index']==54 and
               io.spec(case['archive'])==p['archives']['field'],'Different archived neighbouring field')
    with ZipFile(path) as pack:
        ptr=json.loads(io.signed_member(pack,cur['pointer']))
        state=io.fields(pack,cur['state'])
        saved=cur['saved_shell_gradient']
        force=io.fields(pack,saved['source'])
        prior=case['current_joint_trial_group']
        if prior:
            io.signed_member(pack,prior['candidates'])
            if prior.get('cursor'):
                io.signed_member(pack,prior['cursor'])
    x,d=state['x'],state['d']
    g=force['gradient']
    sm=json.loads(state['metadata'].item())
    gm=json.loads(force['metadata'].item())
    obs=cur['actual']
    io.require(sm['origin']==ptr['origin']==case['origin'] and sm['model_contract']==ptr['model_contract'] and
               sm['observed']==ptr['observed']==obs and cur['state'][2]==ptr['state_sha256'] and
               cur['point']==[raw(x),raw(d)]==[sm['x_sha256'],sm['d_sha256']] and x.shape==(3027,)
               and d.shape==(2,) and g.shape==(3027,) and np.isfinite(g).all(),'Different original state')
    io.require((gm['g'],gm['owner'],gm['x'])==(raw(g),ptr['model_contract']['local_control'],raw(x)) and
               saved['raw']==raw(g) and saved['energy_Nmm']==gm['Nmm'],'Different original total shell derivative')
    return case,(x,d,g,gm['Nmm'],{k:obs[k] for k in PARTS})


def state_file(folder,index,parent,point,obs,details,forces):
    x,d,g,u,fields=point
    record=dict(index=index,parent=parent,x=raw(x),d=raw(d),gs=raw(g),u=float(u),fields=fields,
                observed=obs,decision=details)
    data=BytesIO()
    np.savez_compressed(data,x=x,d=d,gs=g,gc=forces['contact'],gd=forces['contact_travel'],
                        physical=forces['physical'],travel=forces['travel'],
                        metadata=np.array(json.dumps(record,sort_keys=True,allow_nan=False)))
    b=data.getvalue()
    tag=sha256(b).hexdigest()
    name='states/'+tag+'.npz'
    io.write(folder/name,b)
    io.save(folder/'current.json',dict(index=index,parent=parent,member=name,bytes=len(b),sha256=tag))
    return tag


def get_state(folder):
    ptr=json.loads((folder/'current.json').read_bytes())
    path=folder/io.safe(ptr['member'])
    io.require(path.stat().st_size==ptr['bytes'] and io.digest(path)==ptr['sha256'],'Different committed state')
    with np.load(path,allow_pickle=False) as f:
        x,d,g=(f[k].copy() for k in ('x','d','gs'))
        m=json.loads(f['metadata'].item())
    io.require((raw(x),raw(d),raw(g),ptr['index'],ptr['parent'])==(m['x'],m['d'],m['gs'],m['index'],m['parent']),
               'Different state payload')
    return ptr,m,(x,d,g,m['u'],m['fields'])


def measure(ctrl,rule,oracle,x,d):
    # Keep LoadedControl.read's exact evaluation and record the physical force from the same contact call.
    previous=ctrl.cp.value
    captured=[]
    def record(*args,**kw):
        ret=previous(*args,**kw)
        captured.append(ret)
        return ret
    had='value' in vars(ctrl.cp)
    ctrl.cp.value=record
    try:
        energy,g,obs=ctrl.read(rule,x,d)
    finally:
        if had:
            ctrl.cp.value=previous
        else:
            del ctrl.cp.value
    io.require(len(captured)==1,'Missing live contact evaluation')
    _,gc,gd,_,stats=captured[0]
    u,gs,pieces=rule(x)
    physical=gs+gc
    fingers=gd+ctrl.stiffness*d
    bound=oracle.evaluate(physical,fingers)
    status=bool(obs['proper_pose'] and obs['constraint_residual']<1e-7 and bound['supported'] and
                bound['original_scale_bound'] is not None and bound['original_scale_bound']<=ctrl.p.gtol)
    result=dict(obs,optimizer_projected_inf=obs['projected_inf'],original_scale=bound,
                original_scale_stationary=status,shell_gradient=raw(gs),contact_gradient=raw(gc),
                physical_total=raw(physical),travel_total=raw(fingers))
    return energy,g,result,physical,fingers,(x,d,gs,float(u),pieces),dict(
        contact=gc,contact_travel=gd,physical=physical,travel=fingers)


def tile_function(p):
    source=io.module(p['shared_tiles'])
    text=inspect.getsource(source.shells)
    before='if checkpoint is not None and (done%32==0 or done==len(stream.schedule)):'
    io.require(text.count(before)==1,'Different scalar material checkpoint loop')
    scope=dict(source.shells.__globals__)
    exec(compile(text.replace(before,'if checkpoint is not None:'),str(source.__file__)+'::every_tile','exec'),scope)
    return scope['shells'],source


def direction_at(ctrl,g,physical,fingers,folder,ptr,m,guard):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    name=folder/'directions'/(str(ptr['index'])+'.npz')
    owner=dict(state=ptr['sha256'],operator=ctrl.operator_identity,gradient=raw(g),physical=raw(physical),
               fingers=raw(fingers),index=ptr['index'])
    if name.exists():
        with np.load(name,allow_pickle=False) as f:
            rec=json.loads(f['metadata'].item())
            delta=f['delta'].copy()
        io.require(rec['owner']==owner and raw(delta)==rec['delta'],'Different saved trial direction')
        return delta,rec
    _,_,point=get_state(folder)
    x,d=point[:2]
    matrix,*_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,
                              spring_stiffness=ctrl.stiffness,guard=guard)
    # Update only the shell contribution. Contact is already the exact local physical matrix.
    shell=ctrl.W.T@(ctrl.shell._reference@ctrl.W)
    pairs=[]
    child=m
    next_gs=point[2]
    for _ in range(6):
        parent_hash=child['parent']
        if parent_hash is None:
            break
        parent_path=folder/'states'/(parent_hash+'.npz')
        io.require(io.digest(parent_path)==parent_hash,'Different previous field')
        with np.load(parent_path,allow_pickle=False) as f:
            parent=json.loads(f['metadata'].item())
            parent_gs=f['gs'].copy()
        io.require(raw(parent_gs)==parent['gs'],'Different preceding shell derivative')
        rec=child['decision']
        with np.load(folder/io.safe(rec['direction_member']),allow_pickle=False) as fp:
            v=fp['delta'].copy()
        io.require(raw(v)==rec['direction_sha256'] and rec['parent']==parent_hash,
                   'Different accepted search direction')
        s=rec['alpha']*v[:-2]
        y=ctrl.W.T@(next_gs-parent_gs)
        pairs.append((s,y))
        child=parent
        next_gs=parent_gs
    used=[]
    for s,y in reversed(pairs):
        sy=float(s@y)
        b=shell@s
        sb=float(s@b)
        if np.isfinite([sy,sb]).all() and sy>1e-9*np.linalg.norm(s)*np.linalg.norm(y) and sb>0:
            shell=shell+np.outer(y,y)/sy-np.outer(b,b)/sb
            used.append(dict(s=raw(s),y=raw(y),sTy=sy,sBs=sb))
    matrix[:-2,:-2]+=shell
    radius=float(m['decision'].get('next_radius',2.))
    delta,shift=direction(matrix,g,radius)
    travel=delta[-2:]
    displacement=ctrl.W@delta[:-2]
    slope=float(physical@displacement+fingers@travel)
    io.require(np.isfinite(slope) and slope<0,'Invalid physical descent')
    rec=dict(owner=owner,delta=raw(delta),slope_Nmm=slope,optimizer_slope_Nmm=float(g@delta),
             physical_displacement=raw(displacement),radius=radius,shift=float(shift),pairs=used,
             mode='physical contact plus natural shell and retained positive shell secants')
    buffer=BytesIO()
    np.savez_compressed(buffer,delta=delta,displacement=displacement,metadata=np.array(json.dumps(rec,allow_nan=False)))
    io.write(name,buffer.getvalue())
    return delta,rec


def search(a,p,case,initial,ctrl,oracle,make,guard):
    folder=a.out/'search'
    folder.mkdir(parents=True,exist_ok=True)
    high=make(5,4096,32)
    paired=io.module(p['paired_response'])
    tensor,_,contact_work=paired.components(p['paired_tensor'])
    kernel=io.module(p['paired_kernel'])
    packed,unpack,sweep=kernel.numerical_support()
    from math import fsum
    try:
        if not (folder/'current.json').exists():
            x,d,gs,u,parts=initial
            high.bind_signed(x,u,gs,parts)
            result=measure(ctrl,high,oracle,x,d)
            observed=result[2]
            old=case['current']['actual']
            for k in ('total_potential_J','finger_N','finger_travel_mm','contact_J','upper_drive_torque_Nm',
                      'lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio'):
                io.require(np.allclose(observed[k],old[k],rtol=2e-7,atol=2e-8),'Different same-point response '+k)
            io.require(high.traversals==0 and observed['proper_pose'] and observed['constraint_residual']<1e-7,
                       'Different signed initial physical field')
            state_file(folder,0,None,initial,observed,dict(kind='registered physical state',source=p['current'],
                       original_archive=p['archives']['field'],old_operator=old['operator_identity'],
                       old_candidate_group=case['current_joint_trial_group'],old_work_reused_for_new_coordinates=False),result[6])
        while True:
            guard()
            ptr,m,point=get_state(folder)
            x,d,gs,u,parts=point
            high.bind_signed(x,u,gs,parts)
            energy,g,observed,physical,fingers,_,_=measure(ctrl,high,oracle,x,d)
            io.require(observed['physical_total']==m['observed']['physical_total'] and
                       observed['travel_total']==m['observed']['travel_total'] and
                       energy/1000==m['observed']['total_potential_J'],'Different live physical state')
            if observed['original_scale_stationary']:
                return ptr,point,observed
            delta,direction=direction_at(ctrl,g,physical,fingers,folder,ptr,m,guard)
            step=folder/('step_%04d'%ptr['index'])
            step.mkdir(exist_ok=True)
            for j in range(64):
                guard()
                group=step/('group_%03d'%j)
                group.mkdir(exist_ok=True)
                start=1. if j==0 else json.loads((step/('group_%03d'%(j-1))/'decision.json').read_bytes())['next_alpha']
                alphas=[start,.5*start]
                points=[ctrl.trial(x,d,t*delta) for t in alphas]
                owner=dict(operator=ctrl.operator_identity,parent=ptr['sha256'],direction=direction['delta'],
                           index=ptr['index'],alphas=alphas,points=[[raw(xx),raw(dd)] for xx,dd in points])
                decision=group/'decision.json'
                record=json.loads(decision.read_bytes()) if decision.exists() else None
                if record is not None:
                    io.require(record['owner']==owner,'Different group provenance')
                    if record['selected'] is None:
                        continue
                if all(raw(xx)==raw(x) and raw(dd)==raw(d) for xx,dd in points):
                    io.save(group/'precision_stop.json',dict(owner=owner,reason='Both trial fields round to the parent',
                            original_scale=observed['original_scale'],stationary=False))
                    raise RuntimeError('Trial displacements are not representable; original stationarity remains unresolved')
                anchor=dict(parent=ptr['sha256'],parent_x=raw(x),parent_d=raw(d),
                            source=p['paired_tensor'],operator=ctrl.operator_identity,group=owner)
                valid,pieces=paired.paired_group(high,points,x,owner,anchor,group,group/'tiles.npz',
                                                  guard,packed,unpack,sweep,tensor)
                responses=[]
                values=[]
                for alpha,(xx,dd),ok in zip(alphas,points,valid):
                    if not ok:
                        values.append(None)
                        responses.append(dict(alpha=alpha,eligible=False,reason='nonfinite physical material field'))
                        continue
                    actual=measure(ctrl,high,oracle,xx,dd)
                    e,_,ob=actual[:3]
                    cm,ends=contact_work(ctrl,x,xx,d,dd)
                    io.require(np.allclose(ends,[1000*observed['contact_J'],1000*ob['contact_J']],
                                           rtol=2e-7,atol=2e-12),'Different contact work endpoints')
                    spring=float(.5*ctrl.stiffness*np.longdouble(dd-d)@np.longdouble(dd+d))
                    components=[float(v) for v in pieces[len(responses)]]+[float(cm),spring]
                    change=fsum(components)
                    armijo=1e-4*alpha*direction['slope_Nmm']
                    eligible=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                                  np.isfinite(actual[1]).all() and armijo<0 and change<=armijo)
                    responses.append(dict(alpha=alpha,work_Nmm=change,armijo_Nmm=armijo,eligible=eligible,
                         energy_Nmm=float(e),ordinary_difference_Nmm=float(e-energy),work_components_Nmm=components,
                         contact_endpoint_Nmm=list(map(float,ends)),physical_total=ob['physical_total'],travel_total=ob['travel_total'],
                         endpoint=[raw(xx),raw(dd)],original_scale_stationary=ob['original_scale_stationary']))
                    values.append(actual)
                possible=[i for i,r in enumerate(responses) if r['eligible']]
                selected=min(possible,key=lambda i:responses[i]['work_Nmm']) if possible else None
                next_alpha=.25*start
                if selected is None:
                    fits=[]
                    for r in responses:
                        t=r['alpha']
                        excess=r.get('work_Nmm',np.nan)-t*direction['slope_Nmm']
                        if np.isfinite(excess) and excess>0:
                            fits.append(-direction['slope_Nmm']*t*t/(2*excess))
                    if fits:
                        next_alpha=max(start*1e-7,min(next_alpha,min(fits)))
                new=dict(owner=owner,responses=responses,selected=selected,next_alpha=next_alpha)
                if record is not None:
                    io.require(record==new,'Different completed group on continuation')
                else:
                    io.save(decision,new)
                if selected is None:
                    continue
                actual=values[selected]
                alpha=alphas[selected]
                radius=direction['radius']
                norm=float(np.linalg.norm(delta))
                if alpha<.5:
                    radius=max(1e-8,min(.5*radius,2*alpha*norm))
                elif alpha==1 and norm>=.65*radius:
                    radius=min(100.,2*radius)
                decided=dict(kind='true total potential Armijo',parent=ptr['sha256'],alpha=alpha,
                     direction_member='directions/%d.npz'%ptr['index'],direction_sha256=direction['delta'],
                     decision_member=str(decision.relative_to(folder)),decision_sha256=io.digest(decision),
                     selected=selected,slope_Nmm=direction['slope_Nmm'],next_radius=radius)
                state_file(folder,ptr['index']+1,ptr['sha256'],actual[5],actual[2],decided,actual[6])
                break
            else:
                raise RuntimeError('Original-scale residual remains unsettled after all stored trial pairs')
    finally:
        high.stream.close()


def verification(a,p,case,point,observed,ptr,ctrl,oracle,make,guard):
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from copy import copy
    x,d=point[:2]
    root=a.out/'verification'
    root.mkdir(parents=True,exist_ok=True)
    caller=copy(a)
    caller.out=root
    source=io.module(p['face_reader'])
    shells,_=tile_function(p)
    with ZipFile(p['_field_path']) as z:
        prior=json.loads(io.signed_member(z,case['original_report']))
    io.require(prior['target_degree']==p['degree'] and prior['parent_270']['finger_N']==case['parent_270']['force']
               and prior['verified_270_sources']==case['parent_270']['source_certificate'],
               'Different source-checked 270-degree hand measurements')
    previous=prior['coarse_cycle']
    fingers=observed['finger_N']
    dest=root/'measurements.json'
    terminal=dict(endpoint_sha256=ptr['sha256'],origin=case['origin'])
    result=dict(primary=observed,terminal=terminal,x=raw(x),d=raw(d),operator=ctrl.operator_identity,
        face_grids={},independent_sources={},parent_270=case['parent_270'],path=case['path'],
        parent_to_neighbor_finger_N=[compare(v,w) for v,w in zip(case['parent_270']['force'],fingers,strict=True)],
        coarse_force_references={str(k):dict(reference=previous[str(k)],absolute_difference_N=[
            abs(f-w) for f,w in zip(fingers,previous[str(k)]['observed']['finger_N'],strict=True)])
            for k in case['original_coarse_reference_indices']},
        joint_two_neighbor_peak_comparison=None,old_270_equilibrium_recomputed=False)
    primary_grid=root/'terminal_face_grids'/'48x512.json'
    owner=dict(endpoint=ptr['sha256'],operator=ctrl.operator_identity,x=raw(x),d=raw(d),grid=[48,512])
    if primary_grid.exists():
        doc=json.loads(primary_grid.read_bytes())
        io.require(doc['identity']==owner,'Different saved base face field')
        face=doc['face']
    else:
        guard()
        _,_,_,_,stats=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        level=read_level(ctrl.shell,[('loaded',case['origin']['index'],{'fingers':stats['fingers']},x,d)],48,512)[0]
        face=dict(grid=[48,512],envelope=envelope(level),coordinates=level['extrema'])
        io.save(primary_grid,dict(identity=owner,face=face))
    source.face_checks(caller,ctrl,x,d,terminal,guard,face,result,dest)
    for order,nt,cap in ((3,4096,16),(5,8192,32)):
        rule=make(order,nt,cap)
        try:
            folder=root/rule.name
            folder.mkdir(parents=True,exist_ok=True)
            who=dict(source=rule.name,endpoint=ptr['sha256'],operator=ctrl.operator_identity,x=raw(x),d=raw(d))
            ok,stats=shells(rule,[x],who,folder/'tiles.npz',guard)
            io.require(bool(ok[0]),'Invalid independent material field '+rule.name)
            _,g,other,physical,travel,values,_=measure(ctrl,rule,oracle,x,d)
            metrics={k:compare(observed[k],other[k],near_zero=k.endswith('_Nm')) for k in
                 ('membrane_J','bending_J','shell_J','total_potential_J','contact_J','finger_J',
                  'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')}
            metrics['finger_N']=[compare(v,w) for v,w in zip(fingers,other['finger_N'],strict=True)]
            metrics['quadrature_strain_extrema']={k:compare(observed['quadrature_strain_extrema'][k],v)
                            for k,v in other['quadrature_strain_extrema'].items()}
            data=BytesIO()
            np.savez_compressed(data,shell_gradient=values[2],physical_total=physical,travel_total=travel,
                                optimizer_projected=g)
            io.write(folder/'forces.npz',data.getvalue())
            result['independent_sources'][rule.name]=dict(owner=who,actual=other,tiles=stats['tiles_total'],
                        comparison=metrics,forces_sha256=io.digest(folder/'forces.npz'))
            io.save(dest,result)
        finally:
            rule.stream.close()
    result['all_three_original_scale_stationary']=all(r['actual']['original_scale_stationary']
                       for r in result['independent_sources'].values()) and observed['original_scale_stationary']
    def comparisons(item):
        if isinstance(item,dict) and 'within_two_percent' in item:
            yield item
        elif isinstance(item,dict):
            for child in item.values():
                yield from comparisons(child)
        elif isinstance(item,list):
            for child in item:
                yield from comparisons(child)
    axes=list(comparisons([v['comparison'] for v in result['independent_sources'].values()]))
    faces=list(comparisons([{k:v[k] for k in ('versus_48x512','signed_principal_strains')} for key,v in
                            result['face_grids'].items() if key!='48x512']))
    def summary(rows):
        return dict(registered=len(rows),nonzero_passed=sum(v['within_two_percent'] is True for v in rows),
                    outside_two_percent=sum(v['within_two_percent'] is False for v in rows),
                    absolute_only=[v['absolute_difference'] for v in rows if v['within_two_percent'] is None])
    result['two_percent_summary']=dict(independent_material=summary(axes),face_sampling=summary(faces))
    result['measured_nonzero_comparisons_within_two_percent']=all(v['within_two_percent'] is not False
                                                                  for v in axes+faces)
    result['measurements_complete']=True
    result['case_wide_scientific_acceptance']=None
    # The two independent neighbouring controls live in different archives. Their force comparison
    # is made once both actual measurements exist; a single job cannot decide that joint result.
    io.save(dest,result)
    return result


def run(a):
    file=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(file)
    io.FIXED={row['path']:row for row in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    io.require(io.signed(p['entry'])==HERE and p['schema']=='q151-H080-neighbour-explicit-search-coordinates-v1'
               and p['degree'] in (265,275) and a.minutes==270,'Different physical execution')
    for ref in p['implementations']:
        io.signed(ref)
    io.require(io.signed(p['M20_mapping']).stat().st_size==p['M20_mapping_registration']['bytes'],
               'Different original nested map source')
    io.require(io.module(p['input_helper']) is io,'Different loaded input helper')
    for directory in (a.grid_dir,a.out):
        directory.mkdir(parents=True,exist_ok=True)
    transport=io.module(p['transport'])
    mark=io.producer(file,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    io.save(a.out/io.ORIGIN,mark)
    io.restore(p,a,transport)
    paths=io.archives(p,a,transport)
    native=io.doc(p['native_cycle'])
    man=io.doc(p['frozen_manifest'])
    geom=io.doc(p['inventory'])['phase12']['material_geometry']
    io.require(man['source_fields_sha256']==geom and all(io.digest(a.cache/k)==h for k,h in geom.items()),
               'Different natural material input files')
    original=io.module(p['freezer'])
    before=time.monotonic()
    def guard():
        if time.monotonic()-before>=a.minutes*60:
            raise TimeoutError('Saved committed physical fields and every completed material tile')
    with tempfile.TemporaryDirectory(prefix='q151-H080-neighbour-source-') as td:
        frozen,upstream=original.freeze(Path(td),man)
        model=native['model_source_sha256']
        prior=[Path(name).stem for name in model if Path(name).stem in sys.modules]
        io.require(not prior and all(io.digest(frozen/io.safe(k))==v for k,v in model.items()),
                   'Different frozen coordinate-producing sources')
        sys.path.insert(0,str(frozen))
        try:
            geometry=io.module(p['frame_worker'])
            ctrl,oracle,make,frame=geometry.frame(a,p,paths,guard)
            loaded={k: str(Path(sys.modules[Path(k).stem].__file__).resolve()) for k in model
                    if Path(k).stem in sys.modules}
            io.require(all(Path(path)==(frozen/io.safe(k)).resolve() for k,path in loaded.items()),
                       'Different imported physical module')
            io.save(a.out/'coordinates'/'sources.json',dict(model=model,loaded=loaded,upstream=upstream,
                         natural_source=geom,source_commit=man['source_commit'],native=p['native_cycle']))
            case,initial=input_point(p,paths['field'])
            result=search(a,p,case,initial,ctrl,oracle,make,guard)
            ptr,point,observed=result
            end=verification(a,dict(p,_field_path=paths['field']),case,point,observed,ptr,ctrl,oracle,make,guard)
            return 0 if (end['all_three_original_scale_stationary'] and
                         end['measured_nonzero_comparisons_within_two_percent']) else 2
        finally:
            sys.path.remove(str(frozen))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    try:
        sys.exit(run(a))
    except Exception as error:
        io.save(a.out/'H080_neighbour_coordinates_stop.json',dict(type=type(error).__name__,
                   error=str(error),trace=traceback.format_exc()[-4500:]))
        raise
