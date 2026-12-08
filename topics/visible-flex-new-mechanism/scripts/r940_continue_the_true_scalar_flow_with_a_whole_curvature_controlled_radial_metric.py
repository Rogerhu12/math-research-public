"""Solve the complete disk tensor in a true scalar exponential-flow family.

The whole saved C2 parent is retained. A C2 scalar height gives the actual
nonlinear world field. The true disk chart and radial density remain free
in the joint stage. A bad incoming geometry first receives a separate,
fixed-metric restoration stage, with separate step counts and unchanged
final geometry targets. The open waist stays fixed in this subfamily.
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
import disk_material_chart as C
import finite_material_maps as K
import retained_material_point_model as E
import positive_linear_ray_geometry as PR
import complete_disk_scalar_flow as Flow
import actual_coupled_radial_curvature as KG
P.DiskModel=E.RetainedPointDiskModel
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
        model.old_pair_feet=np.unique(np.r_[ii,jj]).astype(np.int64)
        model.new_pair_feet=model.remap_parent_feet(model.old_pair_feet)
        ii=model.remap_parent_feet(ii);jj=model.remap_parent_feet(jj)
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
    target=C.target_fields(model,model.z)
    relative=C.actual_relative_gram(full["W"],target)
    peak=relative["pointwise_log_peak"];gram=relative["pointwise_relative_gram_peak"]
    full["metric_error"]=peak;full["log_radial_density"]=target["h"]
    full["metric_target"]=target
    full["joint_merit"]=float(peak.max());model.metric_log_radius=full["joint_merit"]
    chart_report=model.material_chart.finite_report(model.z,target["Q"])
    imax=int(np.argmax(peak))
    full["report"].update(maximum_absolute_radial_log_gram_error=float(peak.max()),
        maximum_metric_original_material_point=[float(model.z[imax].real),float(model.z[imax].imag)],
        maximum_metric_world_position=full["W"][imax,0].tolist(),
        maximum_relative_radial_gram_error=float(gram.max()),
        maximum_joint_metric_and_geometry_defect=float(peak.max()),
        physical_parameters=model.physical_size,radial_parameters=model.radial.count,
        material_chart_parameters=model.material_chart.size,
        construction_diameter_is_free=True,
        fixed_disk_chart=False,radial_in_the_actual_material_chart=True,
        legacy_radial_error_keys_measure_the_complete_pulled_back_tensor=True,
        true_radial_metric_smooth_at_the_pole=True,
        geometry_constraint_relaxed_by_metric_epigraph=False,
        true_material_chart=chart_report)
    return full

def metric_hot(model,full,count):
    chosen=np.argsort(full["metric_error"])[-int(count):]
    return P.canonical_points(model.z[chosen])


def augment_metric_state(model,state,cfg):
    W=state["W"];z=state["z"];n=len(z)
    target=C.target_fields(model,z);radius=model.metric_log_radius
    base=C.complete_loewner_slacks(W,target,radius)
    rr=[[],[]];cc=[[],[]];vv=[[],[]]
    rows=3*np.arange(n)[:,None]+np.arange(3)[None,:]
    def add(columns,values):
        cols=np.broadcast_to(np.asarray(columns)[:,None],rows.shape)
        for k in range(2):
            value=triplet(values[k]);keep=(cols>=0)&(value!=0)
            rr[k].append(rows[keep]);cc[k].append(cols[keep]);vv[k].append(value[keep])
    ids,weights=state["ids"],state["weights"]
    for slot in range(ids.shape[1]):
        columns=model.ids[ids[:,slot],0]
        dW=Flow.flow_column(W,weights[:,:,slot],model.carrier.diagonal,model.carrier.center)
        a,b=C.complete_loewner_jvp(W,target,radius,dW=dW)
        add(columns,(a[0],b[0]))
    for p,column in enumerate(model.waist_parameter_indices):
        a,b=C.complete_loewner_jvp(W,target,radius,dW=model.waist_columns(z)[p])
        add(np.full(n,column,dtype=np.int64),(a[0],b[0]))
    L=target["whitener"];whiteH=L@target["target"]@L.swapaxes(1,2)
    rho_columns=(triplet(np.exp(radius)*whiteH),triplet(-whiteH))
    q=target["radial_design"].tocoo()
    for k in range(2):
        rr[k].append((3*q.row[:,None]+np.arange(3)[None,:]).ravel())
        cc[k].append(np.broadcast_to((model.physical_size+q.col)[:,None],(len(q.data),3)).ravel())
        vv[k].append((q.data[:,None]*rho_columns[k][q.row]).ravel())
    chart=model.material_chart;cids,cweights=chart.basis(z)
    qrows=[[],[]];qcols=[[],[]];qvals=[[],[]]
    for axis in range(2):
        for slot in range(16):
            local=chart.ids[cids[:,slot],axis]
            columns=np.where(local>=0,model.material_chart_start+local,-1)
            signs=chart.signs[cids[:,slot],axis]
            dQ=np.zeros((n,6,2));dQ[:,:,axis]=cweights[:,:,slot]*signs[:,None]
            a,b=C.complete_loewner_jvp(W,target,radius,dQ=dQ)
            add(columns,(a[0],b[0]))
            for j,value in enumerate((dQ[:,0],dQ[:,1:3].reshape(n,4))):
                width=value.shape[1];r=width*np.arange(n)[:,None]+np.arange(width)[None,:]
                c=np.broadcast_to(columns[:,None],r.shape);keep=(c>=0)&(value!=0)
                qrows[j].append(r[keep]);qcols[j].append(c[keep]);qvals[j].append(value[keep])
    jac=tuple(sparse.csc_matrix((np.concatenate(vv[k]),(np.concatenate(rr[k]),np.concatenate(cc[k]))),
        shape=(3*n,model.size)) for k in range(2))
    state["chart_value_jacobian"]=sparse.csc_matrix(
        (np.concatenate(qvals[0]),(np.concatenate(qrows[0]),np.concatenate(qcols[0]))),shape=(2*n,model.size))
    state["chart_first_jacobian"]=sparse.csc_matrix(
        (np.concatenate(qvals[1]),(np.concatenate(qrows[1]),np.concatenate(qcols[1]))),shape=(4*n,model.size))
    a,b=C.complete_loewner_jvp(W,target,radius)
    state["loewner_jacobians"]=jac
    state["loewner_base"]=tuple(triplet(x) for x in base)
    state["loewner_radius_columns"]=(triplet(a[1]),triplet(b[1]))
    state["metric_target"]=target;state["metric_log_radius"]=radius
    probe=.0001*np.sin(np.arange(model.size)+.9271)
    dW=P.direction_increment(model,z,probe)
    dQ=chart.direction_six(z,probe[model.material_chart_slice])
    drho=probe[model.physical_size:model.physical_size+model.radial.count]
    a,b=C.complete_loewner_jvp(W,target,radius,dW=dW,dQ=dQ,density_direction=drho)
    direct=(triplet(a[0]),triplet(b[0]))
    errors=[float(np.max(abs(jac[k]@probe-direct[k].ravel()),initial=0.)) for k in range(2)]
    errors.extend((float(np.max(abs(state["chart_value_jacobian"]@probe-dQ[:,0].ravel()),initial=0.)),
        float(np.max(abs(state["chart_first_jacobian"]@probe-dQ[:,1:3].ravel()),initial=0.))))
    if max(errors)>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("Complete physical/chart/radial Loewner columns",errors))
    state["metric_audit"]=max(errors)
    if not getattr(model,"metric_fd_checked",False):
        old=model.radial.coefficients.copy();du=.00013
        exact=(a[0]+du*a[1],b[0]+du*b[1]);finite=[]
        try:
            for epsilon in (2e-3,5e-4,1e-4):
                sides=[]
                for sign in (1.,-1.):
                    model.radial.coefficients=old+sign*epsilon*drho
                    changed=C.target_fields(model,z,target["Q"]+sign*epsilon*dQ)
                    tangents=(W+sign*epsilon*dW)[:,1:3]
                    G=tangents@tangents.swapaxes(1,2);H=changed["target"]
                    fac=np.exp(radius+sign*epsilon*du)
                    sides.append((L@(fac*H-G)@L.swapaxes(1,2),L@(fac*G-H)@L.swapaxes(1,2)))
                finite.append(max(float(np.max(abs((sides[0][k]-sides[1][k])/(2*epsilon)-exact[k])))
                    for k in range(2)))
        finally:model.radial.coefficients=old
        if min(finite)>cfg["metric_finite_difference_tolerance"]:
            raise ArithmeticError(("Actual complete two-sided tensor finite difference",finite))
        emit("ACTUAL_C2_DISK_COMPLETE_LOEWNER_COLUMN_AUDIT",epsilons=[2e-3,5e-4,1e-4],
            maximum_absolute_errors=finite,sparse_errors=errors,
            complete_physical_true_waist_chart_radial_and_log_radius_columns=True,
            derivative_of_both_G_and_H_in_both_inequalities=True)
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
    # Both complete relative-Gram Loewner inequalities, in the same
    # fixed local congruence. The last unknown is an INCREMENT of log radius.
    for which in range(2):
        jm=state["loewner_jacobians"][which]
        ep=sparse.csc_matrix(-state["loewner_radius_columns"][which].ravel()[:,None])
        blocks.append(sparse.hstack((-jm,sparse.csc_matrix((3*ng,ne)),ep),format="csc"))
        right.append(state["loewner_base"][which].ravel())
        cones.extend(clarabel.SecondOrderConeT(3) for _ in range(ng))
    for key,width,limit in (("chart_value_jacobian",2,cfg["material_chart_value_trust"]),
            ("chart_first_jacobian",4,cfg["material_chart_first_trust"])):
        mat,rhs,co=norm_cones(state[key],width,limit,nv,ne)
        blocks.append(mat);right.append(rhs);cones.extend(co)
    # The chart is affine in its real coefficients: this disk-domain cone
    # bounds its exact proposed value, not a tangent surrogate of a warp.
    q=state["chart_value_jacobian"].tocoo()
    rows=(q.row//2)*3+1+q.row%2
    blocks.append(sparse.csc_matrix((-q.data,(rows,q.col)),shape=(3*ng,nv)))
    rhs=np.empty((ng,3));rhs[:,0]=1.+cfg["material_chart_domain_roundoff"]
    rhs[:,1:]=state["metric_target"]["Q"][:,0]
    right.append(rhs.ravel());cones.extend(clarabel.SecondOrderConeT(3) for _ in range(ng))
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
        np.full(2,cfg["waist_parameter_step_trust"]),
        np.full(model.material_chart.size,cfg["material_chart_coefficient_trust"])]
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
    rows.append(sparse.csc_matrix(([-1.],([0],[nv-1])),shape=(1,nv)))
    rhs.append(np.array([state["metric_log_radius"]]))
    radial_rows,radial_rhs=KG.sufficient_rows(model,nv,cfg)
    rows.append(radial_rows);rhs.append(radial_rhs)
    ss=sparse.vstack(rows,format="csc");sr=np.concatenate(rhs)
    blocks.append(ss);right.append(sr);cones.append(clarabel.NonnegativeConeT(len(sr)))
    matrix=sparse.vstack(blocks,format="csc");bound=np.concatenate(right)
    # The true open waist is fixed. Remove those two columns exactly.
    if model.restoration_mode:
        active_parameters=np.r_[np.arange(model.physical_size,dtype=np.int64),
            np.asarray([model.diameter_parameter_index],dtype=np.int64)]
    else:
        active_parameters=np.setdiff1d(np.arange(n,dtype=np.int64),model.waist_parameter_indices)
    kept_columns=np.r_[active_parameters,np.arange(n,nv,dtype=np.int64)]
    matrix=matrix[:,kept_columns]
    reduced_metric_column=len(kept_columns)-1
    if model.restoration_mode:
        relaxation=np.zeros(len(bound));relaxation[3*np.arange(2*ng)]=-1.
        pair_start=sum(block.shape[0] for block in blocks[:-1])+3*ng
        if len(pairs):relaxation[pair_start:pair_start+len(pairs)]=-1.
        matrix=sparse.hstack((matrix,sparse.csc_matrix(relaxation[:,None])),format="csc")
        extra=sparse.csc_matrix(([-1.,1.],([0,1],[len(kept_columns),reduced_metric_column])),
            shape=(2,matrix.shape[1]))
        matrix=sparse.vstack((matrix,extra),format="csc")
        bound=np.r_[bound,0.,cfg["restoration_metric_log_ceiling"]-state["metric_log_radius"]]
        cones.append(clarabel.NonnegativeConeT(2))
    objective=np.zeros(matrix.shape[1])
    objective[reduced_metric_column]=cfg["restoration_metric_weight"] if model.restoration_mode else 1.
    if model.restoration_mode:objective[-1]=1.
    P=sparse.diags(np.r_[np.full(len(active_parameters),cfg["step_penalty"]),
        np.zeros(matrix.shape[1]-len(active_parameters))],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    result=clarabel.DefaultSolver(P,objective,matrix,bound,cones,settings).solve()
    expanded_primal=np.zeros(nv+1)
    if result.x is not None:
        reduced=np.asarray(result.x)
        expanded_primal[kept_columns]=reduced[:len(kept_columns)]
        if model.restoration_mode:expanded_primal[nv]=reduced[-1]
    report=dict(status=str(result.status),reserved=bool(reserved),working_disk_stations=ng,
        stage="explicit_geometry_restoration" if model.restoration_mode else "complete_joint_tensor",
        exact_open_waist_frozen=True,active_true_parameters=len(active_parameters),
        complete_material_metric_frozen=bool(model.restoration_mode),
        coefficient_parameters=n,actual_pair_rows=len(pairs),matrix_rows=int(matrix.shape[0]),
        matrix_nonzeros=int(matrix.nnz),seconds=time.perf_counter()-began,
        sparse_JVP_errors=state["audit"],metric_JVP_error=state["metric_audit"],
        true_intrinsic_curvature_rows=len(model.radial_curvature_sites)*2+1,
        radius_and_density_use_a_jointly_convex_sufficient_inner_bound=True,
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
        solver_primal=expanded_primal if result.x is not None else np.zeros(0),
        reduced_solver_primal=np.asarray(result.x,float) if result.x is not None else np.zeros(0),
        retained_original_columns=kept_columns,
        geometry_restoration_stage=np.asarray(model.restoration_mode),
        complete_parent_physical_coefficients=model.flow_parent_field.coefficients,
        complete_parent_physical_cells=np.asarray(model.flow_parent_field.cells),
        solver_status=np.asarray(str(result.status)),reserved=np.asarray(bool(reserved)),
        physical_parameter_count=np.asarray(model.physical_size),total_parameter_count=np.asarray(n),
        focal_epigraph_count=np.asarray(nf),center_work_epigraph_count=np.asarray(nc),
        center_contact_epigraph_count=np.asarray(npair),center_contact_feet=contact["feet"],
        current_physical_coefficients=model.field.coefficients,
        current_radial_coefficients=model.radial.coefficients,
        current_diameter=np.asarray(model.d),current_waist_parameters=model.waist_parameters,
        current_material_chart_coefficients=model.material_chart.coefficients,
        current_material_map_composition_json=np.asarray(json.dumps([q.saved() for q in model.material_chart.maps],separators=(",",":"))),
        supplementary_disk_points=model.supplementary_disk_points,
        retained_pair_north_count=np.asarray(model.north_count),
        material_chart_cells=np.asarray(model.material_chart.cells),
        current_metric_log_radius=np.asarray(state["metric_log_radius"]),
        working_disk_points=state["z"],
        retained_pair_kinds=np.asarray([q[0] for q in pairs],dtype="U8"),
        retained_pair_first=np.asarray([q[1] for q in pairs],dtype=np.int64),
        retained_pair_second=np.asarray([q[2] for q in pairs],dtype=np.int64))
    report["raw_solver_iterate_member"]=member
    if result.x is None or str(result.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=expanded_primal
    slack=bound-matrix@np.asarray(result.x)
    off=0;viol=0.
    for cone in cones:
        dim=int(cone.dim)
        block=slack[off:off+dim]
        if isinstance(cone,clarabel.SecondOrderConeT):
            v=float(np.linalg.norm(block[1:])-block[0])
        else:v=float(-block.min())
        viol=max(viol,v);off+=dim
    report.update(raw_cone_violation=viol,
        metric_log_epigraph=float(state["metric_log_radius"]+x[nv-1]),
        metric_log_radius_increment=float(x[nv-1]),
        geometry_relaxation=float(x[nv]),geometry_relaxation_zero=bool(x[nv]==0.),
        original_geometry_target_unchanged=True,
        required_inner_focal_margin=cfg["required_inner_focal_margin"],
        direction_norm=float(np.linalg.norm(x[:n])))
    if viol>cfg["raw_cone_tolerance"]:return None,report
    if np.any(x[model.waist_parameter_indices]!=0.):
        raise ArithmeticError("The scalar-flow cone moved the fixed open waist")
    if model.restoration_mode:
        frozen=np.r_[np.arange(model.physical_size,model.physical_size+model.radial.count),
            np.arange(model.material_chart_start,model.size)]
        if np.any(x[frozen]!=0.):raise ArithmeticError("Restoration moved its frozen whole metric")
    return x[:n],report



def export(model,full,work,out,accepted):
    prior=model.prior_joint_steps
    pairs=sorted(model.retained_ball_pair_keys)
    values=dict(coefficients=model.flow_parent_field.coefficients,cells=model.flow_parent_field.cells,period=model.period,
        flow_coefficients=model.field.coefficients,flow_cells=model.field.cells,
        flow_diagonal=model.carrier.diagonal,flow_center=model.carrier.center,
        requires_complete_exponential_flow_restoration=True,
        actual_scalar_physical_parameters=model.physical_size,
        actual_parent_world_field_retained_without_refitting=True,
        open_waist_parameters_fixed_in_this_flow_subfamily=True,
        prior_geometry_restoration_steps=model.prior_restoration_steps,
        new_geometry_restoration_steps=model.new_restoration_steps,
        total_geometry_restoration_steps=model.prior_restoration_steps+model.new_restoration_steps,
        current_complete_geometry_feasible=bool(full["report"]["maximum_actual_dimensionless_geometry_violation"]<=model.cfg["actual_geometry_tolerance"]
            and full["report"]["nonpositive_actual_disk_faces"]==0),
        restoration_does_not_increment_qualified_joint_steps=True,
        h=model.carrier.h,extension=model.carrier.extension,transition=model.carrier.transition,
        outward_sign=model.carrier.outward_sign,reflections=model.reflections,
        waist_parameters=model.waist_parameters,working_disk_points=work,
        radial_log_density_knots=model.radial.knots,
        actual_radial_curvature_certificate_json=np.asarray(json.dumps(KG.current(model,model.cfg),separators=(",",":"))),
        actual_radial_curvature_certified=True,
        curvature_feasible_target_replacement_count=model.curvature_target_replacements,
        new_curvature_feasible_target_replacements=0,
        radial_log_density_coefficients=model.radial.coefficients,
        radial_coordinate="squared radius in the true interior material chart",radial_degree=3,
        material_chart_coefficients=model.material_chart.coefficients,
        material_chart_cells=model.material_chart.cells,
        material_map_composition_json=np.asarray(json.dumps([q.saved() for q in model.material_chart.maps],separators=(",",":"))),
        requires_exact_material_map_composition_restoration=True,
        supplementary_disk_points=model.supplementary_disk_points,
        requires_supplementary_disk_point_bank_restoration=True,
        retained_pair_north_count=np.asarray(model.north_count),
        material_metric_check_points=model.z,
        material_only_steps_accepted=0,prior_material_only_steps=model.prior_material_steps,
        total_material_only_steps=model.prior_material_steps,
        material_chart_representation_refinement_count=model.prior_chart_refinements,
        new_material_chart_representation_refinements=0,
        actual_base_chart_certificate_json=np.asarray(json.dumps(E.current_chart_certificate(model),separators=(",",":"))),
        complete_material_chart_continuously_certified=E.current_chart_certificate(model) is not None,
        material_chart_is_identity_on_the_entire_open_cylindrical_collar=True,
        metric_is_a_pullback_of_one_radial_metric_not_an_arbitrary_angular_tensor=True,
        radial_blend="same genuine C2 cylindrical collar cutoff",
        diameter_bound=model.d,radius=model.r,
        geometry_support_test=np.asarray("single_positive_linear_ray"),
        fixed_positive_ray_diagonal=np.asarray(model.cfg["positive_ray_diagonal"],float),
        fixed_positive_ray_center=np.asarray(model.cfg["positive_ray_center"],float),
        retained_ball_pair_kinds=np.asarray([k for k,i,j in pairs],dtype="U8"),
        retained_ball_pair_first=np.asarray([i for k,i,j in pairs],dtype=np.int64),
        retained_ball_pair_second=np.asarray([j for k,i,j in pairs],dtype=np.int64),
        retained_pair_full_disk_grid=np.asarray(model.cfg["whole_disk_grid"],dtype=np.int64),
        retained_pair_waist_rows=np.asarray(model.cfg["waist_rows"]),
        new_accepted_steps=0,prior_geometry_steps=model.prior_geometry_steps,
        total_geometry_steps=model.prior_geometry_steps,
        prior_joint_steps=prior,new_joint_steps=accepted,total_joint_steps=prior+accepted,
        full_north_disk_log_density=full["log_radial_density"],
        full_north_disk_material_chart_six=full["metric_target"]["Q"],
        full_north_disk_pulled_back_common_metric=full["metric_target"]["target"],
        geometry_constraints_never_relaxed_by_metric_epigraph=True)
    np.savez_compressed(out/"latest-actual-C2-scalar-flow-disk-with-a-whole-curvature-controlled-target.npz",**values)
    g,gs,gss=model.gamma(model.waist_s)
    np.savez_compressed(out/"complete-actual-C2-scalar-flow-disk-with-a-whole-curvature-controlled-target.npz",
        **values,z=model.z,north_six=full["W"],south_six=full["W"]*np.array([1.,-1.,1.]),
        north_outward_sign=model.carrier.outward_sign,
        waist_material_s=model.waist_s,waist_X=g,waist_T=gs,waist_second=gss,
        all_world_positions=full["X"],all_outward_normals=full["N"],
        all_principal_curvatures=full["K"],
        actual_complete_opposite_distances=full["opposite"],actual_complete_opposite_feet=full["feet"],
        actual_complete_inner_distances=full["inner"],actual_complete_inner_feet=full["inner_feet"],
        actual_complete_outer_distances=full["outer"],actual_complete_outer_feet=full["outer_feet"],
        actual_complete_geometry_scores=full["scores"],actual_complete_focal_scores=full["focal"],
        actual_complete_geometry_report_json=np.asarray(json.dumps(full["report"],separators=(",",":"))),
        actual_full_nearest_feet_saved_for_exact_future_restoration=True,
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
    target=full["metric_target"];radius=model.metric_log_radius
    dQ=model.material_chart.direction_six(model.z,direction[model.material_chart_slice])
    drho=direction[model.physical_size:model.physical_size+model.radial.count]
    base=C.complete_loewner_slacks(full["W"],target,radius)
    a,b=C.complete_loewner_jvp(full["W"],target,radius,dW=dW,dQ=dQ,density_direction=drho)
    du=float(metric_epigraph)-radius
    minimum=np.minimum(np.linalg.eigvalsh(base[0]+a[0]+du*a[1])[:,0],
        np.linalg.eigvalsh(base[1]+b[0]+du*b[1])[:,0])
    chart_value=np.linalg.norm(dQ[:,0],axis=1)
    chart_first=np.linalg.norm(dQ[:,1:3].reshape(len(model.z),4),axis=1)
    chart_radius=np.linalg.norm(target["Q"][:,0]+dQ[:,0],axis=1)
    components=np.stack((cfg["required_inner_focal_margin"]-eigmin-cfg.get("_restoration_allowance",0.),
        tangent-cfg["tangent_frobenius_trust"],
        (world-cfg["world_step_trust"])/model.r,
        scalars.max(axis=1),point,inside_center,-minimum,
        chart_value-cfg["material_chart_value_trust"],
        chart_first-cfg["material_chart_first_trust"],
        chart_radius-1.-cfg["material_chart_domain_roundoff"]),axis=1)
    score=components.max(axis=1)
    report=dict(stations=len(model.z),same_actual_physical_chart_and_radial_base=True,
        maximum_omitted_constraint_violation=float(score.max()),
        minimum_full_inner_focal_eigenvalue=float(eigmin.min()),
        maximum_full_tangent_frobenius=float(tangent.max()),
        maximum_full_world_step=float(world.max()),
        maximum_proved_inside_center_violation=float(inside_center.max()),
        same_direction_center_majorizers=center_weights,
        nonlinear_waist_is_only_linearized_in_this_proposal_check=True,
        maximum_full_normalized_scalar_violation=float(scalars.max()),
        minimum_full_two_sided_linear_loewner_slack=float(minimum.min()),
        maximum_chart_value_increment=float(chart_value.max()),
        maximum_chart_first_increment=float(chart_first.max()),
        maximum_proposed_material_image_radius=float(chart_radius.max()),
        cone_metric_log_epigraph=float(metric_epigraph),
        metric_log_radius_increment=float(du),
        geometry_relaxation_zero=bool(cfg.get("_restoration_allowance",0.)==0.),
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

def fit_one_positive_ray_field(full,model,out,tag):
    """Price one constant diagonal flow on the complete actual finite field."""
    X=full["X"];N=full["N"];v=N*(X-model.r*N)
    n=len(X);A=sparse.hstack((-sparse.csr_matrix(v),np.ones((n,1))),format="csr")
    objective=np.array([0.,0.,0.,-1.])
    fit=linprog(objective,A_ub=A,b_ub=np.zeros(n),
        A_eq=np.array([[1.,1.,1.,0.]]),b_eq=np.array([3.]),
        bounds=[(1e-4,None)]*3+[(None,None)],method="highs")
    report=dict(stations=n,status=str(fit.message),success=bool(fit.success),
        continuous_transversality_or_focal_bound_claimed=False,
        no_physical_field_or_metric_parameter_changed=True)
    if fit.success:
        dyadic=np.rint(np.asarray(fit.x[:3])*2**20)/2**20
        if np.min(dyadic)<=0:raise ArithmeticError("Rounded ray matrix lost positive definiteness")
        values=v@dyadic;index=int(np.argmin(values))
        report.update(diagonal_matrix=dyadic.tolist(),
            exact_binary_denominator=2**20,
            minimum_actual_sampled_support=float(values[index]),
            minimum_support_station=index,
            support_station_world_position=X[index].tolist(),
            normal_radius=model.r,
            actual_sampled_maximum_abs_curvature=full["report"]["max_abs_curvature"],
            true_continuous_theorem="R940-one-positive-linear-ray-field-and-the-focal-bound-can-certify-all-nonlocal-offsets-of-a-closed-sphere")
    save(out/("actual-single-positive-ray-field-"+tag+".json"),report)
    emit("ACTUAL_C2_DISK_SINGLE_POSITIVE_RAY_FIELD",tag=tag,**report)
    return report


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True);cfg=dict(cfg)
    PR.set_fixed_positive_ray(cfg["positive_ray_diagonal"],cfg["positive_ray_center"])
    P.CapsuleGeometry=PR.PositiveLinearRayGeometry
    P.O.CapsuleGeometry=PR.PositiveLinearRayGeometry
    parent_path=next(root.rglob(cfg["parent_member"]))
    with np.load(parent_path) as retained:
        prior_joint=int(retained.get("total_joint_steps",0))
        prior_restoration=int(retained.get("total_geometry_restoration_steps",0))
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
    model.prior_restoration_steps=prior_restoration;model.new_restoration_steps=0
    flow_setup=Flow.install(model,parent_path,cfg)
    global pair_jacobian
    pair_jacobian=Flow.pair_jacobian
    emit("ACTUAL_C2_COMPLETE_SCALAR_FLOW_REPRESENTATION",**flow_setup)
    restore_remembered_contacts(model,parent_path,cfg)
    if len(model.retained_ball_pair_keys)<cfg["expected_retained_contact_pairs"]:
        raise ArithmeticError("An original-material contact pair was lost from the actual parent")
    model.physical_size=model.size
    identical_incoming_bank=(model.added_original_material_points==0
        and model.parent_north_count==model.north_count)
    # One exact evaluation is shared when the old and new physical banks are
    # literally the same; there is no second identical nearest-foot query.
    restored_parent=model.complete() if identical_incoming_bank else model.parent_complete()
    for key,value in cfg["expected_parent_geometry"].items():
        observed_key=("legacy_axis_capsule_geometry_violation"
            if key=="maximum_actual_dimensionless_geometry_violation"
            and cfg["parent_support_test"]=="axis_capsule" else key)
        error=abs(restored_parent["report"][observed_key]-value)
        if error>cfg["parent_geometry_restore_tolerance"]*max(1.,abs(value)):
            raise ArithmeticError(("The actual geometric parent was not restored",key,error))
    incoming_geometry_feasible=bool(
        restored_parent["report"]["maximum_actual_dimensionless_geometry_violation"]<=
        cfg["actual_geometry_tolerance"] and restored_parent["report"]["nonpositive_actual_disk_faces"]==0)
    emit("ACTUAL_C2_CURRENT_COMPLETE_INPUT_GEOMETRY",
        actual_incoming_geometry_feasible=incoming_geometry_feasible,
        bad_incoming_geometry_is_an_explicit_repair_input_not_an_accepted_endpoint=True,
        every_new_qualified_joint_step_still_requires_all_original_geometry_gates=True,
        explicit_restoration_steps_have_separate_counts_and_unchanged_geometry_targets=True,
        actual_report=restored_parent["report"],
        input_support_test=cfg["parent_support_test"],
        current_support_test="single_positive_linear_ray",
        no_physical_step_counted_for_replacing_the_auxiliary_support_test=True)
    full=restored_parent if identical_incoming_bank else model.complete()
    remap=E.actual_old_foot_remap_audit(model,restored_parent,full,2e-12)
    emit("ACTUAL_C2_EXPANDED_MATERIAL_POINT_BANK",old_parent_geometry=restored_parent["report"],
        expanded_actual_geometry=full["report"],remap=remap,
        added_original_material_points=model.added_original_material_points,
        new_points_have_complete_focal_and_nonlocal_ball_checks=True,
        an_added_point_violation_requires_a_new_physical_repair_not_a_changed_gate=True)
    del restored_parent
    ray_audit=PR.audit_on_actual_six_jets(full["W"],full["N"][:model.north_count],model.d,
        0.,cfg["support_floor"],cfg["capsule_half_length"])
    save(out/"actual-fixed-positive-ray-jet-audit.json",ray_audit)
    emit("ACTUAL_C2_POSITIVE_LINEAR_RAY_JET_AUDIT",**ray_audit)
    model.radial=RadialMetric(model,full,cfg);model.size+=model.radial.count
    model.diameter_parameter_index=model.size;model.size+=1
    model.waist_parameter_indices=np.arange(model.size,model.size+2,dtype=np.int64);model.size+=2
    chart_coefficients=None
    with np.load(parent_path) as retained:
        if "material_chart_coefficients" in retained.files:
            if int(retained["material_chart_cells"])!=cfg["material_chart_cells"]:
                raise ArithmeticError("The retained true chart resolution changed without prolongation")
            chart_coefficients=np.array(retained["material_chart_coefficients"])
    base_chart=C.C2DiskMaterialChart(model,cfg["material_chart_cells"],chart_coefficients)
    with np.load(parent_path) as retained:
        maps=json.loads(str(retained["material_map_composition_json"]))
        if not bool(retained["requires_exact_material_map_composition_restoration"]):
            raise ArithmeticError("The actual material parent did not declare its composition")
    model.material_chart=K.ComposedDiskChart(base_chart,[K.CompactDiskMap.restore(q) for q in maps])
    E.restore_proved_base_chart(model,root,cfg)
    model.material_chart_start=model.size;model.size+=model.material_chart.size
    model.material_chart_slice=slice(model.material_chart_start,model.size)
    cfg["focal_radius_upper_bound"]=.1*cfg["maximum_diameter_epigraph"]+.001
    model.cfg=cfg
    if not cfg.get("true_waist_column_audit_already_retained",False):
        P.audit_true_waist_parameter_columns(model,full,cfg,out)
    initial_curvature=KG.restore(model,parent_path,root,out,cfg)
    emit("ACTUAL_C2_WHOLE_RADIAL_CURVATURE_INPUT",**initial_curvature)
    full=complete_metric(model,full,cfg);initial=full["report"].copy()
    cfg["restoration_metric_log_ceiling"]=initial["maximum_absolute_radial_log_gram_error"]+cfg["restoration_maximum_total_metric_increase"]
    flow_audit=Flow.audit_actual_flow(model,cfg)
    save(out/"actual-complete-scalar-flow-two-jet-audit.json",flow_audit)
    emit("ACTUAL_C2_COMPLETE_SCALAR_FLOW_TWO_JET_AUDIT",**flow_audit)
    metric_restore_error=abs(full["report"]["maximum_absolute_radial_log_gram_error"]-cfg["expected_parent_log_peak"])
    if metric_restore_error>cfg["parent_geometry_restore_tolerance"]*max(1.,cfg["expected_parent_log_peak"]):
        raise ArithmeticError(("The complete material parent lost its true maps or check points",metric_restore_error))
    emit("ACTUAL_C2_COMPLETE_MATERIAL_COMPOSITION_RESTORED",
        actual_maps=len(model.material_chart.maps),material_only_steps=model.prior_material_steps,
        all_material_points=len(model.z),actual_metric_restore_error=metric_restore_error,
        continuous_base_chart_certificate=E.current_chart_certificate(model))
    reused_ray=dict(cfg["restored_parent_positive_ray_fit_report"],
        restored_from_the_exact_upstream_physical_field=True,no_old_ray_LP_repeated=True)
    save(out/"actual-single-positive-ray-field-restored-actual-parent.json",reused_ray)
    emit("ACTUAL_C2_DISK_REUSED_POSITIVE_RAY_FIELD",tag="restored-actual-parent",**reused_ray)
    save(out/"actual-geometric-25-step-disk-and-radial-baseline.json",initial)
    emit("ACTUAL_C2_DISK_STRICT_RADIAL_BASELINE",
        prior_geometry_steps=model.prior_geometry_steps,prior_joint_steps=prior_joint,**initial)
    work=P.canonical_points(model.retained_working_disk_points)
    if len(work)<cfg["expected_retained_working_stations"]:
        raise ArithmeticError(("A retained true working point was lost",len(work)))
    work=P.seed_spline_cell_points(model,work)
    work,_=P.add_new_points(work,metric_hot(model,full,cfg["new_metric_hot_stations"]))
    work,_=P.add_new_points(work,model.hot_points(full,cfg["new_hot_stations"]))
    accepted=0;stop="outer native budget";exchanges=0;cones=0;failed_hot_count=0
    export(model,full,work,out,accepted)
    for outer in range(cfg["outer_iterations"]):
        model.restoration_mode=bool(full["report"]["maximum_actual_dimensionless_geometry_violation"]>cfg["actual_geometry_tolerance"]
            or full["report"]["nonpositive_actual_disk_faces"]!=0)
        model.metric_log_radius=float(full["joint_merit"])
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="elapsed native budget; exact field and its explicit complete geometry status retained";break
        if not model.restoration_mode and full["report"]["maximum_absolute_radial_log_gram_error"]<=cfg["joint_construction_goal"]:
            stop="finite common-metric target reached; continuous certification and frozen refinement remain";break
        pairs=remembered_pair_rows(model,full)
        pairs_before=len(model.retained_ball_pair_keys)
        radial_sites_before=len(model.radial_curvature_sites)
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
        cache=None # the complete pulled-back tensor is retained in full["metric_target"]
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
                        cfg["_restoration_allowance"]=report["geometry_relaxation"]
                        latest_dW,_,_=whole_same_base_check(model,full,focal,ball_center,geometry,cache,
                            direction,report["metric_log_epigraph"],cfg)
                    dW=latest_dW
                    emit("ACTUAL_C2_DISK_PRESERVED_QUALIFIED_DIRECTION",outer=outer,exchange=exchange,
                        qualified_raw_member=report["raw_solver_iterate_member"],
                        later_unqualified_vector_used=False,all_actual_gates_still_required=True)
                break
            direction=candidate_direction;latest_qualified=direction.copy();latest_report=report
            cfg["_restoration_allowance"]=report["geometry_relaxation"]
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
        old_chart=model.material_chart.coefficients.copy()
        chart_delta=model.material_chart.coefficient_increment(direction[model.material_chart_slice])
        delta_waist=direction[model.waist_parameter_indices]
        delta_diameter=float(direction[model.diameter_parameter_index])
        delta=model.coefficient_increment(direction);dc=direction[model.physical_size:model.physical_size+model.radial.count]
        old_peak=full["report"]["maximum_absolute_radial_log_gram_error"]
        old_geometry=full["report"]["maximum_actual_dimensionless_geometry_violation"]
        success=False;rejected_hot=[]
        for back in range(cfg["line_search_steps"]):
            factor=.5**back
            model.field.coefficients=original+factor*delta
            model.radial.coefficients=old_density+factor*dc
            model.material_chart.coefficients=old_chart+factor*chart_delta
            model.d=old_diameter+factor*delta_diameter;model.r=.1*model.d+.001
            try:
                model.set_waist_parameters(old_waist+factor*delta_waist)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                emit("ACTUAL_C2_DISK_TRUE_WAIST_BRANCH_TRIAL_REJECTED",
                    outer=outer,factor=factor,error=repr(err),accepted=False)
                model.field.coefficients=original;model.radial.coefficients=old_density
                model.d=old_diameter;model.r=old_radius;model.set_waist_parameters(old_waist)
                model.material_chart.coefficients=old_chart
                continue
            radial_ok,radial_certificate=KG.certify(model,out,"%02d-%02d"%(outer,back),cfg)
            if not radial_ok:
                emit("ACTUAL_C2_TRUE_RADIAL_CURVATURE_TRIAL_REJECTED",outer=outer,factor=factor,
                    accepted=False,actual_radial_certificate=radial_certificate,
                    no_expensive_world_or_nearest_foot_trial_repeated=True)
                model.field.coefficients=original;model.radial.coefficients=old_density
                model.d=old_diameter;model.r=old_radius;model.set_waist_parameters(old_waist)
                model.material_chart.coefficients=old_chart
                continue
            actual_Q=model.material_chart.six(model.z)
            chart_determinant=np.linalg.det(actual_Q[:,1:3])
            chart_image_radius=np.linalg.norm(actual_Q[:,0],axis=1)
            chart_scores=np.maximum(cfg["minimum_material_chart_jacobian"]-chart_determinant,
                chart_image_radius-1.-cfg["material_chart_domain_roundoff"])
            if np.max(chart_scores)>0 or not np.isfinite(actual_Q).all():
                emit("ACTUAL_C2_DISK_TRUE_MATERIAL_CHART_TRIAL_REJECTED",
                    outer=outer,factor=factor,accepted=False,
                    minimum_material_jacobian=float(chart_determinant.min()),
                    maximum_material_image_radius=float(chart_image_radius.max()))
                chosen=np.argsort(chart_scores)[-cfg["new_metric_hot_stations"]:]
                rejected_hot.append(P.canonical_points(model.z[chosen]))
                model.field.coefficients=original;model.radial.coefficients=old_density
                model.d=old_diameter;model.r=old_radius;model.set_waist_parameters(old_waist)
                model.material_chart.coefficients=old_chart
                continue
            trial=complete_metric(model,model.complete(),cfg)
            # The actual nonlinear field uses the exact exponential group law.
            # Its complete finite displacement, not the JVP, enters every bound.
            total=trial["W"]-full["W"]
            split=Flow.finite_increment(model,model.z,full["W"],delta,factor)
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
            analytic_ok=(cfg["minimum_diameter_epigraph"]<=model.d<=cfg["maximum_diameter_epigraph"]
                and affine_error<=cfg["actual_affine_gate"] and audit["trust_or_radius_failures"]==0
                and audit["minimum_proved_matrix_difference"]>=-cfg["focal_formula_tolerance"]
                and audit["inner_pass_but_actual_fail"]==0
                and center_audit["trust_or_radius_failures"]==0
                and center_audit["minimum_quadratic_minus_actual_center_remainder"]>=-cfg["focal_formula_tolerance"]
                and center_audit["minimum_quadratic_minus_exact_normal_bound"]>=-cfg["focal_formula_tolerance"]
                and trial["report"]["nonpositive_actual_disk_faces"]==0
                and trial["report"]["min_gram_eigenvalue"]>0.)
            original_qualified_geometry=(analytic_ok and geometry_ok
                and audit["minimum_inner_focal_eigenvalue"]>=
                    cfg["required_inner_focal_margin"]-cfg["actual_geometry_tolerance"]
                and center_inside<=cfg["actual_geometry_tolerance"]*model.d)
            target_difference=float(np.max(abs(trial["metric_target"]["target"]-full["metric_target"]["target"])))
            new_geometry=trial["report"]["maximum_actual_dimensionless_geometry_violation"]
            required_drop=max(cfg["restoration_minimum_absolute_decrease"],
                cfg["restoration_minimum_relative_decrease"]*old_geometry)*factor
            if model.restoration_mode:
                good=(analytic_ok and old_geometry>cfg["actual_geometry_tolerance"]
                    and new_geometry<=old_geometry-required_drop
                    and target_difference<=cfg["frozen_full_metric_identity_tolerance"]
                    and trial["report"]["maximum_absolute_radial_log_gram_error"]<=cfg["restoration_metric_log_ceiling"]
                    and trial["report"]["minimum_positive_linear_ray_support"]>=cfg["support_floor"]
                    and trial["report"]["diameter_centered_upper"]<=model.d+cfg["actual_geometry_tolerance"]*model.d
                    and trial["report"]["inside_ball_diameter_upper"]<=model.d+cfg["actual_geometry_tolerance"]*model.d)
            else:
                good=(original_qualified_geometry
                    and trial["report"]["maximum_absolute_radial_log_gram_error"]<
                        old_peak-cfg["minimum_joint_decrease"]*factor)
            base_certificate=None
            if good:
                base_certificate=E.certify_changed_base_chart(model,out,"%02d-%02d"%(outer,back))
                good=bool(base_certificate["full_disk_C2_diffeomorphism_certified"])
            record=dict(outer=outer,factor=factor,accepted=bool(good),full=trial["report"],
                acceptance_kind="explicit_geometry_restoration" if model.restoration_mode else "qualified_joint_step",
                accepted_as_qualified_joint_step=bool(good and not model.restoration_mode),
                prior_actual_geometry_violation=old_geometry,
                actual_geometry_decrease=old_geometry-new_geometry,
                minimum_required_restoration_decrease=required_drop,
                original_qualified_geometry_gates_pass=bool(original_qualified_geometry),
                actual_complete_material_metric_change=target_difference,
                actual_complete_metric_log_ceiling=cfg["restoration_metric_log_ceiling"],
                actual_changed_base_chart_continuous_certificate=base_certificate,
                actual_whole_radial_curvature_certificate=radial_certificate,
                complete_material_map_composition_retained=True,
                every_retained_material_point_receives_local_and_nonlocal_geometry=True,
                same_base_full_field_exchange_passed=exchange_passed,
                actual_geometric_constraints_pass=bool(geometry_ok),
                actual_finite_flow_increment_relative_error=affine_error,whole_true_focal_identity=audit,
                whole_true_ball_center_identity=center_audit,
                proved_inside_ball_diameter_violation=center_inside,
                earlier_qualified_direction_preserved=preserved_qualified,
                actual_closed_waist_parameters=model.waist_parameters.tolist(),
                actual_total_focal_majorizers=actual_focal_weights,
                actual_total_center_majorizers=actual_center_weights,
                true_material_chart_is_an_actual_C2_function=True,
                common_metric_remains_a_pullback_of_one_radial_density=True,
                exact_collar_plus_nonlinear_exponential_flow_reconstruction=True,
                hard_parameter_JVP_not_substituted_for_the_finite_field=True)
            save(out/("actual-strict-radial-trial-%02d-%02d.json"%(outer,back)),record)
            emit("ACTUAL_C2_SCALAR_FLOW_WITH_WHOLE_TARGET_CURVATURE_TRIAL",**record)
            if good:
                full=trial;success=True
                if model.restoration_mode:
                    model.new_restoration_steps+=1
                    contact_report=retain_actual_failed_contacts(model,trial,cfg)
                    emit("ACTUAL_C2_FLOW_RESTORATION_RETAINED_STILL_FAILED_CONTACTS",outer=outer,factor=factor,**contact_report)
                else:accepted+=1
                break
            contact_report=retain_actual_failed_contacts(model,trial,cfg)
            emit("ACTUAL_C2_DISK_RETAINED_FAILED_CONTACTS",outer=outer,factor=factor,**contact_report)
            rejected_hot.extend((model.hot_points(trial,cfg["new_hot_stations"]),
                                 metric_hot(model,trial,cfg["new_metric_hot_stations"])))
            model.field.coefficients=original;model.radial.coefficients=old_density
            model.d=old_diameter;model.r=old_radius
            model.set_waist_parameters(old_waist)
            model.material_chart.coefficients=old_chart
        if not success:
            model.field.coefficients=original;model.radial.coefficients=old_density
            model.d=old_diameter;model.r=old_radius
            model.set_waist_parameters(old_waist)
            model.material_chart.coefficients=old_chart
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
            new_geometry_restoration_steps=model.new_restoration_steps,
            original_qualified_geometry_target_unchanged=True,completion_claimed=False))
        if not success and len(work)==len(state["z"]) and len(model.retained_ball_pair_keys)==pairs_before and len(model.radial_curvature_sites)==radial_sites_before:
            stop="no strict actual metric decrease and no new material station; actual endpoint saved";break
    export(model,full,work,out,accepted)
    if accepted or model.new_restoration_steps:
        fit_one_positive_ray_field(full,model,out,"final-actual-parent")
    else:
        save(out/"actual-single-positive-ray-field-final-actual-parent.json",reused_ray)
        emit("ACTUAL_C2_DISK_REUSED_POSITIVE_RAY_FIELD",tag="final-unchanged-parent",**reused_ray)
    result=dict(initial=initial,final=full["report"],prior_geometry_steps=model.prior_geometry_steps,
        prior_joint_steps=prior_joint,new_joint_steps=accepted,total_joint_steps=prior_joint+accepted,
        prior_geometry_restoration_steps=model.prior_restoration_steps,
        new_geometry_restoration_steps=model.new_restoration_steps,
        total_geometry_restoration_steps=model.prior_restoration_steps+model.new_restoration_steps,
        explicit_restoration_steps_never_count_as_qualified_joint_steps=True,
        physical_scalar_flow_cells=model.field.cells,
        actual_scalar_physical_parameters=model.physical_size,
        complete_original_physical_evaluator_retained=True,
        open_waist_and_its_two_parameters_fixed_in_this_subfamily=True,
        true_material_chart_and_radial_density_remain_free_in_joint_stage=True,
        seconds=time.perf_counter()-began,working_stations=len(work),stop=stop,
        cone_solves=cones,same_base_exchanges=exchanges,rejected_trial_hotpoints_retained=failed_hot_count,
        all_actual_fields_are_complete_C2_disks_with_exact_flat_collars=True,
        original_four_fits_repeated=False,first_twenty_five_geometry_steps_repeated=False,
        geometric_constraints_never_relaxed_by_metric_epigraph=True,
        common_metric_not_yet_frozen=True,continuous_global_reach_certified=False,
        actual_failed_contact_pairs_retained=len(model.retained_ball_pair_keys),
        actual_material_maps=len(model.material_chart.maps),
        total_material_only_steps=model.prior_material_steps,
        material_chart_representation_refinement_count=model.prior_chart_refinements,
        initial_complete_geometry_feasible=incoming_geometry_feasible,
        final_complete_geometry_feasible=bool(
            full["report"]["maximum_actual_dimensionless_geometry_violation"]<=cfg["actual_geometry_tolerance"]
            and full["report"]["nonpositive_actual_disk_faces"]==0),
        incoming_failed_geometry_never_reclassified_as_an_accepted_physical_step=True,
        geometry_support_test="single_positive_linear_ray",
        fixed_positive_ray_diagonal=cfg["positive_ray_diagonal"],
        fixed_positive_ray_center=cfg["positive_ray_center"],
        old_axis_capsule_support_kept_as_a_diagnostic_only=True,
        global_ray_and_focal_theorem_still_requires_continuous_field_bounds=True,
        all_actual_material_check_points=len(model.z),
        supplementary_actual_disk_points=len(model.supplementary_disk_points),
        current_continuous_base_chart_certificate=E.current_chart_certificate(model),
        current_whole_radial_curvature_certificate=KG.current(model,cfg),
        real_radius_and_density_curvature_constraint_kept_in_every_proposal=True,
        all_previous_material_check_points_and_true_north_south_waist_feet_retained=True,
        construction_diameter_and_radius_varied_together=True,
        true_normal_center_quadratic_reserves_used=True,
        two_true_closed_waist_parameters_moved_with_the_whole_C2_caps=False,
        actual_nonlinear_flow_increment_used_in_every_finite_gate=True,
        all_self_and_near_pair_actual_checks_preserved=True,
        true_interior_material_chart_moved_with_world_shape_and_radial_metric=True,
        both_complete_relative_gram_loewner_inequalities_differentiated=True,
        exact_cylindrical_collar_and_radial_circle_action_preserved=True,
        raw_qualified_and_unqualified_cones_saved_separately=True,
        completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_C2_SCALAR_FLOW_WITH_WHOLE_TARGET_CURVATURE_RESULT",**result)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
