"""Continue the nonstationary embedded F51 point with true physical work and the original field tests."""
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
from types import FunctionType,SimpleNamespace
from zipfile import ZipFile
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
SCHEMA='q151-H060-F51-new-physical-pose-chart-and-original-108-directions-v2'
ORIGIN='H060_mobile_F51_producer.json'


def save_anchors(folder,cp):
    """Preserve the two active-band arrays used by the original exact contact replay."""
    root=folder/'contact_anchors'
    root.mkdir(parents=True,exist_ok=True)
    bands=[]
    for band in cp.bands:
        rows=[]
        for field in ('anchor_x','anchor_pos'):
            data=np.ascontiguousarray(getattr(band,field))
            key=raw(data)
            index=root/(key+'.json')
            descriptor=dict(shape=list(data.shape),dtype=data.dtype.str,raw=key)
            if not index.exists():
                flat=data.reshape(-1)
                parts=[]
                for offset in range(0,len(flat),400000):
                    part=flat[offset:offset+400000]
                    b=BytesIO()
                    np.savez_compressed(b,values=part)
                    content=b.getvalue()
                    name=key+'_'+str(offset)+'.npz'
                    io.require(len(content)<5000000,'Oversized original contact anchor')
                    io.write(root/name,content)
                    parts.append([name,len(content),sha256(content).hexdigest(),raw(part),offset,len(part)])
                io.save(index,dict(descriptor,parts=parts))
            else:
                got=json.loads(index.read_bytes())
                io.require(all(got[k]==v for k,v in descriptor.items()),'Different existing contact field')
            rows.append([index.name,io.digest(index)])
        bands.append(rows)
    data=(json.dumps(bands,separators=(',',':'))+'\n').encode()
    key=sha256(data).hexdigest()
    path=root/('bands_'+key+'.json')
    if not path.exists():
        io.write(path,data)
    else:
        io.require(io.digest(path)==key,'Different saved contact anchors')
    return key


def restore_anchors(folder,cp,key):
    root=folder/'contact_anchors'
    data=(root/('bands_'+key+'.json')).read_bytes()
    io.require(sha256(data).hexdigest()==key,'Different committed anchor list')
    bands=json.loads(data)
    io.require(len(bands)==len(cp.bands),'Different contact band count')
    for band,refs in zip(cp.bands,bands,strict=True):
        for field,(name,h) in zip(('anchor_x','anchor_pos'),refs,strict=True):
            index=root/io.safe(name)
            io.require(io.digest(index)==h,'Different stored anchor index')
            meta=json.loads(index.read_bytes())
            current=getattr(band,field)
            io.require(list(current.shape)==meta['shape'] and current.dtype.str==meta['dtype'],
                       'Different actual contact-band geometry')
            if raw(current)==meta['raw']:
                continue
            parts=[]
            count=0
            for n,size,digest,arr_sha,offset,number in meta['parts']:
                child=root/io.safe(n)
                io.require(offset==count and child.stat().st_size==size and io.digest(child)==digest,'Different band payload')
                with np.load(child,allow_pickle=False) as f:
                    arr=f['values'].copy()
                io.require(arr.dtype==current.dtype and arr.shape==(number,) and raw(arr)==arr_sha,'Different anchor rows')
                parts.append(arr)
                count+=number
            restored=(np.concatenate(parts) if parts else np.empty(0,dtype=current.dtype)).reshape(meta['shape'])
            io.require(raw(restored)==meta['raw'],'Different restored band')
            setattr(band,field,restored)


def mark(ref,run,source,attempt):
    plan=io.doc(ref)
    jobpath=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json').as_posix()
    job=json.loads((io.BASE/jobpath).read_bytes())
    io.require(job['script']==Path(plan['entry'][0]).name and job['args']==[
          '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}','--grid-dir','{grid}',
          '--out','{out}','--minutes','270'],'Different moving F51 job')
    return dict(schema=plan['schema'],entry=plan['entry'],plan=ref,job=[jobpath,io.digest(io.BASE/jobpath)],
                run_id=int(run),source_commit=source,run_attempt=int(attempt),case=job['name'],
                measured_point=plan['current'],original_archive=plan['archives']['field'])


def measure(ctrl,rule,oracle,x,d):
    previous=ctrl.cp.value
    captured=[]
    def read_contact(*args,**kwargs):
        contact=previous(*args,**kwargs)
        captured.append(contact)
        return contact
    had='value' in vars(ctrl.cp)
    ctrl.cp.value=read_contact
    try:
        energy,g,obs=ctrl.read(rule,x,d)
    finally:
        if had:ctrl.cp.value=previous
        else:del ctrl.cp.value
    io.require(len(captured)==1 and not ctrl.soft and not np.any(d),'Different fixed-gap fixture')
    _,gc,gd,_,hand=captured[0]
    u,gs,pieces=rule(x)
    physical=gs+gc
    bound=oracle.evaluate(physical)
    direct=ctrl.direct_pose(x)
    old_row_residual=float(obs['constraint_residual'])
    obs=dict(obs,constraint_residual=max(old_row_residual,direct['max_abs']),
             chart_constraint_residual=old_row_residual,direct_physical_pose=direct)
    status=bool(obs['proper_pose'] and obs['constraint_residual']<1e-7 and
                bound['supported'] and bound['original_scale_bound'] is not None and bound['original_scale_bound']<=2e-5)
    result=dict(obs,optimizer_projected_inf=obs['projected_inf'],original_scale=bound,
                original_pose_rows_exact=ctrl.original_pose_rows,original_scale_stationary=status,
                shell_gradient=raw(gs),contact_gradient=raw(gc),physical_total=raw(physical),travel_total=raw(gd))
    return energy,g,result,physical,gd,(x,d,gs,float(u),pieces),dict(
        contact=gc,contact_travel=gd,physical=physical,travel=gd)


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
    shell=ctrl.optimizer_material.copy()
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
        s=rec['alpha']*v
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
    matrix+=shell
    radius=float(m['decision'].get('next_radius',2.))
    delta,shift=direction(matrix,g,radius)
    displacement=ctrl.W@delta
    slope=float(physical@displacement)
    io.require(np.isfinite(slope) and slope<0,'Invalid physical descent')
    rec=dict(owner=owner,delta=raw(delta),slope_Nmm=slope,optimizer_slope_Nmm=float(g@delta),
             physical_displacement=raw(displacement),radius=radius,shift=float(shift),pairs=used,
             mode='fixed contact plus base natural and normalized 108-column optimizer seed with shell secants')
    buffer=BytesIO()
    np.savez_compressed(buffer,delta=delta,displacement=displacement,metadata=np.array(json.dumps(rec,allow_nan=False)))
    io.write(name,buffer.getvalue())
    return delta,rec


def search(a,p,case,initial,ctrl,oracle,make,guard):
    folder=a.out/'search'
    folder.mkdir(parents=True,exist_ok=True)
    high=make(5,8192,32,0.)
    paired=io.module(p['paired_response'])
    tensor,_,contact_work=paired.components(p['paired_tensor'])
    kernel=io.module(p['paired_kernel'])
    packed,unpack,sweep=kernel.numerical_support()
    from math import fsum
    try:
        if not (folder/'current.json').exists():
            x,d,gs,u,parts=initial
            high.bind_signed(x,u,gs,parts)
            before=save_anchors(folder,ctrl.cp)
            result=measure(ctrl,high,oracle,x,d)
            observed=result[2]
            old=case['signed_field_observables']
            for k in ('total_potential_J','finger_N','finger_travel_mm','contact_J','upper_drive_torque_Nm',
                      'lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio'):
                io.require(np.allclose(observed[k],old[k],rtol=2e-7,atol=2e-8),'Different same-point response '+k)
            io.require(high.traversals==0 and observed['proper_pose'] and observed['constraint_residual']<1e-7 and
                       observed['physical_total']==case['raw_total'] and observed['shell_gradient']==case['raw_full_shell']
                       and observed['contact_gradient']==case['raw_full_contact'] and raw(x)==case['point']
                       and raw(d)==case['travel'],'Different saved primary TOTAL or physical origin')
            state_file(folder,0,None,initial,observed,dict(kind='verified nonstationary 545 point; no equilibrium update',
                       source=p['current'],contact_before=before,source_member=case['forces'],
                       original_archive=p['archives']['field'],original_complete_material=case['material']['sha256']),result[6])
        while True:
            guard()
            ptr,m,point=get_state(folder)
            x,d,gs,u,parts=point
            restore_anchors(folder,ctrl.cp,m['decision']['contact_before'])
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
                        restore_anchors(folder,ctrl.cp,record['contact_after'])
                        continue
                if all(raw(xx)==raw(x) and raw(dd)==raw(d) for xx,dd in points):
                    io.save(group/'precision_stop.json',dict(owner=owner,reason='Both trial fields round to the parent',
                            original_scale=observed['original_scale'],stationary=False))
                    raise RuntimeError('Trial displacements are not representable; original stationarity remains unresolved')
                anchor=dict(parent=ptr['sha256'],parent_x=raw(x),parent_d=raw(d),
                            source=p['paired_tensor'],operator=ctrl.operator_identity,group=owner)
                anchor_file=group/'contact_before.json'
                if anchor_file.exists():
                    anchor_record=json.loads(anchor_file.read_bytes())
                    io.require(anchor_record['owner']==owner,'Different group contact replay owner')
                    restore_anchors(folder,ctrl.cp,anchor_record['contact_before'])
                else:
                    io.save(anchor_file,dict(owner=owner,contact_before=save_anchors(folder,ctrl.cp)))
                valid,pieces=paired.paired_group(high,points,x,owner,anchor,group,group/'tiles.npz',
                                                  guard,packed,unpack,sweep,tensor)
                responses=[]
                values=[]
                for alpha,(xx,dd),ok in zip(alphas,points,valid):
                    if not ok:
                        values.append(None)
                        responses.append(dict(alpha=alpha,eligible=False,reason='nonfinite physical material field'))
                        continue
                    before_trial=save_anchors(folder,ctrl.cp)
                    actual=measure(ctrl,high,oracle,xx,dd)
                    e,_,ob=actual[:3]
                    cm,ends=contact_work(ctrl,x,xx,d,dd)
                    io.require(np.allclose(ends,[1000*observed['contact_J'],1000*ob['contact_J']],
                                           rtol=2e-7,atol=2e-12),'Different contact work endpoints')
                    io.require(np.array_equal(dd,d) and not np.any(d),'Fixed displacement changed')
                    spring=0.
                    components=[float(v) for v in pieces[len(responses)]]+[float(cm),spring]
                    change=fsum(components)
                    armijo=1e-4*alpha*direction['slope_Nmm']
                    eligible=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                                  np.isfinite(actual[1]).all() and armijo<0 and change<=armijo)
                    force_file=group/('forces_'+float(alpha).hex()+'.npz')
                    buf=BytesIO()
                    np.savez_compressed(buf,shell=actual[5][2],contact=actual[6]['contact'],physical=actual[3],
                                        hand_derivative=actual[4],projected=actual[1])
                    force_bytes=buf.getvalue()
                    if force_file.exists():
                        with np.load(force_file,allow_pickle=False) as prior_force:
                            io.require(all(raw(prior_force[k])==raw(v) for k,v in (
                                ('shell',actual[5][2]),('contact',actual[6]['contact']),('physical',actual[3]),
                                ('hand_derivative',actual[4]),('projected',actual[1]))),'Different retained trial force')
                    else:
                        io.write(force_file,force_bytes)
                    force_ref=[force_file.relative_to(a.out).as_posix(),force_file.stat().st_size,io.digest(force_file)]
                    responses.append(dict(alpha=alpha,contact_before=before_trial,forces=force_ref,work_Nmm=change,armijo_Nmm=armijo,eligible=eligible,
                         proper_pose=bool(ob['proper_pose']),constraint_residual=float(ob['constraint_residual']),
                         direct_physical_pose=ob['direct_physical_pose'],chart_constraint_residual=ob['chart_constraint_residual'],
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
                new=dict(owner=owner,responses=responses,selected=selected,next_alpha=next_alpha,
                         contact_after=save_anchors(folder,ctrl.cp))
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
                     contact_before=responses[selected]['contact_before'],
                     direction_member='directions/%d.npz'%ptr['index'],direction_sha256=direction['delta'],
                     decision_member=str(decision.relative_to(folder)),decision_sha256=io.digest(decision),
                     selected=selected,slope_Nmm=direction['slope_Nmm'],next_radius=radius)
                state_file(folder,ptr['index']+1,ptr['sha256'],actual[5],actual[2],decided,actual[6])
                break
            else:
                raise RuntimeError('Original-scale residual remains unsettled after all stored trial pairs')
    finally:
        high.stream.close()


def verification(a,p,driver,ctrl,oracle,make,guard,gate,old,point,observed,ptr):
    from types import FunctionType
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    x,d,gs,u,parts=point
    folder=a.out/'verification'
    folder.mkdir(parents=True,exist_ok=True)
    state=json.loads((a.out/'search'/'current.json').read_bytes())
    io.require(state==ptr and observed['original_scale_stationary'],'Different terminal field')
    endpoint=get_state(a.out/'search')[1]
    before=endpoint['decision']['contact_before']
    path=folder/'response.json'
    owner=dict(state=ptr['sha256'],operator=ctrl.operator_identity,x=raw(x),d=raw(d),degree=80)
    result=json.loads(path.read_bytes()) if path.exists() else dict(
        owner=owner,primary=observed,sources={},face=None,adjacent_common_middle=None,
        all_three_source_residuals_within_gate=False,same_field_sources_and_grid_present=False)
    io.require(result['owner']==owner,'Different independent-source field')
    source=inspect.getsource(driver.full_material)
    before_checkpoint='if done%32==0 or done==len(stream.schedule):'
    io.require(source.count(before_checkpoint)==1,'Different original material checkpoint')
    env=dict(driver.full_material.__globals__)
    exec(compile(source.replace(before_checkpoint,'if True:'),str(HERE)+'::every_completed_independent_tile','exec'),env)
    material=env['full_material']
    proxy=SimpleNamespace(operator_identity=ctrl.operator_identity,read=lambda rule,xx,dd:rule(xx))
    for tag,order,nt,cap in (('g5t4096',5,4096,32),('g3t4096',3,4096,16)):
        if tag in result['sources']:
            io.require(result['sources'][tag]['owner']==owner,'Different saved source')
            continue
        guard()
        rule=make(order,nt,cap,0.)
        try:
            material(proxy,rule,folder,x,d,guard,owner)
            restore_anchors(a.out/'search',ctrl.cp,before)
            e,g,ob,physical,fingers,fields,forces=measure(ctrl,rule,oracle,x,d)
            buffer=BytesIO()
            np.savez_compressed(buffer,gs=fields[2],gc=forces['contact'],gd=fingers,total=physical,optimizer=g)
            leaf=folder/(tag+'_forces.npz')
            io.write(leaf,buffer.getvalue())
            checkpoint=folder/'independent'/tag/'current_source_partial.npz'
            with np.load(checkpoint,allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
            io.require(m['done']==len(rule.stream.schedule) and ob['source_rule']==tag and
                       [ob['x_sha256'],ob['d_sha256']]==[owner['x'],owner['d']],'Incomplete original source')
            result['sources'][tag]=dict(owner=owner,observed=ob,tiles=m['done'],
                accumulator=[checkpoint.relative_to(a.out).as_posix(),checkpoint.stat().st_size,io.digest(checkpoint)],
                forces=[leaf.relative_to(a.out).as_posix(),leaf.stat().st_size,io.digest(leaf)])
            if tag=='g5t4096':
                peaks=ob['quadrature_strain_extrema']
                fine=max(abs(peaks['middle_min']),abs(peaks['middle_max']))
                coarse=gate['current_4197']
                relative=abs(fine-coarse)/fine if fine else None
                result['adjacent_common_middle']=dict(rule=tag,quantity='middle_max_abs_strain',
                    coarse_4197=coarse,fine_4221=fine,relative_to_4221=relative,limit=.02,
                    threshold_satisfied=relative is not None and relative<=.02,
                    old_source_stationary=gate['current_g5_stationary'],new_source_stationary=ob['original_scale_stationary'])
            io.save(path,result)
        finally:
            rule.stream.close()
    if result['face'] is None:
        guard()
        restore_anchors(a.out/'search',ctrl.cp,before)
        _,_,_,_,hand=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        grid=old['face']['receipt']['owner']['grid']
        io.require(grid==[96,512],'Different original 96x512 face')
        actual=read_level(ctrl.shell,[('loaded',16,{'fingers':hand['fingers']},x,d)],*grid)[0]
        result['face']=dict(owner=owner,grid=grid,extrema=actual['extrema'],envelope=envelope(actual))
    result['all_three_source_residuals_within_gate']=bool(observed['original_scale_stationary'] and
        len(result['sources'])==2 and all(row['observed']['original_scale_stationary'] for row in result['sources'].values()))
    result['same_field_sources_and_grid_present']=len(result['sources'])==2 and result['face'] is not None
    io.save(path,result)
    return result


def run(a):
    global np,raw,state_file,get_state
    plan=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(plan)
    io.FIXED={row['path']:row for row in p['fixed_sources']}
    io.CACHE=a.grid_dir/'registered_git'
    io.require(io.signed(p['entry'])==HERE and p['schema']==SCHEMA and a.minutes==270.,'Different F51 physical entry')
    prior=io.module(p['original_worker'])
    q=prior.request(p['original_request'])
    core=prior.module(prior.CORE)
    FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
    for ref in p['implementations']:
        io.signed(ref)
    io.require(io.signed(p['M28_mapping']).stat().st_size==p['M28_mapping_registration']['bytes'],
               'Different angular mapping source')
    import numpy as np
    model=io.module(p['shared_equilibrium'])
    raw,state_file,get_state=model.raw,model.state_file,model.get_state
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    who=mark(plan,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    io.require(who['case']==os.environ['CASE'],'Different actual F51 job')
    io.save(a.out/ORIGIN,who)
    transport=io.module(p['transport'])
    restore=FunctionType(io.restore.__code__,dict(io.restore.__globals__,ORIGIN=ORIGIN,producer=mark))
    restore(p,a,transport)
    paths=io.archives(p,a,transport)
    limit=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=limit:
            raise TimeoutError('Saved the current F51 field and every committed material tile')
    freezer=prior.module(q['freezer'])
    manifest=prior.signed(q['frozen_model'])
    driver=prior.module(prior.DRIVER)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        frozen,upstream=freezer.freeze(Path(temp),manifest)
        sys.path.insert(0,str(frozen))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            for cls in (FreeShell,Contact,Experiment,Q151Geometry):
                f=Path(sys.modules[cls.__module__].__file__).resolve()
                io.require(f.parent==frozen and io.digest(f)==manifest['source_files_sha256']['scripts/'+f.name],
                           'Different frozen numerical source '+f.name)
            stage=prior.module(prior.STAGE)
            source=io.module(p['frame_worker'])
            _,primary,gate,reg,base,retained,foot,v24,anchors,old,original_request,initial=source.originals(
                p,paths,a,prior,stage,driver)
            ctrl,oracle,frame=source.physical_frame(a,p,paths,stage,reg,base,retained,foot,v24,guard)
            io.save(a.out/'coordinates'/'sources.json',dict(frozen=q['frozen_model'],upstream=upstream,
                    old_registration=q['stage_request'],point=p['current'],physical_archives=p['archives']))
            proof=prior.signed(original_request['replay'])
            sequence=proof['sequences']['z_x0_x1']['traces']
            for label,(xx,dd) in zip(('z','x0'),anchors,strict=True):
                physical=np.zeros(4227)
                physical[stage.I]=xx
                _,contact,_,_,_=ctrl.cp.value(physical,ctrl.theta,dd,ctrl.p.penalty)
                io.require(raw(contact[stage.I])==sequence[label]['contact_gradient'],'Different original contact anchor '+label)
            make=driver.stream_factory(reg,foot,a.grid_dir,guard,2)
            ptr,point,observed=search(a,p,primary,initial,ctrl,oracle,make,guard)
            result=verification(a,p,driver,ctrl,oracle,make,guard,gate,old,point,observed,ptr)
            return 0 if result['all_three_source_residuals_within_gate'] and result['same_field_sources_and_grid_present'] and result['adjacent_common_middle']['threshold_satisfied'] else 2
        finally:
            sys.path.remove(str(frozen))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,required=True)
    args=cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        io.save(args.out/'H060_mobile_F51_stop.json',dict(type=type(error).__name__,error=str(error),
                    trace=traceback.format_exc()[-4500:]))
        raise
