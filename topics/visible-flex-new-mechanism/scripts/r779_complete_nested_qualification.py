"""Qualification on the nested R779 position and separately integrated target angular speeds."""
from types import FunctionType

import numpy as np

import r775_complete_position_qualification as old
import r775_periodic_material_controls as controls
import r775_true_annulus_data as native
import r779_actual_nested_grids as grids
import r779_monotone_axis_and_U_controls as axes
import r779_same_nested_position as position


def period_check(build,phase,degree,q,true,order):
    if not phase and not np.any(q):
        return dict(order=order,known_zero_source_increment=True,maximum_position_increment_difference=0.)
    e=true['ell'][::5];s=true['sigma'][::6]
    half=build.ring.length/2.
    s=np.unique(np.r_[0.,s,half])
    _,extra=axes.extra_material_cuts(build.ring.LU)
    # Evaluation labels are protected exactly. Merge only roundoff-equivalent auxiliary
    # quadrature cut locations. The polar length belongs to the original fixed material.
    cuts=grids.retain_original_knots(s,np.r_[controls.actual_cuts(build,degree)[1],extra])
    x,w=native.weak.physical.quadrature(order)
    dh=np.diff(cuts)/2
    points=(cuts[:-1,None]+dh[:,None]*(1.+x)).ravel()
    indices=np.searchsorted(cuts,s)
    delta=np.zeros((len(e),len(s),2))
    free=np.flatnonzero((e>native.HC)&(e<native.FREE))
    for j in range(0,len(free),4):
        rows=free[j:j+4]
        layer=native.fixed_layer(build,e[rows],points)
        fields=native.native(build,phase,e[rows],points,layer)
        radial=axes.radial_amplitudes(layer,phase,build.ring.LU)
        extra=axes.axes(radial,points,build.ring.LU)
        vec=position.continuous_difference(fields,extra,degree,q)
        part=np.einsum('rsqi,q,s->rsi',vec.reshape(len(rows),len(dh),order,2),w,dh)
        prefix=np.concatenate((np.zeros((len(rows),1,2)),np.cumsum(part,axis=1)),axis=1)
        delta[rows]=prefix[:,indices]-.5*prefix[:,-1:]
    ref=native.native(build,phase,e,s)['ref'][0,...,1:]
    real=true['jets'][0,::5][:,np.searchsorted(true['sigma'],s),1:]
    return dict(order=order,ell=e,sigma=s,continuous_increment_quadrature=delta,
                actual_representative_increment=real-ref,
                maximum_position_increment_difference=float(np.linalg.norm(real-(ref+delta),axis=-1).max()))


qualify=FunctionType(old.qualify.__code__,{**old.qualify.__globals__,'primitive':position,'period_check':period_check},
                     old.qualify.__name__,old.qualify.__defaults__,old.qualify.__closure__)
