"""Probe Y_s(q,u)=X(q,u+s) on the measured released shell, keeping the spherical pads in their world positions."""
from types import SimpleNamespace

import numpy as np
from scipy.spatial.transform import Rotation
from contact_F15_30deg_fine_4f20805d import check, raw
from q151_ritz import D, forms

OFFSETS=(-4,-2,-1,0,1,2,4)


def shell_potentials(stream, x):
    """Periodic node permutations evaluate the six physical jets exactly at the selected angular offsets."""
    check(len(stream.u)==512 and np.allclose(stream.u,np.arange(512)*2*np.pi/512,atol=2.e-15,rtol=0),
          'The material slide requires a complete uniform 512-point circle')
    sums=np.zeros((2,len(OFFSETS),2))
    area_variation=metric_variation=0.;node_count=0
    sampled_jets={}
    for i in range(len(stream.schedule)):
        stream.guard()
        block,_=stream.block(i)
        y=block.jets(x)
        node_count+=y.shape[1]*y.shape[2]
        chart,side,q,_=stream.schedule[i]
        tag=f'{chart}/{side}'
        if tag not in sampled_jets:
            indices=np.array([0,83,255,421]);at=min(1,len(q)-1)
            records=[]
            for shift in (-2,1):
                points=(stream.u[indices]+shift*2*np.pi/512)%(2*np.pi)
                truth=stream.old.sample(chart,q[at:at+1],points,side).jets(x)[:,0]
                reference=y[:,at][:,(indices+shift)%512]
                differences=np.linalg.norm(truth-reference,axis=-1).max(axis=1)
                scales=np.max(np.linalg.norm(reference,axis=-1),axis=1)
                normalized=differences/np.maximum(1.,scales)
                check(np.max(normalized)<1.e-7,'Direct shifted six-jet samples disagree on '+tag)
                records.append(dict(step=shift,q=float(q[at]),indices=indices.tolist(),
                                    absolute_by_jet=differences.tolist(),relative_or_absolute_by_jet=normalized.tolist()))
            sampled_jets[tag]=records
        ac,bc,_,_=forms(y)
        ac,bc,a0,b0=map(np.asarray,(ac,bc,block.s.a,block.s.b))
        reference_weights=block.s.weights
        area_variation=max(area_variation,float(np.max(np.ptp(reference_weights,axis=1)/
                            np.maximum(reference_weights.mean(axis=1),1.e-30))))
        metric_scale=np.stack((a0[0],np.sqrt(a0[0]*a0[2]),a0[2]))
        metric_variation=max(metric_variation,float(np.max(np.ptp(a0,axis=2)/
                            np.maximum(metric_scale.mean(axis=2),1.e-30))))
        for j,shift in enumerate(OFFSETS):
            membrane=block.s.invariant((np.roll(ac,-shift,axis=2)-a0)/2,block.Cm)[0]
            bending=block.s.invariant(np.roll(bc,-shift,axis=2)-b0,block.Cb)[0]
            sums[0,j]+=np.array([membrane.sum(),bending.sum()])
            sums[1,j]+=2*np.array([membrane[:,::2].sum(),bending[:,::2].sum()])
    return sums/1000.,dict(reference_area_max_relative_range=area_variation,
                          reference_metric_max_scaled_angular_range=metric_variation,
                          integrated_material_points=node_count,independent_shifted_field_checks=sampled_jets)


def pad_potentials(sh, cp, x, extra, guard):
    from contact_waist_4f20805d import skin
    check(extra.shape==(6,), 'Expected a polar release with fixed finger centers and all six pose coordinates')
    rot=Rotation.from_rotvec(extra[:3]/30.).as_matrix()
    shift_world=extra[3:]
    centers=cp.rest_centers
    angle=0.
    zero=cp.value(x,angle,np.zeros(2),128.,rot,shift_world)
    area_variation=0.
    e=np.zeros(len(OFFSETS)); node_count=np.zeros((len(OFFSETS),2),dtype=int)
    rows=np.zeros((len(OFFSETS),5,3));integration_nodes=0
    certificate={'weight_sum':0.}
    native=cp.bands[0];g=sh.grid
    samples=[]
    for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            indices=np.flatnonzero(mask & (g.side==side))
            weights=native.weights[indices]
            top=(g.d[indices]<=.1*D)&(g.side[indices]>0)
            samples.append((chart,side,g.q[indices],weights,top,sh.weights[indices],128))
    for side in (1,-1):
        pieces=[band for band in cp.bands[1:] if np.all(band.side==side)]
        check(pieces and all(np.array_equal(band.q,pieces[0].q) for band in pieces),'Different fine contact rings')
        u=np.concatenate([band.u for band in pieces])
        check(len(u)==1536 and np.allclose(u,np.arange(len(u))*2*np.pi/len(u)), 'Incomplete circumference of finger quadrature')
        w=np.concatenate([band.weights for band in pieces],axis=1)
        samples.append(('shoulder',side,pieces[0].q,w,np.zeros(len(w),bool),None,1536))
    for chart,side,q,weights,top,frame_weights,nu in samples:
        count=max(nu,512);stride=count//nu;u=np.arange(count)*2*np.pi/count
        sign=-side if chart=='shoulder' else side
        for i in range(0,len(q),4):
            guard();sl=slice(i,i+4);w=weights[sl];gauge=top[sl]
            if not np.any(w) and not np.any(gauge):continue
            integration_nodes+=w.size
            block=sh.sample(chart,q[sl],u,side);y=block.jets(x)
            surf=skin(y,sign,sh.h)[0];world=surf@rot.T+shift_world
            area_variation=max(area_variation,float(np.max(np.ptp(w,axis=1)/np.maximum(w.mean(axis=1),1.e-30))))
            if np.any(gauge):
                fw=frame_weights[sl][gauge];Yref=block.grid.y0[0,gauge,::stride,:]
                certificate['weight_sum']+=float(fw.sum())
            for a,unit in enumerate(OFFSETS):
                shift=unit*(count//512)
                points=np.roll(world,-shift,axis=1)[:,::stride]
                for k,center in enumerate(centers):
                    penetration=np.maximum(0.,cp.radius-np.linalg.norm(points-center,axis=-1))
                    e[a]+=.5*128.*float(np.sum(w*penetration**2))
                    node_count[a,k]+=np.count_nonzero((w>0)&(penetration>0))
                if np.any(gauge):
                    Ys=np.roll(y[0,gauge],-shift,axis=1)[:,::stride]
                    rows[a,0]+=np.einsum('ru,ruc->c',fw,Yref)
                    rows[a,1]+=np.einsum('ru,ruc->c',fw,Ys)
                    rows[a,2:]+=np.einsum('ru,rui,ruj->ij',fw,Ys,Yref)
    idx=OFFSETS.index(0);expected=[f['active_nodes'] for f in zero[4]['fingers']]
    check(np.isclose(e[idx],zero[0],rtol=3.e-7,atol=1.e-9) and np.array_equal(node_count[idx],expected),
          'Direct sphere-distance sum does not reproduce the original signed pose at zero slide')
    gauge=[]
    weight=certificate['weight_sum']
    check(weight>0,'Empty registration patch')
    for moment in rows:
        natural,moved=moment[:2]/weight
        cross=moment[2:]/weight-np.outer(moved,natural)
        U,sv,Vt=np.linalg.svd(cross)
        correction=np.eye(3);correction[-1,-1]=np.linalg.det(U@Vt)
        rigid=U@correction@Vt
        t=natural-moved@rigid
        aligned=rigid.T@cross
        gauge.append(dict(proper_determinant=float(np.linalg.det(rigid)),rigid_rotation_angle_deg=float(
             np.linalg.norm(Rotation.from_matrix(rigid.T).as_rotvec())*180/np.pi),frame_translation_mm=t.tolist(),
             registration_cross_skew_mm2=float(np.max(abs(aligned-aligned.T))),
             centroid_residual_mm=float(np.linalg.norm(moved@rigid+t-natural)),correlation_singular_values_mm2=sv.tolist(),
             world_compensation_matrix_error=float(np.linalg.norm(rigid@rigid.T-np.eye(3)))))
    return e/1000.,dict(integrated_material_points=integration_nodes,initial_original_contact_J=zero[0]/1000.,active_node_counts=node_count.tolist(),
        fixed_world_centers_mm=centers.tolist(),reference_area_max_relative_range=area_variation,
        per_shift_upper_patch_registering_transform=gauge,
        convention='Rotate/translate shifted material coordinates to register the six upper mean-frame components, and compose the free exterior pose with the exact inverse. Each material point has the same world position after the two transforms.')


def measure(sh,cp,geom,folder,x,extra,record,guard,high_rule=None,label='K12'):
    from contact_parent_stream_rule_4f20805d import StreamedShell
    check(sh.h==.2 and sh.M==8 and cp.radius==10. and record['source']['release']=='polar'
          and record['source']['theta_deg']==0 and raw(x)==record['observed']['x_sha256']
          and raw(extra)==record['observed']['extra_sha256'], 'Different released material field or pose')
    contact,details=pad_potentials(sh,cp,x,extra,guard)
    data={};invariants={}
    for order,cap in [(5,32),(3,16)]:
        keep=order==5 and high_rule is not None
        stream=high_rule.stream if keep else StreamedShell(sh,SimpleNamespace(geometry=geom),None,
             'source',512,None,cap,order,folder,0,4,guard)
        try:
            values,obs=shell_potentials(stream,x)
        finally:
            if not keep:stream.close()
        for j,nt in [(0,512),(1,256)]:
            rows=[]
            for a,step in enumerate(OFFSETS):
                um,ub=values[j,a];uc=contact[a]
                rows.append(dict(step_in_512=step,phase_rad=step*2*np.pi/512,membrane_J=float(um),bending_J=float(ub),
                                 contact_J=float(uc),potential_J=float(um+ub+uc)))
            slopes={}
            for step in (4,2,1):
                left,center,right=[rows[OFFSETS.index(k)] for k in (-step,0,step)]
                d=right['phase_rad']
                slopes[str(step)]={key:dict(central_J_per_rad=(right[key]-left[key])/(2*d),
                     symmetric_J_per_rad2=(right[key]+left[key]-2*center[key])/d**2,
                     increment_negative_J=left[key]-center[key],increment_positive_J=right[key]-center[key])
                     for key in ('membrane_J','bending_J','contact_J','potential_J')}
            name=f'g{order}t{nt}';data[name]=dict(rows=rows,finite_differences=slopes)
            invariants[name]=obs
    center=data['g5t512']['rows'][OFFSETS.index(0)];old=record['observed']
    for key in ('membrane_J','bending_J','total_potential_J'):
        v=center['potential_J' if key=='total_potential_J' else key]
        check(np.isclose(v,old[key],atol=2.e-11,rtol=3.e-7),'The zero shift does not reproduce the released source '+key)
    estimates={}
    for key in ('membrane_J','bending_J','contact_J','potential_J'):
        latest=data['g5t512']['finite_differences']
        derivative=latest['1'][key]['central_J_per_rad']
        errors={name:abs(data[name]['finite_differences']['1'][key]['central_J_per_rad']-derivative)
                for name in ('g3t512','g5t256')}
        errors['step_halving']=abs(latest['2'][key]['central_J_per_rad']-derivative)
        rows=data['g5t512']['rows']
        left,right=[rows[OFFSETS.index(i)] for i in (-1,1)]
        nt=invariants['g5t512']['integrated_material_points']
        if key=='contact_J':nt=details['integrated_material_points']
        if key=='potential_J':nt+=details['integrated_material_points']
        eps=np.finfo(float).eps
        gamma=(nt+8)*eps/(1.-(nt+8)*eps)
        # Linear accumulation of positive component energies bounds summation roundoff;
        # the zero-shift replay independently tests the physical geometry and formula.
        if key=='potential_J':
            scale=sum(abs(r[c]) for r in (left,right) for c in ('membrane_J','bending_J','contact_J'))
        else:scale=abs(left[key])+abs(right[key])
        errors['energy_summation_and_subtraction']=(gamma+eps)*scale/(2*right['phase_rad'])
        lookup={'potential_J':'total_potential_J','membrane_J':'membrane_J','bending_J':'bending_J'}
        baseline=details['initial_original_contact_J'] if key=='contact_J' else old[lookup[key]]
        errors['zero_shift_actual_replay']=abs(center[key]-baseline)/right['phase_rad']
        resolved=bool(abs(derivative)>max(errors.values()) and
                      min(latest['1'][key]['increment_negative_J'],latest['1'][key]['increment_positive_J'])<
                      -errors['energy_summation_and_subtraction']*right['phase_rad'])
        estimates[key]=dict(central_J_per_rad=derivative,observed_absolute_differences=errors,
                            decreasing_side=('negative phase' if derivative>0 else 'positive phase') if resolved else None,
                            candidate_sign_resolved_at_sampled_rule_and_subtraction_precision=resolved)
    return dict(K=sh.K,label=label,derivative_resolution=estimates,x_sha256=raw(x),extra_sha256=raw(extra),recorded_pose=extra.tolist(),
        hand='polar released; both spherical centers fixed and all six world pose coordinates free',
        phase_change='Y_s(q,u)=X(q,u+s), same folded angle on both complete charts, six jets, at fixed unstressed material parameters',
        node_steps_512=list(OFFSETS),data=data,reference_axisymmetry=invariants,finger_and_gauge=details,
        original=old,scope='Finite-dimensional source measurements of one admissible material sliding curve, outside the K/M/F15 candidate. A decrease measures an actual trial direction. Constancy along this one curve does not classify other admissible modes.')
