"""Move the actual closed waist with C2 disks, radial density and diameter.

The physical field starts at the saved feasible finite-geometry endpoint.
Geometry has its own hard constraints; the metric epigraph never relaxes a
focal or signed-ball inequality. Whole-field metric/focal exchange takes
place at one unchanged actual base. Every rejected trial retains its sites.
"""
import json
import sys
import time
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import disk_phase_one as P
from finite_focal_reserve import FiniteFocalReserve,triplet
from finite_ball_center_reserve import FiniteBallCenterReserve
from exact_normal_focal_bound import exact_normal_lower_bound
from directed_actual_focal_endpoint import refine_undecided_actual_focal_sites

emit,save,dot=P.emit,P.save,P.dot
padded,norm_cones,pair_jacobian=P.padded,P.norm_cones,P.pair_jacobian

def remembered_pair_rows(model,full):
    keys=set(getattr(model,"retained_ball_pair_keys",set()))
    keys.update((kind,int(i),int(j)) for kind,i,j,_ in model.bad_pairs(full))
    model.retained_ball_pair_keys=keys;rows=[]
    for kind,i,j in sorted(keys):
        if kind=="opposite":gap=np.linalg.norm(full["E"][i]-full["C"][j])-2*model.r
        elif kind=="inner":gap=np.linalg.norm(full["C"][i]-full["X"][j])-model.r
        else:gap=np.linalg.norm(full["E"][i]-full["X"][j])-model.r
        rows.append((kind,i,j,float(gap)))
    return rows

def retain_actual_failed_contacts(model,trial,cfg):
    keys=model.retained_ball_pair_keys;before=len(keys);candidate_count=0
    for kind,gap,foot,denom in (
        ("opposite",trial["opposite"]-2*model.r,trial["feet"],2*model.r),
        ("inner",trial["inner"]-model.r,trial["inner_feet"],model.r),
        ("outer",trial["outer"]-model.r,trial["outer_feet"],model.r)):
        bad=np.flatnonzero(gap < -cfg["actual_geometry_tolerance"]*denom)
        candidate_count+=len(bad)
        # A bounded active-set addition; every chosen pair stays in all later cones.
        # All omitted pairs still face the unchanged complete actual acceptance gate.
        if len(bad)>cfg["maximum_new_contact_pairs_per_kind"]:
            bad=bad[np.argsort(gap[bad])[:cfg["maximum_new_contact_pairs_per_kind"]]]
        for i in bad:keys.add((kind,int(i),int(foot[i])))
    return dict(actual_violating_candidate_pairs=candidate_count,new_retained_pairs=len(keys)-before,
        total_retained_pairs=len(keys),all_omitted_pairs_still_checked_on_each_actual_trial=True)

def restore_remembered_contacts(model,path,cfg):
    model.retained_ball_pair_keys=set()
    with np.load(path) as old:
        if "retained_ball_pair_kinds" not in old.files:return
        if not np.array_equal(old["retained_pair_full_disk_grid"],np.asarray(cfg["whole_disk_grid"])):
            raise ArithmeticError("A changed grid requires an explicit original-material pair remap")
        if int(old["retained_pair_waist_rows"])!=int(cfg["waist_rows"]):
            raise ArithmeticError("The retained waist pair grid changed")
        kinds=np.asarray(old["retained_ball_pair_kinds"])
        ii=np.asarray(old["retained_ball_pair_first"],int);jj=np.asarray(old["retained_ball_pair_second"],int)
        if not(len(kinds)==len(ii)==len(jj)):raise ArithmeticError("Invalid retained pair columns")
        model.retained_ball_pair_keys={(str(k),int(i),int(j)) for k,i,j in zip(kinds,ii,jj)}


class RadialMetric:
    def __init__(self, model, full, cfg):
        self.model=model
        self.count=int(cfg["radial_coefficients"])
        self.knots=np.r_[np.zeros(4),np.linspace(0,1,self.count-2)[1:-1],np.ones(4)]
        if len(self.knots)!=self.count+4:raise ArithmeticError("radial cubic knot dimension")
        if cfg.get("_retained_radial_snapshot"):
            with np.load(cfg["_retained_radial_snapshot"]) as parent:
                knots=np.asarray(parent["radial_log_density_knots"])
                coefficients=np.asarray(parent["radial_log_density_coefficients"])
                if not np.array_equal(knots,self.knots) or coefficients.shape!=(self.count,):
                    raise ArithmeticError("The actual retained radial snapshot uses a different finite space")
                self.coefficients=coefficients.copy()
            self.initial_lp_peak=None
            return
        rr=np.r_[0.,model.radii]
        base,design=self.rows(rr.astype(complex))
        eig=np.linalg.eigvalsh(np.einsum("nic,njc->nij",full["W"][:,1:3],full["W"][:,1:3]))
        lg=np.log(eig)
        rings=lg[1:].reshape(len(model.radii),len(model.angles),2)
        low=np.r_[lg[0].min(),rings.min(axis=(1,2))]
        high=np.r_[lg[0].max(),rings.max(axis=(1,2))]
        A=sparse.vstack((sparse.hstack((design,-np.ones((len(rr),1)))),
                          sparse.hstack((-design,-np.ones((len(rr),1))))),format="csc")
        b=np.r_[low-base,-high+base]
        objective=np.zeros(self.count+1);objective[-1]=1.
        fit=linprog(objective,A_ub=A,b_ub=b,
            bounds=[(-12.,12.)]*self.count+[(0.,None)],method="highs")
        if not fit.success:raise ArithmeticError(("initial actual radial density LP",fit.message))
        self.coefficients=np.asarray(fit.x[:-1])
        self.initial_lp_peak=float(fit.x[-1])

    def rows(self,z):
        radius_squared=np.clip(abs(np.asarray(z))**2,0.,1.)
        rr=np.sqrt(radius_squared)
        length=-np.log(np.maximum(rr,1e-200))/self.model.carrier.sigma
        u=np.clip((length-self.model.carrier.extension)/self.model.carrier.transition,0.,1.)
        H=u**3*(10-15*u+6*u*u)
        base=-(1-H)*(2*np.log(self.model.carrier.sigma)+np.log(np.maximum(radius_squared,1e-200)))
        B=BSpline.design_matrix(radius_squared,self.knots,3,extrapolate=False).tocsr()
        return base,B.multiply(H[:,None]).tocsr()

    def evaluate(self,z):
        base,design=self.rows(z)
        return base+design@self.coefficients


def log_gram(W):
    G=np.einsum("nic,njc->nij",W[:,1:3],W[:,1:3])
    eig,V=np.linalg.eigh(G)
    if np.any(eig<=0):raise ArithmeticError("actual disk Gram has lost rank")
    loge=np.log(eig)
    L=(V*loge[:,None,:])@V.swapaxes(1,2)
    delta=eig[:,1]-eig[:,0]
    center=(eig[:,1]+eig[:,0])/2
    off=np.empty(len(W))
    small=abs(delta)<1e-6*center
    x=delta[small]/(2*center[small])
    off[small]=(1+x*x/3+x**4/5)/center[small]
    off[~small]=(loge[~small,1]-loge[~small,0])/delta[~small]
    factor=np.zeros_like(G)
    factor[:,0,0]=1/eig[:,0];factor[:,1,1]=1/eig[:,1]
    factor[:,0,1]=factor[:,1,0]=off
    return G,eig,V,L,factor


def log_jvp(W,V,factor,dW):
    dG=np.einsum("nic,njc->nij",W[:,1:3],dW[:,1:3])
    dG=dG+dG.swapaxes(1,2)
    inner=V.swapaxes(1,2)@dG@V
    return V@(factor*inner)@V.swapaxes(1,2)


def complete_metric(model,full,cfg):
    _,eig,_,_,_=log_gram(full["W"])
    h=model.radial.evaluate(model.z)
    error=np.log(eig)-h[:,None]
    peak=np.max(abs(error),axis=1)
    gram=np.max(abs(np.expm1(error)),axis=1)
    geom=full["report"]["maximum_actual_dimensionless_geometry_violation"]
    joint=float(peak.max())
    full["metric_error"]=peak
    full["log_radial_density"]=h
    full["joint_merit"]=joint
    full["report"].update(maximum_absolute_radial_log_gram_error=float(peak.max()),
        maximum_relative_radial_gram_error=float(gram.max()),
        maximum_joint_metric_and_geometry_defect=joint,
        physical_parameters=model.physical_size,radial_parameters=model.radial.count,
        construction_diameter_is_free=True,
        fixed_disk_chart=True,true_radial_metric_smooth_at_the_pole=True,
        geometry_constraint_relaxed_by_metric_epigraph=False)
    return full


def metric_hot(model,full,count):
    chosen=np.argsort(full["metric_error"])[-int(count):]
    return P.canonical_points(model.z[chosen])


def augment_metric_state(model,state,cfg):
    W=state["W"];z=state["z"];n=len(z)
    _,eig,V,L,factor=log_gram(W)
    base,design=model.radial.rows(z)
    h=base+design@model.radial.coefficients
    state["metric_residual"]=L-h[:,None,None]*np.eye(2)[None]
    ids,weights=state["ids"],state["weights"]
    rr=[];cc=[];vv=[]
    for axis in range(3):
        for slot in range(16):
            columns=model.ids[ids[:,slot],axis]
            signs=model.signs[ids[:,slot],axis]
            dW=np.zeros_like(W);dW[:,:,axis]=weights[:,:,slot]*signs[:,None]
            dlog=triplet(log_jvp(W,V,factor,dW))
            rows=3*np.arange(n)[:,None]+np.arange(3)[None,:]
            cols=np.broadcast_to(columns[:,None],rows.shape)
            keep=(cols>=0)&(dlog!=0)
            rr.append(rows[keep]);cc.append(cols[keep]);vv.append(dlog[keep])
    q=design.tocoo()
    rr.append(3*q.row);cc.append(model.physical_size+q.col);vv.append(-q.data)
    jac=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,model.size))
    for p,column in enumerate(model.waist_parameter_indices):
        value=triplet(log_jvp(W,V,factor,model.waist_columns(z)[p]))
        jac=P.add_column(jac,value,column)
    probe=.0001*np.sin(np.arange(model.size)+.9271)
    dF=P.direction_increment(model,z,probe)
    dh=design@probe[model.physical_size:model.physical_size+model.radial.count]
    direct=triplet(log_jvp(W,V,factor,dF)-dh[:,None,None]*np.eye(2)[None])
    error=float(np.max(abs(jac@probe-direct.ravel()),initial=0.))
    if error>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("actual sparse matrix-log/radial chain",error))
    state["metric_jacobian"]=jac
    state["metric_audit"]=error
    if not getattr(model,"metric_fd_checked",False):
        # Independently price matrix logarithms of two actual perturbed tangent
        # frames, rather than reusing their differential in this check.
        finite=[]
        for epsilon in (2e-3,5e-4,1e-4):
            plus=log_gram(W+epsilon*dF)[3]-(h+epsilon*dh)[:,None,None]*np.eye(2)[None]
            minus=log_gram(W-epsilon*dF)[3]-(h-epsilon*dh)[:,None,None]*np.eye(2)[None]
            fd=triplet((plus-minus)/(2*epsilon))
            finite.append(float(np.max(abs(fd-direct))))
        if min(finite)>cfg["metric_finite_difference_tolerance"]:
            raise ArithmeticError(("Actual disk/radial metric finite difference",finite))
        emit("ACTUAL_C2_DISK_NEW_DIRECT_METRIC_DERIVATIVE_AUDIT",
            epsilons=[2e-3,5e-4,1e-4],max_absolute_errors=finite,
            sparse_column_error=error,true_complete_coefficient_direction=True)
        model.metric_fd_checked=True
    return state


def contact_center_quadratics(model,full,pairs,cfg,pilot):
    return P.contact_center_quadratics(model,full,pairs,cfg,pilot)


def append_quadratic_epigraph(blocks,right,cones,jac,width,count,offset,nv,sigma):
    if not count:return
    q=jac.tocoo();stride=width+2
    rows=np.r_[(q.row//width)*stride+2+q.row%width,stride*np.arange(count),stride*np.arange(count)+1]
    cols=np.r_[q.col,offset+np.arange(count),offset+np.arange(count)]
    vals=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(count),-np.ones(count)]
    blocks.append(sparse.csc_matrix((vals,(rows,cols)),shape=(stride*count,nv)))
    rhs=np.zeros(stride*count);rhs[::stride]=sigma;rhs[1::stride]=-sigma
    right.append(rhs);cones.extend(clarabel.SecondOrderConeT(stride) for _ in range(count))


def solve_joint(model, state, full, pairs, cfg, reserved):
    began=time.perf_counter()
    n=model.size;ng=len(state["z"])
    contact=contact_center_quadratics(model,full,pairs,cfg,state.get("_center_pilot")) if reserved else dict(
        feet=np.zeros(0,dtype=np.int64),selected=[],lookup={},audit_error=0.)
    nf=ng if reserved else 0;nc=ng if reserved else 0;npair=len(contact["feet"])
    ne=nf+nc+npair;nv=n+ne+1
    jac=state["jac"]
    blocks=[];right=[];cones=[]
    focal=jac["focal"]
    rr=6*np.arange(ng)[:,None]+np.array([0,3])[None,:]
    cc=np.broadcast_to(np.arange(ng)[:,None],rr.shape)
    if reserved:
        eta=sparse.csc_matrix((np.ones(rr.size),(rr.ravel(),cc.ravel())),shape=(ng*6,ne))
    else:eta=sparse.csc_matrix((ng*6,0))
    peak=sparse.csc_matrix((ng*6,1))
    blocks.append(sparse.hstack((-focal,eta,peak),format="csc"))
    focal_rhs=state["focal"].base-cfg["required_inner_focal_margin"]*np.eye(2)[None,None]
    right.append(triplet(focal_rhs).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*ng))
    # Two genuine matrix-log inequalities for the actual Cartesian disk metric.
    jm=state["metric_jacobian"].tocoo()
    metric_rows=np.r_[(jm.row//3)*6+jm.row%3,(jm.row//3)*6+3+jm.row%3]
    metric_cols=np.r_[jm.col,jm.col]
    metric_values=np.r_[jm.data,-jm.data]
    mj=sparse.csc_matrix((metric_values,(metric_rows,metric_cols)),shape=(6*ng,n))
    erows=(6*np.arange(ng)[:,None]+np.array([0,3])[None,:]).ravel()
    ep=sparse.csc_matrix((-np.ones(len(erows)),(erows,np.zeros(len(erows),int))),shape=(6*ng,1))
    blocks.append(sparse.hstack((mj,sparse.csc_matrix((6*ng,ne)),ep),format="csc"))
    residual=triplet(state["metric_residual"])
    right.append(np.stack((-residual,residual),axis=1).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*ng))
    for key,width,limit in (("world",3,cfg["world_step_trust"]),("tangent",4,cfg["tangent_frobenius_trust"])):
        mat,rhs,co=norm_cones(jac[key],width,limit,nv,ne)
        blocks.append(mat);right.append(rhs);cones.extend(co)
    if reserved:
        sigma=cfg["focal_epigraph_scale"];q=jac["quadratic"].tocoo()
        rows=(q.row//12)*14+2+q.row%12
        rr=np.r_[rows,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        rhs=np.zeros(14*ng);rhs[::14]=sigma;rhs[1::14]=-sigma
        right.append(rhs);cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    if reserved:
        append_quadratic_epigraph(blocks,right,cones,jac["center_quadratic"],7,ng,n+nf,nv,cfg["center_epigraph_scale"])
        append_quadratic_epigraph(blocks,right,cones,contact["jac"],7,npair,n+nf+nc,nv,cfg["center_epigraph_scale"])
        # This bounds the affine tangent proposal. The actual nonlinear
        # waist endpoint receives its own full displacement and remainder.
        jc=jac["center_linear"].tocoo()
        cr=np.r_[(jc.row//3)*4+1+jc.row%3,4*np.arange(ng),4*np.arange(ng)]
        cc=np.r_[jc.col,np.full(ng,model.diameter_parameter_index),n+nf+np.arange(ng)]
        cv=np.r_[-jc.data,-.4*np.ones(ng),np.ones(ng)]
        blocks.append(sparse.csc_matrix((cv,(cr,cc)),shape=(4*ng,nv)))
        cb=np.empty((ng,4));cb[:,0]=.5*model.d-model.r;cb[:,1:]=state["ball_center"].base[:,0]
        right.append(cb.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    # The tangent centered point-diameter cone also includes the true waist JVP.
    # The nonlinear waist endpoint is separately checked on its actual full field.
    q=jac["world"].tocoo()
    rr=(q.row//3)*4+1+q.row%3
    point_rows=np.r_[rr,4*np.arange(ng)]
    point_cols=np.r_[q.col,np.full(ng,model.diameter_parameter_index)]
    point_values=np.r_[-2*q.data,-np.ones(ng)]
    blocks.append(sparse.csc_matrix((point_values,(point_rows,point_cols)),shape=(4*ng,nv)))
    rhs=np.empty((ng,4));rhs[:,0]=model.d;rhs[:,1:]=2*state["W"][:,0]
    right.append(rhs.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    Jpair,bpair=pair_jacobian(model,full,pairs)
    rows=[padded(jac["scalars"],ne)]
    rhs=[-state["geometry"].scalars.ravel()/np.tile([model.d,model.d,model.r],ng)]
    if len(pairs):
        pair_matrix=sparse.hstack((Jpair,sparse.csc_matrix((len(pairs),ne+1))),format="csc")
        if reserved and npair:
            pr=[];pc=[];pv=[]
            for row,kind,feet in contact["selected"]:
                denominator=(2. if kind=="opposite" else 1.)*model.r
                for foot in feet:
                    pr.append(row);pc.append(n+nf+nc+contact["lookup"][foot]);pv.append(1./denominator)
            pair_matrix+=sparse.csc_matrix((pv,(pr,pc)),shape=(len(pairs),nv))
        rows.append(pair_matrix)
        rhs.append(bpair)
    box=padded(sparse.eye(n,format="csc"),ne)
    trust=np.r_[np.full(model.physical_size,cfg["coefficient_step_trust"]),
        np.full(model.radial.count,cfg["radial_coefficient_step_trust"]),cfg["diameter_step_trust"],
        np.full(2,cfg["waist_parameter_step_trust"])]
    rows.extend((box,-box));rhs.extend((trust,trust))
    drows=sparse.csc_matrix(([1.,-1.],([0,1],[model.diameter_parameter_index]*2)),shape=(2,nv))
    rows.append(drows)
    rhs.append(np.array([cfg["maximum_diameter_epigraph"]-model.d,model.d-cfg["minimum_diameter_epigraph"]]))
    wr=np.repeat(np.arange(4),1);wc=np.repeat(model.waist_parameter_indices,2)
    wv=np.tile([1.,-1.],2)
    rows.append(sparse.csc_matrix((wv,(wr,wc)),shape=(4,nv)))
    limits=np.column_stack((np.asarray(cfg["waist_parameter_upper_bounds"])-model.waist_parameters,
        model.waist_parameters-np.asarray(cfg["waist_parameter_lower_bounds"]))).ravel()
    rhs.append(limits)
    rows.append(sparse.csc_matrix(([-1.],([0],[nv-1])),shape=(1,nv)));rhs.append(np.zeros(1))
    ss=sparse.vstack(rows,format="csc");sr=np.concatenate(rhs)
    blocks.append(ss);right.append(sr);cones.append(clarabel.NonnegativeConeT(len(sr)))
    matrix=sparse.vstack(blocks,format="csc");bound=np.concatenate(right)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    result=clarabel.DefaultSolver(P,objective,matrix,bound,cones,settings).solve()
    report=dict(status=str(result.status),reserved=bool(reserved),working_disk_stations=ng,
        coefficient_parameters=n,actual_pair_rows=len(pairs),matrix_rows=int(matrix.shape[0]),
        matrix_nonzeros=int(matrix.nnz),seconds=time.perf_counter()-began,
        sparse_JVP_errors=state["audit"],metric_JVP_error=state["metric_audit"],
        finite_center_work_epigraphs=nc,finite_center_contact_epigraphs=npair,
        reserved_separated_actual_contact_rows=len(contact["selected"]),
        self_and_near_pairs_keep_the_original_actual_checks=True,
        actual_contact_center_column_error=contact["audit_error"],
        nonlinear_waist_cone_is_only_a_tangent_proposal=True)
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(result,key,None)
        if value is not None:report["solver_"+key]=float(value)
    serial=getattr(solve_joint,"serial",0);solve_joint.serial=serial+1
    member="strict-center-raw-cone-%03d.npz"%serial
    np.savez_compressed(model.native_out/member,
        solver_primal=np.asarray(result.x,float) if result.x is not None else np.zeros(0),
        solver_status=np.asarray(str(result.status)),reserved=np.asarray(bool(reserved)),
        physical_parameter_count=np.asarray(model.physical_size),total_parameter_count=np.asarray(n),
        focal_epigraph_count=np.asarray(nf),center_work_epigraph_count=np.asarray(nc),
        center_contact_epigraph_count=np.asarray(npair),center_contact_feet=contact["feet"],
        current_physical_coefficients=model.field.coefficients,
        current_radial_coefficients=model.radial.coefficients,
        current_diameter=np.asarray(model.d),current_waist_parameters=model.waist_parameters,
        working_disk_points=state["z"],
        retained_pair_kinds=np.asarray([q[0] for q in pairs],dtype="U8"),
        retained_pair_first=np.asarray([q[1] for q in pairs],dtype=np.int64),
        retained_pair_second=np.asarray([q[2] for q in pairs],dtype=np.int64))
    report["raw_solver_iterate_member"]=member
    if result.x is None or str(result.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=np.asarray(result.x)
    slack=bound-matrix@x
    off=0;viol=0.
    for cone in cones:
        dim=int(cone.dim)
        block=slack[off:off+dim]
        if isinstance(cone,clarabel.SecondOrderConeT):
            v=float(np.linalg.norm(block[1:])-block[0])
        else:v=float(-block.min())
        viol=max(viol,v);off+=dim
    report.update(raw_cone_violation=viol,metric_log_epigraph=float(x[-1]),
        geometry_relaxation_zero=True,required_inner_focal_margin=cfg["required_inner_focal_margin"],
        direction_norm=float(np.linalg.norm(x[:n])))
    if viol>cfg["raw_cone_tolerance"]:return None,report
    return x[:n],report



def export(model,full,work,out,accepted):
    prior=model.prior_joint_steps
    pairs=sorted(model.retained_ball_pair_keys)
    values=dict(coefficients=model.field.coefficients,cells=model.field.cells,period=model.period,
        h=model.carrier.h,extension=model.carrier.extension,transition=model.carrier.transition,
        outward_sign=model.carrier.outward_sign,reflections=model.reflections,
        waist_parameters=model.waist_parameters,working_disk_points=work,
        radial_log_density_knots=model.radial.knots,
        radial_log_density_coefficients=model.radial.coefficients,
        radial_coordinate="squared Cartesian disk radius",radial_degree=3,
        radial_blend="same genuine C2 cylindrical collar cutoff",
        diameter_bound=model.d,radius=model.r,
        retained_ball_pair_kinds=np.asarray([k for k,i,j in pairs],dtype="U8"),
        retained_ball_pair_first=np.asarray([i for k,i,j in pairs],dtype=np.int64),
        retained_ball_pair_second=np.asarray([j for k,i,j in pairs],dtype=np.int64),
        retained_pair_full_disk_grid=np.asarray(model.cfg["whole_disk_grid"],dtype=np.int64),
        retained_pair_waist_rows=np.asarray(model.cfg["waist_rows"]),
        new_accepted_steps=0,prior_geometry_steps=model.prior_geometry_steps,
        total_geometry_steps=model.prior_geometry_steps,
        prior_joint_steps=prior,new_joint_steps=accepted,total_joint_steps=prior+accepted,
        full_north_disk_log_density=full["log_radial_density"],
        geometry_constraints_never_relaxed_by_metric_epigraph=True)
    np.savez_compressed(out/"latest-actual-C2-disks-with-a-true-moving-waist-and-a-common-radial-metric.npz",**values)
    g,gs,gss=model.gamma(model.waist_s)
    np.savez_compressed(out/"complete-actual-C2-disks-with-their-true-moving-waist-and-common-radial-metric.npz",
        **values,z=model.z,north_six=full["W"],south_six=full["W"]*np.array([1.,-1.,1.]),
        north_outward_sign=model.carrier.outward_sign,
        waist_material_s=model.waist_s,waist_X=g,waist_T=gs,waist_second=gss,
        all_world_positions=full["X"],all_outward_normals=full["N"],
        finite_samples_are_not_a_continuous_reach_certificate=True,common_metric_not_yet_frozen=True)


def whole_same_base_check(model,full,focal,ball_center,geometry,log_cache,direction,metric_epigraph,cfg):
    dW=P.direction_increment(model,model.z,direction)
    dd=float(direction[model.diameter_parameter_index])
    center_weights=ball_center.choose_majorizers_from_direction(dW,.1*dd)
    fields=focal.linear_fields(dW,.1*dd)
    eta=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
    inner=focal.base+fields["linear_pencil_increment"]-eta[:,None,None,None]*np.eye(2)[None,None]
    eigmin=np.linalg.eigvalsh(inner)[...,0].min(axis=1)
    tangent=np.linalg.norm(fields["A"].reshape(len(model.z),-1),axis=1)
    world=np.linalg.norm(dW[:,0],axis=1)
    _,ds=geometry.jvp(dW,dd)
    scalars=(geometry.scalars+ds)/np.array([model.d,model.d,model.r])
    point=(2*np.linalg.norm(full["W"][:,0]+dW[:,0],axis=1)-model.d-dd)/model.d
    inside_center=ball_center.inside_diameter_score(dW,.1*dd,model.d,dd)/model.d
    _,_,V,L,factor=log_cache
    base,design=model.radial.rows(model.z)
    h=base+design@model.radial.coefficients
    dh=design@direction[model.physical_size:model.physical_size+model.radial.count]
    residual=L+log_jvp(full["W"],V,factor,dW)-(h+dh)[:,None,None]*np.eye(2)[None]
    metric_peak=np.max(abs(np.linalg.eigvalsh(residual)),axis=1)
    components=np.stack((cfg["required_inner_focal_margin"]-eigmin,
        tangent-cfg["tangent_frobenius_trust"],
        (world-cfg["world_step_trust"])/model.r,
        scalars.max(axis=1),point,inside_center,metric_peak-float(metric_epigraph)),axis=1)
    score=components.max(axis=1)
    report=dict(stations=len(model.z),same_actual_physical_and_radial_base=True,
        maximum_omitted_constraint_violation=float(score.max()),
        minimum_full_inner_focal_eigenvalue=float(eigmin.min()),
        maximum_full_tangent_frobenius=float(tangent.max()),
        maximum_full_world_step=float(world.max()),
        maximum_proved_inside_center_violation=float(inside_center.max()),
        same_direction_center_majorizers=center_weights,
        nonlinear_waist_is_only_linearized_in_this_proposal_check=True,
        maximum_full_normalized_scalar_violation=float(scalars.max()),
        maximum_full_linear_metric_log_peak=float(metric_peak.max()),
        cone_metric_log_epigraph=float(metric_epigraph),
        geometry_relaxation_zero=True,
        violations_above_exchange_tolerance=int(np.sum(score>cfg["full_linear_exchange_tolerance"])))
    return dW,score,report


def audit_true_diameter_column(model,full,cfg,out):
    W=full["W"];normal=full["N"][:model.north_count]
    factory=P.CapsuleGeometry(W,normal,rank_floor=0.,support_floor=cfg["support_floor"],
        half_length=cfg["capsule_half_length"])
    base=factory.linearize(W,model.d);gm,gs=base.jvp(np.zeros_like(W),1.)
    errors=[]
    for step in (1e-4,2e-5):
        plus=factory.linearize(W,model.d+step);minus=factory.linearize(W,model.d-step)
        em=float(np.max(abs((plus.matrices-minus.matrices)/(2*step)-gm)/np.maximum(1.,abs(gm))))
        es=float(np.max(abs((plus.scalars-minus.scalars)/(2*step)-gs)/np.maximum(1.,abs(gs))))
        errors.append(dict(step=step,actual_matrix_error=em,actual_scalar_error=es))
    sample=np.linspace(0,len(full["X"])-1,16,dtype=np.int64);pairs=[]
    for kind in ("opposite","inner","outer"):
        for i in sample:
            j=(int(i)+len(full["X"])//3+17)%len(full["X"]);pairs.append((kind,int(i),j,0.))
    J,_=P.pair_jacobian(model,full,pairs)
    predicted=-np.asarray(J[:,model.diameter_parameter_index].toarray()).ravel()
    def values(diameter):
        radius=.1*diameter+.001;answer=[]
        for kind,i,j,_ in pairs:
            if kind=="opposite":
                D=full["X"][i]+radius*full["N"][i]-full["X"][j]+radius*full["N"][j]
                answer.append((np.linalg.norm(D)-2*radius)/(2*model.r))
            elif kind=="inner":
                D=full["X"][i]-radius*full["N"][i]-full["X"][j]
                answer.append((np.linalg.norm(D)-radius)/model.r)
            else:
                D=full["X"][i]+radius*full["N"][i]-full["X"][j]
                answer.append((np.linalg.norm(D)-radius)/model.r)
        return np.asarray(answer)
    pair_errors=[]
    for step in (1e-4,2e-5):
        fd=(values(model.d+step)-values(model.d-step))/(2*step)
        pair_errors.append(float(np.max(abs(fd-predicted))))
    limit=cfg["sparse_column_audit_tolerance"]
    if min(max(x["actual_matrix_error"],x["actual_scalar_error"]) for x in errors)>limit or min(pair_errors)>limit:
        raise ArithmeticError(("Independent true diameter and rolling derivatives failed",errors,pair_errors))
    report=dict(matrix_and_scalar_centered_differences=errors,actual_rolling_pair_count=len(pairs),
        actual_pair_centered_difference_errors=pair_errors,relation="r=.1*d+.001",
        physical_and_radial_coefficients_unchanged=True,original_tolerance=limit)
    save(out/"new-true-diameter-and-three-rolling-pair-derivative-audit.json",report)
    emit("ACTUAL_C2_DISK_FREE_DIAMETER_DERIVATIVE_AUDIT",**report)

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True);cfg=dict(cfg)
    parent_path=next(root.rglob(cfg["parent_member"]))
    with np.load(parent_path) as retained:
        prior_joint=int(retained.get("total_joint_steps",0))
        if prior_joint!=cfg["expected_prior_joint_steps"]:
            raise ArithmeticError(("Wrong actual joint endpoint",prior_joint,cfg["expected_prior_joint_steps"]))
        if "radial_log_density_coefficients" in retained.files:
            cfg["_retained_radial_snapshot"]=str(parent_path)
        if "diameter_bound" in retained.files:
            exact_diameter=float(retained["diameter_bound"])
            if abs(exact_diameter-cfg["diameter_bound"])>cfg["parent_geometry_restore_tolerance"]:
                raise ArithmeticError("The configuration diameter differs from the last accepted true parent")
            cfg["diameter_bound"]=exact_diameter
        if "waist_parameters" not in retained.files:
            raise ArithmeticError("The actual complete parent does not store its true waist")
        exact_waist=np.asarray(retained["waist_parameters"],float)
        if not np.array_equal(exact_waist,np.asarray(cfg["waist_parameters"],float)):
            raise ArithmeticError("The configured waist differs from the last actual parent")
        cfg["waist_parameters"]=exact_waist.tolist()
    model=P.DiskModel(root,cfg);model.prior_joint_steps=prior_joint;model.native_out=out
    restore_remembered_contacts(model,parent_path,cfg)
    if len(model.retained_ball_pair_keys)<cfg["expected_retained_contact_pairs"]:
        raise ArithmeticError("An original-material contact pair was lost from the actual parent")
    model.physical_size=model.size
    full=model.complete()
    for key,value in cfg["expected_parent_geometry"].items():
        error=abs(full["report"][key]-value)
        if error>cfg["parent_geometry_restore_tolerance"]*max(1.,abs(value)):
            raise ArithmeticError(("The actual geometric parent was not restored",key,error))
    if (full["report"]["maximum_actual_dimensionless_geometry_violation"]>
        cfg["actual_geometry_tolerance"] or full["report"]["nonpositive_actual_disk_faces"]):
        raise ArithmeticError(("The retained input is not finite-geometrically feasible",full["report"]))
    model.radial=RadialMetric(model,full,cfg);model.size+=model.radial.count
    model.diameter_parameter_index=model.size;model.size+=1
    model.waist_parameter_indices=np.arange(model.size,model.size+2,dtype=np.int64);model.size+=2
    cfg["focal_radius_upper_bound"]=.1*cfg["maximum_diameter_epigraph"]+.001
    model.cfg=cfg
    P.audit_true_waist_parameter_columns(model,full,cfg,out)
    full=complete_metric(model,full,cfg);initial=full["report"].copy()
    save(out/"actual-geometric-25-step-disk-and-radial-baseline.json",initial)
    emit("ACTUAL_C2_DISK_STRICT_RADIAL_BASELINE",
        prior_geometry_steps=model.prior_geometry_steps,prior_joint_steps=prior_joint,**initial)
    work=P.canonical_points(model.retained_working_disk_points)
    if len(work)<cfg["expected_retained_working_stations"]:
        raise ArithmeticError(("A retained true working point was lost",len(work)))
    work=P.seed_spline_cell_points(model,work)
    work,_=P.add_new_points(work,metric_hot(model,full,cfg["new_metric_hot_stations"]))
    accepted=0;stop="outer native budget";exchanges=0;cones=0;failed_hot_count=0
    export(model,full,work,out,accepted)
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="elapsed native budget; actual geometrically feasible joint field retained";break
        if full["report"]["maximum_absolute_radial_log_gram_error"]<=cfg["joint_construction_goal"]:
            stop="finite common-metric target reached; continuous certification and frozen refinement remain";break
        pairs=remembered_pair_rows(model,full)
        pairs_before=len(model.retained_ball_pair_keys)
        state=augment_metric_state(model,P.local_sparse(model,work,cfg),cfg)
        pilot,pilot_report=solve_joint(model,state,full,pairs,cfg,False);cones+=1
        save(out/("strict-radial-pilot-%02d.json"%outer),pilot_report)
        emit("ACTUAL_C2_DISK_STRICT_RADIAL_MAJORIZE_ONLY_PILOT",outer=outer,**pilot_report)
        focal=FiniteFocalReserve(full["W"],model.r,cfg["focal_radius_upper_bound"],
            tangent_norm_bound=cfg["tangent_frobenius_trust"],
            gamma=cfg["initial_focal_gamma"],gamma_radius=cfg["initial_focal_gamma_radius"])
        ball_center=FiniteBallCenterReserve(focal,outward_sign=model.carrier.outward_sign,
            gamma=cfg["initial_center_gamma"],gamma_radius=cfg["initial_center_gamma_radius"])
        pilot_coeff=None
        if pilot is not None:
            pilot_coeff=model.coefficient_increment(pilot)
            weights=focal.choose_majorizers_from_direction(
                P.direction_increment(model,model.z,pilot),.1*float(pilot[model.diameter_parameter_index]))
            center_weights=ball_center.choose_majorizers_from_direction(
                P.direction_increment(model,model.z,pilot),.1*float(pilot[model.diameter_parameter_index]))
            save(out/("strict-radial-full-majorizers-%02d.json"%outer),dict(focal=weights,ball_center=center_weights))
        geometry=P.CapsuleGeometry(full["W"],full["N"][:model.north_count],
            rank_floor=0.,support_floor=cfg["support_floor"],
            half_length=cfg["capsule_half_length"]).linearize(full["W"],model.d)
        cache=log_gram(full["W"])
        direction=None;exchange_passed=False
        latest_qualified=None if pilot is None else pilot.copy()
        latest_report=pilot_report;latest_dW=None;preserved_qualified=False
        for exchange in range(cfg["same_base_exchange_rounds"]+1):
            if time.perf_counter()-began>cfg["seconds_budget"]:
                stop="native budget inside exchange; exact current actual field retained";break
            if exchange>0:state=augment_metric_state(model,P.local_sparse(model,work,cfg),cfg)
            if pilot_coeff is not None:
                state["focal"].choose_majorizers_from_direction(
                    P.direction_increment(model,work,pilot),.1*float(pilot[model.diameter_parameter_index]))
                state["ball_center"].choose_majorizers_from_direction(
                    P.direction_increment(model,work,pilot),.1*float(pilot[model.diameter_parameter_index]))
                state=augment_metric_state(model,P.local_sparse(model,work,cfg,
                    state["focal"].gamma,state["focal"].gamma_radius,
                    state["ball_center"].gamma,state["ball_center"].gamma_radius),cfg)
            state["_center_pilot"]=pilot
            candidate_direction,report=solve_joint(model,state,full,pairs,cfg,True);cones+=1
            save(out/("strict-radial-reserved-cone-%02d-%02d.json"%(outer,exchange)),report)
            emit("ACTUAL_C2_DISK_STRICT_RADIAL_RESERVED_CONE",outer=outer,exchange=exchange,**report)
            if candidate_direction is None:
                if latest_qualified is not None:
                    direction=latest_qualified.copy();report=latest_report
                    preserved_qualified=True
                    if latest_dW is None:
                        latest_dW,_,_=whole_same_base_check(model,full,focal,ball_center,geometry,cache,
                            direction,report["metric_log_epigraph"],cfg)
                    dW=latest_dW
                    emit("ACTUAL_C2_DISK_PRESERVED_QUALIFIED_DIRECTION",outer=outer,exchange=exchange,
                        qualified_raw_member=report["raw_solver_iterate_member"],
                        later_unqualified_vector_used=False,all_actual_gates_still_required=True)
                break
            direction=candidate_direction;latest_qualified=direction.copy();latest_report=report
            dW,scores,check=whole_same_base_check(model,full,focal,ball_center,geometry,cache,
                direction,report["metric_log_epigraph"],cfg)
            latest_dW=dW
            order=np.argsort(scores)[::-1]
            order=order[scores[order]>cfg["full_linear_exchange_tolerance"]]
            next_work,added=P.add_new_points(work,model.z[order],cfg["new_exchange_stations"])
            check.update(outer=outer,exchange=exchange,new_material_stations=added,
                working_stations_before=len(work),working_stations_after=len(next_work))
            save(out/("strict-radial-same-base-exchange-%02d-%02d.json"%(outer,exchange)),check)
            emit("ACTUAL_C2_DISK_STRICT_RADIAL_FULL_FIELD_EXCHANGE",**check)
            if check["maximum_omitted_constraint_violation"]<=cfg["full_linear_exchange_tolerance"]:
                exchange_passed=True;break
            if added==0:break
            work=next_work;exchanges+=1
            if exchange==cfg["same_base_exchange_rounds"]:break
        if direction is None:
            stop="no verified strict geometric metric-cone direction; actual parent retained";break
        original=model.field.coefficients.copy();old_density=model.radial.coefficients.copy()
        old_diameter=model.d;old_radius=model.r
        old_waist=model.waist_parameters.copy()
        old_collar=P.collar_contribution(model,model.z)
        delta_waist=direction[model.waist_parameter_indices]
        delta_diameter=float(direction[model.diameter_parameter_index])
        delta=model.coefficient_increment(direction);dc=direction[model.physical_size:model.physical_size+model.radial.count]
        soft_dW=P.actual_increment(model,model.z,delta)
        old_peak=full["report"]["maximum_absolute_radial_log_gram_error"]
        success=False;rejected_hot=[]
        for back in range(cfg["line_search_steps"]):
            factor=.5**back
            model.field.coefficients=original+factor*delta
            model.radial.coefficients=old_density+factor*dc
            model.d=old_diameter+factor*delta_diameter;model.r=.1*model.d+.001
            try:
                model.set_waist_parameters(old_waist+factor*delta_waist)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                emit("ACTUAL_C2_DISK_TRUE_WAIST_BRANCH_TRIAL_REJECTED",
                    outer=outer,factor=factor,error=repr(err),accepted=False)
                model.field.coefficients=original;model.radial.coefficients=old_density
                model.d=old_diameter;model.r=old_radius;model.set_waist_parameters(old_waist)
                continue
            trial=complete_metric(model,model.complete(),cfg)
            # This is the ACTUAL nonlinear closed-waist displacement.
            # Its independent reconstruction separates the affine spline
            # change from the exact old/new cylindrical collar two-jets.
            total=trial["W"]-full["W"]
            split=factor*soft_dW+P.collar_contribution(model,model.z)-old_collar
            affine_error=float(np.max(abs(total-split)/np.maximum(1.,abs(full["W"]))))
            geometry_ok=(trial["report"]["maximum_actual_dimensionless_geometry_violation"]<=cfg["actual_geometry_tolerance"])
            actual_focal_weights=focal.choose_majorizers_from_direction(total,model.r-old_radius)
            actual_center_weights=ball_center.choose_majorizers_from_direction(total,model.r-old_radius)
            original_audit=focal.actual_step_report(total,model.r-old_radius)
            audit,inner=exact_normal_lower_bound(focal,total,model.r-old_radius,original_audit)
            if geometry_ok:
                audit,_=refine_undecided_actual_focal_sites(focal,trial["W"],model.r-old_radius,
                    audit,inner,cfg,out/("actual-moving-waist-directed-focal-%02d-%02d.json"%(outer,back)),
                    minimum_required=cfg["required_inner_focal_margin"])
            center_audit=ball_center.actual_step_report(total,model.r-old_radius)
            center_inside=float(np.max(ball_center.inside_diameter_score(
                total,model.r-old_radius,old_diameter,factor*delta_diameter)))
            good=(cfg["minimum_diameter_epigraph"]<=model.d<=cfg["maximum_diameter_epigraph"]
                and affine_error<=cfg["actual_affine_gate"] and audit["trust_or_radius_failures"]==0
                and audit["minimum_proved_matrix_difference"]>=-cfg["focal_formula_tolerance"]
                and audit["minimum_inner_focal_eigenvalue"]>=
                    cfg["required_inner_focal_margin"]-cfg["actual_geometry_tolerance"]
                and audit["inner_pass_but_actual_fail"]==0 and geometry_ok
                and center_audit["trust_or_radius_failures"]==0
                and center_audit["minimum_quadratic_minus_actual_center_remainder"]>=-cfg["focal_formula_tolerance"]
                and center_audit["minimum_quadratic_minus_exact_normal_bound"]>=-cfg["focal_formula_tolerance"]
                and center_inside<=cfg["actual_geometry_tolerance"]*model.d
                and trial["report"]["nonpositive_actual_disk_faces"]==0
                and trial["report"]["maximum_absolute_radial_log_gram_error"]<
                    old_peak-cfg["minimum_joint_decrease"]*factor)
            record=dict(outer=outer,factor=factor,accepted=bool(good),full=trial["report"],
                same_base_full_field_exchange_passed=exchange_passed,
                actual_geometric_constraints_pass=bool(geometry_ok),
                actual_affine_increment_relative_error=affine_error,whole_true_focal_identity=audit,
                whole_true_ball_center_identity=center_audit,
                proved_inside_ball_diameter_violation=center_inside,
                earlier_qualified_direction_preserved=preserved_qualified,
                actual_closed_waist_parameters=model.waist_parameters.tolist(),
                actual_total_focal_majorizers=actual_focal_weights,
                actual_total_center_majorizers=actual_center_weights,
                exact_collar_plus_affine_spline_reconstruction=True,
                hard_parameter_JVP_not_substituted_for_the_finite_field=True)
            save(out/("actual-strict-radial-trial-%02d-%02d.json"%(outer,back)),record)
            emit("ACTUAL_C2_DISK_STRICT_RADIAL_WHOLE_TRIAL",**record)
            if good:
                full=trial;accepted+=1;success=True;break
            contact_report=retain_actual_failed_contacts(model,trial,cfg)
            emit("ACTUAL_C2_DISK_RETAINED_FAILED_CONTACTS",outer=outer,factor=factor,**contact_report)
            rejected_hot.extend((model.hot_points(trial,cfg["new_hot_stations"]),
                                 metric_hot(model,trial,cfg["new_metric_hot_stations"])))
            model.field.coefficients=original;model.radial.coefficients=old_density
            model.d=old_diameter;model.r=old_radius
            model.set_waist_parameters(old_waist)
        if not success:
            model.field.coefficients=original;model.radial.coefficients=old_density
            model.d=old_diameter;model.r=old_radius
            model.set_waist_parameters(old_waist)
        work,_=P.add_new_points(work,model.hot_points(full,cfg["new_hot_stations"]))
        work,_=P.add_new_points(work,metric_hot(model,full,cfg["new_metric_hot_stations"]))
        for hot in rejected_hot:
            work,added=P.add_new_points(work,hot);failed_hot_count+=added
        export(model,full,work,out,accepted)
        save(out/"latest-actual-strict-radial-summary.json",dict(initial=initial,final=full["report"],
            prior_geometry_steps=model.prior_geometry_steps,prior_joint_steps=prior_joint,
            new_joint_steps=accepted,total_joint_steps=prior_joint+accepted,
            seconds=time.perf_counter()-began,working_stations=len(work),
            same_base_exchanges=exchanges,rejected_trial_hotpoints_retained=failed_hot_count,
            geometric_constraints_never_relaxed=True,completion_claimed=False))
        if not success and len(work)==len(state["z"]) and len(model.retained_ball_pair_keys)==pairs_before:
            stop="no strict actual metric decrease and no new material station; actual endpoint saved";break
    export(model,full,work,out,accepted)
    result=dict(initial=initial,final=full["report"],prior_geometry_steps=model.prior_geometry_steps,
        prior_joint_steps=prior_joint,new_joint_steps=accepted,total_joint_steps=prior_joint+accepted,
        seconds=time.perf_counter()-began,working_stations=len(work),stop=stop,
        cone_solves=cones,same_base_exchanges=exchanges,rejected_trial_hotpoints_retained=failed_hot_count,
        all_actual_fields_are_complete_C2_disks_with_exact_flat_collars=True,
        original_four_fits_repeated=False,first_twenty_five_geometry_steps_repeated=False,
        geometric_constraints_never_relaxed_by_metric_epigraph=True,
        common_metric_not_yet_frozen=True,continuous_global_reach_certified=False,
        actual_failed_contact_pairs_retained=len(model.retained_ball_pair_keys),
        construction_diameter_and_radius_varied_together=True,
        true_normal_center_quadratic_reserves_used=True,
        two_true_closed_waist_parameters_moved_with_the_whole_C2_caps=True,
        actual_nonlinear_waist_increment_used_in_every_finite_gate=True,
        all_self_and_near_pair_actual_checks_preserved=True,
        raw_qualified_and_unqualified_cones_saved_separately=True,
        completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_C2_DISK_STRICT_RADIAL_RESULT",**result)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
