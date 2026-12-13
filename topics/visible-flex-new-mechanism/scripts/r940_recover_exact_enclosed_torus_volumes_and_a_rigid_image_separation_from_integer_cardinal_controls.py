"""Recover exact embedded-torus volumes and a rigid Hausdorff separation."""
from fractions import Fraction as F
from math import isqrt, lcm, prod
import numpy as np
import exact_quintic_volume as quadrature


def primes():
    yield 65521
    p = (1<<29)-1
    while p > 65521:
        if all(p%q for q in range(3,isqrt(p)+1,2)):
            yield p
        p -= 2


def recover(net, den, *, embedded=True):
    # Both cardinal directions contribute a factor 120 in each coordinate.
    den = int(den)
    Q = 3*(14400*den)**3*lcm(*range(1,16))**2
    widths = [F(int(net[:,:,i].max())-int(net[:,:,i].min()),den) for i in range(3)]
    # The enclosed bounded domain lies in the convex hull of its boundary.
    limit = Q*prod(widths)
    if not embedded:
        # Translate each component to its control minimum. The two derivative bounds
        # are nx*width and ny*width, including every cardinal cell on the unit torus.
        # The six alternating terms in the signed volume integral each carry 1/3.
        limit *= 2*net.shape[0]*net.shape[1]
    x = 0
    modulus = 1
    archive = []
    old = quadrature.PRIME
    try:
        for p in primes():
            if Q%p==0:
                continue
            quadrature.PRIME = p
            v = quadrature.volume(net,den)
            value = Q*v%p
            archive.append([p,v])
            if modulus>2*limit:
                if x>modulus//2:
                    x-=modulus
                if abs(x)>limit or x%p!=value:
                    raise ArithmeticError('exact-volume reconstruction failed its independent residue')
                return F(x,Q),widths,archive
            x += modulus*((value-x)*pow(modulus,-1,p)%p)
            modulus *= p
    finally:
        quadrature.PRIME=old
    raise ArithmeticError('the available primes did not isolate the signed volume')


def separation(v1, v2, widths1, widths2, radius):
    delta = abs(abs(v1)-abs(v2))
    # The 2-sided radius-r tube on a torus has volume 2r A, and it is contained in this expanded box.
    area = min(prod(a+2*radius for a in w)/(2*radius) for w in [widths1,widths2])
    lo,hi=F(0),radius
    for _ in range(105):
        m=(lo+hi)/2
        if area*m*(1+m/radius)<=delta:
            lo=m
        else:
            hi=m
    return dict(absolute_volume_difference=str(delta),physical_area_upper=str(area),
                common_rolling_radius=str(radius),unmarked_hausdorff_lower=str(lo))
