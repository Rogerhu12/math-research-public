"""Actual finite hard-shape offsets in one affine soft physical focal cone.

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

def solve_global_offset_cone(state,cfg,gradients,values,offset,offset_slopes,reserved=True):
    began=time.perf_counter();V=state.view;M=V.model;ids=M.active;n=len(ids)
    ng=len(V.gi);ne=ng if reserved else 0;nv=n+ne+1
    offset=np.asarray(offset,float)
    if offset.shape!=(M.n,6,3):raise ValueError("An actual full hard-shape six-jet offset is required")
    og=offset[V.gi]
    gp,gs=state.geometry.jvp(og,0.)
    of=state.focal.linear_fields(og,0.)
    offsets=dict(geometry=C.triplet(gp).ravel(),
        scalars=np.r_[(gs/M.scalar_scales).ravel(),np.zeros(2*len(V.mi))],
        world=og[:,0].ravel(),physical_first=og[:,1:3].ravel(),
        focal_quadratic=of["convex_quadratic_coordinates"].ravel(),
        tangent_A=of["A"].ravel())
    offset_slopes=np.asarray(offset_slopes,float)
    if offset_slopes.shape!=np.asarray(values).shape:raise ValueError("One true hard-offset price per objective is required")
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
    blocks=[two];rhs=[-offset_slopes/np.asarray(values)]
    cones=[clarabel.NonnegativeConeT(len(values))]
    if reserved:
        gram=C.triplet(state.geometry.G)
        station=np.repeat(np.arange(ng),6)
        rows=(9*np.arange(ng)[:,None]+np.arange(6)[None,:]).ravel()
        vals=np.repeat(gram[:,None,:],2,axis=1).ravel()
        eta_gram=sparse.csc_matrix((vals,(rows,station)),shape=(9*ng,ng))
        geometry=sparse.hstack([-A,eta_gram,sparse.csc_matrix((9*ng,1))],format="csc")
    else:geometry=K.padded(-A,0)
    blocks.append(geometry);rhs.append(state.gt.ravel()+offsets["geometry"])
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(3*ng))
    trusts=[("world",3,cfg["world_step_trust"]),
            ("physical_first",6,cfg["first_jet_step_trust"]),
            ("tangent_A",4,cfg["focal_tangent_frobenius_bound"])]
    for key,width,limit in trusts:
        mat,rr,cc=K.norm_rows(jac[key],width,limit,ne)
        rr.reshape(-1,width+1)[:,1:]=offsets[key].reshape(-1,width)
        blocks.append(mat);rhs.append(rr);cones.extend(cc)
    if reserved:
        sigma=cfg["focal_epigraph_scale"];q=jac["focal_quadratic"].tocoo()
        qr=(q.row//12)*14+2+q.row%12
        rr=np.r_[qr,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        right=np.zeros((ng,14));right[:,0]=sigma;right[:,1]=-sigma
        right[:,2:]=2*np.sqrt(sigma)*offsets["focal_quadratic"].reshape(ng,12)
        rhs.append(right.ravel())
        cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    q=jac["world"].tocoo();rr=np.r_[(q.row//3)*4+1+q.row%3,4*np.arange(ng)]
    cc=np.r_[q.col,np.full(ng,n-1)]
    ddscale=M.cfg["diameter_parameter_scale"]*scale[-1]
    vv=np.r_[-2*q.data,np.full(ng,-ddscale)]
    blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(4*ng,nv)))
    right=np.empty((ng,4));right[:,0]=state.d;right[:,1:]=2*(state.Fg[:,0]+og[:,0])
    rhs.append(right.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    scalar_blocks=[K.padded(SC,ne)];scalar_rhs=[-state.sc-offsets["scalars"]]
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
        target="maximum of the normalized actual total finite-offset plus soft directional prices",
        actual_finite_hard_offset_used=True,
        actual_hard_offset_prices=offset_slopes.tolist(),
        maximum_full_hard_offset_position=float(np.max(B.row_norm(offset[:,0]))),
        maximum_full_hard_offset_first_jet=float(np.max(B.row_norm(offset[:,1:3]))),
        source_sphere_objective_values=np.asarray(values).tolist(),
        diagnostic_metric_is_not_the_optimization_target=True,
        Q_radial_modulus_and_inner_hard_target_fixed=True,
        metric_sites_retained=len(V.mi),geometry_sites=ng,
        matrix_rows=int(matrix.shape[0]),matrix_nonzeros=int(matrix.nnz),
        full_column_jvp_errors=agreement,right_scale_range=[float(scale.min()),float(scale.max())],
        actual_quadratic_focal_reserve_enforced=bool(reserved),
        exact_affine_point_diameter_cones=True,seconds=time.perf_counter()-began)
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(solution,key,None)
        if value is not None:report["solver_"+key]=float(value)
    if solution.x is None or str(solution.status) not in ("Solved","AlmostSolved"):
        report["reason"]="No solved cone candidate; the solver iterate is not an accepted direction"
        return None,report
    x=np.asarray(solution.x);primary=x[:n];direction=np.zeros(M.size);direction[ids]=primary*scale
    bound=float(x[-1]);pg=(state.gt+(offsets["geometry"]+A@primary).reshape(3*ng,3)).reshape(ng,3,3)
    if reserved:pg[:,:2]-=x[n:n+ng,None,None]*C.triplet(state.geometry.G)[:,None,:]
    tests=dict(global_objective_epigraph=float(np.max(global_rows@primary+offset_slopes/np.asarray(values)-bound)),
        geometry=float(np.max(np.linalg.norm(pg[...,1:],axis=-1)-pg[...,0])),
        all_scalar_rows=float(np.max(scalar@x-br)))
    for key,width,limit in trusts:
        tests[key]=float(np.max(B.row_norm((offsets[key]+jac[key]@primary).reshape(-1,width))-limit))
    newX=state.Fg[:,0]+og[:,0]+(jac["world"]@primary).reshape(ng,3)
    tests["actual_point_diameter"]=float(np.max(2*np.linalg.norm(newX,axis=1)-state.d-ddscale*primary[-1]))
    if reserved:
        quadratic=(offsets["focal_quadratic"]+jac["focal_quadratic"]@primary).reshape(ng,12)
        tests["focal_quadratic_epigraph"]=float(np.max(np.sum(quadratic**2,axis=1)-x[n:n+ng]))
        report["maximum_focal_epigraph"]=float(np.max(x[n:n+ng]))
    slopes=offset_slopes+np.asarray(gradients)@direction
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


class FiniteHardOffsetModel(K.Model):
    """One actual parent, fixed material two-jet coordinates and exact new hard values.

    Only the soft coefficients and D are inner variables. Hard parameters are
    changed by explicit nonlinear evaluation between the inner problems.
    """
    def __init__(self,data,atlas,cfg):
        super().__init__(data,atlas,cfg)
        self.active=physical_active_ids(self)
        self.target_cap=self.cap_base.copy()
        self.target_waist=self.waist_base.copy()
        self.hard_raw_offset=np.zeros_like(self.raw)
        self.offset_cap=np.zeros_like(self.W)
        self.offset_waist=np.zeros_like(self.W)
        self.offset=np.zeros_like(self.W)
        self.original_actual_cap_report=dict(self.actual_cap_report)
        self.original_actual_waist_report=dict(self.actual_waist_report)

    def cap_parameters(self,z):
        K.assert_affine_direction(self,z)
        return self.target_cap.copy() if hasattr(self,"target_cap") else self.cap_base.copy()

    def waist_parameters(self,z):
        K.assert_affine_direction(self,z)
        return self.target_waist.copy() if hasattr(self,"target_waist") else self.waist_base.copy()

    def cap_data(self,z,ids=None):
        K.assert_affine_direction(self,z)
        change=self.offset_cap if ids is None else self.offset_cap[np.asarray(ids,int)]
        zero=self.frozen_zero if ids is None else np.zeros_like(change)
        return (change,)+(zero,)*self.nc

    def waist_data(self,z,ids=None):
        K.assert_affine_direction(self,z)
        change=self.offset_waist if ids is None else self.offset_waist[np.asarray(ids,int)]
        zero=self.frozen_zero if ids is None else np.zeros_like(change)
        return (change,)+(zero,)*self.nw

    def full(self,z):
        K.assert_affine_direction(self,z)
        A,Q,a,d=self.split(z)
        F=self.W+self.offset+self.basis.eval(A);Y=self.Y+self.basis.eval(Q)
        metric=B.JointRotationalMetric(F,Y,self.radial,a,self.weights)
        return F,Y,metric,self.geometry.linearize(F,d)

    def set_actual_hard_target(self,cap,waist):
        cap=np.asarray(cap,float);waist=np.asarray(waist,float)
        if cap.shape!=(4,) or waist.shape!=(2,):raise ValueError("Four cap and two waist values are required")
        for p,lo,hi in ((cap,self.cfg["released_cap_lower_bounds"],self.cfg["released_cap_upper_bounds"]),
                        (waist,self.cfg["released_waist_lower_bounds"],self.cfg["released_waist_upper_bounds"])):
            if np.any(p<lo) or np.any(p>hi):raise ValueError("A new hard shape lies outside its original parameter domain")
        cv=self.cap.evaluate(*cap,stations=self.cap.active)[0]
        cap_report=dict(self.cap.last_report)
        wv=self.waist.evaluate(*waist,stations=self.waist.active)[0]
        waist_report=dict(self.waist.last_report)
        cr=np.zeros_like(self.raw);wr=np.zeros_like(self.raw)
        cr[self.cap.active]=cv-self.cap_reference
        wr[self.waist.active]=wv-self.waist_reference
        oc=self.change_second_coordinates(S.transform_six(cr,self.L),-1)
        ow=self.change_second_coordinates(S.transform_six(wr,self.L),-1)
        # Commit all fields together only after both genuine hard solves pass.
        self.target_cap=cap.copy();self.target_waist=waist.copy()
        self.hard_raw_offset=cr+wr;self.offset_cap=oc;self.offset_waist=ow;self.offset=oc+ow
        self.actual_cap_report=cap_report;self.actual_waist_report=waist_report
        weak=float(np.max(abs(self.offset[self.unchanged_weak_seat]),initial=0))
        if weak>self.cfg["hard_jet_tolerance"]:
            raise ArithmeticError(("The actual hard change moved the original rigid clock seat",weak))
        return dict(actual_cap_parameters=cap.tolist(),actual_waist_parameters=waist.tolist(),
            actual_cap_darboux_report=cap_report,actual_waist_closure_report=waist_report,
            maximum_actual_hard_offset_position=float(np.max(B.row_norm(self.offset[:,0]))),
            unchanged_weak_seat_six_difference=weak,
            actual_nonlinear_six_jet_evaluated=True,linearized_hard_step_not_substituted=True)

    def actual_hard_pressure_columns(self,loads):
        # The original cap and waist derivative kernels were independently
        # audited. Here only their exact world-position scatter is paired.
        columns=[]
        for obj,p in ((self.cap,self.cap_base),(self.waist,self.waist_base)):
            fields=obj.evaluate(*p,stations=obj.active)
            for value in fields[1:]:
                gradients=[]
                for load in loads:
                    ids=np.asarray(load["parent_flat_ids"],int)
                    lookup=obj.lookup[ids];good=lookup>=0
                    world=np.asarray(load["world_gradient"])[good]
                    gradients.append(float(np.sum(world*value[lookup[good],0])))
                columns.append(gradients)
        answer=np.asarray(columns).T
        if answer.shape!=(len(loads),6):raise ArithmeticError("The six actual hard world loads changed ordering")
        return answer

    def export_material_six(self,F,Q,Y):
        delta=self.change_second_coordinates(F-self.W,1)
        original_F=self.original_W+delta
        physical_raw=self.raw+S.transform_six(delta,self.Linv)
        # The zero-jet is already in world coordinates. Subtracting the old
        # parent and adding it back needlessly rounds near-zero coordinates.
        # Preserve the exact accepted position snapshot used by all loads.
        original_F[:,0]=F[:,0]
        physical_raw[:,0]=F[:,0]
        if not np.array_equal(original_F[:,0],F[:,0]) or not np.array_equal(physical_raw[:,0],F[:,0]):
            raise ArithmeticError("The accepted position zero-jet changed dtype during export")
        defect=physical_raw[self.hard]-self.raw[self.hard]-self.hard_raw_offset[self.hard]
        error=float(np.max(abs(defect),initial=0))
        if error>self.cfg["hard_jet_tolerance"]:
            raise ArithmeticError(("The exact new original-material hard jets did not export",error))
        # Q and its radial reference have no inner variables on this branch.
        # Keep the original material Q rather than re-rounding a fixed field.
        q_raw=np.concatenate([np.asarray(self.data["Q_six_global_rows"]).reshape(-1,6,3),
                              np.asarray(self.data["Q_pole_six"])])
        return original_F,physical_raw,q_raw,np.array(q_raw,copy=True)

def price_actual_offset(offset,loads):
    return np.array([np.sum(np.asarray(item["world_gradient"])*
                    offset[np.asarray(item["parent_flat_ids"],int),0]) for item in loads])

def whole_offset_focal_report(M,parent,direction,cfg):
    soft,_,_,dd=M.variation(direction,np.zeros(M.size))
    total=M.offset+soft
    reserve=K.full_reserve(M,parent)
    fields=reserve.linear_fields(total,.1*dd)
    eta=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
    inner=reserve.base+fields["linear_pencil_increment"]-eta[:,None,None,None]*np.eye(2)[None,None]
    score=np.maximum(0.,-np.linalg.eigvalsh(inner).min(axis=(1,2)))
    tangent=np.linalg.norm(fields["A"].reshape(M.n,-1),axis=1)
    point=2*np.linalg.norm(parent["F"][:,0]+total[:,0],axis=1)-parent["geometry"].d-dd
    score=np.maximum.reduce([score,tangent-reserve.a0,point])
    report=reserve.actual_step_report(total,.1*dd)
    report.update(actual_total_hard_and_soft_displacement_used=True,
        maximum_full_inner_or_tangent_or_point_violation=float(np.max(score)))
    return report,score

def choose_actual_hard_proposal(M,loads,values):
    from scipy.optimize import linprog
    columns=M.actual_hard_pressure_columns(loads)
    current=np.r_[M.cap_base,M.waist_base]
    trust=np.r_[M.cfg["released_cap_step_trust"],M.cfg["released_waist_step_trust"]]
    lower=np.r_[M.cfg["released_cap_lower_bounds"],M.cfg["released_waist_lower_bounds"]]
    upper=np.r_[M.cfg["released_cap_upper_bounds"],M.cfg["released_waist_upper_bounds"]]
    lo=np.maximum(-1.,(lower-current)/trust);hi=np.minimum(1.,(upper-current)/trust)
    matrix=np.c_[columns*trust[None,:]/np.asarray(values)[:,None],-np.ones(len(values))]
    solved=linprog(np.r_[np.zeros(6),1.],A_ub=matrix,b_ub=np.zeros(len(values)),
        bounds=list(zip(lo,hi))+[(None,None)],method="highs")
    report=dict(status=int(solved.status),message=solved.message,
        actual_hard_world_pressure_columns=columns.tolist(),parameter_order=["cap_aspect","cap_height","cap_cos4","cap_cos6","closed_waist_alpha","closed_waist_beta"],
        hard_parameter_trust=trust.tolist(),initial_values=current.tolist())
    if not solved.success:return None,report
    increment=trust*np.asarray(solved.x[:6])
    report.update(actual_parameter_increment=increment.tolist(),
        predicted_normalized_hard_prices=(columns@increment/np.asarray(values)).tolist(),
        predicted_common_bound=float(solved.x[-1]))
    if np.max(abs(increment/trust))<1e-8:
        report["no_nonzero_common_hard_proposal"]=True
        return None,report
    return increment,report
