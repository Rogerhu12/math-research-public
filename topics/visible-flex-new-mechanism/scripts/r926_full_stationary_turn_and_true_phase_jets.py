"""R926 complete stationary turning strip. Phase is applied before the fixed fold."""
from fractions import Fraction as Q
from math import factorial

import numpy as np

from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable, lift
from r912_displaced_circular_meridian_and_folded_sheet import fold, smooth
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six, arc_columns


ID = 'R926-original-full-coaxial-return-before-fixed-odd-quarter-weight-fold-v1'
BEND = 1/4096
OFFSET = .105


def folded(x):
    right_x,right_z = fold(x,-BEND)
    left_x,left_z = fold(x,3*BEND/4)
    positive = x.value>=0.
    return right_x.where(positive,left_x),right_z.where(positive,left_z)


def raw_return(v,theta):
    """Regular on both closed endpoints, including the true horizontal top."""
    remainder = 1-v
    f = 1-remainder**3*(1+v)
    fp = 3*remainder**2*(1+v)-remainder**3
    root = ((1+v).log()/3).exp()
    g = 1-remainder*root
    gp = root-remainder/(3*root**2)
    radius = .82-.02*f**3*g
    dr = -.02*(3*f**2*fp*g+f**3*gp)
    dz = .01*fp
    speed = (dr**2+dz**2).sqrt()
    orbit = radius+OFFSET*dz/speed
    z = 1.06+.01*f-OFFSET*dr/speed
    sn,cs = theta.sincos()
    return orbit*cs,orbit*sn,z


def upper(u,phi,phase):
    if not np.isfinite(phase):
        raise ValueError('nonfinite phase')
    x,y,z = raw_return(u,phi+phase)
    # Compose the two actions before the height-dependent spatial change.
    sn,cs = np.sin(phase),np.cos(phase)
    x,y = cs*x+sn*y,-sn*x+cs*y
    dx,dz = folded(x)
    weight = smooth((z-1.08)/.06)
    return x+weight*dx,y,z+weight*dz


def arrays(v,phi,sign,phase):
    if sign not in (-1,1):
        raise ValueError('upper or lower turning strip required')
    v,phi = np.broadcast_arrays(np.asarray(v,dtype=float),np.asarray(phi,dtype=float))
    if not np.isfinite(v).all() or not np.isfinite(phi).all() or np.any((v<0)|(v>1)):
        raise ValueError('invalid full return coordinates')
    V = variable(v,(1,0,0))
    P = variable(phi,(0,1,0))
    x,y,z = upper(V,P,phase)
    field = six((x,y,sign*z),v.shape)
    U,A = field[...,1,:],field[...,2,:]
    metric = np.stack((np.sum(U*U,axis=-1),np.sum(U*A,axis=-1),
                       np.sum(A*A,axis=-1)),axis=-1)
    cross = np.cross(U,A)
    area = np.linalg.norm(cross,axis=-1)
    if not np.isfinite(field).all() or np.any(area<=0.):
        raise ArithmeticError('singular full return')
    return dict(six=field,metric=metric,normal=-sign*cross/area[...,None],area=area)


def named_read(book,v,phi,sign,phase):
    v,phi = np.broadcast_arrays(np.asarray(v,dtype=float),np.asarray(phi,dtype=float))
    key = [ID,aid(v),aid(phi),sign]
    fixed = book.unit('R926_stationary_complete_return_fixed_world_and_metric',key,
                      lambda:arrays(v,phi,sign,0.))
    if phase!=0.:
        direct = book.unit('R926_actual_phase_precomposition_whole_return',
                           key+[float(phase).hex()],lambda:arrays(v,phi,sign,phase))
    else:
        direct = fixed
    return dict(fixed_world=fixed,sampled_phase=direct,
                max_abs_six_difference=float(np.max(np.abs(direct['six']-fixed['six']))),
                max_abs_metric_difference=float(np.max(np.abs(direct['metric']-fixed['metric']))))


def rim_trace(phi,sign):
    """Compare the actual end chart with the same folded material disk in inward arclength."""
    phi = np.asarray(phi,dtype=float)
    rim = arrays(np.ones_like(phi),phi,sign,0.)['six']
    # Arclength here is the reference unbent meridian, preserved along the
    # disk before the tiny explicit trigonometric polynomial truncation.
    s = variable(np.ones_like(phi),(1,0,0))
    theta = variable(phi,(0,1,0))
    unbent = six(raw_return(s,theta),phi.shape)
    velocity = unbent[...,1,:]
    speed = np.linalg.norm(velocity,axis=-1)
    speed_derivative = np.sum(velocity*unbent[...,3,:],axis=-1)/speed
    actual = arc_columns(rim,speed,speed_derivative)
    inward = variable(np.zeros_like(phi),(1,0,0))
    sn,cs = theta.sincos()
    rho = .80-inward
    x,y = rho*cs,rho*sn
    dx,dz = folded(x)
    disk = six((x+dx,y,sign*(1.175+dz)),phi.shape)
    return dict(turn=actual,folded_disk=disk,difference=actual-disk)


def analytic_debits():
    b = Q(1,4096)
    first = b**11/factorial(11)+b**12/factorial(12)
    second = Q(15,8)*b/Q(22,100)*(b**10/factorial(10)+b**11/factorial(11))
    cut_d1 = Q(15,8)/Q(6,100)
    cut_d2 = Q(5774,1000)/Q(6,100)**2
    length = Q(109,100)
    error = [length*first,(1+length*cut_d1)*first,
             second+(2*cut_d1+length*cut_d2)*first]
    return dict(identity=ID,bend=str(b),negative_half='three_quarters_amplitude',
                analytic_world_map_max_errors=list(map(str,error)),
                error_order='displacement, operator norm of first and second differential',
                complete_return_same_marked_world_all_phases=True,
                floating_evaluation_roundoff_certified=False,
                new_target_on_bridge_proved=False)
