"""The stationary R926 cap in the original R925 material disk coordinates."""
from fractions import Fraction as Q

import numpy as np
from scipy.spatial import Delaunay

from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r912_displaced_circular_meridian_and_folded_sheet import HARD, TOP


ID = 'R926-R925-nonambient-exit-static-relief-3over20-23over200-1over125-v1'
CENTER = .15
RADIUS = .115
HEIGHT = .008
EXACT_CENTER = Q(3,20)
EXACT_RADIUS = Q(23,200)
EXACT_HEIGHT = Q(1,125)


def cut_power(x, y, cx, cy, radius, amplitude, exponent, tilt):
    """Value, Cartesian gradient, and Hessian of one compact graph term."""
    dx, dy = x-cx, y-cy
    scale = 1/(radius*radius)
    v = np.maximum(0., 1.-scale*(dx*dx+dy*dy))
    ax, ay = -2*scale*dx, -2*scale*dy
    u0 = v**exponent
    u1 = exponent*v**(exponent-1)
    u2 = exponent*(exponent-1)*v**(exponent-2)
    line = 1+tilt*dx
    return amplitude*np.stack((
        line*u0,
        tilt*u0+line*u1*ax,
        line*u1*ay,
        2*tilt*u1*ax+line*(u2*ax*ax-2*scale*u1),
        tilt*u1*ay+line*u2*ax*ay,
        line*(u2*ay*ay-2*scale*u1),
    ),axis=-1)


def cartesian(x, y, sign):
    """Actual fixed six spatial jets, true target tensor, and outward normal."""
    if sign not in (-1,1):
        raise ValueError('upper or lower cap sign required')
    x,y = np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float))
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('nonfinite stationary cap material coordinates')
    if np.any(x*x+y*y>np.nextafter(HARD*HARD,np.inf)+8*np.finfo(float).eps):
        raise ValueError('outside the complete stationary material disk')
    relief = cut_power(x,y,CENTER,0.,RADIUS,HEIGHT,4,1/(4*RADIUS))
    marker = np.zeros_like(relief)
    for mx,my,index in MARKS:
        if (index==4)==(sign==-1):
            marker += cut_power(x,y,mx,my,.002,1e-15,2+index/8,0.)
    total = relief+marker
    total[...,0] += TOP
    zero = np.zeros_like(x)
    one = np.ones_like(x)
    vectors = [(x,y),(one,zero),(zero,one),(zero,zero),(zero,zero),(zero,zero)]
    six = np.stack([np.stack((a,b,sign*total[...,i]),axis=-1)
                    for i,(a,b) in enumerate(vectors)],axis=-2)
    fx,fy = total[...,1],total[...,2]
    metric = np.stack((1+fx*fx,fx*fy,1+fy*fy),axis=-1)
    n = np.stack((-fx,-fy,sign*one),axis=-1)
    n /= np.sqrt(1+fx*fx+fy*fy)[...,None]
    return dict(six=six,metric=metric,normal=n,relief=relief[...,0],
                mark=marker[...,0])


def polar(rho,phi,sign):
    """Six jets in increasing inward meridian s, with rho_s=-1, and original phi."""
    rho,phi = np.broadcast_arrays(np.asarray(rho,dtype=float),np.asarray(phi,dtype=float))
    if np.any(rho<0):
        raise ValueError('negative radius')
    c,z = np.cos(phi),np.sin(phi)
    data = cartesian(rho*c,rho*z,sign)
    X,Xx,Xy,Xxx,Xxy,Xyy = np.moveaxis(data['six'],-2,0)
    c,z,rho = (v[...,None] for v in (c,z,rho))
    radial = c*Xx+z*Xy
    tangent = -z*Xx+c*Xy
    rr = c*c*Xxx+2*c*z*Xxy+z*z*Xyy
    rt = -c*z*Xxx+(c*c-z*z)*Xxy+z*c*Xyy
    tt = z*z*Xxx-2*z*c*Xxy+c*c*Xyy
    six = np.stack((X,-radial,rho*tangent,rr,-tangent-rho*rt,
                    -rho*radial+rho*rho*tt),axis=-2)
    U,V = six[...,1,:],six[...,2,:]
    metric = np.stack((np.sum(U*U,axis=-1),np.sum(U*V,axis=-1),
                       np.sum(V*V,axis=-1)),axis=-1)
    return dict(six=six,metric=metric,normal=data['normal'])


def disk_mesh(phi,sign,relief_order):
    """Connector mesh adapter. The first ring uses the original fixed material labels."""
    phi = np.asarray(phi,dtype=float)
    if phi.ndim!=1 or len(phi)<8 or type(relief_order) is not int or relief_order<8:
        raise ValueError('a full boundary ring and eight relief angles are required')
    gaps = np.diff(np.r_[phi,phi[0]+2*np.pi])
    if np.any(gaps<=0.) or np.max(gaps)>1.:
        raise ValueError('the ordered boundary polygon does not cover the relief')
    rim = np.column_stack((np.cos(phi),np.sin(phi)))
    xy = [HARD*rim,np.zeros((1,2)),.12*rim,.23*rim]
    for x,y,index in MARKS:
        if (index==4)!=(sign==-1):
            continue
        center = np.array([[x,y]])
        xy.append(center)
        a = 2*np.pi*np.arange(12)/12
        unit = np.column_stack((np.cos(a),np.sin(a)))
        for r in (.001,.002,.00225):
            xy.append(center+r*unit)
    center = np.array([[CENTER,0.]])
    xy.append(center)
    a = 2*np.pi*np.arange(relief_order)/relief_order
    unit = np.column_stack((np.cos(a),np.sin(a)))
    for r in (.25,.5,.75,1.):
        xy.append(center+(r*RADIUS)*unit)
    raw = np.vstack(xy)
    _,indices = np.unique(raw,axis=0,return_index=True)
    raw = raw[np.sort(indices)]
    if not np.array_equal(raw[:len(phi)],HARD*rim):
        raise ValueError('fixed boundary labels lost')
    face = Delaunay(raw).simplices.copy()
    u = raw[face[:,1]]-raw[face[:,0]]
    v = raw[face[:,2]]-raw[face[:,0]]
    det = u[:,0]*v[:,1]-u[:,1]*v[:,0]
    if np.any(det==0.):
        raise ValueError('degenerate stationary material triangle')
    reverse = sign*det<0.
    face[reverse] = face[reverse][:,[0,2,1]]
    data = cartesian(raw[:,0],raw[:,1],sign)
    return data['six'][...,0,:],face


def separation(box,sign):
    """Exact lower squared distance of a supplied world interval box from either raised cap bump.

    Coordinates are closed rational endpoint pairs. This certifies both normal
    signs and both orders when the returned lower bound exceeds (2*tau)**2.
    The two static graph normals use the separate global Hessian bound.
    """
    if sign not in (-1,1) or len(box)!=3:
        raise ValueError('one actual closed world position box and cap sign required')
    intervals = [(Q(a),Q(b)) for a,b in box]
    if any(a>b for a,b in intervals):
        raise ValueError('reversed world interval')
    zlo = Q(47,40)
    zhi = zlo+5*EXACT_HEIGHT/4
    if sign==-1:
        zlo,zhi = -zhi,-zlo
    z0,z1 = intervals[2]
    dz = max(Q(0),zlo-z1,z0-zhi)
    def gap(v,a,b):
        return max(Q(0),a-v,v-b)
    dx = gap(EXACT_CENTER,*intervals[0])
    dy = gap(Q(0),*intervals[1])
    # Round the radial norm toward zero by an exact integer square-root.
    from math import isqrt
    scaled = (dx*dx+dy*dy)*(1<<160)
    lower_norm = Q(isqrt(scaled.numerator//scaled.denominator),1<<80)
    horizontal = max(Q(0),lower_norm-EXACT_RADIUS)
    return horizontal*horizontal+dz*dz


def analytic_receipt():
    hessian = 11*EXACT_HEIGHT/EXACT_RADIUS**2
    side_gap = Q(17,100)+Q(65,100)/2-Q(1,10000)-Q(1,1000000)-EXACT_CENTER-EXACT_RADIUS
    opposite_height_gap = Q(47,40)-Q(785,1000)-Q(1,1000000)
    if hessian>=Q(666,100) or min(side_gap,opposite_height_gap)<=Q(228,1000):
        raise ArithmeticError('R926 closed shape constants failed')
    return dict(identity=ID,bump_hessian_upper=str(hessian),
                translating_high_part_distance_lower=str(side_gap),
                translating_low_part_distance_lower=str(opposite_height_gap),
                analytic_reach_lower='19/200',optional_inlet_patch_reach_lower='1801/20000',
                diameter_upper='2999/1000',fixed_world_distance_lower='1807/2000',
                common_metric_on_stationary_cap=True,common_metric_on_whole_bridge=False,
                direct_floating_jet_roundoff_certified=False)
