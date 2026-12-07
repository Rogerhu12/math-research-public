"""Two complete logarithmic matrix cones and true geometry for a joint surface.

At each actual material site, minimize tau subject to
-tau I <= log(H^{-1/2} G H^{-1/2}) + its full differential <= tau I.
The target H may vary. The existing exact log differential includes both
inverse-root derivatives, the physical Gram derivative, and repeated roots.
This is a local construction subproblem; nonlinear full-field acceptance is
mandatory and is deliberately outside this solver.
"""
import time
import numpy as np
from scipy import sparse
import clarabel
from joint_log_metric import JointRotationalMetric

def triplet(A):
    return np.stack([.5*(A[:,0,0]+A[:,1,1]),
                     .5*(A[:,0,0]-A[:,1,1]),A[:,0,1]],axis=1)

def from_symmetric_coordinates(A):
    return np.stack([.5*(A[:,0]+A[:,1]),.5*(A[:,0]-A[:,1]),
                     A[:,2]/np.sqrt(2.)],axis=1)

def direction(state,cfg):
    began=time.perf_counter()
    view=state.view;model=view.master;n=model.size;m=len(state.F)
    if state.phase!="metric":
        raise ArithmeticError("The matrix-cone step requires a geometrically feasible actual field")
    # Uniform weight makes recovery of each unweighted log differential exact,
    # including sites with zero aggregate area in another quadrature.
    metric=JointRotationalMetric(state.F,state.Y,model.radial,state.coeff,np.ones(m))
    h=triplet(metric.common.R)
    keep=np.flatnonzero(state.a>=-cfg["cone_geometry_slack_window"])
    jc=[];gc=[]
    e=np.zeros(n)
    for k in range(n):
        e[k]=1.
        dF,dY,da=view.variation(e)
        dr=metric.jvp(dF,dY,da)*np.sqrt(m)
        jc.append(sparse.csc_matrix(from_symmetric_coordinates(dr).reshape(-1,1)))
        gc.append(sparse.csc_matrix(state.inequality_jvp(e)[keep,None]))
        e[k]=0.
    J=sparse.hstack(jc,format="csc");A=sparse.hstack(gc,format="csc")
    del jc,gc
    norm=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()/(3*m))
    scale=np.minimum(cfg["cone_maximum_right_scale"],
                     1/np.maximum(norm,cfg["cone_column_floor"]))
    J=(J@sparse.diags(scale)).tocsc();A=(A@sparse.diags(scale)).tocsc()
    nonzero=np.asarray(abs(A).sum(axis=1)).ravel()>0
    if np.any(state.a[keep[~nonzero]]>cfg["actual_geometry_tolerance"]):
        raise ArithmeticError("A truly immobile geometric constraint is already violated")
    keep=keep[nonzero];A=A[nonzero].tocsc()
    if len(keep):
        gnorm=np.sqrt(np.asarray(A.power(2).sum(axis=1)).ravel())
        row_scale=1/np.maximum.reduce([gnorm,abs(state.a[keep]),
                                      np.full(len(keep),cfg["cone_geometry_row_floor"])])
    else:row_scale=np.zeros(0)
    ageo=(sparse.diags(row_scale)@A).tocsc()
    # The tiny absolute allowance only accommodates the inherited finite
    # geometry tolerance; original unscaled rows are checked below.
    bgeo=np.maximum(-cfg["linear_slack_fraction"]*state.a[keep],
                     .1*cfg["actual_geometry_tolerance"])*row_scale
    tau=sparse.csc_matrix((-np.ones(m),(np.arange(m)*3,np.zeros(m,int))),shape=(3*m,1))
    low=sparse.hstack([-J,tau],format="csc")
    high=sparse.hstack([J,tau],format="csc")
    geo=sparse.hstack([ageo,sparse.csc_matrix((len(keep),1))],format="csc")
    box=sparse.hstack([sparse.eye(n,format="csc"),sparse.csc_matrix((n,1))],format="csc")
    matrix=sparse.vstack([low,high,geo,box,-box],format="csc")
    rhs=np.r_[h.ravel(),-h.ravel(),bgeo,
              np.full(2*n,cfg["cone_scaled_parameter_box"])]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m)]
    if len(keep)+2*n:
        cones.append(clarabel.NonnegativeConeT(len(keep)+2*n))
    quadratic=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),0.],format="csc")
    objective=np.zeros(n+1);objective[-1]=1.
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=cfg["cone_tolerance"]
    settings.tol_gap_rel=cfg["cone_tolerance"]
    settings.tol_feas=cfg["cone_tolerance"]
    solved=clarabel.DefaultSolver(quadratic,objective,matrix,rhs,cones,settings).solve()
    info=dict(status=str(solved.status),actual_material_sites=m,parameters=n,
              geometry_rows=len(keep),log_matrix_nonzeros=int(J.nnz),
              geometry_nonzeros=int(A.nnz),right_scale_range=[float(scale.min()),float(scale.max())],
              raw_column_rms_range=[float(norm.min()),float(norm.max())],
              starting_maximum_absolute_log_eigenvalue=float(abs(metric.common.loge).max()),
              seconds=time.perf_counter()-began,
              target_inverse_root_and_log_both_differentiated=True)
    if solved.x is None or str(solved.status) not in ("Solved","AlmostSolved"):
        return None,info
    x=np.asarray(solved.x);d=scale*x[:-1];bound=float(x[-1])
    pred=h+(J@x[:-1]).reshape(m,3)
    deviation=np.linalg.norm(pred[:,1:],axis=1)
    violation=float(max(0.,np.max(abs(pred[:,0])+deviation-bound)))
    raw_geometry=state.a+state.inequality_jvp(d)
    maximum_geometry=float(max(0.,raw_geometry.max()))
    nonlinear_derivative=from_symmetric_coordinates(metric.jvp(*view.variation(d))*np.sqrt(m))
    multiplication_error=float(np.max(abs(nonlinear_derivative-(J@x[:-1]).reshape(m,3))))
    info.update(predicted_tau=bound,
                maximum_original_log_matrix_cone_violation=violation,
                maximum_all_original_linear_geometry_violation=maximum_geometry,
                parameter_box_violation=float(max(0,abs(x[:-1]).max()-cfg["cone_scaled_parameter_box"])),
                full_jacobian_column_multiplication_error=multiplication_error,
                seconds=time.perf_counter()-began)
    if violation>cfg["cone_raw_tolerance"] or multiplication_error>cfg["cone_raw_tolerance"]:
        raise ArithmeticError(("The original unscaled log matrix cone check failed",info))
    # All originally omitted slack rows are also audited. Shrink the actual
    # direction until they satisfy the same original linear tolerance.
    dg=state.inequality_jvp(d)
    rising=dg>0
    factor=1.
    if np.any(rising):
        factor=min(1.,float(np.min((cfg["actual_geometry_tolerance"]-state.a[rising])/dg[rising])))
        factor=max(0.,factor*.999999 if factor<1 else factor)
    info["additional_full_linear_geometry_factor"]=factor
    return d*factor,info
