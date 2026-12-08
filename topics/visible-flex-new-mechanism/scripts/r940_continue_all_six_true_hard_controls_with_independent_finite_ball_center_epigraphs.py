"""Continue the actual twenty-third six-hard sphere with independent ball-center proposals.

A tangent cone chooses all six genuine cap and closed-waist parameters together
with the full soft physical field. Its focal reserve is only a proposal constraint.
Every finite acceptance uses H(k0+alpha*dk), its real complete six-jet
difference from the accepted parent, and a newly evaluated finite focal
reserve. No linearized hard displacement is accepted as an actual field.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy import sparse
import clarabel
import actual_hard_offset_driver as D
from exact_normal_focal_bound import exact_normal_lower_bound
from finite_ball_center_reserve import FiniteBallCenterReserve
from directed_actual_focal_endpoint import refine_undecided_actual_focal_sites

K,G,B,S,C=D.K,D.G,D.B,D.S,D.C
class GeometryState(D.GeometryState):
    def __init__(self,V,z):
        super().__init__(V,z)
        M=V.model
        gamma=M.center_gamma[V.gi] if hasattr(M,"center_gamma") else 2.
        radius_gamma=M.center_gamma_radius[V.gi] if hasattr(M,"center_gamma_radius") else 2.
        self.center=FiniteBallCenterReserve(self.focal,self.geometry.sign,gamma,radius_gamma)
    def derivative(self,dz):
        result=super().derivative(dz)
        _,_,_,dG,dd=self.view.variation(dz,self.z)
        fields=self.center.linear_fields(dG,.1*dd)
        result.update(inside_center=fields["center_linear_increment"][:,0].ravel(),
            ball_center_quadratic=fields["convex_quadratic_coordinates"].ravel())
        return result


def hard_ids(M):
    first=2*M.nf+M.nafree
    return np.arange(first,first+M.nw+M.nc,dtype=np.int64)

def released_hard_slots(M):
    slots=np.asarray(M.cfg["joint_released_hard_slots"],dtype=np.int64)
    if slots.ndim!=1 or len(np.unique(slots))!=len(slots) or np.any(slots<0) or np.any(slots>=6):
        raise ValueError("Invalid released genuine hard slots")
    return slots

def joint_active_ids(M):
    return np.r_[np.arange(M.nf),hard_ids(M)[released_hard_slots(M)],M.size-1].astype(np.int64)

def assert_proposal(M,z):
    inactive=np.ones(M.size,dtype=bool);inactive[joint_active_ids(M)]=False
    if np.max(abs(np.asarray(z)[inactive]),initial=0)>1e-15:
        raise ArithmeticError("A joint proposal changed a frozen Q, radial or unselected hard parameter")

def soft_only(M,z):
    assert_proposal(M,z)
    result=np.array(z,copy=True);result[hard_ids(M)]=0.
    return result

def reset_actual_hard(M):
    M.target_cap=M.cap_base.copy();M.target_waist=M.waist_base.copy()
    M.hard_raw_offset.fill(0.);M.offset_cap.fill(0.);M.offset_waist.fill(0.);M.offset.fill(0.)
    M.actual_cap_report=dict(M.original_actual_cap_report)
    M.actual_waist_report=dict(M.original_actual_waist_report)

def set_new_actual_hard_target(M,target):
    target=np.asarray(target,float)
    if np.array_equal(target,M.joint_hard_base):
        reset_actual_hard(M)
        return dict(actual_cap_parameters=M.cap_base.tolist(),actual_waist_parameters=M.waist_base.tolist(),
            zero_hard_increment=True,hard_kernel_evaluated=False)
    for old in M.cfg.get("previous_eight_hard_targets_in_waist_cap_order",[]):
        if np.max(abs(target-np.asarray(old)))<=1e-14:
            raise ValueError("This exact old hard target is already saved; no repeated hard solve is performed")
    attempted=getattr(M,"attempted_actual_hard_targets",[])
    for old in attempted:
        if np.max(abs(target-np.asarray(old["parameters"])))<=1e-14:
            raise ValueError("This exact actual hard target was already attempted in this child")
    record=dict(parameters=target.tolist(),status="attempting")
    attempted.append(record);M.attempted_actual_hard_targets=attempted
    S.save(K.RUN_OUT/"actual-attempted-hard-targets.json",attempted)
    M.new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0)+1
    try:
        result=M.set_actual_hard_target(target[2:],target[:2])
    except BaseException as error:
        record.update(status="failed",error=repr(error))
        S.save(K.RUN_OUT/"actual-attempted-hard-targets.json",attempted)
        S.emit("ACTUAL_TRUE_HARD_TARGET_FAILURE",record)
        raise
    M.new_hard_target_evaluations=getattr(M,"new_hard_target_evaluations",0)+1
    record["status"]="evaluated"
    S.save(K.RUN_OUT/"actual-attempted-hard-targets.json",attempted)
    return result

def prepare_actual_hard_columns(M,out):
    columns=[];slot=0;released=set(released_hard_slots(M).tolist())
    for obj,parameters,scales in ((M.waist,M.waist_base,M.waist_scales),
                                  (M.cap,M.cap_base,M.cap_scales)):
        active_here=any(slot+j in released for j in range(len(scales)))
        actual=obj.evaluate(*parameters,stations=obj.active) if active_here else None
        for j,scale in enumerate(scales):
            if slot+j in released:
                raw=np.zeros_like(M.raw);raw[obj.active]=actual[j+1]*scale
                columns.append(M.change_second_coordinates(S.transform_six(raw,M.L),-1))
            else:
                columns.append(np.zeros_like(M.W))
        slot+=len(scales)
    M.joint_hard_columns=np.stack(columns,axis=0)
    if M.joint_hard_columns.shape!=(6,M.n,6,3):raise ArithmeticError("The six-slot hard derivative layout changed")
    weak=float(np.max(abs(M.joint_hard_columns[:,M.unchanged_weak_seat]),initial=0))
    if weak>M.cfg["hard_jet_tolerance"]:raise ArithmeticError(("A true hard derivative moved the weak clock seat",weak))
    M.active=joint_active_ids(M)
    M.joint_hard_scales=np.r_[M.waist_scales,M.cap_scales]
    M.joint_hard_base=np.r_[M.waist_base,M.cap_base]
    M.joint_hard_trust=np.r_[M.cfg["released_waist_step_trust"],M.cfg["released_cap_step_trust"]]
    M.joint_hard_lower=np.r_[M.cfg["released_waist_lower_bounds"],M.cfg["released_cap_lower_bounds"]]
    M.joint_hard_upper=np.r_[M.cfg["released_waist_upper_bounds"],M.cfg["released_cap_upper_bounds"]]
    report=dict(actual_hard_parameter_order=["closed_waist_alpha","closed_waist_beta","cap_aspect","cap_height","cap_cos4","cap_cos6"],
        true_full_material_station_count=M.n,hard_parameter_ids=hard_ids(M).tolist(),
        released_hard_slots=released_hard_slots(M).tolist(),
        positive_cap_parameters_frozen=not bool(set(released_hard_slots(M)) & {2,3,4,5}),
        unchanged_weak_seat_derivative_maximum=weak,
        current_parent_fixed_coordinate_two_jet_applied_to_all_true_hard_columns=True,
        old_independent_hard_pressure_LP_not_repeated=True,
        no_nonlinear_hard_trial_is_replaced_by_a_tangent_field=True)
    S.save(out/"actual-joint-hard-column-definition.json",report)
    return report

class JointProposalView(K.AffineView):
    def variation(self,dz,z):
        soft=soft_only(self.model,dz)
        fm,ym,a,fg,d=super().variation(soft,soft_only(self.model,z))
        coefficient=np.asarray(dz)[hard_ids(self.model)]
        if np.any(coefficient):
            columns=self.model.joint_hard_columns
            fm+=np.einsum("k,knjc->njc",coefficient,columns[:,self.mi])
            fg+=np.einsum("k,knjc->njc",coefficient,columns[:,self.gi])
        return fm,ym,a,fg,d
    def fields(self,z):
        M=self.model;soft=soft_only(M,z)
        fm,ym,a,fg,d=super().fields(soft)
        coefficient=np.asarray(z)[hard_ids(M)]
        if np.any(coefficient):
            fm+=np.einsum("k,knjc->njc",coefficient,M.joint_hard_columns[:,self.mi])
            fg+=np.einsum("k,knjc->njc",coefficient,M.joint_hard_columns[:,self.gi])
        return fm,ym,a,fg,d

def complete_linear_proposal(M,direction):
    soft=soft_only(M,direction)
    df,_,_,dd=M.variation(soft,np.zeros(M.size))
    df+=np.einsum("k,knjc->njc",np.asarray(direction)[hard_ids(M)],M.joint_hard_columns)
    return df,dd

def whole_joint_pressure_pullback(M,loads):
    gradients=[]
    for item in loads:
        ids=np.asarray(item["parent_flat_ids"],np.int64);load=np.asarray(item["world_gradient"])
        six=np.zeros((len(ids),6,3));six[:,0]=load
        g=np.zeros(M.size);g[:M.nf]=(M.basis.subset(ids).transpose(six)*M.scales).ravel()
        g[hard_ids(M)]=np.einsum("nic,ic->n",M.joint_hard_columns[:,ids,0],load)
        gradients.append(g)
    gradients=np.asarray(gradients)
    probe=np.zeros(M.size);probe[M.active]=np.sin(np.arange(len(M.active))+.317)/np.sqrt(len(M.active))
    field,_=complete_linear_proposal(M,probe);errors=[]
    for g,item in zip(gradients,loads):
        ids=np.asarray(item["parent_flat_ids"],np.int64)
        direct=float(np.sum(np.asarray(item["world_gradient"])*field[ids,0]))
        paired=float(g@probe);errors.append(abs(direct-paired)/max(1.,abs(direct),abs(paired)))
    if max(errors,default=0)>2e-12:raise ArithmeticError(("True joint world-load pullback",errors))
    return gradients,dict(whole_material_joint_world_load_pullback_errors=errors,
        actual_released_hard_columns_and_soft_columns_priced_together=True)

def audit_true_hard_nonlinearity(M,out):
    direction=np.zeros(M.size)
    slots=released_hard_slots(M)
    direction[hard_ids(M)[slots]]=.013*np.sin(np.arange(len(slots))+.37)
    exact,_=complete_linear_proposal(M,direction)
    reports=[]
    for h in (2e-4,5e-5):
        fields=[]
        for sign in (1.,-1.):
            parameters=M.joint_hard_base+sign*h*M.joint_hard_scales*direction[hard_ids(M)]
            set_new_actual_hard_target(M,parameters)
            fields.append(M.offset.copy())
        numerical=(fields[0]-fields[1])/(2*h)
        error=float(np.linalg.norm(numerical-exact)/max(np.linalg.norm(exact),1e-30))
        reports.append(dict(step=h,true_complete_six_jet_relative_error=error))
    reset_actual_hard(M)
    if min(x["true_complete_six_jet_relative_error"] for x in reports)>3e-5:
        raise ArithmeticError(("The new joint hard columns failed a true nonlinear full-field check",reports))
    result=dict(centered_true_hard_parameter_probes=reports,
        new_small_nonlinear_hard_evaluations=4,old_saved_hard_targets_repeated=0,
        probe_fields_are_not_accepted_physical_steps=True)
    S.save(out/"new-current-parent-joint-hard-nonlinear-column-audit.json",result)
    S.emit("ACTUAL_JOINT_HARD_NONLINEAR_COLUMN_AUDIT",result)
    return result

def solve_joint_hard_proposal(state,cfg,gradients,values,offset,offset_slopes,reserved=True):
    began=time.perf_counter();V=state.view;M=V.model;ids=M.active;n=len(ids)
    ng=len(V.gi);ne=2*ng if reserved else 0;nv=n+ne+1
    offset=np.asarray(offset,float)
    if offset.shape!=(M.n,6,3):raise ValueError("An actual full hard-shape six-jet offset is required")
    og=offset[V.gi]
    gp,gs=state.geometry.jvp(og,0.)
    of=state.focal.linear_fields(og,0.)
    oc=state.center.linear_fields(og,0.)
    offsets=dict(geometry=C.triplet(gp).ravel(),
        scalars=np.r_[(gs/M.scalar_scales).ravel(),np.zeros(2*len(V.mi))],
        world=og[:,0].ravel(),physical_first=og[:,1:3].ravel(),
        focal_quadratic=of["convex_quadratic_coordinates"].ravel(),
        tangent_A=of["A"].ravel(),inside_center=oc["center_linear_increment"][:,0].ravel(),
        ball_center_quadratic=oc["convex_quadratic_coordinates"].ravel())
    offset_slopes=np.asarray(offset_slopes,float)
    if offset_slopes.shape!=np.asarray(values).shape:raise ValueError("One true hard-offset price per objective is required")
    if not np.array_equal(ids,joint_active_ids(M)):
        raise ArithmeticError("The joint proposal must preserve Q, density and modulus")
    keys=("geometry","scalars","world","physical_first","focal_quadratic","tangent_A",
          "inside_center","ball_center_quadratic")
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
        eta_gram=sparse.hstack([sparse.csc_matrix((vals,(rows,station)),shape=(9*ng,ng)),
            sparse.csc_matrix((9*ng,ng))],format="csc")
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
    if reserved:
        # A separate center epigraph avoids identifying a length remainder
        # with the dimensionless focal remainder.
        center_start=n+ng
        sigma=float(cfg["ball_center_epigraph_scale"])
        q=jac["ball_center_quadratic"].tocoo()
        qr=(q.row//7)*9+2+q.row%7
        rr=np.r_[qr,9*np.arange(ng),9*np.arange(ng)+1]
        cc=np.r_[q.col,center_start+np.arange(ng),center_start+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(9*ng,nv)))
        right=np.zeros((ng,9));right[:,0]=sigma;right[:,1]=-sigma
        right[:,2:]=2*np.sqrt(sigma)*offsets["ball_center_quadratic"].reshape(ng,7)
        rhs.append(right.ravel());cones.extend(clarabel.SecondOrderConeT(9) for _ in range(ng))
        # 2||C0+dC||+2 eta_center+2(r+dr) <= d+dd.
        q=jac["inside_center"].tocoo()
        rr=np.r_[(q.row//3)*4+1+q.row%3,4*np.arange(ng),4*np.arange(ng)]
        cc=np.r_[q.col,np.full(ng,n-1),center_start+np.arange(ng)]
        vv=np.r_[-2*q.data,np.full(ng,-.8*ddscale),np.full(ng,2.)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(4*ng,nv)))
        right=np.empty((ng,4));right[:,0]=state.d-2*state.center.r
        right[:,1:]=2*(state.center.base[:,0]+offsets["inside_center"].reshape(ng,3))
        rhs.append(right.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    scalar_blocks=[K.padded(SC,ne)];scalar_rhs=[-state.sc-offsets["scalars"]]
    box=K.padded(sparse.eye(n,format="csc"),ne)
    scalar_blocks.extend([box,-box]);scalar_rhs.extend([np.full(n,cfg["cone_scaled_parameter_box"])]*2)
    diameter=np.zeros((4,nv));diameter[:,n-1]=[ddscale,-ddscale,ddscale,-ddscale]
    scalar_blocks.append(sparse.csc_matrix(diameter))
    scalar_rhs.append(np.array([cfg["maximum_diameter_epigraph"]-state.d,
        state.d-cfg["minimum_diameter_epigraph"],cfg["diameter_step_trust"],cfg["diameter_step_trust"]]))
    # Keep every original true hard parameter box and finite step trust.
    local={int(k):j for j,k in enumerate(ids)}
    hard_matrix=np.zeros((12,nv))
    for j,k in enumerate(hard_ids(M)):
        if int(k) not in local:continue
        value=M.joint_hard_scales[j]*scale[local[int(k)]]
        hard_matrix[j,local[int(k)]]=value
        hard_matrix[j+6,local[int(k)]]=-value
    lower=np.maximum(-M.joint_hard_trust,M.joint_hard_lower-M.joint_hard_base)
    upper=np.minimum(M.joint_hard_trust,M.joint_hard_upper-M.joint_hard_base)
    scalar_blocks.append(sparse.csc_matrix(hard_matrix));scalar_rhs.append(np.r_[upper,-lower])
    scalar=sparse.vstack(scalar_blocks,format="csc");br=np.concatenate(scalar_rhs)
    blocks.append(scalar);rhs.append(br);cones.append(clarabel.NonnegativeConeT(len(br)))
    matrix=sparse.vstack(blocks,format="csc");right=np.concatenate(rhs)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    solution=clarabel.DefaultSolver(P,objective,matrix,right,cones,settings).solve()
    report=dict(status=str(solution.status),parameters=n,physical_parameters=M.nf,
        finite_focal_epigraph_parameters=(ng if reserved else 0),
        finite_inside_center_epigraph_parameters=(ng if reserved else 0),free_diameter_parameters=1,
        true_ball_center_quadratic_proposal_enforced=bool(reserved),
        nonlinear_hard_trial_is_still_recomputed_completely=True,
        target="maximum normalized derivative with all six true hard controls and the full soft physical field",
        tangent_hard_proposal_is_not_a_finite_physical_field=True,
        actual_hard_offset_prices=offset_slopes.tolist(),
        maximum_full_hard_offset_position=float(np.max(B.row_norm(offset[:,0]))),
        maximum_full_hard_offset_first_jet=float(np.max(B.row_norm(offset[:,1:3]))),
        source_sphere_objective_values=np.asarray(values).tolist(),
        diagnostic_metric_is_not_the_optimization_target=True,
        Q_radial_modulus_fixed=True,
        all_six_true_hard_controls_released=bool(np.array_equal(released_hard_slots(M),np.arange(6))),
        released_hard_slots=released_hard_slots(M).tolist(),
        metric_sites_retained=len(V.mi),geometry_sites=ng,
        matrix_rows=int(matrix.shape[0]),matrix_nonzeros=int(matrix.nnz),
        full_column_jvp_errors=agreement,right_scale_range=[float(scale.min()),float(scale.max())],
        tangent_proposal_quadratic_focal_reserve_enforced=bool(reserved),
        point_diameter_cones_only_apply_to_tangent_proposal=True,seconds=time.perf_counter()-began)
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(solution,key,None)
        if value is not None:report["solver_"+key]=float(value)
    number=getattr(solve_joint_hard_proposal,"serial",0)
    solve_joint_hard_proposal.serial=number+1
    member="joint-hard-raw-cone-%03d.npz"%number
    raw=np.asarray(solution.x,dtype=float) if solution.x is not None else np.zeros(0)
    np.savez_compressed(K.RUN_OUT/member,solver_primal=raw,
        solver_status=np.asarray(str(solution.status)),active_parameter_ids=ids,
        right_scales=scale,at_parameters=state.z,metric_sites=V.mi,geometry_sites=V.gi,
        reserved=np.asarray(reserved),
        ball_center_gamma=state.center.gamma,ball_center_gamma_radius=state.center.gamma_radius,
        raw_iterate_is_not_an_accepted_direction=np.asarray(True))
    report["raw_solver_iterate_member"]=member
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
    tests["linear_proposal_point_diameter"]=float(np.max(2*np.linalg.norm(newX,axis=1)-state.d-ddscale*primary[-1]))
    if reserved:
        quadratic=(offsets["focal_quadratic"]+jac["focal_quadratic"]@primary).reshape(ng,12)
        tests["focal_quadratic_epigraph"]=float(np.max(np.sum(quadratic**2,axis=1)-x[n:n+ng]))
        report["maximum_focal_epigraph"]=float(np.max(x[n:n+ng]))
        cq=(offsets["ball_center_quadratic"]+jac["ball_center_quadratic"]@primary).reshape(ng,7)
        eta=x[n+ng:n+2*ng]
        tests["ball_center_quadratic_epigraph"]=float(np.max(np.sum(cq*cq,axis=1)-eta))
        center=state.center.base[:,0]+(offsets["inside_center"]+jac["inside_center"]@primary).reshape(ng,3)
        dr=.1*ddscale*primary[-1]
        tests["finite_proposal_inside_ball_diameter"]=float(np.max(
            2*(np.linalg.norm(center,axis=1)+eta+state.center.r+dr)-state.d-ddscale*primary[-1]))
        report["maximum_center_epigraph"]=float(np.max(eta))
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
    assert_proposal(M,direction)
    return direction,report


def evaluate_true_joint_trial(M,initial,direction,factor,cfg,out,label):
    reset_actual_hard(M)
    target=M.joint_hard_base+factor*M.joint_hard_scales*direction[hard_ids(M)]
    hard=set_new_actual_hard_target(M,target)
    soft=factor*soft_only(M,direction)
    cand=K.full_state(M,soft,cfg,mesh=False)
    np.savez_compressed(out/("actual-joint-hard-target-"+label+".npz"),
        actual_hard_raw_offset=M.hard_raw_offset,
        actual_cap_parameters=M.target_cap,actual_waist_parameters=M.target_waist,
        soft_parameters=soft,joint_proposal=direction,factor=factor)
    geometry_passed=G.complete_checks(M,cand,cfg,mesh=False)
    S.save(out/("actual-joint-hard-target-"+label+"-before-focal-refinement.json"),dict(
        actual_hard_parameters=target.tolist(),actual_hard_evaluation=hard,
        actual_complete_geometry=cand["report"],factor=float(factor),
        all_original_geometry_and_hard_checks=bool(geometry_passed)))
    total=cand["F"]-initial["F"];dr=cand["geometry"].r-initial["geometry"].r
    reserve=K.full_reserve(M,initial)
    weights=reserve.choose_majorizers_from_direction(total,dr)
    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
    original_audit=reserve.actual_step_report(total,dr)
    audit,inner=exact_normal_lower_bound(reserve,total,dr,original_audit)
    fields=reserve.linear_fields(total,dr)
    center=FiniteBallCenterReserve(reserve,initial["geometry"].sign,
        getattr(M,"center_gamma",2.),getattr(M,"center_gamma_radius",2.))
    center_weights=center.choose_majorizers_from_direction(total,dr)
    center_audit=center.actual_step_report(total,dr)
    M.center_gamma=center.gamma.copy();M.center_gamma_radius=center.gamma_radius.copy()
    minimum=np.linalg.eigvalsh(inner)[...,0].min(axis=1)
    if geometry_passed:
        audit,minimum=refine_undecided_actual_focal_sites(reserve,cand["F"],dr,
            audit,inner,cfg,out/("directed-actual-focal-"+label+".json"))
    tangent=np.linalg.norm(fields["A"].reshape(M.n,-1),axis=1)
    score=np.maximum.reduce([cand["gscore"],-minimum,tangent-reserve.a0])
    record=dict(factor=float(factor),actual_hard_parameters=target.tolist(),
        actual_hard_evaluation=hard,actual_complete_geometry=cand["report"],
        actual_complete_finite_focal=audit,actual_total_majorizers=weights,
        actual_complete_ball_center_remainder=center_audit,
        actual_complete_ball_center_majorizers=center_weights,
        tangent_hard_field_not_substituted_for_finite_increment=True,
        all_original_geometry_and_hard_checks=bool(geometry_passed),
        all_original_finite_focal_guards=bool(audit["trust_or_radius_failures"]==0
          and audit["inner_pass_but_actual_fail"]==0
          and audit["minimum_proved_matrix_difference"]>=-2e-10
          and audit["minimum_inner_focal_eigenvalue"]>=-cfg["actual_geometry_tolerance"]),
        accepted=False)
    return cand,soft,score,record

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);K.RUN_OUT=out
    data,atlas,parent,cfg=G.retained_inputs(cfg,root,out)
    M=D.FiniteHardOffsetModel(data,atlas,cfg);zero=np.zeros(M.size)
    initial=K.full_state(M,zero,cfg,mesh=True)
    if not G.complete_checks(M,initial,cfg,mesh=True):
        raise ArithmeticError(("The real accepted parent failed its original gates",initial["report"]))
    maps=[];loads=[];values=[]
    for j,item in enumerate(cfg["global_grid_inputs"]):
        mapping=dict(np.load(B.named(root,item["mapping_member"])))
        saved=dict(np.load(B.named(root,item["retained_load_member"])))
        ids=np.asarray(saved["parent_flat_ids"],np.int64)
        if not np.array_equal(ids,np.asarray(mapping["parent_flat_ids"],np.int64)):
            raise ArithmeticError(("Actual parent material scatter changed",j))
        if not np.array_equal(M.W[ids,0],np.asarray(saved["physical_vertices"])):
            raise ArithmeticError(("The saved objective belongs to a different actual surface",j))
        value=float(saved["whole_degree6_score"])
        if abs(value-item["retained_objective_value"])>1e-12:raise ArithmeticError(("Saved objective changed",j,value))
        maps.append(mapping);values.append(value)
        loads.append(dict(parent_flat_ids=ids,world_gradient=np.asarray(saved["world_gradient"])))
    values=np.asarray(values);old_values=values.copy()
    mi=B.restored_material_ids(parent["metric_sites"]);gi=B.restored_material_ids(parent["geometry_sites"])
    if len(mi)<cfg["minimum_retained_metric_sites"] or len(gi)<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("A genuine inherited work station was dropped")
    column_report=prepare_actual_hard_columns(M,out)
    nonlinear_audit=audit_true_hard_nonlinearity(M,out)
    gradients,pullback=whole_joint_pressure_pullback(M,loads)
    initial_record=dict(parent=initial["report"],global_objectives=values.tolist(),
        actual_parent_native_run=cfg["global_parent_native_run"],
        prior_joint_steps=cfg["restored_joint_steps"],prior_global_steps=cfg["restored_global_physical_steps"],
        true_hard_columns=column_report,new_nonlinear_column_audit=nonlinear_audit,
        actual_joint_pressure_pullback=pullback,original_parent_Poisson_solves_repeated=0,
        current_cap_reference_order=cfg["released_cap_darboux_order"],
        current_cap_reference_ray_nodes=cfg["released_cap_ray_nodes"],
        actual_parent_positions_and_six_jets_preserved_without_projection=True,
        all_six_true_hard_controls_released=bool(np.array_equal(released_hard_slots(M),np.arange(6))),
        finite_path_is_actual_parent_plus_difference_of_one_current_hard_operator=True,
        old_independent_hard_target_LP_or_eight_targets_not_repeated=True)
    S.save(out/"initial.json",initial_record);S.emit("ACTUAL_TRUE_JOINT_HARD_INITIAL",initial_record)
    D.checkpoint(M,initial,zero,mi,gi,loads,values,maps,cfg,out,0)
    state=GeometryState(JointProposalView(M,mi,gi),zero)
    pilot,pilot_report=solve_joint_hard_proposal(state,cfg,gradients,values,
        np.zeros_like(M.W),np.zeros(len(values)),False)
    S.save(out/"joint-hard-pilot.json",pilot_report);S.emit("ACTUAL_TRUE_JOINT_HARD_PILOT",pilot_report)
    accepted=0;full=initial;z=zero;history=[];exchanges=[];direction=None;cached=None;reports=[]
    latest_qualified=None;latest_kind=None;latest_raw=None;selected_full_already_tried=False
    preserved_after_later_failure=False
    stop="No verified joint proposal returned by this finite cone"
    if pilot is not None:
        latest_qualified=pilot.copy();latest_kind="pilot"
        latest_raw=pilot_report["raw_solver_iterate_member"]
        direction=pilot.copy()
        field,dd=complete_linear_proposal(M,pilot)
        reserve=K.full_reserve(M,initial)
        weights=reserve.choose_majorizers_from_direction(field,.1*dd)
        M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
        S.save(out/"joint-hard-tangent-majorizers.json",weights)
        center=FiniteBallCenterReserve(reserve,initial["geometry"].sign)
        center_weights=center.choose_majorizers_from_direction(field,.1*dd)
        M.center_gamma=center.gamma.copy();M.center_gamma_radius=center.gamma_radius.copy()
        S.save(out/"joint-hard-tangent-ball-center-majorizers.json",center_weights)
        S.emit("ACTUAL_TRUE_JOINT_HARD_BALL_CENTER_WEIGHTS",center_weights)
        for exchange in range(cfg["maximum_same_base_exchanges"]):
            if time.perf_counter()-began>cfg["seconds_budget"]:
                stop="Finite native budget; exact accepted parent retained";break
            reset_actual_hard(M)
            state=GeometryState(JointProposalView(M,mi,gi),zero)
            candidate_direction,cone=solve_joint_hard_proposal(state,cfg,gradients,old_values,
                np.zeros_like(M.W),np.zeros(len(values)),True)
            rec=dict(exchange=exchange,cone=cone);cached=None
            if candidate_direction is None:
                if latest_qualified is None:
                    raise ArithmeticError("A lost qualified-direction provenance")
                direction=latest_qualified.copy()
                preserved_after_later_failure=True
                rec.update(later_unqualified_vector_not_used=True,
                    retained_preceding_qualified_kind=latest_kind,
                    retained_preceding_qualified_raw_member=latest_raw,
                    preceding_actual_full_factor_already_tried=selected_full_already_tried)
                exchanges.append(rec);S.save(out/"same-base-joint-hard-exchanges.json",exchanges)
                S.emit("ACTUAL_TRUE_JOINT_HARD_EXCHANGE",rec);break
            direction=candidate_direction
            latest_qualified=direction.copy();latest_kind="reserved"
            latest_raw=cone["raw_solver_iterate_member"]
            selected_full_already_tried=False
            np.savez_compressed(out/("actual-joint-hard-direction-%02d.npz"%exchange),
                direction=direction,metric_sites=mi,geometry_sites=gi,
                active_parameter_ids=M.active,hard_parameter_ids=hard_ids(M))
            try:
                selected_full_already_tried=True
                cached=evaluate_true_joint_trial(M,initial,direction,1.,cfg,out,"%02d-full"%exchange)
                cand,soft,score,trial=cached
                fresh=B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                    cfg["full_linear_exchange_tolerance"],M.cut_groups)
                rec.update(actual_full_nonlinear_trial=trial,new_geometry_sites=fresh.tolist())
                gi=np.unique(np.r_[gi,fresh]).astype(np.int64)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                rec["true_nonlinear_trial_error"]=repr(err);fresh=np.zeros(0,dtype=np.int64)
            exchanges.append(rec);S.save(out/"same-base-joint-hard-exchanges.json",exchanges)
            S.emit("ACTUAL_TRUE_JOINT_HARD_EXCHANGE",rec)
            if not len(fresh):break
        if direction is not None:
            stop="No exact nonlinear trial passed every unchanged original gate"
            for ls in range(cfg["line_search_steps"]):
                if time.perf_counter()-began>cfg["seconds_budget"]:
                    stop="Finite native budget; exact accepted parent retained";break
                factor=2.**(-ls)
                if factor<=cfg["minimum_trial_factor"]:break
                try:
                    if ls==0 and cached is not None:
                        cand,soft,score,rec=cached
                    elif ls==0 and selected_full_already_tried:
                        # The most recent qualified reserved direction was
                        # already tested at full scale. Recomputing that H
                        # target after a later failed cone would be a replay.
                        continue
                    else:
                        cand,soft,score,rec=evaluate_true_joint_trial(M,initial,direction,factor,cfg,out,"line-%02d"%ls)
                    gi=np.unique(np.r_[gi,B.new_sites(score,gi,cfg["maximum_new_geometry_sites"],
                        cfg["full_linear_exchange_tolerance"],M.cut_groups)]).astype(np.int64)
                    rec["line_search_index"]=ls
                    if rec["all_original_geometry_and_hard_checks"] and rec["all_original_finite_focal_guards"]:
                        rec["all_original_complete_meshes"]=G.complete_checks(M,cand,cfg,mesh=True)
                        if rec["all_original_complete_meshes"]:
                            prices=D.price_actual_offset(cand["F"]-initial["F"],loads)
                            new_reports,newloads=G.evaluate_new_physical_fields(M,cand["F"],maps)
                            newvalues=np.asarray([q["J"] for q in new_reports])
                            valid=G.valid_global_charts(new_reports)
                            decrease=bool(np.all(newvalues<old_values+
                                cfg["global_armijo_fraction"]*np.minimum(prices,0.)))
                            rec.update(actual_global_charts=new_reports,actual_global_objectives=newvalues.tolist(),
                                actual_total_displacement_prices=prices.tolist(),
                                all_actual_global_charts_valid=bool(valid),both_actual_global_objectives_decrease=decrease)
                            if valid and decrease:
                                accepted=1;rec["accepted"]=True;full=cand;z=soft
                                values=newvalues;loads=newloads;reports=new_reports
                                stop="One true nonlinear jointly selected hard-and-soft step passed every original gate"
                except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                    rec=dict(factor=factor,line_search_index=ls,accepted=False,error=repr(err))
                history.append(rec);S.save(out/"actual-joint-hard-trials.json",history)
                S.emit("ACTUAL_TRUE_JOINT_HARD_TRIAL",rec)
                if accepted:break
    if not accepted:reset_actual_hard(M)
    D.checkpoint(M,full,z,mi,gi,loads,values,maps,cfg,out,accepted)
    result=dict(seconds=time.perf_counter()-began,initial=initial_record,final_full=full["report"],
        whole_global_objective_values=values.tolist(),new_global_charts=reports,
        new_actual_joint_hard_and_soft_steps_accepted=accepted,
        total_global_physical_steps=cfg["restored_global_physical_steps"]+accepted,
        old_joint_steps_restored=cfg["restored_joint_steps"],metric_sites=len(mi),geometry_sites=len(gi),
        actual_new_cones=getattr(solve_joint_hard_proposal,"serial",0),
        actual_nonlinear_line_trials=len(history),same_base_exchanges=len(exchanges),
        old_parent_Poisson_solves_repeated=0,old_independent_hard_LP_repeated=0,
        retained_latest_qualified_direction_after_a_later_failure=preserved_after_later_failure,
        final_qualified_direction_kind=latest_kind,final_qualified_raw_member=latest_raw,
        later_unqualified_reserved_vector_used=False,
        previously_tried_full_factor_not_recomputed=True,
        original_eight_hard_targets_repeated=0,
        actual_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0),
        successful_new_hard_target_evaluations=getattr(M,"new_hard_target_evaluations",0),
        failed_new_hard_target_attempts=getattr(M,"new_hard_target_attempts",0)-getattr(M,"new_hard_target_evaluations",0),
        previous_target_parameters_checked_before_every_new_hard_evaluation=True,
        tangent_hard_cones_are_only_proposals=True,
        accepted_steps_use_the_actual_complete_nonlinear_difference=True,
        original_solver_metric_hard_geometry_mesh_and_focal_tolerances_unchanged=True,
        continuous_common_metric_or_reach_claimed=False,completion_claimed=False,stop=stop)
    S.save(out/"summary.json",result);S.emit("ACTUAL_TRUE_JOINT_HARD_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
