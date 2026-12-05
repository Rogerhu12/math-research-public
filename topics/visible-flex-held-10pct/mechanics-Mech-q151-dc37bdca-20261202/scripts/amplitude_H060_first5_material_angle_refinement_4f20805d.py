"""Read all 36 new midpoint material variations at the actual H150 h=.6, outgoing 5-degree field."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_actual_canonical_F5_geometry_4f20805d as cli
import amplitude_archived_canonical_material_frame_4f20805d as archived
import amplitude_canonical_first5_complete_phase_tangent_4f20805d as accepted
import amplitude_canonical_first5_intermediate_material_angles_4f20805d as angles
import amplitude_radial_finish_4f20805d as pieces
import fold_source_blocks_4f20805d as blocks
from fold_wall_complete_material_virtual_work_4f20805d import forces, checkpoint
from koiter_block_tangent_kernel_4f20805d import local_material_tangent

history,radial,require=accepted.history,accepted.radial,accepted.require


def restore(a,sig,tmp):
    if not a.resume:return
    path,mf=history.manifest_for(a,a.resume)
    require(mf['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
            'Different angle-dictionary measurement')
    names=['refinement_identity.json']+[n for n in mf['outputs'] if n.startswith('material_midpoint_arrays/')]
    require(all(n in mf['outputs'] for n in names),'Missing original refinement identity')
    root,proof=archived.archive.fetch_members(a,a.resume,names,tmp)
    require(json.loads((root/names[0]).read_bytes())['contract']==sig and proof['receipt_sha256']==radial.sha(path),
            'Different parent or material axes')
    for n in names[1:]:
        history.copy_member(root,a,n,proof['members'][n])


def frame_data(model,folder,sig):
    path=folder/'native_chart.npz'
    if path.exists():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['contract'])==sig and z['centers'].shape==(36,39) and
                    np.array_equal(z['centers'],angles.interpolants(model)),'Different angular anchors')
            frame={k:z[k].copy() for k in ('centers','projection','transform','inverse','values')}
            frame.update(rank=int(z['rank']),floor=float(z['floor']))
            rows,error=z['rows'].copy(),z['error'].copy()
            independent,absmax=z['independent'].copy(),z['absmax'].copy()
    else:
        frame=angles.native_chart(model)
        rows,error,independent,absmax=angles.native_rows(model,frame)
        checkpoint(path,contract=sig,**frame,rows=rows,error=error,independent=independent,absmax=absmax)
    r=frame['rank']
    require(0<=r<=36 and rows.shape==(8,r) and error.shape==(36,6) and
        frame['projection'].shape==(39,36) and frame['transform'].shape==(36,r) and
        frame['inverse'].shape==(r,36) and np.isfinite(rows).all() and np.isfinite(error).all(),
        'Invalid midpoint chart or body and harmonic rows')
    require(independent.shape==absmax.shape==(r,6) and np.isfinite(independent).all() and np.isfinite(absmax).all(),
            'Different independent normalized material coordinate shapes')
    return frame,rows,error,independent,absmax


def derivative_layout(v):
    r,nr,nt=v.shape[0],v.shape[2],v.shape[3]
    return v[:,1:].transpose(2,3,1,4,0).reshape(nr,nt,15,r)


def accumulate(a,folder,model,x,g,rule,frame,owner):
    lab='G'+str(rule.meta['order'])
    r=frame['rank']
    terms=blocks.spans(rule)
    require(len(terms)==(328 if lab=='G3' else 556) and len(rule.u)==128,'Different physical source grid')
    cross=lab=='G3'
    ids=np.array([int(np.argmax(abs(g[:2970]))),2970+int(np.argmax(abs(g[2970:])))])
    basis_probes=np.eye(1,model.size,ids[0]).reshape(-1),np.eye(1,model.size,ids[1]).reshape(-1)
    state=dict(new_force=np.zeros(r),old_probes=np.zeros(2),energy_Nmm=np.zeros(2),
        all36_rebuild_error=np.zeros((36,6)),normalized_error=np.zeros((r,6)),normalized_absmax=np.zeros((r,6)),block_hvp=np.zeros(1))
    if cross:
        state.update(cross=np.zeros((model.size,r)),self_block=np.zeros((r,r)),
                     old_action_check=np.zeros(model.size),new_action_check=np.zeros(r))
    contract=history.nested.signature(dict(owner=owner,order=rule.meta,original_force=radial.digest(g),
                                         chosen_original_columns=ids.tolist(),chart=radial.digest(frame['transform'])))
    path=folder/(lab+'_new_angles.npz')
    done=0
    if path.exists():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['contract'])==contract and 0<int(z['done'])<=len(terms),'Different midpoint source cursor')
            done=int(z['done'])
            for k,v in state.items():
                val=z[k]
                require(val.shape==v.shape and np.isfinite(val).all(),'Changed '+k)
                state[k]=val.copy()
    ival=done
    zold=np.zeros(model.size)
    probe=np.sin(.39*np.arange(1,r+1))
    if r:probe/=np.linalg.norm(probe)
    for i,(chart,side,part) in enumerate(terms[done:],done+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Saved midpoint source cursor')
        tile=pieces.ChartBlock(rule,chart,side,part)
        (b,_,_),=radial.SplitQuadrature(model,tile,False).blocks()
        v,err,test,mag=angles.block_columns(model,b,chart,side,frame)
        state['normalized_error']=np.maximum(state['normalized_error'],test)
        state['normalized_absmax']=np.maximum(state['normalized_absmax'],mag)
        state['all36_rebuild_error']=np.maximum(err,state['all36_rebuild_error'])
        _,f,um,ub,_=forces(b,x)
        state['energy_Nmm']+=[um.sum(),ub.sum()]
        for j,t in enumerate(basis_probes):
            state['old_probes'][j]+=np.vdot(np.asarray(b.basis.apply(t))[1:],f).real
        if r:
            state['new_force']+=v[:,1:].reshape(r,-1)@f.reshape(-1)
        if r and cross:
            J=derivative_layout(v)
            material=local_material_tangent(b,zold)
            weighted=material@J
            nr,nt=weighted.shape[:2]
            for j in range(r):
                physical=weighted[...,j].reshape(nr,nt,5,3).transpose(2,0,1,3)
                state['cross'][:,j]+=b.basis.adj(physical)
            state['self_block']+=J.reshape(-1,r).T@weighted.reshape(-1,r)
            local=copy(b);local.basis=copy(b.basis)
            local.basis.extra=[*b.basis.extra,*v]
            local.size=model.size+r
            act=local.hessian_action(np.zeros(local.size))(np.r_[zold,probe])
            state['old_action_check']+=act[:model.size]
            state['new_action_check']+=act[model.size:]
        if i%8==0 or i==len(terms) or time.monotonic()>=a.deadline:
            checkpoint(path,contract=contract,done=i,**state)
            done=i
    require(done==len(terms) and np.max(abs(state['old_probes']-g[ids]))<1e-8*max(1.,np.max(abs(g[ids]))),
            'Original source directional derivatives changed')
    if cross and r:
        expected=np.r_[state['cross']@probe,state['self_block']@probe]
        exact=np.r_[state['old_action_check'],state['new_action_check']]
        state['block_hvp'][0]=np.linalg.norm(expected-exact)/max(1.,np.linalg.norm(exact))
        require(state['block_hvp'][0]<=2e-8,'The assembled new natural columns failed their original source HVP')
    return state,dict(contract=contract,blocks=done,resumed=ival,member=str(path.relative_to(a.out)),
        sha256=radial.sha(path),old_probes=ids.tolist(),current_old_work=state['old_probes'].tolist(),
        archived_old_work=g[ids].tolist(),all36_raw_source_error_by_jet=state['all36_rebuild_error'].max(axis=0).tolist())


def constrained_frame(H,W,K,J,B,Q):
    """Preserve the old allowed directions; normalize only their measured natural complement."""
    r=Q.shape[0]
    if r==0:return np.empty((len(H),0)),np.empty((0,0)),dict(rank=0,requested=0,whitening_error=0.,old_to_new_natural_cross=0.,constraint_error=0.)
    lift=-np.linalg.lstsq(K,J,rcond=None)[0]
    HW=H@W
    gw=W.T@HW
    c=W.T@(H@lift+B)
    lift-=W@cho_solve(cho_factor((gw+gw.T)*.5,check_finite=False),c,check_finite=False)
    h=lift.T@(H@lift+B)+B.T@lift+Q
    vals,U=np.linalg.eigh((h+h.T)*.5)
    arithmetic=max(np.linalg.norm(h-h.T,ord=2),np.finfo(float).eps*max(1.,float(np.linalg.norm(Q,ord=2)),
        float(np.linalg.norm(lift.T@(H@lift),ord=2)))*len(H))
    keep=vals>arithmetic
    T=U[:,keep]/np.sqrt(vals[keep])
    F=lift@T
    constrained=K@F+J@T
    actual=F.T@(H@F+B@T)+T.T@(B.T@F+Q@T)
    whitening=float(np.max(abs(actual-np.eye(len(actual))))) if len(actual) else 0.
    constraint=float(np.max(abs(constrained))) if len(actual) else 0.
    mixed=float(np.max(abs(W.T@(H@F+B@T)))) if len(actual) else 0.
    return F,T,dict(rank=int(sum(keep)),requested=r,natural_schur_eigenvalues=vals.tolist(),
        measured_schur_asymmetry=float(np.linalg.norm(h-h.T,ord=2)),numerical_resolution=arithmetic,
        whitening_error=whitening,old_to_new_natural_cross=mixed,constraint_error=constraint)


def work(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed midpoint physical source')
    reg=history.geom.load_signed(a.base,*p['first5_registration'])
    archived.install(a,p['native_frame'],tmp,reg['first_point'])
    plan,docs,point,x,proof=history.incoming(a,reg,tmp)
    model,solver,_,rules,chart,_,_=archived.prepare(a,plan,docs,tmp,.6)
    g,force_record=accepted.accepted_forces(a,reg,point,x,tmp)
    require(radial.digest(x)==p['field_sha256'] and model.size==3009 and model.h==.6 and
            point['control']==dict(degree=5.,target_mm=None) and point['G5']['stationarity_pass'] and
            point['G5']['C_mm']>0 and model.grid.q[model.rings].tolist()==point['material_ring_q'],
            'Different H150 physical point, controls, or archived natural metric')
    owner=dict(native_gauge=radial.digest(model.gauge),native_harmonic_rows=radial.digest(model.observables),registration=p['first5_registration'],native_frame=p['native_frame'],x=p['field_sha256'],
        force_payloads={k:radial.digest(v) for k,v in g.items()},rule_meta=[v.meta for v in rules],
        reference=radial.digest(model._reference),chart=chart,new_material_angles_degree=angles.DEGREES.tolist(),
        entry=radial.sha(Path(__file__)),parameters=a.plan_sha,accepted_potential=point['G5']['total_J'])
    sig=history.nested.signature(owner)
    restore(a,sig,tmp)
    radial.save(a.out/'refinement_identity.json',dict(contract=sig,source=owner))
    folder=a.out/'material_midpoint_arrays';folder.mkdir(exist_ok=True)
    frame,rows,native_error,native_independent,native_absmax=frame_data(model,folder,sig)
    source={};obs={}
    for rule in rules:
        k='G'+str(rule.meta['order'])
        obs[k],source[k]=accumulate(a,folder,model,x,g[k],rule,frame,sig)
        expected=np.array([point[k]['membrane_J'],point[k]['bending_J']])
        require(np.allclose(obs[k]['energy_Nmm']/1000.,expected,rtol=1e-8,atol=1e-13),
                'Physical source components at the original field differ')
    independent=np.maximum.reduce([native_independent,obs['G3']['normalized_error'],obs['G5']['normalized_error']])
    absmax=np.maximum.reduce([native_absmax,obs['G3']['normalized_absmax'],obs['G5']['normalized_absmax']])
    include=np.max(independent,axis=1)<=angles.material.SAMPLER_GATE
    retained=np.flatnonzero(include)
    cm=obs['G3']['cross'][:,include]
    raw=obs['G3']['self_block'][np.ix_(retained,retained)]
    rows=rows[:,include]
    o,A,_,_,_,_,D,_=solver.control(5.,False)
    rad=np.deg2rad(10.)
    new_s=-np.sin(rad)*rows[-2]+np.cos(rad)*rows[-1]
    fixed,tt,check=constrained_frame(model._reference,D,np.vstack((model.gauge,A[1])),
                                    np.vstack((rows[:6],new_s)),cm,raw)
    pose,pp,body=constrained_frame(model._reference,solver.W,model.gauge,rows[:6],cm,raw)
    coord_ok=all(max(v['whitening_error'],v['old_to_new_natural_cross'])<1e-5 and v['constraint_error']<1e-8 for v in (check,body))
    source_err=np.maximum.reduce([native_error,obs['G3']['all36_rebuild_error'],obs['G5']['all36_rebuild_error']])
    # Original raw-displacement error is relative to max(1, abs(F)). The absolute sum
    # of omitted normalized contributions therefore conservatively bounds the extra relative error.
    source_err+=np.abs(frame['inverse'][~include]).T@absmax[~include]
    rows_out={}
    for rule in rules:
        k='G'+str(rule.meta['order'])
        original=radial.assess(model,solver,point['control'],x,g[k])
        require(original['stationarity_pass'] and original['constraint_pose_pass'] and not original['active_C_nonnegative'],
                'Original positive-amplitude stationary field did not replay')
        new_force=obs[k]['new_force'][include]
        work_fixed=fixed.T@g[k]+tt.T@new_force
        combined_inf=max(float(np.max(abs(work_fixed),initial=0.)),original['projected_inf'])
        W_S=np.r_[A[1]@solver.W,A[1]@pose+new_s@pp]
        g_W=np.r_[solver.W.T@g[k],pose.T@g[k]+pp.T@new_force]
        tau=float(2*original['C_mm']*(W_S@g_W)/(W_S@W_S)/1000.)
        stationary=bool(coord_ok and combined_inf<=radial.GATE)
        changes={}
        for name in ('C_mm','membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','torque_Nm'):
            old=point[k].get(name,max(point[k]['quadrature_exterior_abs'],point[k]['quadrature_interior_abs']))
            new=tau if name=='torque_Nm' else old
            changes[name]=dict(original=old,at_same_physical_field=new,relative=abs(new-old)/abs(new) if new else None)
        rows_out[k]=dict(old_section=original,sampled_phase_work=work_fixed.tolist(),full_resolved_section_inf=combined_inf,
            full_resolved_section_l2=float(np.hypot(original['projected_l2'],np.linalg.norm(work_fixed))),
            stationary_at_original_field=stationary,torque_Nm=tau,original_to_same_field_observables=changes)
    complete=bool(coord_ok and check['rank']==body['rank']==len(retained) and np.max(source_err)<=angles.material.SAMPLER_GATE)
    stationary=all(r['stationary_at_original_field'] for r in rows_out.values())
    chosen=None
    if check['rank']:
        coarse=np.asarray(rows_out['G3']['sampled_phase_work'])
        fine=np.asarray(rows_out['G5']['sampled_phase_work'])
        j=int(np.argmax(abs(coarse)))
        chosen=dict(index=j,original_coefficients=radial.digest(fixed[:,j]),new_coefficients=radial.digest(tt[:,j]),
                    G3=float(coarse[j]),G5=float(fine[j]),both_same_sense_over_gate=bool(np.sign(coarse[j])==np.sign(fine[j]) and
                    min(abs(coarse[j]),abs(fine[j]))>radial.GATE and coord_ok))
    result=dict(contract=sig,point_x_sha256=p['field_sha256'],h_mm=.6,degree=5.,controls='fixed S; free positive C',
        old_physical_coordinates=3009,old_allowed_directions=D.shape[1],material_angles=angles.DEGREES.tolist(),
        geometric_singular_values=frame['values'].tolist(),geometric_rank=frame['rank'],geometric_resolution=frame['floor'],verified_normalized_material_indices=retained.tolist(),
        normalized_material_error_by_coordinate_and_jet=independent.tolist(),
        normalized_geometry_sampler_gate=angles.material.SAMPLER_GATE,
        reconstruction_error_by_angle_and_jet=source_err.tolist(),full_material_displacements_replayed=complete,
        all_36_new_independent_directions_resolved=bool(complete and len(retained)==36),strongest_same_G3_direction_on_both_rules=chosen,
        fixed_S_natural_complement=check,gauge_natural_complement=body,source=source,by_rule=rows_out,
        same_field_meets_original_resolved_gate=stationary,measured_adjacent_response_pass_on_resolved_coordinates=bool(complete and stationary and
            all(all(t['relative'] is not None and t['relative']<=.02 for t in r['original_to_same_field_observables'].values()) for r in rows_out.values())),
        first5_responses_qualified_on_all_36_new_directions=bool(complete and len(retained)==36 and stationary and
            all(all(t['relative'] is not None and t['relative']<=.02 for t in r['original_to_same_field_observables'].values()) for r in rows_out.values())),
        further_correction_required=bool(coord_ok and not stationary),new_equilibrium_solves=0,
        full_deformed_spectra_computed=0,recomputed_old_natural_blocks=0,
        scope='Only the outgoing 5-degree point and this adjacent material dictionary are assessed. If a source residual exceeds its original gate, the same-field read is a seed for another physical correction.')
    checkpoint(folder/'allowed_midpoint_directions.npz',contract=sig,chart_indices=retained,old_coeff=fixed,new_coeff=tt,pose_old_coeff=pose,pose_new_coeff=pp)
    accepted.scalar_atomic_json(a.out/'first5_material_midpoint_result.json',result)


if __name__=='__main__':
    import py_compile
    for n in (__file__,angles.__file__):py_compile.compile(n,doraise=True)
    archived.bind(cli.main,work=work)()
