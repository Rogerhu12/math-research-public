"""Diagnose the complete horizontal conformal-disk equations on one actual field.

Only saved real world and material-chart two-jets are used. No world
field, material registration, density, cone, PDE or inverse proof changes.
Finite loop windings here are candidate diagnostics, not directed proofs.
"""
from pathlib import Path
import json,sys,time
import numpy as np

def json_save(path,data):
    Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")

def quantiles(x):
    x=np.asarray(x,float);x=x[np.isfinite(x)]
    if not len(x):return None
    return dict(zip(("minimum","q50","q90","q99","maximum"),
        map(float,np.quantile(x,[0,.5,.9,.99,1.]))))

def transformed_two_jets(W,Q):
    J=Q[:,1:3]
    determinant=np.linalg.det(J)
    if np.min(determinant)<=0:raise ArithmeticError("The actual material orientation failed")
    inv=np.linalg.inv(J)
    first=np.einsum("nai,nic->nac",inv,W[:,1:3])
    remainder=W[:,3:6]-np.einsum("nka,nac->nkc",Q[:,3:6],first)
    second=np.stack((remainder[:,0],remainder[:,1],remainder[:,1],remainder[:,2]),axis=1).reshape(-1,2,2,3)
    second=np.einsum("nai,nijc,nbj->nabc",inv,second,inv)
    return first,second,determinant

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True)
    parent_path=next(root.rglob(cfg["parent_member"]))
    with np.load(parent_path) as parent:
        W=np.asarray(parent["north_six"],float)
        Q=np.asarray(parent["full_north_disk_material_chart_six"],float)
        h=np.asarray(parent["full_north_disk_log_density"],float)
        p=np.asarray(parent["z"],complex)
        nr,na=map(int,parent["retained_pair_full_disk_grid"])
        steps=int(parent["total_joint_steps"])
        material_steps=int(parent["total_material_only_steps"])
        proof=json.loads(str(parent["actual_base_chart_certificate_json"]))
        if steps!=cfg["expected_prior_joint_steps"]:
            raise ArithmeticError("The selected actual endpoint changed")
        if not proof["full_disk_C2_diffeomorphism_certified"]:
            raise ArithmeticError("The declared material coordinate has no whole-disk inverse proof")
    n=len(W)
    if W.shape!=(n,6,3) or Q.shape!=(n,6,2) or len(h)!=n or len(p)!=n:
        raise ArithmeticError("The saved complete two-jets have different material points")
    first,second,det=transformed_two_jets(W,Q)
    gram=first@first.swapaxes(1,2)
    eig=np.linalg.eigvalsh(gram)
    if np.min(eig)<=0:raise ArithmeticError("The actual physical sample is singular")
    log_relative=np.log(eig)-h[:,None]
    restored_peak=float(np.max(abs(log_relative)))
    restore_error=abs(restored_peak-cfg["expected_parent_log_peak"])
    if restore_error>2e-9:
        raise ArithmeticError(("The same whole relative tensor was not restored",restore_error))
    px=first[:,0,0]+1j*first[:,0,2]
    py=first[:,1,0]+1j*first[:,1,2]
    a=.5*(px-1j*py);b=.5*(px+1j*py)
    actual_H=.5*(first[:,0,1]-1j*first[:,1,1])
    square=-a*np.conj(b)
    horizontal_largest=(abs(a)+abs(b))**2
    if np.min(horizontal_largest)<=0:
        raise ArithmeticError("The actual horizontal projection has rank zero")
    actual_hopf=actual_H**2-square
    exact_gap=(eig[:,1]-eig[:,0])/4
    gap_identity=float(np.max(abs(abs(actual_hopf)-exact_gap)/np.maximum(1.,exact_gap)))
    if gap_identity>2e-10:raise ArithmeticError(("The true Hopf/Gram identity failed",gap_identity))
    pointwise_conformal_lower=(eig[:,1]-eig[:,0])/(eig[:,1]+eig[:,0])
    rank_one_ratio=abs(square)/horizontal_largest
    root_H=np.sqrt(square)
    flip=np.real(root_H*np.conj(actual_H))<0
    root_H[flip]*=-1
    safe=rank_one_ratio>cfg["minimum_relative_square_root_magnitude"]
    Pxx=second[:,0,0,0]+1j*second[:,0,0,2]
    Pxy=second[:,0,1,0]+1j*second[:,0,1,2]
    Pyy=second[:,1,1,0]+1j*second[:,1,1,2]
    ax=.5*(Pxx-1j*Pxy);ay=.5*(Pxy-1j*Pyy)
    bx=.5*(Pxx+1j*Pxy);by=.5*(Pxy+1j*Pyy)
    sx=-ax*np.conj(b)-a*np.conj(bx)
    sy=-ay*np.conj(b)-a*np.conj(by)
    hx=sx[safe]/(2*root_H[safe]);hy=sy[safe]/(2*root_H[safe])
    # For alpha=2Re(H dz), d alpha=-2(Im H_x+Re H_y) dx wedge dy.
    curl=-2*(hx.imag+hy.real)
    derivative_normalizer=np.sqrt(horizontal_largest[safe])
    curl_norm=abs(curl)/derivative_normalizer
    actual_curl=-second[:,0,1,1]+second[:,1,0,1]
    if np.max(abs(actual_curl),initial=0.)>2e-8:
        raise ArithmeticError("The saved true height Hessian lost symmetry")
    q=Q[:,0,0]+1j*Q[:,0,1]
    def witness(index):
        i=int(index)
        return dict(station=i,original_material=[float(p[i].real),float(p[i].imag)],
            true_material=[float(q[i].real),float(q[i].imag)],
            world=W[i,0].tolist(),
            actual_relative_log_peak=float(np.max(abs(log_relative[i]))),
            best_local_conformal_relative_error=float(pointwise_conformal_lower[i]),
            horizontal_largest_stretch_squared=float(horizontal_largest[i]),
            square_root_field_real_imag=[float(square[i].real),float(square[i].imag)],
            relative_square_root_magnitude=float(rank_one_ratio[i]))
    # The actual Q sends each original polar quadrilateral to a true Jordan
    # cell. Only its four sampled vertices are tested here; a continuous
    # winding conclusion needs nonzero directed bounds along every edge.
    count=1+nr*na
    if count>n:raise ArithmeticError("The original structured disk prefix was lost")
    ids=np.arange(1,count).reshape(nr,na)
    corners=np.stack((ids[:-1],np.roll(ids[:-1],-1,axis=1),
        np.roll(ids[1:],-1,axis=1),ids[1:]),axis=-1).reshape(-1,4)
    values=square[corners]
    valid=np.min(abs(values),axis=1)>0
    argument_steps=np.zeros(values.shape)
    argument_steps[valid]=np.angle(np.roll(values[valid],-1,axis=1)/values[valid])
    turns=argument_steps.sum(axis=1)/(2*np.pi)
    integers=np.rint(turns).astype(np.int64)
    odd=np.flatnonzero(valid&(abs(integers)%2==1)&(abs(turns-integers)<1e-8))
    sampled_min=np.min(rank_one_ratio[corners],axis=1)
    order=odd[np.argsort(sampled_min[odd])[::-1]][:cfg["maximum_loop_candidates"]]
    loops=[]
    for cell in order:
        ci=corners[cell]
        loops.append(dict(polar_cell=int(cell),sampled_winding=int(integers[cell]),
            original_vertex_indices=ci.tolist(),
            original_vertices=[[float(p[i].real),float(p[i].imag)] for i in ci],
            true_material_vertices=[[float(q[i].real),float(q[i].imag)] for i in ci],
            minimum_vertex_relative_square_magnitude=float(sampled_min[cell]),
            largest_sampled_argument_increment=float(np.max(abs(argument_steps[cell]))),
            continuous_winding_or_lower_bound_certified=False))
    # Longer closed paths use only already saved structured-grid vertices.
    # Their trapezoidal periods locate prospective directed tests; these
    # finite integrals are not the true periods of the continuous form.
    metric_order=np.argsort(pointwise_conformal_lower[1:count])[::-1]+1
    centers=[];blocks=set()
    for index in metric_order:
        ir,ia=divmod(int(index)-1,na)
        key=(ir//8,ia//16)
        if key not in blocks:
            blocks.add(key);centers.append((ir,ia))
        if len(centers)>=cfg["maximum_period_centers"]:break
    period_candidates=[]
    for ir,ia in centers:
        for dr,da in ((1,2),(3,6),(8,16)):
            lo=max(0,ir-dr);hi=min(nr-1,ir+dr)
            if lo==hi:continue
            aa=range(ia-da,ia+da+1)
            path=[int(ids[lo,j%na]) for j in aa]
            path.extend(int(ids[i,(ia+da)%na]) for i in range(lo+1,hi+1))
            path.extend(int(ids[hi,j%na]) for j in range(ia+da-1,ia-da-1,-1))
            path.extend(int(ids[i,(ia-da)%na]) for i in range(hi-1,lo,-1))
            path=np.asarray(path,dtype=np.int64)
            zeta=square[path]
            if np.min(abs(zeta))<=0:continue
            turns_step=np.angle(np.roll(zeta,-1)/zeta)
            turn=float(turns_step.sum()/(2*np.pi));w=int(round(turn))
            if w%2 or abs(turn-w)>1e-8:continue
            phase=np.angle(zeta[0])+np.r_[0.,np.cumsum(turns_step[:-1])]
            branch=np.sqrt(abs(zeta))*np.exp(.5j*phase)
            dq=np.roll(q[path],-1)-q[path]
            numerator=abs(float(np.real(np.sum((branch+np.roll(branch,-1))*dq))))
            denominator=float(np.sum((abs(branch)+np.roll(abs(branch),-1))*abs(dq)))
            if denominator<=0:continue
            period_ratio=numerator/denominator
            minimum=float(np.min(rank_one_ratio[path]))
            auxiliary=2*minimum*(2*period_ratio-period_ratio**2)
            period_candidates.append(dict(original_polar_center=[ir,ia],radial_half_span=dr,
                angular_half_span=da,actual_saved_edge_vertices=len(path),
                sampled_even_winding=w,
                largest_sampled_argument_increment=float(np.max(abs(turns_step))),
                trapezoidal_absolute_real_period=numerator,
                trapezoidal_normalizer=denominator,approximate_period_ratio=period_ratio,
                minimum_vertex_relative_square_magnitude=minimum,
                conditional_formula_at_these_unproved_sampled_values=auxiliary/(1+auxiliary),
                continuous_form_period_and_edge_minimum_not_certified=True))
    period_candidates.sort(key=lambda x:x["conditional_formula_at_these_unproved_sampled_values"],reverse=True)
    period_candidates=period_candidates[:cfg["maximum_loop_candidates"]]
    safe_ids=np.flatnonzero(safe)
    curl_index=int(safe_ids[int(np.argmax(curl_norm))]) if len(safe_ids) else None
    report=dict(actual_joint_steps=steps,actual_material_only_steps=material_steps,
        complete_north_points=n,current_chart_full_inverse_restored=True,
        transformed_coordinate_minimum_sampled_jacobian=float(det.min()),
        complete_relative_tensor_peak_restoration_error=restore_error,
        complete_maximum_absolute_log_gram_error=restored_peak,
        maximum_pointwise_conformal_lower_bound_on_this_finite_bank=float(pointwise_conformal_lower.max()),
        best_local_conformal_error_distribution=quantiles(pointwise_conformal_lower),
        horizontal_to_saved_radial_density_ratio_distribution=quantiles(horizontal_largest/np.exp(h)),
        horizontal_hopf_relative_magnitude_distribution=quantiles(rank_one_ratio),
        exact_actual_hopf_to_gram_gap_identity_error=gap_identity,
        local_square_root_regular_stations=int(np.sum(safe)),
        local_square_root_excluded_near_zero_stations=int(np.sum(~safe)),
        square_root_closure_normalized_curl_distribution=quantiles(curl_norm),
        maximum_metric_witness=witness(np.argmax(np.max(abs(log_relative),axis=1))),
        maximum_conformal_witness=witness(np.argmax(pointwise_conformal_lower)),
        maximum_square_root_curl_witness=None if curl_index is None else witness(curl_index),
        actual_height_closed_form_symmetry_error=float(np.max(abs(actual_curl),initial=0.)),
        sampled_odd_loop_count=len(odd),sampled_odd_loop_candidates=loops,
        sampled_even_loop_period_candidates=period_candidates,
        root_sign_selected_locally_only_by_nearness_to_the_actual_height=True,
        global_C1_square_root_across_all_zeroes_not_claimed=True,
        radial_latitude_constancy_not_inferred_from_old_material_polar_circles=True,
        no_world_or_chart_or_density_parameter_changed=True,
        old_cones_PDEs_and_inverse_proofs_repeated=0,
        finite_diagnostics_are_not_a_continuous_obstruction_or_completion=True,
        seconds=time.perf_counter()-began,completion_claimed=False)
    json_save(out/"summary.json",report)
    print("ACTUAL_COMPLETE_DISK_HORIZONTAL_HOPF_DIAGNOSTIC",json.dumps(report,allow_nan=False),flush=True)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
