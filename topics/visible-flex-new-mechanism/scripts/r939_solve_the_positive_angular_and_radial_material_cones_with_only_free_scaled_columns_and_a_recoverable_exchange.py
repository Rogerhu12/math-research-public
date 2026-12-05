"""Solve the fixed-foliation polar stretch cones with bounded, addressed exchange steps."""
import hashlib
import time

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack

import r938_solve_for_a_whole_positive_angular_material_label_and_a_free_latitude_radius_in_two_exact_finite_amplitude_cones as cone


def fit(form, epsilon, widths, equality=None, curvature=None, start=None, rounds=18,
        cuts=32, per_solve_seconds=22., total_seconds=150., checkpoint=None):
    """Use normalized coefficients only for genuinely free directions.

    Zero widths pin the corresponding entries to their supplied starting values.
    Every exchange emits the current complete coefficient vector, including the
    input before the first LP. The best returned field is always one evaluated
    against the original full work cones. Expiration gives a partial result.
    """
    begin=time.perf_counter()
    n=form['X'].shape[1]
    current=np.zeros(n) if start is None else np.asarray(start,dtype=float).copy()
    widths=np.asarray(widths,dtype=float)
    if widths.shape!=(n,) or current.shape!=(n,) or np.any(widths<0):
        raise ValueError('Invalid coefficient box or initial vector')
    free=np.flatnonzero(widths>0);scales=widths[free];nf=len(free)
    if np.any(abs(current[free])>scales+2e-12):
        raise ValueError('Initial material coordinates lie outside the free box')
    offset=current.copy();offset[free]=0.
    lower=float(np.max(abs(1/form['s2']-1)));history=[]
    data=dict(status='started',history=history,lapse_obstruction=lower,
              free_columns=nf,fixed_columns=n-nf)
    best=current.copy();best_error=np.inf
    def update(step):
        if checkpoint is not None:checkpoint(step,current.copy(),best.copy(),data)
    if lower>epsilon+2e-13:
        data['status']='fixed_radial_lapse';update(-1);return best,data
    eq=None;eqrhs=None
    if equality is not None:
        E=np.asarray(equality,dtype=float);vector=E[free]*scales
        val=-float(E@offset);norm=float(np.max(abs(vector),initial=0.))
        if norm>0:
            eq=csr_matrix(np.r_[vector/norm,0.,0.][None,:]);eqrhs=[val/norm]
        elif abs(val)>2e-13:raise ValueError('Fixed material coefficients violate the modulus equality')
    ident=eye(nf,format='csr');z=csr_matrix((nf,1))
    matrix=[vstack((hstack((ident,z,-np.ones((nf,1)))),hstack((-ident,z,-np.ones((nf,1))))),format='csr')]
    bounds=[np.zeros(2*nf)];used=set()
    for it in range(rounds+1):
        identity=hashlib.sha256(current.tobytes()).hexdigest()
        if identity in used:data['status']='repeated_proposal';break
        used.add(identity)
        groups=[cone.cone_cuts(form,current,epsilon,cuts)]
        if groups[0] is None:data['status']='fixed_radial_lapse';break
        if curvature is not None:groups.append(cone.curvature_cuts(curvature,current,cuts))
        err=max(g[2] for g in groups);actual=cone.read(form,current)
        if err<best_error:best_error=err;best=current.copy()
        row=dict(exchange=it,maximum_cone_residual=err,actual=actual,elapsed=time.perf_counter()-begin)
        history.append(row);update(it)
        if err<=2e-8 and actual['orientation'] and actual['gram']<=epsilon+2e-8:
            data['status']='sampled_feasible';best=current.copy();break
        if nf==0 or it==rounds:data['status']='exchange_limit';break
        for A,b,_ in groups:
            F=A[:,free].multiply(scales[None,:]).tocsr();F.eliminate_zeros()
            remainder=b-A@offset
            matrix.append(hstack((F,-np.ones((len(b),1)),csr_matrix((len(b),1))),format='csr'))
            bounds.append(remainder)
        remaining=total_seconds-(time.perf_counter()-begin)
        if remaining<=0:data['status']='exchange_time_limit';break
        sol=linprog(np.r_[np.zeros(nf),1.,1.e-7],
                    A_ub=vstack(matrix,format='csr'),b_ub=np.concatenate(bounds),A_eq=eq,b_eq=eqrhs,
                    bounds=[(-1.,1.)]*nf+[(0.,None),(0.,1.)],method='highs-ipm',
                    options={'time_limit':float(min(per_solve_seconds,remaining))})
        row['lp_status']=int(sol.status);row['lp_message']=str(sol.message)
        if not sol.success:data['status']='linear_'+str(sol.status);break
        row['linearized_slack']=float(sol.x[-2])
        if sol.x[-2]>1.e-7 and it>0:
            data['status']='positive_outer_relaxation';break
        current=offset.copy();current[free]=scales*sol.x[:nf]
    data['elapsed_seconds']=time.perf_counter()-begin
    data['best_measured_cone_excess']=None if not np.isfinite(best_error) else float(best_error)
    update(len(history))
    return best,data
