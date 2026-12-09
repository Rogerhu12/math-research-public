"""A new exchanged linear proposal for one saved complete fine-world pair.

Only candidate generation changes. The original driver still reprices every
historical material foot, exact global map inverse, common SPD control,
target curvature, both physical focal signs, positive-flow support and D/r
before accepting a real fine-lattice world. Linear predictions are not
promoted to finite-step cone certificates.
"""
import hashlib,time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from finite_focal_reserve import FiniteFocalReserve
from actual_old_world_optimizer import matrices
from fixed_core_comparison_maps import coefficient_trust_vector
from actual_nested_world_columns import (
    comparison_jacobians,cardinal_hessian_control_rows,
    rescale_finite_radius_columns,prepare_actual_nested_direction)

def eigentriplet_rows(vectors):
    """Project the exact normalized symmetric triplet onto unit eigenvectors."""
    v=np.asarray(vectors);n=len(v)
    c=np.column_stack((np.ones(n),v[:,0]**2-v[:,1]**2,2*v[:,0]*v[:,1]))
    return sparse.csc_matrix((c.ravel(),
        (np.repeat(np.arange(n),3),np.arange(3*n))),shape=(n,3*n))

def proposal_selection(W,Q,white,r,D,orientation,ray,cfg):
    T=white@W[:,1:3];G=T@T.swapaxes(1,2)
    ev=np.linalg.eigvalsh(G)
    focal=FiniteFocalReserve(W,r,r,tangent_norm_bound=cfg["tangent_trust"],
        gamma=cfg["focal_gamma"],gamma_radius=cfg["focal_radius_gamma"])
    pv=np.linalg.eigvalsh(focal.base)[:,:,0]
    N=orientation*focal.normal
    support=np.sum(N*(W[:,0]-r*N)*ray,axis=1)
    values=(ev[:,1]-1,1-ev[:,0],-pv[:,0],-pv[:,1],
        2*np.linalg.norm(W[:,0],axis=1)/D-1,cfg["support_floor"]-support)
    amount=min(int(cfg.get("lp_rows_per_type",160)),len(W))
    selected=[]
    for value in values:
        selected.extend(np.argpartition(value,len(value)-amount)[-amount:].tolist())
    # One worst actual metric/geometry row in every occupied material bin
    # keeps the candidate global even when its largest residuals are localized.
    na=int(cfg.get("lp_angular_bins",24));nr=int(cfg.get("lp_radial_bins",16))
    q=Q[:,0];rho=np.sqrt(np.sum(q*q,axis=1))
    theta=np.mod(np.arctan2(q[:,1],q[:,0]),2*np.pi)
    bins=np.minimum((rho*nr).astype(int),nr-1)*na+np.minimum((theta*na/(2*np.pi)).astype(int),na-1)
    score=np.maximum.reduce(values)
    order=np.lexsort((score,bins))
    last=np.r_[np.flatnonzero(np.diff(bins[order])!=0),len(order)-1]
    selected.extend(order[last].tolist())
    return np.unique(np.asarray(selected,int))

def propose_true_joint_with_diameter(carrier,z,W,Q,model,white,world_ids,signs,nworld,
                       material_ids,nmaterial,material_cells,cutoff_s,
                       r,D,orientation,ray,old_error,cfg):
    began=time.perf_counter();full_count=len(z)
    selected=proposal_selection(W,Q,white,r,D,orientation,ray,cfg)
    z=z[selected];W=W[selected];Q=Q[selected];white=white[selected];n=len(z)
    original_ids=world_ids;original_signs=signs;original_nworld=nworld
    carrier,world_ids,signs,nworld,refinement,nested=prepare_actual_nested_direction(
        carrier,z,world_ids,signs,nworld,cfg)
    cfg=dict(cfg);cfg["world_control_cells"]=int(cfg["coarse_world_control_cells"])
    ng=model.nv;mstart=nworld;gstart=nworld+nmaterial;dindex=gstart+ng
    nv=dindex+1;eps=nv;geo=nv+1;absolute=nv+2;total=absolute+nv
    f,j,G,world_audit=matrices(carrier,z,W,np.arange(n),white,world_ids,signs,nworld,r,D,orientation,ray,cfg)
    f,j,dcolumn=rescale_finite_radius_columns(f,j,W,r,cfg)
    jm,jg,comparison_audit=comparison_jacobians(model,Q,white,material_ids,nmaterial,material_cells,cutoff_s,cfg)
    rows=[];rhs=[]
    def block(matrix,b):
        if matrix.shape[1]!=total:raise ArithmeticError("The new linear row width changed")
        rows.append(matrix.tocsc());rhs.append(np.asarray(b,float).ravel())
    def padded(parts,ep=None,gp=None):
        A=sparse.hstack(parts,format="csc");count=A.shape[0]
        if A.shape[1]!=nv:raise ArithmeticError("The true XYZ/Q/g/D column layout changed")
        e=sparse.csc_matrix((count,1)) if ep is None else sparse.csc_matrix(np.asarray(ep,float).reshape(count,1))
        g=sparse.csc_matrix((count,1)) if gp is None else sparse.csc_matrix(np.asarray(gp,float).reshape(count,1))
        return sparse.hstack((A,e,g,sparse.csc_matrix((count,nv))),format="csc")
    def physical_rows(A,d=None,ep=None,gp=None):
        count=A.shape[0]
        return padded((A,sparse.csc_matrix((count,nmaterial+ng)),
            sparse.csc_matrix((count,1)) if d is None else sparse.csc_matrix(np.asarray(d).reshape(count,1))),ep,gp)
    # The full generalized-eigenvalue derivative includes the physical,
    # complete comparison-map and common tensor columns at the same point.
    eigen,vectors=np.linalg.eigh(G)
    for which,side in ((0,-1),(1,1)):
        P=eigentriplet_rows(vectors[:,:,which]);lam=eigen[:,which]
        w=P@j["metric"];m=sparse.diags(lam)@(P@jm);g=sparse.diags(lam)@(P@jg)
        A=padded((side*w,-side*m,-side*g,sparse.csc_matrix((n,1))),ep=-np.ones(n))
        block(A,side*(1-lam))
    pe,pv=np.linalg.eigh(f.base)
    P=eigentriplet_rows(pv[:,:,:,0].reshape(2*n,2))
    focal_world=P@j["focal"];focal_d=np.asarray(P@dcolumn["focal"].reshape(6*n,1)).ravel()
    block(physical_rows(-focal_world,-focal_d,gp=-np.ones(2*n)),
        pe[:,:,0].ravel()-cfg["desired_focal_margin"])
    # The true diameter derivative is part of every support and point row.
    norm=np.linalg.norm(W[:,0],axis=1)
    if np.min(norm)<=0:raise ArithmeticError("A point-radius derivative has no direction")
    unit=W[:,0]/norm[:,None]
    P=sparse.csc_matrix((unit.ravel(),(np.repeat(np.arange(n),3),np.arange(3*n))),shape=(n,3*n))
    block(physical_rows(P@j["world"],-.5*np.ones(n),gp=-.5*D*np.ones(n)),D/2-norm)
    N=orientation*f.normal;support=np.sum(N*(W[:,0]-r*N)*ray,axis=1)
    dS=-.1*np.sum(N*N*ray,axis=1)
    block(physical_rows(-j["support"],-dS,gp=-np.ones(n)),support-cfg["support_floor"])
    # Component trust boxes imply the stated Euclidean vector bounds.
    for key,width,limit in (("world",3,cfg["world_trust"]),("tangent",6,cfg["tangent_trust"])):
        A=physical_rows(j[key]);b=np.full(A.shape[0],limit/np.sqrt(width))
        block(A,b);block(-A,b)
    hessian_report=None
    if cfg.get("world_Hessian_control_trust",0)>0:
        HC,hessian_report=cardinal_hessian_control_rows(world_ids,signs,nworld,cfg["world_control_cells"])
        A=physical_rows(HC);b=np.full(A.shape[0],cfg["world_Hessian_control_trust"]/np.sqrt(3))
        block(A,b);block(-A,b)
        hessian_report["component_box_implies_the_entire_raw_vector_Hessian_trust"]=True
    controls=model.controls();ce,cv=np.linalg.eigh(controls);P=eigentriplet_rows(cv[:,:,0])
    control_rows=-(P@model.control_map)
    block(padded((sparse.csc_matrix((model.count,nworld+nmaterial)),control_rows,
        sparse.csc_matrix((model.count,1)))),ce[:,0]-cfg["positive_control_floor"])
    radial=np.unique(np.r_[0.,np.linspace(1e-4,1.,cfg["curvature_radial_points"]),
        np.unique(model.knots),np.unique(model.base.density.model.knots)])
    radial=radial[(radial>=0)&(radial<=1)]
    K,JK,curvature_audit=model.curvature_jacobian(radial);nr=len(radial)
    bound=cfg["curvature_safety_factor"]/r**2;dK=np.full(nr,.2*cfg["curvature_safety_factor"]/r**3)
    for side in (-1,1):
        block(padded((sparse.csc_matrix((nr,nworld+nmaterial)),side*sparse.csc_matrix(JK),
            sparse.csc_matrix(dK[:,None]))),bound-side*K)
    trust_map=coefficient_trust_vector(material_ids,material_cells,cutoff_s,cfg["material_trust"])
    trust=np.r_[np.full(nworld,cfg["coefficient_trust"]),trust_map,
        np.full(ng,cfg["metric_parameter_trust"]),cfg["diameter_step_trust"]]
    if np.any(trust<=0):raise ArithmeticError("An actual variable lacks positive trust")
    # A tiny normalized L1 cost chooses smaller changes among equal predictions.
    B=sparse.eye(nv,format="csc")
    block(sparse.hstack((B,sparse.csc_matrix((nv,2)),-B),format="csc"),np.zeros(nv))
    block(sparse.hstack((-B,sparse.csc_matrix((nv,2)),-B),format="csc"),np.zeros(nv))
    bounds=[(-float(v),float(v)) for v in trust]
    bounds[dindex]=(max(-float(trust[-1]),cfg["minimum_diameter_bound"]-D),0.)
    bounds.extend([(0.,None),(0.,float(cfg["maximum_focal_epigraph"]))])
    bounds.extend([(0.,float(v)) for v in trust])
    objective=np.zeros(total);objective[eps]=1.;objective[geo]=cfg["geometry_objective_weight"]
    objective[dindex]=cfg.get("diameter_objective_weight",.1)
    objective[absolute:]=cfg.get("lp_normalized_l1_weight",1e-7)/trust
    A=sparse.vstack(rows,format="csc");b=np.concatenate(rhs)
    scales=np.r_[trust,max(old_error,1e-3),
        max(cfg["desired_focal_margin"],cfg["maximum_focal_epigraph"],1e-3),trust]
    scaled_bounds=[(None if lo is None else lo/s,None if hi is None else hi/s)
        for (lo,hi),s in zip(bounds,scales)]
    answer=linprog(objective*scales,A_ub=A@sparse.diags(scales,format="csc"),
        b_ub=b,bounds=scaled_bounds,method="highs",options={
        "time_limit":float(cfg.get("maximum_linear_proposal_seconds",120)),
        "dual_feasibility_tolerance":1e-8,"primal_feasibility_tolerance":1e-8})
    report=dict(status=str(answer.message),solver_status=int(answer.status),solver_iterations=int(answer.nit or 0),
        incoming_selected_working_points=full_count,new_linear_working_points=n,
        new_linear_working_indices=selected.tolist(),new_linear_rows=A.shape[0],new_linear_nonzeros=A.nnz,
        actual_nested_physical_direction=nested,actual_world_column_audit=world_audit,
        full_radial_curvature_column_audit=curvature_audit,**comparison_audit,
        whole_raw_increment_Hessian_controls=hessian_report,
        coefficient_variables_scaled_by_their_actual_trust_and_unscaled_before_validation=True,
        no_finite_cone_proof_claimed_for_linear_predictions=True,
        original_complete_nonlinear_fine_world_acceptance_gates_retained=True,
        current_diameter_bound=D,current_normal_radius=r,world_variables=nworld,
        actual_original_world_variables=original_nworld,material_variables=nmaterial,global_radial_metric_variables=ng,
        proposal_seconds=time.perf_counter()-began,no_solver_optimality_claimed=True)
    if answer.x is None:return None,report
    x=np.asarray(answer.x)*scales
    if not np.all(np.isfinite(x)):return None,report
    violation=float(np.max(A@x-b,initial=0.))
    for value,(lower,upper) in zip(x,bounds):
        if lower is not None:violation=max(violation,float(lower-value))
        if upper is not None:violation=max(violation,float(value-upper))
    report.update(raw_linear_violation=violation,complete_relative_Gram_epigraph=float(x[eps]),
        geometry_relaxation_epigraph=float(x[geo]),normalized_L1_increment=float(np.sum(abs(x[:nv])/trust)))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    coefficients=np.where(world_ids>=0,x[np.maximum(world_ids,0)]*signs,0.)
    fine=np.asarray(refinement@coefficients);active=original_ids>=0
    physical=np.zeros(original_nworld);physical[original_ids[active]]=fine[active]/original_signs[active]
    return dict(world=physical,material=x[mstart:gstart],metric=x[gstart:dindex],diameter=float(x[dindex])),report
