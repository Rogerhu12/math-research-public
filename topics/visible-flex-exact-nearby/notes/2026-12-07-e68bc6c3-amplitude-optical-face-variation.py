"""Bound radial variation at fixed physical optical angle on both turning germs."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

def up(a, scale=10**9):
    return -((-a.numerator * scale) // a.denominator) / scale

def price(receipt):
    analytic_radius = F('.00014')
    old_radius = F('.0002')
    angular_disc = F('.000001')
    shift = F('.00000566')  # upper endpoint of 2*old_radius**(3/2)
    assert shift**2 > 4*old_radius**3
    derivative_width = F('.00017')/12
    max_prime, max_second, max_third = F('1.24'), F('2.2'), F(2000)
    # Three-lines for h''' on the working strip. South dominates both ports.
    source_width = F('.00017')
    boundary = source_width * 7/8
    rho = derivative_width
    bound = 2*F('10.756')/(source_width-boundary)**2
    # rho/boundary=2/21
    assert max_third**21 >= F('334')**19 * bound**2
    gap = angular_disc+shift
    assert gap < rho and F('2.098')+gap*max_third < max_second
    assert F('1.230')+gap*max_second < max_prime
    m = F('.65')
    assert F('.6564')-gap*max_second > m
    assert angular_disc*(F('.6564')-angular_disc*max_second/2) > shift**2*max_second/2
    assert (analytic_radius/old_radius)**3 < m**2
    rx, aw = F('.00049'), F('.00028')-angular_disc
    vbound = 2000 + 21/(rx-old_radius)**2+189*old_radius/aw**2
    bound_z = max_second**2 + max_prime*max_third*2
    # B, P are within the stated neighborhoods of the same positive real slope.
    power = F('1.16')
    assert power**3 > max_prime**2
    actual_v = power/m**2*vbound + F(5,4)*old_radius*power*bound_z/m**4
    assert (actual_v+100+4000*analytic_radius)/analytic_radius**2+200000 < 10**17
    # Real angular derivative of the old curvature coefficient V2.
    middle_radius = F('.0003')
    complex_angular = F('.00014')
    c2bound = (2000+21/(rx-middle_radius)**2+
               189*middle_radius/(F('.00028')-complex_angular)**2)/middle_radius**2
    assert c2bound < 10**17
    assert (10**11*F('.00001'))**14 >= F(91400)**13*10**17

    rows = []
    for end, source_i, d, k, l, degree in [
        (0,1,'.00000755310','11783.48',37,9),
        (1,1,'.00000918954','128175.65',30,11),
        (1,2,'.0000183790','128347',15,14),
    ]:
        tab = receipt['finiteWindowPrices'][end][source_i]
        old_d = F.from_float(tab['curvatureNormalWindow'])+F('1e-19')
        D, K = F(d), F(k)
        fac = F.from_float(tab['warpFactor']) + F('1e-10')
        top = max(map(abs, map(F.from_float, receipt['curvatureNormalTaylor'][end]['taylor'][2])))
        Kc = F.from_float(tab['curvatureQuadraticUpper'])+F('1e-8')
        warp = F.from_float(tab['warpSpatialRemainder'])+F('1e-8')
        # The receipt bounds the terms of orders >=3 by Kc - top.
        delta2 = 4*old_d**3
        phase_shift = max_second*delta2/(2*m)
        # ep and eb are relative to the slope g at the evaluation angle.
        ep = delta2*((1+shift*max_second/m)*max_third/m+(max_second/m)**2)
        eb = delta2*max_third/(6*m)
        floor_power = F('3.16')
        assert floor_power**3*m**8>=1
        changes = floor_power*((ep+eb)/((1-ep)*(1-eb))
                               +F(8,3)*max_second*phase_shift/m)
        A = warp+fac*(Kc-top +10**11*phase_shift)+top*changes
        assert D*(l+F(1,l))/2 < analytic_radius
        q = F(1,l)
        cheb = F(2*10**17,(l-1)*l**degree)
        derivative_tail = cheb*((degree+1+q/(1-q))**2+q/(1-q)**2)
        oscillation = D*(degree*(A+cheb)+derivative_tail/2)
        rows.append(dict(end=['south','north'][end],physicalWindow=d,
            ellipse=l,degree=degree,quadraticMinusFace=up(A),
            regularOpticalVariation=up(K*D+oscillation),
            afterExplicitXQuadratic=up(A*D+oscillation),
            regularOpticalEndpoint=up(K*D),
            afterExplicitEndpoint=up(A*D)))
    return dict(lockedNormalDisc=float(analytic_radius),complexVUpper=up(actual_v,1),
                   quadraticAnalyticBound=10**17, rows=rows)

if __name__=='__main__':
    path=(Path(sys.argv[1]) if len(sys.argv)>1 else
          Path(__file__).with_name('2026-12-07-e68bc6c3-amplitude-signed-turn-quadratic-receipt.json'))
    print(json.dumps(price(json.loads(path.read_text())),indent=2))
