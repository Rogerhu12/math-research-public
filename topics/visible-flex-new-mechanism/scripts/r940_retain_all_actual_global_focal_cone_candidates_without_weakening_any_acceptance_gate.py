"""Several actual whole-sphere area objectives, one affine physical focal cone.

Only F and the diameter move here. The old finite Q/radial representation is
retained as a diagnostic. The two independently assembled global gradients
are loaded at the SAME physical parent and both must actually decrease.
"""
import time
import numpy as np
from scipy import sparse
import clarabel
import finite_focal_continuation as K

B,S,C=K.B,K.S,K.C

class GeometryState(K.State):
    def derivative(self,dz):
        V=self.view;M=V.model
        _,_,_,dG,dd=V.variation(dz,self.z)
        gp,gs=self.geometry.jvp(dG,dd)
        focal=self.focal.linear_fields(dG,.1*dd)
        return dict(geometry=C.triplet(gp).ravel(),
            scalars=np.r_[(gs/M.scalar_scales).ravel(),np.zeros(2*len(V.mi))],
            world=dG[:,0].ravel(),physical_first=dG[:,1:3].ravel(),
            focal_quadratic=focal["convex_quadratic_coordinates"].ravel(),
            tangent_A=focal["A"].ravel())

def physical_active_ids(M):
    return np.r_[np.arange(M.nf),M.size-1].astype(np.int64)

def pull_world_loads(M,loads):
    gradients=[]
    for item in loads:
        ids=np.asarray(item["parent_flat_ids"],dtype=np.int64)
        load=np.asarray(item["world_gradient"],dtype=float)
        if load.shape!=(len(ids),3) or np.any(ids<0) or np.any(ids>=M.n):
            raise ValueError("The actual complete-material load has an invalid scatter")
        V=M.basis.subset(ids);six=np.zeros((len(ids),6,3));six[:,0]=load
        g=np.zeros(M.size);g[:M.nf]=(V.transpose(six)*M.scales).ravel()
        gradients.append(g)
    gradients=np.asarray(gradients)
    # Independent full-field contraction verifies both scatter and scaling.
    probe=np.zeros(M.size);probe[M.active]=np.sin(np.arange(len(M.active))+.291)/np.sqrt(len(M.active))
    field,_,_,_=M.variation(probe,np.zeros(M.size))
    errors=[]
    for g,item in zip(gradients,loads):
        ids=np.asarray(item["parent_flat_ids"],dtype=np.int64)
        direct=float(np.sum(np.asarray(item["world_gradient"])*field[ids,0]))
        paired=float(g@probe)
        error=abs(direct-paired)/max(1.,abs(direct),abs(paired));errors.append(error)
    if max(errors,default=0)>2e-12:
        raise ArithmeticError(("The whole-material physical pressure pullback failed",errors))
    return gradients,dict(whole_material_world_load_pullback_errors=errors,
        physical_scatter_is_explicit=True,only_the_actual_position_slot_carries_the_P1_load=True)

def solve_global_cone(state,cfg,gradients,values,reserved):
    began=time.perf_counter();V=state.view;M=V.model;ids=M.active;n=len(ids)
    ng=len(V.gi);ne=ng if reserved else 0;nv=n+ne+1
    if not np.array_equal(ids,physical_active_ids(M)):
        raise ArithmeticError("The global physical step must freeze Q, density, modulus and six hard shapes")
    keys=("geometry","scalars","world","physical_first","focal_quadratic","tangent_A")
    columns={key:[] for key in keys};unit=np.zeros(M.size)
    for k in ids:
        unit[k]=1.;der=state.derivative(unit)
        for key in keys:columns[key].append(sparse.csc_matrix(der[key][:,None]))
        unit[k]=0.
    jac={key:sparse.hstack(columns[key],format="csc") for key in keys};del columns
    probe=np.sin(np.arange(n)+.71)/np.sqrt(n);full_probe=np.zeros(M.size);full_probe[ids]=probe
    direct=state.derivative(full_probe)
    agreement={key:float(np.max(abs(jac[key]@probe-direct[key]),initial=0)) for key in keys}
    if max(agreement.values())>cfg["jacobian_column_audit_tolerance"]:
        raise ArithmeticError(("Global focal cone columns disagree with the actual physical JVP",agreement))
    norm=np.sqrt(sum(np.asarray(jac[key].power(2).sum(axis=0)).ravel()/max(1,jac[key].shape[0])
                     for key in ("geometry","scalars")))
    scale=np.minimum(cfg["cone_maximum_right_scale"],1/np.maximum(norm,cfg["cone_column_floor"]))
    for key in keys:jac[key]=(jac[key]@sparse.diags(scale)).tocsc()
    A,SC=jac["geometry"],jac["scalars"]
    # All true grid objectives must have decreasing normalized derivatives.
    global_rows=np.asarray(gradients)[:,ids]*scale[None,:]/np.asarray(values)[:,None]
    two=sparse.hstack([sparse.csc_matrix(global_rows),sparse.csc_matrix((len(values),ne)),
                       -np.ones((len(values),1))],format="csc")
    blocks=[two];rhs=[np.zeros(len(values))]
    cones=[clarabel.NonnegativeConeT(len(values))]
    if reserved:
        gram=C.triplet(state.geometry.G)
        station=np.repeat(np.arange(ng),6)
        rows=(9*np.arange(ng)[:,None]+np.arange(6)[None,:]).ravel()
        vals=np.repeat(gram[:,None,:],2,axis=1).ravel()
        eta_gram=sparse.csc_matrix((vals,(rows,station)),shape=(9*ng,ng))
        geometry=sparse.hstack([-A,eta_gram,sparse.csc_matrix((9*ng,1))],format="csc")
    else:geometry=K.padded(-A,0)
    blocks.append(geometry);rhs.append(state.gt.ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(3*ng))
    trusts=[("world",3,cfg["world_step_trust"]),
            ("physical_first",6,cfg["first_jet_step_trust"]),
            ("tangent_A",4,cfg["focal_tangent_frobenius_bound"])]
    for key,width,limit in trusts:
        mat,rr,cc=K.norm_rows(jac[key],width,limit,ne);blocks.append(mat);rhs.append(rr);cones.extend(cc)
    if reserved:
        sigma=cfg["focal_epigraph_scale"];q=jac["focal_quadratic"].tocoo()
        qr=(q.row//12)*14+2+q.row%12
        rr=np.r_[qr,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        right=np.zeros(14*ng);right[::14]=sigma;right[1::14]=-sigma;rhs.append(right)
        cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    q=jac["world"].tocoo();rr=np.r_[(q.row//3)*4+1+q.row%3,4*np.arange(ng)]
    cc=np.r_[q.col,np.full(ng,n-1)]
    ddscale=M.cfg["diameter_parameter_scale"]*scale[-1]
    vv=np.r_[-2*q.data,np.full(ng,-ddscale)]
    blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(4*ng,nv)))
    right=np.empty((ng,4));right[:,0]=state.d;right[:,1:]=2*state.Fg[:,0]
    rhs.append(right.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    scalar_blocks=[K.padded(SC,ne)];scalar_rhs=[-state.sc]
    box=K.padded(sparse.eye(n,format="csc"),ne)
    scalar_blocks.extend([box,-box]);scalar_rhs.extend([np.full(n,cfg["cone_scaled_parameter_box"])]*2)
    diameter=np.zeros((4,nv));diameter[:,n-1]=[ddscale,-ddscale,ddscale,-ddscale]
    scalar_blocks.append(sparse.csc_matrix(diameter))
    scalar_rhs.append(np.array([cfg["maximum_diameter_epigraph"]-state.d,
        state.d-cfg["minimum_diameter_epigraph"],cfg["diameter_step_trust"],cfg["diameter_step_trust"]]))
    scalar=sparse.vstack(scalar_blocks,format="csc");br=np.concatenate(scalar_rhs)
    blocks.append(scalar);rhs.append(br);cones.append(clarabel.NonnegativeConeT(len(br)))
    matrix=sparse.vstack(blocks,format="csc");right=np.concatenate(rhs)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    solution=clarabel.DefaultSolver(P,objective,matrix,right,cones,settings).solve()
    report=dict(status=str(solution.status),parameters=n,physical_parameters=M.nf,
        finite_focal_epigraph_parameters=ne,free_diameter_parameters=1,
        target="maximum of the normalized actual whole-area directional derivatives",
        source_sphere_objective_values=np.asarray(values).tolist(),
        diagnostic_metric_is_not_the_optimization_target=True,
        Q_radial_modulus_and_six_hard_shape_increments_fixed=True,
        metric_sites_retained=len(V.mi),geometry_sites=ng,
        matrix_rows=int(matrix.shape[0]),matrix_nonzeros=int(matrix.nnz),
        full_column_jvp_errors=agreement,right_scale_range=[float(scale.min()),float(scale.max())],
        actual_quadratic_focal_reserve_enforced=bool(reserved),
        exact_affine_point_diameter_cones=True,seconds=time.perf_counter()-began)
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(solution,key,None)
        if value is not None:report["solver_"+key]=float(value)
    # Preserve every raw candidate for a later independent feasibility audit.
    # Saving is not qualification: the existing solver-status, unscaled-cone,
    # strict-descent and subsequent full actual-field gates remain unchanged.
    serial=int(getattr(M,"retained_global_cone_candidates",0))
    M.retained_global_cone_candidates=serial+1
    if K.RUN_OUT is not None:
        np.savez_compressed(K.RUN_OUT/("raw-global-cone-candidate-%03d.npz"%serial),
            solver_candidate=np.asarray([] if solution.x is None else solution.x),
            solver_status=str(solution.status),physical_active_ids=ids,
            parameter_right_scaling=scale,base_parameters=state.z,
            actual_source_objectives=np.asarray(values),reserved=bool(reserved))
        report["raw_candidate_saved_for_later_independent_audit"]=True
        report["raw_candidate_is_not_an_accepted_direction"]=True
    if solution.x is None or str(solution.status) not in ("Solved","AlmostSolved"):
        report["reason"]="No solved cone candidate; the solver iterate is not an accepted direction"
        return None,report
    x=np.asarray(solution.x);primary=x[:n];direction=np.zeros(M.size);direction[ids]=primary*scale
    bound=float(x[-1]);pg=(state.gt+(A@primary).reshape(3*ng,3)).reshape(ng,3,3)
    if reserved:pg[:,:2]-=x[n:n+ng,None,None]*C.triplet(state.geometry.G)[:,None,:]
    tests=dict(global_objective_epigraph=float(np.max(global_rows@primary-bound)),
        geometry=float(np.max(np.linalg.norm(pg[...,1:],axis=-1)-pg[...,0])),
        all_scalar_rows=float(np.max(scalar@x-br)))
    for key,width,limit in trusts:
        tests[key]=float(np.max(B.row_norm((jac[key]@primary).reshape(-1,width))-limit))
    newX=state.Fg[:,0]+(jac["world"]@primary).reshape(ng,3)
    tests["actual_point_diameter"]=float(np.max(2*np.linalg.norm(newX,axis=1)-state.d-ddscale*primary[-1]))
    if reserved:
        quadratic=(jac["focal_quadratic"]@primary).reshape(ng,12)
        tests["focal_quadratic_epigraph"]=float(np.max(np.sum(quadratic**2,axis=1)-x[n:n+ng]))
        report["maximum_focal_epigraph"]=float(np.max(x[n:n+ng]))
    slopes=np.asarray(gradients)@direction
    worst=max(0.,*tests.values())
    report.update(predicted_maximum_normalized_global_derivative=bound,
        actual_global_directional_derivatives=slopes.tolist(),
        maximum_original_unscaled_violation=worst,original_cone_checks=tests,
        seconds=time.perf_counter()-began)
    if worst>cfg["cone_raw_tolerance"]:
        report["reason"]="The original unscaled cone tolerance rejected this candidate"
        return None,report
    if np.max(slopes/np.asarray(values))>=-cfg["minimum_global_normalized_slope"]:
        report["no_strict_common_global_descent"]=True
        return None,report
    K.assert_affine_direction(M,direction)
    return direction,report
