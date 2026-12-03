"""Optional source-gradient pre-relaxation before the existing complete fold section check.

This module changes only the route to a fixed-C iterate.  It does not classify
stability, evaluate a fold Jacobian, or replace full_section.  The caller must
still run the original complete source tangent and all final acceptance checks.
"""
from copy import copy
import hashlib
from pathlib import Path
import time

import numpy as np

from amplitude_radial_equilibrium_4f20805d import digest, native_tangent
from fold_source_blocks_4f20805d import tiles


def module_sha256():
    with Path(__file__).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def source_energy_gradient(q,x,guard):
    """N mm energy and full physical gradient on the unchanged signed source rule."""
    acc=dict(energy_Nmm=np.zeros(1),gradient=np.zeros_like(x),
             minimum_area_ratio=np.full(1,np.inf))
    def update(saved,block,j0,sign,index):
        jets=block.jets(x)
        frozen=copy(block)
        frozen.jets=lambda _:jets
        energy,gradient=frozen.energy_gradient(x)
        _,jac,_,_=frozen.forms_at(jets)
        saved['energy_Nmm'][0]+=energy
        saved['gradient']+=gradient
        saved['minimum_area_ratio'][0]=min(saved['minimum_area_ratio'][0],
                                          float(np.min(jac/j0)))
    phase='fast_inner_eg_'+module_sha256()
    saved,count=tiles(q,phase,x,(),acc,guard,update)
    return (float(saved['energy_Nmm'][0]),saved['gradient'],
            float(saved['minimum_area_ratio'][0]),int(count))


def relax_section(q,x0,D,guard,admissible,*,target=2.e-9,max_steps=24,
                  initial=None,on_accept=None):
    """Return a feasible source-relaxed candidate plus a compact algorithm record.

    admissible(x) must test the caller's ORIGINAL material controls, rigid gauge,
    and proper registered pose; it must not introduce pointwise constraints.
    on_accept(x,record) may save a canonical continuation checkpoint.  It is
    called for the initial actual source point and every accepted new iterate.
    A supplied initial=(energy_Nmm, full_gradient, min_area_ratio, provenance)
    may reuse an already verified same-field, same-h, same-rule accumulation.
    The caller owns that verification and records its complete provenance.

    If this pre-relaxation stalls, its last feasible field remains a candidate.
    The caller must continue through its original full-section route; none of
    the success flags below is a physical stability or fold qualification.
    """
    start=time.monotonic()
    x=np.asarray(x0,dtype=float).copy()
    D=np.asarray(D,dtype=float)
    if (D.ndim!=2 or D.shape[0]!=len(x) or D.shape[1]==0 or target<=0 or max_steps<0
            or not np.isfinite(x).all() or not np.isfinite(D).all()):
        raise ValueError('Invalid fixed-section pre-relaxation input')
    original=digest(x)
    def permitted(z):
        if not np.isfinite(z).all():
            return False
        try:
            return bool(admissible(z))
        except (ValueError,FloatingPointError):
            return False
    if not permitted(x):
        raise ValueError('Initial field is outside the original fixed section')
    source_passes=0
    source_blocks=0
    if initial is None:
        energy,g,area,blocks=source_energy_gradient(q,x,guard)
        source_passes+=1;source_blocks+=blocks
        reused=None
    else:
        energy,g,area,reused=initial
        energy=float(energy);g=np.asarray(g,dtype=float).copy();area=float(area)
        if not isinstance(reused,dict) or not reused:
            raise ValueError('Reused same-field accumulation requires explicit provenance')
    if (g.shape!=x.shape or not np.isfinite(g).all() or not np.isfinite(energy)
            or not np.isfinite(area) or area<=0):
        raise ValueError('Invalid actual source energy, gradient, or area')
    result=dict(schema='q151-fold-source-inner-pre-relaxation-v1',
        method_sha256=module_sha256(),initial_x_sha256=original,
        fixed_section_D_sha256=digest(np.ascontiguousarray(D)),
        physical_h_mm=float(q.shell.h),target_projected_inf=float(target),
        maximum_new_steps=int(max_steps),reused_initial_accumulation=reused,
        source_rule=q.rule.meta,history=[],
        stability_evaluated=False,fold_jacobian_evaluated=False,
        original_complete_section_required_afterwards=True)
    inverse=None
    base_inverse=None
    conditioning=None
    reason='maximum_iterations'
    accepted_steps=0
    for iteration in range(max_steps+1):
        guard()
        p=D.T@g
        residual=float(np.max(abs(p)))
        row=dict(iteration=iteration,energy_J=energy/1000,projected_inf=residual,
                 projected_l2=float(np.linalg.norm(p)),minimum_area_ratio=area,
                 x_sha256=digest(x))
        result['history'].append(row)
        if on_accept is not None:
            on_accept(x.copy(),dict(iteration=iteration,energy_Nmm=energy,
                projected_inf=residual,x_sha256=row['x_sha256'],
                method_sha256=result['method_sha256'],h_mm=float(q.shell.h),
                history=list(result['history'])))
        if residual<=target:
            reason='requested_gradient_tolerance'
            break
        if iteration==max_steps:
            break
        if inverse is None:
            begin=time.monotonic()
            vals,vectors=native_tangent(q.shell,x,D)
            if not np.isfinite(vals).all() or not np.isfinite(vectors).all():
                raise ValueError('Native preconditioner is not finite')
            # This positive inverse supplies descent only. Its signs are not
            # used to classify the source-integrated fixed section.
            denominator=np.maximum(abs(vals),1.e-7)
            base_inverse=(vectors/denominator)@vectors.T
            inverse=base_inverse.copy()
            conditioning=dict(native_min=float(vals[0]),native_max=float(vals[-1]),
                native_negative=int(np.sum(vals<0)),regularization_floor=1.e-7,
                wall_seconds=time.monotonic()-begin,
                role='preconditioner only; not source stability evidence')
        dz=-(inverse@p)
        slope=float(p@dz)
        if not np.isfinite(slope) or slope>=0:
            inverse=base_inverse.copy()
            dz=-(inverse@p)
            slope=float(p@dz)
            row['inverse_reset_for_descent']=True
        if not np.isfinite(slope) or slope>=0:
            reason='no_preconditioned_descent'
            break
        dx=D@dz
        accepted=False
        band=5.e-12*max(1.,abs(energy))
        for j in range(18):
            guard()
            step=2.**(-j)
            z=x+step*dx
            if not permitted(z):
                continue
            next_energy,next_g,next_area,blocks=source_energy_gradient(q,z,guard)
            source_passes+=1;source_blocks+=blocks
            if (not np.isfinite(next_energy) or not np.isfinite(next_g).all()
                    or not np.isfinite(next_area) or next_area<=0):
                continue
            next_residual=float(np.max(abs(D.T@next_g)))
            armijo=bool(next_energy<energy and next_energy<=energy+1.e-4*step*slope)
            rounding=bool(next_energy<=energy+band and next_residual<residual)
            if armijo or rounding:
                accepted=True
                row.update(accepted_step=step,line_trials=j+1,
                           accepted_in_roundoff_band=bool(not armijo),
                           directional_slope_Nmm=slope)
                break
        if not accepted:
            row['line_search_failed']=True
            reason='line_search_no_progress'
            break
        s=step*dz
        y=D.T@next_g-p
        sy=float(s@y)
        if sy>1.e-10*np.linalg.norm(s)*np.linalg.norm(y):
            iy=inverse@y
            inverse+=(1.+float(y@iy)/sy)*np.outer(s,s)/sy-(np.outer(s,iy)+np.outer(iy,s))/sy
            inverse=(inverse+inverse.T)/2
            row['bfgs_update']=True
        else:
            row['bfgs_update']=False
        if not np.isfinite(inverse).all():
            inverse=base_inverse.copy()
            row['inverse_reset_nonfinite']=True
        x,energy,g,area=z,next_energy,next_g,next_area
        accepted_steps+=1
    result.update(status=reason,accepted_new_steps=accepted_steps,final_x_sha256=digest(x),
        final_energy_J=energy/1000,final_projected_inf=float(np.max(abs(D.T@g))),
        final_minimum_area_ratio=area,
        reached_requested_gradient=bool(np.max(abs(D.T@g))<=target),
        native_preconditioner=conditioning,new_source_passes=source_passes,
        new_source_blocks=source_blocks,elapsed_seconds=time.monotonic()-start)
    return x,result
