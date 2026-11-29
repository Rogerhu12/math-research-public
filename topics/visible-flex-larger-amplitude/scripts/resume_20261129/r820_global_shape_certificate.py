"""Continuous R820 registration criterion for one frozen R821 Fourier/Hermite shell.

The map is the exact real function of its supplied IEEE binary64 coefficients.
Radial coefficients use increasing powers of normalized cell t in [0, 1].
Positive Fourier coefficients have weight two, including a halved Nyquist
coefficient when the caller constructed its curve from an even real FFT.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
import math
from pathlib import Path

import numpy as np


# Decimal truncation of pi. Both bounding rational numbers are used below.
_PI_DEN = 10**50
_PI_LO = Fraction(314159265358979323846264338327950288419716939937510, _PI_DEN)
_PI_HI = _PI_LO + Fraction(1, _PI_DEN)
_ZERO = Fraction(0)
_ONE = Fraction(1)


def rational(value):
    if isinstance(value, str) and "0x" in value.lower():
        return Fraction.from_float(float.fromhex(value))
    if isinstance(value, (float, np.floating)):
        return Fraction.from_float(float(value))
    return Fraction(value)


def directed(value, upper):
    number = float(value)
    represented = Fraction.from_float(number)
    if upper and represented < value:
        return math.nextafter(number, math.inf)
    if not upper and represented > value:
        return math.nextafter(number, -math.inf)
    return number


def outward_pair(lo, hi):
    return directed(lo, False), directed(hi, True)


def exact_trig_near_zero(x):
    """Rational Lagrange bounds at an exact rational |x|<=1."""
    if abs(x) > 1:
        raise ValueError("the reduced trigonometric argument must lie in [-1,1]")
    square = x*x
    cterm, sterm = _ONE, x
    cosine, sine = cterm, sterm
    for n in range(1, 13):
        cterm *= -square / ((2*n-1)*(2*n))
        sterm *= -square / ((2*n)*(2*n+1))
        cosine += cterm
        sine += sterm
    cerr = abs(x)**25 / math.factorial(25)
    serr = abs(x)**26 / math.factorial(26)
    return (cosine-cerr, cosine+cerr), (sine-serr, sine+serr)


@lru_cache(maxsize=8)
def circle_endpoints(cells):
    endpoints = []
    for j in range(cells):
        quarter = (8*j + cells)//(2*cells)
        multiple = Fraction(4*j - quarter*cells, 2*cells)
        halfwidth = abs(multiple)*(_PI_HI-_PI_LO)/2
        argument = multiple*(_PI_LO+_PI_HI)/2
        cos, sin = exact_trig_near_zero(argument)
        c = (cos[0]-halfwidth, cos[1]+halfwidth)
        s = (sin[0]-halfwidth, sin[1]+halfwidth)
        negc, negs = (-c[1], -c[0]), (-s[1], -s[0])
        c, s = ((c,s), (negs,c), (negc,negs), (s,negc))[quarter%4]
        endpoints.append((outward_pair(*c), outward_pair(*s)))
    return endpoints


def contains_quarter(low, high, quarter, cells):
    period = 4*cells
    return (4*low-quarter*cells+period-1)//period <= (4*high-quarter*cells)//period


def harmonic_bounds(k, first, count, cells):
    endpoint = circle_endpoints(cells)
    out = np.empty((count,4), dtype=np.float64)
    for row, j in enumerate(range(first,first+count)):
        low, high = k*j, k*(j+1)
        (c0,s0), (c1,s1) = endpoint[low%cells], endpoint[high%cells]
        out[row] = (
            -1.0 if contains_quarter(low,high,2,cells) else min(c0[0],c1[0]),
            1.0 if contains_quarter(low,high,0,cells) else max(c0[1],c1[1]),
            -1.0 if contains_quarter(low,high,3,cells) else min(s0[0],s1[0]),
            1.0 if contains_quarter(low,high,1,cells) else max(s0[1],s1[1]),
        )
    return [out[:,i,None,None,None] for i in range(4)]


def add_interval(alo, ahi, blo, bhi):
    return np.nextafter(alo+blo,-np.inf), np.nextafter(ahi+bhi,np.inf)


def product_interval(alo, ahi, blo, bhi):
    p, q, r, s = alo*blo, alo*bhi, ahi*blo, ahi*bhi
    return (np.nextafter(np.minimum(np.minimum(p,q),np.minimum(r,s)),-np.inf),
            np.nextafter(np.maximum(np.maximum(p,q),np.maximum(r,s)),np.inf))


def bernstein_interval(powers):
    # For degree 5, b_l = sum_{j<=l} binom(l,j)/binom(5,j) * a_j.
    lower = np.zeros_like(powers)
    upper = np.zeros_like(powers)
    for ell in range(6):
        lo, hi = powers[:,0].copy(), powers[:,0].copy()
        for j in range(1,ell+1):
            weight = Fraction(math.comb(ell,j),math.comb(5,j))
            wl, wh = outward_pair(weight,weight)
            part = product_interval(powers[:,j],powers[:,j],wl,wh)
            lo, hi = add_interval(lo,hi,*part)
        lower[:,ell], upper[:,ell] = lo, hi
    return lower, upper


def continuous_annulus_bounds(coeff, cells):
    rl, rh = bernstein_interval(coeff.real)
    il, ih = bernstein_interval(coeff.imag)
    rho2, zmin, zmax = 0.0, math.inf, -math.inf
    block = 12
    for first in range(0,cells,block):
        count = min(block,cells-first)
        lo, hi = rl[None,:,:,0,:], rh[None,:,:,0,:]
        for k in range(1,coeff.shape[2]):
            cl, ch, sl, sh = harmonic_bounds(k,first,count,cells)
            ac = product_interval(rl[None,:,:,k,:],rh[None,:,:,k,:],cl,ch)
            bs = product_interval(il[None,:,:,k,:],ih[None,:,:,k,:],sl,sh)
            dl, dh = add_interval(*ac,-bs[1],-bs[0])
            # Multiplication by 2 is exact on finite binary64 results.
            lo, hi = add_interval(lo,hi,2*dl,2*dh)
        # Every radial evaluation is a convex combination over ell, with
        # the same nonnegative weights in all three coordinates. Its norm
        # is bounded by the maximum norm of those vector control points.
        xy = np.maximum(np.abs(lo[...,:2]),np.abs(hi[...,:2]))
        square = np.nextafter(xy*xy,np.inf)
        upper_radius_squared = np.nextafter(square[...,0]+square[...,1],np.inf)
        rho2 = max(rho2,float(np.max(upper_radius_squared)))
        zmin = min(zmin,float(np.min(lo[...,2])))
        zmax = max(zmax,float(np.max(hi[...,2])))
    if not all(map(math.isfinite,(rho2,zmin,zmax))):
        raise ValueError("the Cartesian interval bounds overflowed")
    return rho2,zmin,zmax


def positive_sqrt_enclosure(q):
    """Exact rational bracket using an integer square root, including q=0."""
    if q < 0:
        raise ValueError("negative squared radius")
    denominator = 1 << 90
    low = math.isqrt((q.numerator*denominator**2)//q.denominator)
    lo = Fraction(low,denominator)
    return lo, lo if lo*lo == q else Fraction(low+1,denominator)


def tilt_bounds(value):
    if isinstance(value, dict) and "angle_radians" in value:
        theta = rational(value["angle_radians"])
        cosine,sine = exact_trig_near_zero(theta)
        return sine,cosine,{"angle_radians_exact":str(theta)}
    if isinstance(value, dict):
        low,high = map(rational,value["sine_interval"])
    else:
        low = high = rational(value)
    if not (-1 < low <= high < 1):
        raise ValueError("expected a finite sine interval on the positive-cosine branch")
    maxabs = max(abs(low),abs(high))
    minabs = 0 if low <= 0 <= high else min(abs(low),abs(high))
    cl = positive_sqrt_enclosure(1-maxabs*maxabs)[0]
    ch = positive_sqrt_enclosure(1-minabs*minabs)[1]
    return (low,high),(cl,ch),{"sine_interval_exact":[str(low),str(high)],"cosine_branch":"positive"}


def two_dyadic_heights(lower, upper):
    if not lower < upper:
        return []
    denominator = 1
    while True:
        first = (lower.numerator*denominator)//lower.denominator + 1
        if Fraction(first+1,denominator) < upper:
            return [str(Fraction(first,denominator)),str(Fraction(first+1,denominator))]
        denominator *= 2


def certify(out, knots, coefficients, center, sin_tilt, *, angular_cells=256):
    """Save finite conclusions for the represented continuous shell, in one runner-local file."""
    knots = np.asarray(knots)
    c = np.asarray(coefficients)
    if knots.dtype.kind != "f" or knots.dtype.itemsize != 8 or knots.ndim != 1:
        raise ValueError("knots must be one binary64 vector")
    if c.dtype.kind != "c" or c.dtype.itemsize != 16:
        raise ValueError("expected complex binary64 Fourier coefficients")
    if c.ndim != 4 or c.shape[:2] != (len(knots)-1,6) or c.shape[2]<1 or c.shape[3]!=3:
        raise ValueError("expected (radial intervals,6,positive frequencies including DC,3)")
    if len(knots)<2 or not np.isfinite(knots).all() or not (knots[1:]>knots[:-1]).all():
        raise ValueError("expected finite and strictly increasing radial knots")
    if not np.isfinite(c).all() or not isinstance(angular_cells,int) or angular_cells<4:
        raise ValueError("expected finite coefficients and at least four complete angular intervals")
    cx,cy,h = map(rational,center)
    sine,cosine,tilt = tilt_bounds(sin_tilt)
    if cosine[0] <= 0:
        raise ValueError("the R820 registration requires the positive cosine branch")
    with np.errstate(over="raise",invalid="raise",under="ignore"):
        radius_squared,zlow,zhigh = continuous_annulus_bounds(c,angular_cells)
    zlo,zhi = rational(zlow),rational(zhigh)
    sat = max(abs(sine[0]),abs(sine[1]))
    a, rc, zw = Fraction(".075"),Fraction(".043"),Fraction(".28")
    rho_center = positive_sqrt_enclosure(cx*cx+cy*cy)[1]
    rho_grip = rho_center+a+zw*sat
    grip_zmin,grip_zmax = h-a*sat, h+zw*cosine[1]+a*sat
    lower = max(_ZERO,zhi,h+Fraction(".0336")*cosine[1]+a*sat)
    upper = h+Fraction(".201")*cosine[0]-rc*sat
    small_radius = Fraction(".28")
    checks = {
        "entire_motion_horizontal_diameter_below_0_56":
            rational(radius_squared)<small_radius**2 and rho_grip<small_radius,
        "entire_motion_strictly_above_deep_section":
            min(zlo,grip_zmin)>Fraction("-.14"),
        "upper_extent_strictly_below_magnitude_of_unique_lowest_point":
            max(zhi,grip_zmax)<Fraction(".37999"),
        "two_genuine_isolated_full_tilted_cylinder_sections":
            lower<upper and (sine[1]<0 or sine[0]>0),
    }
    data = {
        "schema":"r820-continuous-registration-of-stored-r821-field-v1",
        "coefficient_definition":"Per radial knot interval, increasing normalized powers 0..5, DC plus twice real positive-frequency exp(i*k*phi).",
        "whole_ieee_input":{"radial_knots_f64_le_sha256":sha256(np.ascontiguousarray(knots,dtype="<f8").tobytes()).hexdigest(),
                            "coefficients_c128_le_sha256":sha256(np.ascontiguousarray(c,dtype="<c16").tobytes()).hexdigest(),
                            "coefficient_shape":list(c.shape),"center_exact":[str(cx),str(cy),str(h)],"registered_Ry":tilt},
        "angular_intervals":angular_cells,
        "annulus_horizontal_radius_squared_upper":radius_squared,
        "annulus_z_interval":[zlow,zhigh],
        "true_grip_horizontal_radius_upper":directed(rho_grip,True),
        "true_grip_z_interval":[directed(grip_zmin,False),directed(grip_zmax,True)],
        "isolated_height_open_interval_inner_bounds":[directed(lower,True),directed(upper,False)],
        "continuous_geometric_inequalities":checks,
        "two_exact_isolated_section_heights":two_dyadic_heights(lower,upper),
        "whole_field_delta_E_strictly_positive_by_R820":all(checks.values()),
        "scope":"Exact real Fourier/Hermite finite representative with its R680 rigid outer cap, R655 rigid grip, Ry tilt, common center and phase conjugation. This calculation uses all coordinates of every radial cell and all physical angles. A failed sufficient inequality is inconclusive. This predicate makes no inference about the common metric, reach, or convergence of the finite representative.",
    }
    output = Path(out)
    output.mkdir(parents=True,exist_ok=True)
    (output/"continuous-shape-distance.json").write_text(json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+"\n")
    return data
