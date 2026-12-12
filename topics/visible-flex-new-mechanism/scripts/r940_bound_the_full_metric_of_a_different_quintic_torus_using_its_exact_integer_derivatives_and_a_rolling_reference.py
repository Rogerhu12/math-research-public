"""Transport a proved whole-domain Gram window to new Cartesian periodic quintic controls."""
from fractions import Fraction as F
from math import isqrt
import numpy as np

# Rows give the six Bernstein controls on the unit cell from the six neighboring cardinal controls.
B = np.array([[1,26,66,26,1,0],[0,16,66,36,2,0],[0,8,60,48,4,0],
              [0,4,48,60,8,0],[0,2,36,66,16,0],[0,1,26,66,26,1]], dtype=np.int64)


def ceiling_sqrt(n):
    a = isqrt(n)
    return a + (a*a != n)


def derivative_hulls(net):
    """Integer intervals for 14,400 times the material derivatives, with spatial denominator omitted."""
    nx, ny, _ = net.shape
    bound = int(np.max(np.abs(net)))
    if bound * 14400 * 10 * max(nx, ny) >= 2**62:
        raise OverflowError('increase the integer precision of the Cartesian Bernstein transform')
    lines = [sum(int(w)*np.roll(net, 2-r, axis=0) for r,w in enumerate(row) if w)
             for row in B]
    z = np.stack([np.stack([sum(int(w)*np.roll(a, 2-r, axis=1) for r,w in enumerate(row) if w)
                            for row in B]) for a in lines])
    t = [5*nx*np.diff(z,axis=0), 5*ny*np.diff(z,axis=1)]
    return (np.stack([a.min(axis=(0,1)) for a in t],axis=-2),
            np.stack([a.max(axis=(0,1)) for a in t],axis=-2))


def cell_patch(net, i, j):
    nx, ny = net.shape[:2]
    z = net[(np.arange(-2,4)+i)%nx][:,(np.arange(-2,4)+j)%ny].astype(object)
    return np.stack([B.astype(object)@z[:,:,axis]@B.T.astype(object) for axis in range(3)],axis=2)


def halve(patch, axis):
    v = np.moveaxis(patch,axis,0)
    degree = len(v)-1
    left, right = [], []
    for i in range(degree+1):
        left.append(v[0]*2**(degree-i))
        right.append(v[-1]*2**(degree-i))
        v = v[:-1]+v[1:]
    return [np.moveaxis(np.stack(z),0,axis) for z in (left,right[::-1])]


def positive_floor(z, nx, ny, depth=0):
    t = [5*nx*np.diff(z,axis=0),5*ny*np.diff(z,axis=1)]
    lo = np.stack([a.min(axis=(0,1)) for a in t])
    hi = np.stack([a.max(axis=(0,1)) for a in t])
    u,v = lo+hi
    aa,ac,cc = sum(u*u),sum(u*v),sum(v*v)
    raw = isqrt(int((aa*cc-ac*ac)//max(aa+cc,1)))-ceiling_sqrt(sum(int(x)**2 for x in (hi-lo).ravel()))
    # Each dyadic square multiplies the position numerator by 2^10.
    # Differentiation in the original cell coordinates then pays a factor 2.
    floor = raw//(1<<(9*depth))
    if floor>0 or depth==12:
        return floor
    return min(positive_floor(w,nx,ny,depth+1) for v in halve(z,0) for w in halve(v,1))


def reference_lower(net):
    lo, hi = derivative_hulls(net)
    centers = (lo+hi).reshape(-1,2,3)
    errors = (hi-lo).reshape(-1,6)
    floors = []
    for C, E in zip(centers, errors):
        u, v = [[int(x) for x in row] for row in C]
        aa = sum(x*x for x in u)
        ac = sum(x*y for x,y in zip(u,v))
        cc = sum(x*x for x in v)
        # sigma_min(C)^2 >= det(CC^T)/trace(CC^T).
        lam = isqrt((aa*cc-ac*ac)//max(1,aa+cc))
        floors.append(lam-ceiling_sqrt(sum(int(x)**2 for x in E)))
    nx,ny = net.shape[:2]
    for tile,lower in enumerate(floors):
        if lower<=0:
            i,j=divmod(tile,ny)
            floors[tile]=positive_floor(cell_patch(net,i,j),nx,ny)
    return floors


def full_bound(base, new, minimum_scale, maximum_scale, exponent=42):
    """Return a dyadic upper bound on every spatial point and every continuous physical time."""
    if base.shape != new.shape or base.dtype != np.int64 or new.dtype != np.int64:
        raise ValueError('require the two actual equally normalized integral control arrays')
    if not 0 < minimum_scale <= maximum_scale:
        raise ValueError('require positive physical scales')
    original = F(2743,8192)
    m = reference_lower(base[0])
    if min(m) <= 0:
        return dict(certified=False,minimum_tangent_floor=min(m))
    per_tile = np.zeros((len(m),6),dtype=np.int64)
    changed = []
    for k,(a,b) in enumerate(zip(base,new)):
        if np.array_equal(a,b):
            continue
        changed.append(k)
        lo,hi = derivative_hulls(b-a)
        bound = np.maximum(np.abs(lo),np.abs(hi)).reshape(-1,6)
        per_tile = np.maximum(per_tile,bound)
    vals = [F(2*ceiling_sqrt(sum(int(x)**2 for x in row)),floor) for row,floor in zip(per_tile,m)]
    peak = max(vals)
    unit = 1<<exponent
    def root(q,upper):
        n = q.numerator*unit**2
        integer = isqrt(n//q.denominator)
        if upper and integer**2*q.denominator<n:
            integer += 1
        return F(integer,unit)
    eta = root(1+original,True)*peak
    lower = (minimum_scale*max(F(0),root(1-original,False)-eta))**2
    upper = (maximum_scale*(root(1+original,True)+eta))**2
    return dict(certified=True,changed=changed,maximum_relative_derivative=str(peak),
                active_material_tile=list(map(int,np.unravel_index(vals.index(peak),base.shape[1:3]))),
                tangent_lower=str(lower),tangent_upper=str(upper),full_error=str(max(1-lower,upper-1)))
