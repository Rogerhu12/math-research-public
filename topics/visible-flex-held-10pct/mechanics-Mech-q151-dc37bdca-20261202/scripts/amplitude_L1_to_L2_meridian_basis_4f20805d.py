"""Strict nested free-meridian extension of an actual K57+L1 shell using original source-span knots."""
from copy import copy

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import qr

import amplitude_local_meridian_basis_4f20805d as first
from amplitude_radial_equilibrium_4f20805d import digest


def sampled(functions,z,order):
    result=np.zeros((len(z),len(functions)))
    for i,f in enumerate(functions):
        valid=(z>=f.t[f.k])&(z<=f.t[-1-f.k])
        op=f if order==0 else f.derivative(order)
        result[valid,i]=op(z[valid])
    return result


def build(old,targets):
    source=np.asarray(old._geom.data['knots'])
    lo=np.asarray(old.local_edges)
    nearest=np.asarray([source[int(np.argmin(abs(source-w)))] for w in targets])
    first.require(len(np.unique(nearest))==len(targets) and np.max(abs(nearest-targets))<=.004 and
                  np.all(nearest>0) and not np.intersect1d(lo,nearest).size,
                  'Local refinement target did not hit an unused original shoulder knot')
    t=np.sort(np.r_[lo,nearest,-nearest])
    outer=t[(t<lo[0])|(t>lo[-1])]
    first.require(np.sum(outer<lo[0])>=3 and np.sum(outer>lo[-1])>=3,
                  'Insufficient exterior knots to preserve the complete old compact support')
    partial=np.sort(np.r_[lo,outer])
    count=len(lo)-4
    C=np.zeros((len(partial)-4,count))
    left=np.count_nonzero(outer<lo[0])
    C[left:left+count]=np.eye(count)
    spl=BSpline(partial,C,3,axis=0,extrapolate=False)
    for knot in t[(t>lo[0])&(t<lo[-1])]:
        if not np.any(lo==knot):
            spl=spl.insert_knot(float(knot))
    P=spl.c[:len(t)-4]
    first.require(np.array_equal(spl.t,t) and P.shape==(len(t)-4,count),
                  'Boehm insertion returned the wrong meridian space')
    allfine=[BSpline.basis_element(t[j:j+5],extrapolate=False) for j in range(len(t)-4)]
    nodes=np.unique(np.r_[t,(t[:-1]+t[1:])/2,.25*t[:-1]+.75*t[1:],.75*t[:-1]+.25*t[1:],
                           np.nextafter(t,-np.inf),np.nextafter(t,np.inf)])
    errors=[]
    for d in range(3):
        expected=sampled(old.local_functions,nodes,d)
        retained=sampled(allfine,nodes,d)@P
        errors.append(float(np.max(abs(expected-retained))/max(1.,np.max(abs(expected)))))
    first.require(max(errors)<1e-10,'Insertion lost an old displacement, slope or curvature')
    # Exactly retain the old coefficient columns. Only add refined B-splines
    # independent modulo their span; [P,I_selected] spans every fine compact spline.
    _,_,pivot=qr(P.T,pivoting=True,mode='economic')
    selected=np.sort(pivot[count:])
    change=np.column_stack((P,np.eye(len(P))[:,selected]))
    cond=float(np.linalg.cond(change))
    first.require(np.isfinite(cond) and cond<1.e7,'Ill-conditioned hierarchical complement')
    shell=copy(old)
    shell.parent=old
    shell.local_functions=[allfine[j] for j in selected]
    shell.local_edges=t.tolist()
    shell.basis=first.augmented_basis(old.basis,old.grid,shell.local_functions)
    shell.size=shell.basis.size+len(shell.basis.extra)
    shell.s=copy(old.s)
    shell.s.basis=shell.basis
    shell.s.size=shell.size+2
    shell.s.xrest=np.zeros(shell.s.size)
    shell.s._last=shell._reference=None
    shell.gauge=shell.pose_rows(shell.registration_weights,shell.grid.yr[0])
    u=shell.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    obs=[]
    for phase in (np.cos,np.sin):
        f=np.zeros_like(shell.grid.y0[0])
        f[shell.rings]=er*(2*phase(2*u)/(len(u)*len(shell.rings)))[:,None]
        obs.append(shell.position_adjoint(f))
    shell.observables=np.asarray(obs)
    previous=old.basis.shape[1]
    shell.parent_indices=np.r_[np.arange(shell.basis.size).reshape(shell.basis.shape)[:,:previous,:].ravel(),
                               np.arange(shell.basis.size,shell.size)]
    first.require(previous==68 and old.K==57 and len(shell.parent_indices)==old.size and
        shell.size-old.size==33*len(selected) and all(np.array_equal(b[:,:,:previous],a) for a,b in zip(old.basis.B,shell.basis.B))
        and np.allclose(old.gauge,shell.gauge[:,shell.parent_indices],atol=2e-13,rtol=2e-12)
        and np.allclose(old.observables,shell.observables[:,shell.parent_indices],atol=2e-13,rtol=2e-12),
        'An original spherical, L1 spline, enrichment or registered control column changed')
    receipt=dict(original_globally_free_radial_K=old.K,retained_meridian_columns=previous,
        new_meridian_columns=shell.basis.shape[1],retained_local_splines=count,
        inserted_actual_source_q=nearest.tolist(),inserted_shoulder_knot_indices=np.searchsorted(source,nearest).tolist(),
        final_positive_knots=t[t>=0].tolist(),old_to_Boehm_refined_coefficient_matrix_sha256=digest(P),
        appended_complement_indices=selected.tolist(),hierarchical_change_condition=cond,
        old_splines_value_slope_curvature_relative=errors,analytic_identity_test_coordinates=len(nodes),
        source_span_split_required=False,actual_parent_coefficients_unchanged_in_retained_coordinates=True)
    return shell,receipt
