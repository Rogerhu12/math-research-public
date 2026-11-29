"""R860. New all-angle vertical-plane shoulder; the dimensionless outer inputs are paid donor fields.

The numerical height integral is made explicit by its order and all physical
branch reads are separate native units. The true continuum theorem concerns
the actual integral. Frozen finite surfaces are assembled from a common set of
radial two-jets and checked independently.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq

T = .75
RB = 1.05
ZTOP = -.45
BOTTOM = -.81
CUT = 1 / 512
SIM = RB / .22
RE = RB - SIM * CUT
B = .0705
DELTA = .08
EPS = .002
HALF_KNOTS = np.array([0., EPS, 2 * EPS, 1 - EPS, 1.])
RAY_DEFINITION = 'R860-Rb1.05-top-.45-projection-UT-p-height-real-root-v1'


def dot(a, b):
    return np.real(np.conj(a) * b)


def smooth(x):
    return x**3 * (10 + x * (-15 + 6 * x))


def primitive_smooth(x):
    return x**4 * (2.5 + x * (-3 + x))


def edge(sigma, mother):
    # mother is R855 radial_data(T0, ...) [..,W,Wp,v,v1,total]; the last
    # three entries have no physical similarity or physical height offset.
    raw = np.asarray(mother, dtype=float)
    if raw.shape != (9,) or not np.all(np.isfinite(raw)):
        raise ValueError('full actual donor cut and its original nine scalars required')
    _, _, _, _, _, _, v, v1, total = raw
    if not (abs(v) < 1.e-10 and abs(v1 / SIM) < 1.e-8 and abs(SIM * total) < 2.1e-8):
        raise ValueError('actual dimensionless outer cut outside the proved bounds')
    a = np.exp(1j * sigma)
    c = np.cos(2 * sigma)
    u0 = T * a - T**3 * a**-3 / 3
    ur = a - T**2 * a**-3
    urr = -2 * T * a**-3
    speed = abs(ur)
    xi = ur / speed
    along = dot(u0, xi)
    # Rationalized positive intersection with the enclosing physical circle.
    d = (RE**2 - abs(u0)**2) / (np.sqrt(along**2 + RE**2 - abs(u0)**2) + along)
    end = u0 + d * xi
    re1 = dot(end, xi) / RE
    re2 = (1 - re1**2) / RE
    z0, z1 = T**2 * c, ZTOP - SIM * total
    gi1 = 2 * T * c / speed
    grad = 2 * T * np.conj(a) / (1 - T**2)
    gi2 = (2 * c - dot(grad, urr)) / speed**2
    go1 = v * re1
    go2 = (-v1 / SIM) * re1**2 + v * re2
    p0, p1 = gi1 / np.hypot(1, gi1), go1 / np.hypot(1, go1)
    k0, k1 = gi2 / np.hypot(1, gi1)**3, go2 / np.hypot(1, go1)**3
    wi = B * (1 + np.hypot(p0, DELTA))
    wo = B * (1 + 1.e-9)
    if np.any(d - wi - wo <= .0024) or np.any(abs(k0) > 2.93):
        raise ArithmeticError('actual ray failed the full-angle source margin')
    return dict(u0=u0, xi=xi, d=d, z0=z0, z1=z1, p0=p0, p1=p1, k0=k0, k1=k1,
                gi1=gi1, gi2=gi2, go1=go1, go2=go2, wi=wi, wo=wo)


def ramps(v):
    v = np.clip(np.asarray(v), 0., 1.)
    root = np.clip((v - EPS) / EPS, 0., 1.)
    tip = np.clip((1 - v) / EPS, 0., 1.)
    z = np.clip(v / EPS, 0., 1.)
    den = 1 - 2 * EPS
    a = np.select([v < EPS, v < 2 * EPS, v <= 1 - EPS],
                  [0., EPS * primitive_smooth(root), v - 1.5 * EPS],
                  default=den - EPS * primitive_smooth(tip)) / den
    ad = np.select([v < EPS, v < 2 * EPS, v <= 1 - EPS],
                   [0., smooth(root), 1.], default=smooth(tip)) / den
    kick = v * (1 - smooth(z))
    kick_d = (1 - smooth(z)) - 30 * v * z**2 * (1-z)**2 / EPS
    return a, ad, kick, kick_d


def slope(e, lam, x):
    ell = np.asarray(x) * e['d']
    mid = np.ones_like(ell) * lam
    p = mid
    k = np.zeros_like(mid)
    h_lambda = np.ones_like(mid)
    for v, width, base, kd, inward in ((ell / e['wi'], e['wi'], e['p0'], e['k0'], 1.),
            ((e['d'] - ell) / e['wo'], e['wo'], e['p1'], e['k1'], -1.)):
        a, ad, kick, kick_d = ramps(v)
        use = v <= 1
        p = np.where(use, base + (lam - base)*a + inward*width*kd*kick, p)
        k = np.where(use, inward*(lam - base)*ad/width + kd*kick_d, k)
        h_lambda = np.where(use, a, h_lambda)
    if not np.all(np.abs(p) < 1):
        raise ArithmeticError('physical graph leaves its actual positive projection')
    g = np.sqrt((1-p)*(1+p))
    return p/g, k/g**3, h_lambda/g**3, k


@lru_cache(maxsize=16)
def gauss(order):
    if not 6 <= order <= 256:
        raise ValueError('unsupported positive full-band Gauss order')
    return np.polynomial.legendre.leggauss(order)


def quadrature(e, x, order):
    if not 0 <= x <= 1:
        raise ValueError('outside the new full shoulder')
    knots = np.unique(np.r_[0., x, np.clip(HALF_KNOTS*e['wi']/e['d'],0,x),
                             np.clip(1-HALF_KNOTS*e['wo']/e['d'],0,x)])
    nodes, w = gauss(order)
    b = np.diff(knots)/2
    return ((knots[:-1,None]+b[:,None]*(1+nodes)).ravel(),
            (e['d']*b[:,None]*w).ravel())


def sample_ray(sigma, mother, xs, order):
    e = edge(float(sigma), mother)
    nodes, w = quadrature(e, 1., int(order))
    def balance(lam):
        z = slope(e, lam, nodes)[0]
        return float(w @ z - (e['z1']-e['z0']))
    bound = 1 - 2.**-32
    limits = (balance(-bound), balance(bound))
    if not limits[0] < 0 < limits[1]:
        raise ArithmeticError('the actual weighted branch was not bracketed')
    lam = brentq(balance, -bound, bound, xtol=2.**-51, rtol=2.**-50)
    xs = np.asarray(xs, dtype=float)
    if xs.ndim != 1 or np.any(np.diff(xs)<=0) or xs[0]!=0. or xs[-1]!=1.:
        raise ValueError('strict complete radial net including both endpoints required')
    dz, ddz, _, _ = slope(e, lam, xs)
    zz = np.empty_like(xs)
    for j,x in enumerate(xs):
        nn, ww = quadrature(e, float(x), int(order))
        zz[j] = e['z0'] + ww @ slope(e, lam, nn)[0]
    raw_end = float(zz[-1] - e['z1'])
    # The finite canonical Hermite tensor is anchored literally at both hard
    # positions and has the two physical x-jets of the endpoint graphs.
    zz[[0,-1]] = [e['z0'],e['z1']]
    dz[[0,-1]] = [e['gi1'],e['go1']]
    ddz[[0,-1]] = [e['gi2'],e['go2']]
    dr, ddr, jac, curvature = slope(e,lam,nodes)
    length = float(w @ np.hypot(1., dr))
    record = dict(sigma=float(sigma), root=float(lam), bracket=list(limits), relation_at_root=raw_end,
                  lambda_derivative=float(w@jac), positive_middle=float(e['d']-e['wi']-e['wo']),
                  true_space_meridian_quadrature_length=length, sampled_meridian_curvature=float(max(abs(curvature))),
                  cut_angle=float(np.angle(e['u0']+e['xi']*e['d'])), mother_fields=np.asarray(mother))
    return dict(heights=np.stack((zz,dz*e['d'],ddz*e['d']**2)), record=record)


def canonical_tensor(book, axes, angle_count, order, mother, source_id):
    """Full odd angular net, real C² radial endpoint nodal data. No reused paid R855 ray is renamed."""
    x = np.asarray(axes,float)
    if angle_count%2!=1 or angle_count<9:
        raise ValueError('whole odd angular net required')
    ss = np.arange(angle_count) * (2*np.pi/angle_count)
    ans = []
    signature=[RAY_DEFINITION,source_id,x.tolist(),int(angle_count),int(order),np.asarray(mother).tolist()]
    for j,s in enumerate(ss):
        def make(s=s):
            return sample_ray(s,mother,x,order)
        ans.append(book.unit('r860_new_physical_meridian_height_and_two_radial_jets',signature+[j],make))
    def materialize():
        heights=np.stack([z['heights'] for z in ans],axis=0)
        # Exact hard endpoint analytic jets are imposed by the consumer, which
        # reads these coefficients only at interior shared radial knots.
        coeff=np.fft.rfft(heights[:,:,1:-1],axis=0)/angle_count
        return dict(x=x,angular_count=angle_count,interior_radial_two_jets_Fourier=coeff,
                    ray_records=[z['record'] for z in ans],mother=np.asarray(mother,float))
    return book.unit('r860_actual_full_odd_angle_two_jet_tensor',signature,materialize)
