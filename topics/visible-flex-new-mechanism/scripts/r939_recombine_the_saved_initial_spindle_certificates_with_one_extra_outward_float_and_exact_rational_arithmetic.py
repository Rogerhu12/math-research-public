"""Recombine the two hash-pinned certificate summaries using exact fractions."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path


def above(x):
    return Q(math.nextafter(float(x), math.inf))


def below(x):
    return Q(math.nextafter(float(x), -math.inf))


def decimal(x, digits, upper):
    multiple = 10**digits
    integer = (math.ceil if upper else math.floor)(x * multiple)
    sign = '-' if integer < 0 else ''
    whole, part = divmod(abs(integer), multiple)
    return f'{sign}{whole}.{part:0{digits}d}'


def transfer(B, eta, L):
    assert 0 <= eta < 1 and L >= 0 and B > 0
    return ((1 + eta) * B + L) / (1 - eta)**2


def main(args, cfg):
    reports = []
    for key in ('analytic_return', 'junction_return'):
        path = args.input / key / 'summary.json'
        raw = path.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == cfg[key]['summary']['sha256']
        reports.append(json.loads(raw))
    a, j = reports
    assert a['passes'] and j['passes']
    r = Q(.30)
    loss = above(max(row[1] for row in a['signed_rows']))
    ds = above(max(row[2] for row in a['signed_rows']))
    d0, d1, d2 = map(above, a['analytic_endpoint_log_jets'])
    assert 0 <= d0 < 1
    # exp(x) <= 1/(1-x) on 0 <= x < 1.
    ex = 1 / (1 - d0)
    R = Q('1.47335735050') - r + ds
    eta = ex - 1 + R*ex*d1
    L = 2*ex*d1 + R*ex*(d2+d1*d1)
    B = max(transfer(Q(500,299)+loss, eta, L), -below(a['analytic_center_lower']))
    changes = [max(above(row[i]) for row in j['ratio_jet_bounds']) for i in range(3)]
    A, D, DD = changes
    eta2 = A + ex*R*D
    L2 = 2*D + ex*R*DD
    Bfinal = transfer(B, eta2, L2)
    focal = 1/Bfinal - r
    cap = above(j['analytic_cap']['origin_radius'])
    cap_floor = below(j['analytic_cap']['meridian_floor'])
    outer = (1+A)*ex*R + r
    diameter = 2*max(outer, cap, Q('1.395656565'))
    target = Q(2979,10000)
    assert focal > target and Q('.29794') > target and cap_floor > r
    assert diameter / 10 < target
    assert below(a['minimum_analytic_horizontal_support']) > 0
    assert below(a['minimum_analytic_section_radius']) > 0
    out = dict(status='complete', passes=True, upper_cap_radius=decimal(cap,15,True),
        free_outer_radius=decimal(outer,15,True), diameter=decimal(diameter,15,True),
        diameter_tenth=decimal(diameter/10,15,True), cleaned_minimum_focal=decimal(focal,15,False),
        analytic_curvature_lower=decimal(-B,15,False), cleaned_curvature_lower=decimal(-Bfinal,15,False),
        receiver_radius_floor=decimal(cap_floor,15,False), tube_exact=str(target))
    (args.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ['config','input','out']:
        parser.add_argument('--'+name, required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True)
    main(args,json.loads(args.config.read_bytes()))
