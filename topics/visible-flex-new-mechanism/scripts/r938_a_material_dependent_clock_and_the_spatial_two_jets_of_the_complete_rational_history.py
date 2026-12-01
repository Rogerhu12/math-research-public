"""A material-dependent positive clock on every complete rational Cartesian edge."""
from math import comb
import numpy as np
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import W

PAIR = ((0, 0), (0, 1), (1, 1))


def bernstein(controls, time):
    degree = len(controls) - 1
    weights = np.stack([comb(degree, j) * time**j * (1. - time)**(degree-j)
                        for j in range(degree+1)])
    return np.einsum('in,in...->n...', weights, controls, optimize=True)


def time_derivatives(control, time, order):
    """Derivatives at fixed material, in the edge parameter before its physical S5."""
    t = np.asarray(time)
    if control.shape[:2] != (8, len(t)) or control.shape[2:] != (6, 3) or not 0 <= order <= 3:
        raise ValueError('eight full spatial controls and at most three time derivatives required')
    if np.any((t < 0.) | (t > 1.)):
        raise ValueError('the material clock left its original edge')
    P = W.astype(float)[:,None,None,None] * control
    denominator = [(1.+t*t)**2, 4*t*(1.+t*t), 4+12*t*t, 24*t]
    result = []
    for k in range(order+1):
        value = bernstein(P, t)
        for j in range(1,k+1):
            value -= comb(k,j)*denominator[j][:,None,None]*result[k-j]
        result.append(value/denominator[0][:,None,None])
        if k < order:
            P = (7-k)*np.diff(P, axis=0)
    return result


def pullback(value, first, second, clock):
    """The six derivatives of an arbitrary spatial field evaluated at this same clock."""
    Z = value.copy()
    Z[:,1:3] += first[:,0,None,:]*clock[:,1:3,None]
    for k,(i,j) in enumerate(PAIR,3):
        Z[:,k] += first[:,i+1]*clock[:,j+1,None] + first[:,j+1]*clock[:,i+1,None]
        Z[:,k] += second[:,0]*(clock[:,i+1]*clock[:,j+1])[:,None] + first[:,0]*clock[:,k,None]
    return Z


def product(scalar, vector):
    """Product of two spatial two-jets, with a scalar first factor at each material point."""
    res = scalar[:,0,None,None]*vector
    res[:,1:3] += scalar[:,1:3,None]*vector[:,0,None]
    for k,(i,j) in enumerate(PAIR,3):
        res[:,k] += (scalar[:,i+1,None]*vector[:,j+1] + scalar[:,j+1,None]*vector[:,i+1]
                     + scalar[:,k,None]*vector[:,0])
    return res


def spatial_at(control, geometric_time, scalar_basis, coefficients, need_columns=False, boost=None):
    """Physical six-jets plus, when requested, real six-jet columns for every free scalar."""
    t = float(geometric_time)
    if not 0 <= t <= 1 or scalar_basis.shape[:2] != (control.shape[1],6):
        raise ValueError('incorrect material/time dimensions')
    if coefficients.shape != (scalar_basis.shape[2],):
        raise ValueError('one amplitude per actual scalar basis function required')
    scale = t*(1.-t)
    shift = scale*(scalar_basis@coefficients)
    clock = shift.copy();clock[:,0] += t
    Z = time_derivatives(control, clock[:,0], 3 if need_columns else 2)
    field = pullback(Z[0], Z[1], Z[2], clock)
    if boost is not None:
        field+=shift[:,:,None]*np.asarray(boost)[None,None,:]
    if not need_columns:
        return field
    speed = pullback(Z[1], Z[2], Z[3], clock)
    if boost is not None:speed[:,0]+=np.asarray(boost)[None,:]
    columns = np.stack([product(scale*B, speed) for B in np.moveaxis(scalar_basis,2,0)],axis=2)
    return field, columns


def transverse_error(controls, times, whitener, boost=None):
    """Measured clock-independent Gram lower bound. The input metric is the unchanged material metric."""
    out=[]
    for t in times:
        val,speed = time_derivatives(controls,np.full(controls.shape[1],t),1)
        b=speed[:,0].copy()
        if boost is not None:b+=np.asarray(boost(t) if callable(boost) else boost)
        T=whitener@val[:,1:3]
        # Scale before normalization to handle a small, nonzero physical velocity without an arbitrary speed cut.
        scale=np.max(np.abs(b),axis=1);moving=scale>0
        e=np.zeros_like(b);e[moving]=b[moving]/scale[moving,None]
        e[moving]/=np.linalg.norm(e[moving],axis=1)[:,None]
        proj=T-np.einsum('nai,ni->na',T,e)[:,:,None]*e[:,None]
        spectrum=np.linalg.eigvalsh(proj@proj.swapaxes(1,2))
        err=np.abs(spectrum[:,-1]-1.)
        err[~moving]=np.maximum(err[~moving],np.abs(spectrum[~moving,0]-1.))
        i=int(np.argmax(err))
        out.append(dict(time=float(t),material_index=i,error=float(err[i]),
                        transverse_spectrum=spectrum[i].tolist(),physical_speed=b[i].tolist(),
                        exact_zero_in_the_evaluated_speed=bool(not moving[i])))
    return out


def clock_slope_lower(coefficients, global_scalar_suprema):
    """Outward comparison for binary coefficients against supplied exact nonnegative basis bounds."""
    from fractions import Fraction
    if len(coefficients)!=len(global_scalar_suprema):
        raise ValueError('one whole-material bound per scalar basis function')
    upper=Fraction(0)
    for x, bound in zip(coefficients,global_scalar_suprema,strict=True):
        b=Fraction(bound)
        if b<0:raise ValueError('nonnegative whole-material basis bound required')
        upper+=abs(Fraction(float(x)))*b
    return Fraction(1)-upper
