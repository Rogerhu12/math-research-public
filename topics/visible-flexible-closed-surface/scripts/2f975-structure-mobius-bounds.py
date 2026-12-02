"""Rational full-time transfer for the three-mark closed waist under normalized Mobius motion."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
import json


def decimal(q, upward):
    with localcontext() as ctx:
        ctx.prec = 50
        ctx.rounding = 'ROUND_CEILING' if upward else 'ROUND_FLOOR'
        return str((Decimal(q.numerator) / Decimal(q.denominator)).quantize(Decimal('1e-15')))


def bound(diameter, strain, material):
    radius = F('1.85')
    reach = F('.370')
    beta = F(1, 2**29)
    low = (1-beta*radius)**2
    high = (1+beta*radius)**2
    distance = (high-1)*radius + high*beta*radius**2/(1-beta*radius)
    rnew = low*reach/(1+beta*(radius+reach))**2
    strain = max(strain, F('.00049')**2)
    high_metric = (high/low)**2*(1+strain)
    low_metric = (low/high)**2*(1-strain)
    return {
        'displacement_up': decimal(distance, True),
        'reach_down': decimal(rnew, False),
        'reach_over_D_down': decimal(rnew/diameter, False),
        'all_O3_material_over_D_down': decimal((material-distance)/diameter, False),
        'raw_shift_reference_error_up': decimal(max(high_metric-1, 1-low_metric), True),
        'raw_shift_own_initial_error_up': decimal(high_metric/(1-strain)-1, True),
    }


if __name__ == '__main__':
    r395 = bound(F('3.688972'), F('.018917182'), 2*(F('1.5858100')-F('1.4816970308')))
    r434 = bound(F('3.693036'), F('.00005799817'), F(97987313074085558391723, 500000000000000000000000))
    r435 = bound(F('3.690130'), F('.00005096396'), F('.19597566530116'))
    print(json.dumps({'R395': r395, 'R434': r434, 'R435': r435}, sort_keys=True))
