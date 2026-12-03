"""Verify one genuinely new phase direction using subsets with the exact positive material weights."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh

import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent


class WeightedSubset:
    def __init__(self,rule):
        self.rule=rule
        self.indices={}
        for chart,(q,_) in rule.axes.items():
            if chart=='cap':
                ids=np.arange(len(q))
            else:
                t=(1-np.cos(np.linspace(0,np.pi,90)))/2
                points=q[0]+(q[-1]-q[0])*t
                ids=np.unique([int(np.argmin(abs(q-v))) for v in points])
            self.indices[chart]=ids

    def integration(self,chart,side):
        q,w,u,wu=self.rule.integration(chart,side)
        idx=self.indices[chart]
        return q[idx],w[idx],u,wu


def threshold(shell,oldsolver,rule,candidate,guard):
    # No missing weight is reassigned. Every discarded material sample has
    # positive-semidefinite natural second variation. Minimization over all
    # old gauged directions preserves the order: S_full >= S_subset.
    support=WeightedSubset(rule)
    sampler=radial.SplitQuadrature(shell,support,False)
    H=np.zeros((shell.size,shell.size))
    zero=np.zeros(shell.size)
    W=oldsolver.W
    blocks=0
    for block,_,_ in sampler.blocks():
        guard()
        H+=cartesian_tangent(block,zero)
        blocks+=1
    skew=float(np.linalg.norm(H-H.T)/max(np.linalg.norm(H),1e-30))
    H=(H+H.T)*.5
    A=W.T@H[:-1,:-1]@W
    A=(A+A.T)*.5
    lo=float(eigh(A,subset_by_index=(0,0),eigvals_only=True)[0])
    roundoff=float(128*np.finfo(float).eps*len(A)*max(1.,np.linalg.norm(A,ord=np.inf)))
    out=dict(azimuth_sha256=radial.digest(rule.u),rule=rule.meta,checked_positive_source_blocks=blocks,
        positive_weight_sample_count=2*len(rule.u)*sum(map(len,support.indices.values())),
        full_previous_gauged_dof=A.shape[0],new_directions=1,
        subset_radial_index_sha256={k:radial.digest(v) for k,v in support.indices.items()},
        minimum_previous_subspace_rayleigh=lo,estimated_matrix_roundoff=roundoff,relative_skew=skew,
        identification_method='Minimize one positive-weight contribution over the complete retained gauged space; the full-rule natural stiffness is at least this value.')
    if not np.isfinite(lo) or lo<=roundoff or skew>1e-8:
        return dict(out,identified=False,reason='Positive subset did not resolve all retained natural directions')
    rhs=W.T@(H@candidate)[:-1]
    v=candidate.copy()
    v[:-1]-=W@cho_solve(cho_factor(A,lower=True),rhs)
    assembled=float(v@(H@v))
    work=0.
    force=np.zeros(shell.size)
    abswork=0.
    for block,_,_ in sampler.blocks():
        guard()
        g=block.hessian_action(zero)(v)
        d=float(g@v)
        work+=d
        abswork+=abs(d)
        force+=g
    p=W.T@force[:-1]
    residual=float(np.linalg.norm(p))
    uncertainty=abs(work-assembled)+128*np.finfo(float).eps*max(1e-14,abswork)
    lower=float(work-uncertainty-residual**2/(lo-roundoff))
    out.update(assembled_subset_stiffness=assembled,direct_subset_stiffness=work,
        actual_old_projected_l2=residual,observed_direct_assembly_error=abs(work-assembled),
        lower_stiffness_estimate_after_full_old_relaxation=lower,
        actual_minimizing_subset_direction_sha256=radial.digest(v),
        numeric_error_estimate=uncertainty,identified=bool(np.isfinite(lower) and lower>8*max(uncertainty,1e-30)))
    return out
