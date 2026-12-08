"""A stronger proved focal lower bound from the ACTUAL finite normal change.

The original positive-weight bound and every physical threshold remain
visible. This helper uses the full finite six-jet difference; it never
certifies a nonlinear parameter change from its tangent proposal.
"""
import numpy as np
from finite_focal_reserve import transform_six,matrix

def exact_normal_lower_bound(reserve,delta_F,delta_radius,old_report=None):
    if old_report is None:
        old_report=reserve.actual_step_report(delta_F,delta_radius)
    v=reserve.linear_fields(delta_F,delta_radius)
    A,b,D,dr=v["A"],v["b"],v["D"],v["dr"]
    n=reserve.n
    rotated=np.linalg.solve((np.eye(2)[None]+A).swapaxes(1,2),b[...,None])[...,0]
    square=np.sum(rotated*rotated,axis=1)
    length=np.sqrt(1+square)
    phi=square/(length*(length+1))
    normal_distance=np.sqrt(2*phi)
    tensor_norm=np.sqrt(np.sum(D*D*np.array([1.,2.,1.])[None,:,None],axis=(1,2)))
    new_radius=reserve.r+dr
    eta=abs(dr)*tensor_norm+new_radius*(reserve.k*phi+normal_distance*tensor_norm)
    positive_gram=np.einsum("nki,nkj->nij",A,A)+np.einsum("ni,nj->nij",b,b)
    linear=reserve.base+v["linear_pencil_increment"]
    lower=linear+positive_gram[:,None]-eta[:,None,None,None]*np.eye(2)[None,None]
    old_eta=np.sum(v["convex_quadratic_coordinates"]**2,axis=1)
    old_lower=linear-old_eta[:,None,None,None]*np.eye(2)[None,None]
    # Independent construction of the actual new matrices from actual jets.
    W=transform_six(reserve.F+np.asarray(delta_F,float),reserve.L)
    T=W[:,1:3];G=np.einsum("nic,njc->nij",T,T)
    cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
    if np.any(area<=0):raise ArithmeticError("The actual finite field collapsed")
    actual_normal=cross/area[:,None]
    Bnew=matrix(np.einsum("nsc,nc->ns",W[:,3:],actual_normal))
    actual=np.stack([G+new_radius[:,None,None]*Bnew,
                     G-new_radius[:,None,None]*Bnew],axis=1)
    tangent=np.linalg.norm(A.reshape(n,-1),axis=1)
    admissible=(tangent<=reserve.a0)&(new_radius>0)&(new_radius<=reserve.rmax)
    gap=np.linalg.eigvalsh(actual-lower)[...,0]
    improvement=np.linalg.eigvalsh(lower-old_lower)[...,0]
    minimum=np.linalg.eigvalsh(lower)[...,0]
    actual_minimum=np.linalg.eigvalsh(actual)[...,0]
    gap_min=float(np.min(gap[admissible],initial=np.inf))
    gain_min=float(np.min(improvement[admissible],initial=np.inf))
    if gap_min< -2e-10 or gain_min< -2e-10:
        raise ArithmeticError(("The proved exact-normal lower bound failed its independent matrix identity",
                               gap_min,gain_min))
    certified=admissible[:,None]&(minimum>=0)
    report=dict(old_report)
    report.update(
        original_positive_weight_minimum_inner_focal_eigenvalue=old_report["minimum_inner_focal_eigenvalue"],
        original_positive_weight_maximum_reserve=old_report["maximum_reserve"],
        minimum_inner_focal_eigenvalue=float(minimum.min()),
        minimum_proved_matrix_difference=gap_min,
        minimum_matrix_improvement_over_original_positive_weight_bound=gain_min,
        minimum_actual_focal_eigenvalue=float(actual_minimum.min()),
        maximum_reserve=float(np.max(eta)),
        maximum_actual_normal_change=float(normal_distance.max()),
        maximum_preserved_positive_gram_increment=float(np.linalg.eigvalsh(positive_gram)[...,-1].max()),
        trust_or_radius_failures=int(np.sum(~admissible)),
        inner_pass_but_actual_fail=int(np.sum(certified&(actual_minimum< -2e-12))),
        finite_increment_lower_bound="actual normal remainder plus the exact positive Gram square",
        actual_full_jet_difference_used=True,
        tangent_radius_and_physical_thresholds_unchanged=True,
        old_positive_weight_bound_also_retained=True,
        whole_surface_reach_not_certified=True)
    return report,lower
