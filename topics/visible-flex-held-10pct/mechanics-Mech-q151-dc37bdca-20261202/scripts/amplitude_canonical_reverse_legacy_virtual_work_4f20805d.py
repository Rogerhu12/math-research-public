"""Measure 15 legacy virtual works at actual canonical phase states, using their signed common bulk gradients."""
import json
from pathlib import Path
import time
import numpy as np

import amplitude_canonical_reverse_phase_inputs_4f20805d as inputs
import amplitude_joint_material_half_space_4f20805d as joint
import amplitude_radial_finish_4f20805d as pieces
import fold_source_blocks_4f20805d as blocks
from fold_wall_complete_material_virtual_work_4f20805d import forces,checkpoint

survey,history,radial,require=inputs.survey,inputs.history,inputs.radial,inputs.require


def work_bank(a,folder,rule,old,can,points,identity,directions):
    order=rule.meta['order']
    label=f'G{order}'
    spans=blocks.spans(rule)
    require(len(spans)==(328 if order==3 else 556) and len(rule.u)==128,'Unexpected source rule')
    choices=[]
    for point in points:
        g=point['g'][label]
        choices.append([int(np.argmax(abs(g[:2970]))),2970+int(np.argmax(abs(g[2970:])))])
    ids=sorted(set(k for pair in choices for k in pair))
    checks=np.zeros((can.size,len(ids)))
    checks[ids,np.arange(len(ids))]=1.
    directions_sha=None if directions is None else [radial.digest(v) for v in directions]
    contract=history.nested.signature(dict(frame=identity,rule=rule.meta,probes=choices,directions=directions_sha))
    path=folder/(label+'_'+contract+'.npz')
    state=dict(old_tail=np.zeros((3,15)),absolute_tail=np.zeros((3,15)),probes=np.zeros((3,2)),
               energy=np.zeros((3,2)),min_area=np.full(3,np.finfo(float).max),direct=np.zeros(3),
               direct_abs=np.zeros(3),largest_dot=np.zeros(1,dtype=int))
    done=0
    if path.exists():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['identity'])==contract,'Different reverse phase source prefix')
            done=int(z['done'])
            require(0<done<=len(spans),'Invalid reverse source cursor')
            for k,v in state.items():
                saved=z[k]
                require(saved.shape==v.shape and saved.dtype==v.dtype and np.isfinite(saved).all(),'Changed '+k)
                state[k]=saved.copy()
    start=done
    for i,(chart,side,part) in enumerate(spans[start:],start+1):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Last durable reverse phase-work cursor '+str(done))
        tile=pieces.ChartBlock(rule,chart,side,part)
        (b,jb,sign),=radial.SplitQuadrature(can,tile,False).blocks()
        (legacy,jl,sl),=radial.SplitQuadrature(old,tile,False).blocks()
        joint.same_bulk(legacy,b)
        require(sign==sl and (b.h,b.Cm,b.Cb)==(legacy.h,legacy.Cm,legacy.Cb) and
                max(np.max(abs(x-y))/max(1.,np.max(abs(x))) for x,y in
                    [(jb,jl),(b.s.weights,legacy.s.weights),*zip(b.grid.y0,legacy.grid.y0,strict=True)])<=1e-9,
                'Legacy and canonical virtual fields have different physical material or source weights')
        tail=np.stack([c[1:].reshape(-1) for c in legacy.basis.extra])
        require(len(tail)==15,'Unexpected legacy material coordinates')
        tail_abs=np.abs(tail)
        test={k:np.asarray(b.basis.apply(checks[:,j]))[1:].reshape(-1) for j,k in enumerate(ids)}
        for ip,point in enumerate(points):
            _,force,em,eb,area=forces(b,point['x'])
            f=force.reshape(-1)
            state['old_tail'][ip]+=tail@f
            state['absolute_tail'][ip]+=tail_abs@abs(f)
            state['probes'][ip]+=[test[k]@f for k in choices[ip]]
            state['energy'][ip]+=(em.sum(),eb.sum())
            state['min_area'][ip]=min(state['min_area'][ip],float(np.min(area/jb)))
            state['largest_dot'][0]=max(state['largest_dot'][0],len(f))
            if directions is not None:
                dv=np.asarray(legacy.basis.apply(directions[ip]))[1:].reshape(-1)
                state['direct'][ip]+=dv@f
                state['direct_abs'][ip]+=abs(dv)@abs(f)
        if i%8==0 or i==len(spans) or time.monotonic()>=a.deadline:
            checkpoint(path,identity=contract,done=i,**state)
            done=i
    return state,choices,dict(rule=rule.meta,signature=contract,blocks=done,restored=start,
        path=str(path.relative_to(a.out)),file_sha256=radial.sha(path),directly_accumulated_legacy_columns=15)


def assess(old,osolver,can,csolver,point,label,data,index,choices,v,metric_error):
    doc=point['doc'];degree=doc['degree'];record=doc[label]
    g=point['g'][label]
    replay=radial.assess(can,csolver,doc['control'],point['x'],g)
    e=data['energy'][index]/1000
    require(replay['constraint_pose_pass'] and replay['stationarity_pass'] and not replay['active_C_nonnegative'] and
            abs(replay['C_mm']-record['C_mm'])<1e-8 and abs(replay['S_mm']-record['S_mm'])<1e-8 and
            abs(replay['torque_Nm']-record['torque_Nm'])<1e-8 and
            all(abs(z-record[k])<=max(1e-12,1e-8*abs(record[k])) for z,k in zip(e,('membrane_J','bending_J'),strict=True))
            and data['min_area'][index]>0,'The actual field, constraints, energy or canonical force did not replay')
    check=np.asarray(choices[index])
    probe=data['probes'][index]
    require(np.all(abs(probe-g[check])<=1e-10+2e-8*abs(g[check])),'Stored bulk or canonical nonbulk force failed direct replay')
    old_g=np.r_[g[:2970],data['old_tail'][index]]
    _,rows,_,_,_,_,D,_=osolver.control(degree,False)
    require(D.shape==(2985,2978) and csolver.control(degree,False)[6].shape==(3009,3002),
            'Different azimuth-controlled tangent')
    projected=D.T@old_g
    peak=int(np.argmax(abs(projected)))
    if v is None:
        v=D[:,peak].copy()
        v/=float(np.sqrt(v@(old._reference@v)))
    pose=survey.minpose(can,can.jets(point['x'])[0])
    norm=float(np.sqrt(v@(old._reference@v)))
    allowed=float(max(np.max(abs(old.gauge@v)),abs(rows[1]@v)))
    require(abs(norm-1)<1e-7 and allowed<1e-8 and pose>0 and replay['C_mm']>1e-7,
            'The test direction or the loaded field is outside the free-amplitude interior')
    work=float(v@old_g)
    abs_work=float(abs(v[:2970])@abs(g[:2970])+abs(v[2970:])@data['absolute_tail'][index])
    count=int(data['largest_dot'][0])+len(g)+556+12
    eps=count*np.finfo(float).eps
    error=eps/(1-eps)*abs_work
    direct=None
    if label=='G5':
        direct=float(data['direct'][index])
        error+=abs(direct-work)+eps/(1-eps)*data['direct_abs'][index]
    prior=replay['projected_l2']/np.sqrt(1-metric_error)
    result=dict(degree=degree,x_sha256=doc['field']['x_sha256'],source_gradient_sha256=doc[label+'_force']['g_payload_sha256'],
        original_canonical_projected_inf=record['projected_inf'],replayed_canonical_projected_inf=replay['projected_inf'],
        canonical_unit_tangent_work_bound=float(prior),greatest_legacy_coordinate=peak,
        largest_legacy_projected_magnitude=float(np.max(abs(projected))),tested_direction_sha256=radial.digest(v),
        tested_work=work,independent_same_direction_direct_work=direct,estimated_arithmetic_error=float(error),
        absolute_work_above_canonical_bound=float(abs(work)-error-prior),direction_norm=norm,
        constraint_error=allowed,amplitude_direction_mm=float(rows[0]@v),registration_min_eigen_mm2=float(pose),
        C_mm=replay['C_mm'],true_legacy_covector_tail=data['old_tail'][index].tolist(),signed_bulk_entries_reused=2970,
        direct_source_probes=probe.tolist(),signed_probe_values=g[check].tolist(),probe_indices=check.tolist(),
        membrane_J=float(e[0]),bending_J=float(e[1]),minimum_area_ratio=float(data['min_area'][index]))
    return result,v


def read(a,plan_pair,old,osolver,can,csolver,rules,tmp,*,resume_producer=None):
    """Read-only phase-history side stage on two already prepared H150 shells and their natural metrics."""
    p=history.geom.load_signed(a.base,*plan_pair)
    require(radial.sha(Path(inputs.__file__))==p['operators'][Path(inputs.__file__).name],'Changed phase-parent reader')
    verified=history.geom.load_signed(a.base,*p['legacy_natural_registration'])['inputs']
    require(old.size==2985 and can.size==3009 and old.h==can.h==.6 and old.scale==can.scale==1. and
            np.array_equal(old.rings,can.rings) and np.array_equal(old.grid.q,can.grid.q) and np.array_equal(old.grid.u,can.grid.u) and
            osolver.s is old and csolver.s is can and radial.digest(old._reference)==verified['original']['old_reference_sha256'] and
            radial.digest(can._reference)==verified['canonical_reference_sha256'],'Different registered shell or reference')
    joint.same_bulk(old,can)
    legacy_rows=survey.physical_rows(can,old)
    canonical_rows=survey.physical_rows(can,can)
    W=csolver.W
    metric_error=float(np.linalg.norm(W.T@(can._reference@W)-np.eye(W.shape[1]),ord=np.inf))
    require(metric_error<1,'Canonical unit-tangent residual is not bounded by the registered metric')
    points=inputs.read(a,p,tmp)
    require([r.meta for r in rules]==p['expected_rules'] and [r.meta['order'] for r in rules]==[3,5] and all(len(r.u)==128 for r in rules) and
            all(radial.RadialRule(old._geom,*v).meta==r.meta for v,r in zip(radial.RULES,rules,strict=True)),
            'Different G3/G5 material coordinates')
    identity=history.nested.signature(dict(parameters=plan_pair,entry=radial.sha(Path(__file__)),
        inputs=radial.sha(Path(inputs.__file__)),old_rows=radial.digest(legacy_rows),canonical_rows=radial.digest(canonical_rows),
        canonical_gradient_sources=[v['source'] for v in points],rules=[r.meta for r in rules]))
    folder=a.out/'canonical_prefix_reverse_legacy_work'/identity
    folder.mkdir(parents=True,exist_ok=True)
    if resume_producer:
        path,mf=history.manifest_for(a,resume_producer)
        prefix=str(folder.relative_to(a.out))+'/'
        members=[k for k in mf['outputs'] if k.startswith(prefix) and k.endswith('.npz')]
        if members:
            root,proof=survey.half.spectra.fetch_members(a,resume_producer,members,tmp)
            require(proof['receipt_sha256']==radial.sha(path),'Changed reverse work resume producer')
            for k in members:history.copy_member(root,a,k,proof['members'][k])
    stages={};records={};directions=None
    selected_file=folder/'selected_legacy_directions.npz'
    accepted=None
    if selected_file.exists():
        with np.load(selected_file,allow_pickle=False) as z:
            require(str(z['identity'])==identity and list(z['degrees'])==[5,10,15] and
                    z['vectors'].shape==(3,2985) and np.isfinite(z['vectors']).all(),'Changed previously tested directions')
            accepted=z['vectors'].copy()
    for r in rules:
        lab='G'+str(r.meta['order'])
        state,choices,stages[lab]=work_bank(a,folder,r,old,can,points,identity,directions)
        stage=[];chosen=[]
        for i,point in enumerate(points):
            actual=accepted[i] if lab=='G3' and accepted is not None else (None if directions is None else directions[i])
            item,v=assess(old,osolver,can,csolver,point,lab,state,i,choices,actual,metric_error)
            stage.append(item);chosen.append(v)
        records[lab]=stage
        if directions is None:
            directions=chosen
            if not selected_file.exists():
                checkpoint(selected_file,identity=identity,degrees=np.array([5,10,15]),vectors=np.stack(chosen))
        radial.save(folder/(lab+'_measured.json'),dict(source=stages[lab],fields=stage))
    rows=[]
    for lo,hi in zip(records['G3'],records['G5'],strict=True):
        require(lo['tested_direction_sha256']==hi['tested_direction_sha256'],'The two real sources tested different directions')
        rejects=(lo['absolute_work_above_canonical_bound']>radial.GATE and hi['absolute_work_above_canonical_bound']>radial.GATE
                 and np.sign(lo['tested_work'])==np.sign(hi['tested_work']))
        rows.append(dict(degree=lo['degree'],x_sha256=lo['x_sha256'],both_rules_detect_nonstationary_legacy_direction=bool(rejects),
                         G3_normalized_legacy_work=lo['tested_work'],G5_normalized_legacy_work=hi['tested_work'],
                         finite_displacement_energy_difference_measured=False))
    summary=dict(contract=identity,source_fields=[v['source'] for v in points],canonical_full_reference_gram_error=metric_error,
        genuine_source_rules=stages,phase_control='S=0, C free and strictly positive',fields=rows,
        legacy_joint_stationarity_established=False,complete_deformed_stability_computed=False,new_equilibrium_solves=0)
    radial.save(folder/'summary.json',summary)
    return summary

def read_on_history(a,plan_pair,can,csolver,rules,tmp,*,resume_producer=None):
    """Attach to an actual H150/.6 continuation that already holds its signed canonical 3009 model."""
    from types import SimpleNamespace
    p=history.geom.load_signed(a.base,*plan_pair)
    lane=tmp/'reverse_legacy_reference'
    lane.mkdir(parents=True,exist_ok=True)
    old,_,_,_=survey.held_field(a,p,lane)
    osolver=radial.PathSolver(old,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    return read(a,plan_pair,old,osolver,can,csolver,rules,lane,resume_producer=resume_producer)
