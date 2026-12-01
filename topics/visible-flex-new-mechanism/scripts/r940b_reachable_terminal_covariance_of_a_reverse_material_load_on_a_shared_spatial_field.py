"""Compensate a finite common Cartesian coefficient step for an actual forward or reverse material load."""
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def norm1(C):
    return float(np.linalg.svd(C,compute_uv=False).sum())


@measured('B0_reachable_nuclear_norm_of_the_reverse_distributed_load_and_exact_terminal_coefficient_lift')
def compensate(step,K,X,Y,w,reverse,ask,mass):
    # Terminal positions are Y+K@step. Each scalar basis column has three independent physical outputs.
    Z=Y+K@step;k=K/mass[None,:]
    if not reverse:
        f=float(np.sum(w*Z))-norm1(w.T@X);a=k.T@w;sq=float(np.sum(a*a))
        if f>=ask:return step,dict(attained=f,rank=None)
        if sq<=1.e-24:return None,dict(start=f,numerically_constant=True)
        q=step+a*((ask-f)/sq)/mass[:,None]
        return q,dict(start=f,attained=float(np.sum(w*(Y+K@q)))-norm1(w.T@X),rank=None)
    A=w.T@k;C=w.T@Z;constant=float(np.sum(w*X))
    u,s,vt=np.linalg.svd(A,full_matrices=False);rank=int((s>2.e-12*max(1.,float(s[0]))).sum())
    U=u[:,:rank];Ct=U.T@C;cp=U@Ct;cn=C-cp
    val=constant-norm1(C);reachable=constant-norm1(cn)
    details=dict(start=val,largest_in_resolved_coefficient_image=reachable,numerical_rank=rank,singular_values=s.tolist())
    if val>=ask:return step,dict(**details,attained=val)
    if ask>reachable+1.e-10 or rank==0:return None,details
    lo=0.;hi=1.
    for _ in range(48):
        a=(lo+hi)/2.
        if constant-norm1(cn+(1.-a)*cp)>=ask:hi=a
        else:lo=a
    q=step-hi*(vt[:rank].T@(Ct/s[:rank,None]))/mass[:,None]
    actual=constant-norm1(w.T@(Y+K@q));details.update(fraction=hi,attained=actual)
    if actual<ask-2.e-7*max(1.,abs(ask)):return None,details
    return q,details
