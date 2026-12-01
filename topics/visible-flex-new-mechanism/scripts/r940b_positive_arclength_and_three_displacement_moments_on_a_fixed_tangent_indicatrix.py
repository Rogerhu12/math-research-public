"""Positive arclength densities for a measured spatial tangent indicatrix with fixed collar germs and curvature reserve."""
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def background(l,turn,free,radius,strict):
    core=.09*l
    if strict:core=np.maximum(core,1.006*radius*turn)
    return (1.-free)*l+free*core


def smooth(u):
    x=np.clip(u,0.,1.);return x**3*(10.+x*(-15.+6.*x))


@measured('B1_positive_tangent_indicatrix_speed_and_exact_vector_moments_on_one_measured_quadrature_rule')
def density(T,quad,old_speed,turn_speed,free,displacement,target_length,radius,strict_curvature,features=None):
    """Use one positive quadrature. A missed convex target or an actual unresolved rank is reported explicitly."""
    T,quad,old_speed,turn_speed,free=map(np.asarray,(T,quad,old_speed,turn_speed,free))
    if np.min(quad)<=0. or np.min(old_speed)<=0. or np.any((free<0.)|(free>1.)):
        raise ValueError('invalid quadrature, collar speed, or free mask')
    # The positive background equals the original material arclength density on both complete collars.
    w0=background(old_speed,turn_speed,free,radius,strict_curvature)
    if strict_curvature and np.any(w0+2.e-12*target_length<radius*turn_speed):
        return None,dict(status='required_curve_curvature_reserve_exceeds_the_given_collar_transition')
    total=float(quad@w0);mass=target_length-total;free_mass=quad*free*old_speed
    ok=free_mass>0.
    if mass<=1.e-12*target_length or not np.any(ok):
        return None,dict(status='positive_free_length_exhausted',required_background=total,original_length=target_length)
    # If a rank-opening geometry has a known smooth rescaling, supply features=(U,desiredU)
    # with T=b+A U and physical mean=b+A desiredU. The physical equation is independently checked below.
    desired=(np.asarray(displacement)-(quad*w0)@T)/mass
    U,goal=(T,desired) if features is None else features
    U=np.asarray(U)[ok];goal=np.asarray(goal);weights=free_mass[ok];weights/=weights.sum()
    center=weights@U;V=U-center
    e,Q=eigh((V.T*weights)@V);live=e>max(2.e-14*max(1.,float(e[-1])),2.e-25)
    basis=Q[:,live];unresolved=goal-center-basis@(basis.T@(goal-center))
    if np.linalg.norm(unresolved)>2.e-10:
        return None,dict(status='target_outside_measured_affine_span',normal_component=float(np.linalg.norm(unresolved)),
                         measured_covariance_eigenvalues=e)
    V=V@basis;z=(goal-center)@basis
    if V.shape[1]:
        dl=np.sqrt(e[live]);V=V/dl;z=z/dl
    scale=np.log(weights);lam=np.zeros(len(z));steps=[]
    def value(v):
        a=scale+V@v;w=np.exp(a-logsumexp(a));y=w@V
        g=y-z;P=V-y;H=(P.T*w)@P
        return float(logsumexp(a)-z@v),g,H,w
    for i in range(40):
        old,g,H,w=value(lam);e2=float(np.linalg.norm(g))
        if e2<7.e-11:break
        if not len(g):break
        he=np.linalg.eigvalsh(H)
        if he[0]<=2.e-14:
            return None,dict(status='unresolved_measured_angular_moment_covariance',iteration=i,residual=e2,covariance=he)
        step=np.linalg.solve(H,g);take=False
        for k in range(25):
            gain=2.**(-k);c=lam-gain*step
            if value(c)[0]<=old-.15*gain*(g@step)+2.e-15:
                lam=c;take=True;break
        steps.append((e2,k))
        if not take:break
    _,g,H,w=value(lam)
    out=w0.copy();out[ok]+=mass*w/quad[ok]
    drift=(quad*out)@T-displacement
    rec=dict(measured_rank=int(live.sum()),affine_span_residual=float(np.linalg.norm(unresolved)),
             normalized_gradient=float(np.linalg.norm(g)),length_error=float(quad@out-target_length),
             endpoint_residual=float(np.linalg.norm(drift)),positive_minimum=float(np.min(out)),
             largest_indicatrix_curvature=float(np.max(turn_speed/out)),iterations=steps,
             strict_curve_curvature_reserve_requested=bool(strict_curvature),continuous_integrals_established=False)
    if rec['endpoint_residual']>2.e-8*max(1.,target_length) or rec['normalized_gradient']>2.e-8:
        return None,dict(rec,status='moment_problem_unresolved')
    return out,dict(rec,status='resolved_on_this_quadrature')
