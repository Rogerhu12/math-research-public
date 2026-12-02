"""Bound the full signed R14 independent ratio of an actual returned pair on the entire circle."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import numpy as np

from affine_macro_model import metric_key, specification
from rim_darboux_split import plus, times, product, derivative, at
from verify_35d_rim import poly, power_to_bernstein, halves


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(p):
    return json.loads(p.read_bytes())


def outward(x, direction):
    y = float(x)
    if direction < 0:
        while Q(y) > x:
            y = math.nextafter(y, -math.inf)
    else:
        while Q(y) < x:
            y = math.nextafter(y, math.inf)
    return y


def bound_ratio(numer, denom, precision=Q(1, 10000)):
    npow, dpow = poly(numer), poly(denom)
    size = max(len(npow), len(dpow))
    bn = power_to_bernstein(npow + [Q(0)] * (size-len(npow)))
    bd = power_to_bernstein(dpow + [Q(0)] * (size-len(dpow)))
    witness = max((Q(i, 128) for i in range(-128, 129)),
                  key=lambda t: abs(at(numer, t))/at(denom, t))
    lower = abs(at(numer, witness))/at(denom, witness)
    assert lower > 0 and denom[0] > sum(map(abs, denom[1:]))
    todo = [(Q(-1), Q(1), bn, bd)]
    accepted = []
    splits = 0
    while todo:
        left, right, n, d = todo.pop()
        assert d[0] > 0 and d[-1] > 0
        for t, nn, dd in ((left, n[0], d[0]), (right, n[-1], d[-1])):
            val = abs(nn)/dd
            if val > lower:
                lower, witness = val, t
        if min(d) > 0:
            upper = max(abs(x)/y for x, y in zip(n, d, strict=True))
            if upper <= lower*(1+precision):
                accepted.append((left, right, upper))
                continue
        nl, nr = halves(n)
        dl, dr = halves(d)
        middle = (left+right)/2
        todo.extend(((left, middle, nl, dl), (middle, right, nr, dr)))
        splits += 1
        assert splits < 10000
    accepted.sort()
    assert accepted[0][0] == -1 and accepted[-1][1] == 1
    assert all(a[1] == b[0] for a, b in zip(accepted, accepted[1:]))
    upper = max(item[2] for item in accepted)
    assert lower <= upper <= lower*(1+precision)
    assert lower == abs(at(numer, witness))/at(denom, witness)
    encoded = [[str(a), str(b), str(c)] for a, b, c in accepted]
    return dict(lower=str(lower), upper=str(upper),
                outward=[outward(lower, -1), outward(upper, 1)],
                witness_cos2theta=str(witness), subdivisions=splits,
                covered_intervals=len(accepted),
                rational_leaf_digest=hashlib.sha256(json.dumps(encoded).encode()).hexdigest())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('field', 'geometry', 'shoulder', 'paired-receipt', 'out'):
        ap.add_argument('--'+name, type=Path, required=True)
    ap.add_argument('--side', choices=('parent', 'actual'), default='actual')
    a = ap.parse_args()
    pair = read(a.paired_receipt)
    checkpoint = read(a.paired_receipt.parent/'checkpoint.json')
    assert checkpoint['complete'] and checkpoint['receipts']['true-rim.json'] == sha(a.paired_receipt)
    reference = pair[a.side]
    sh = read(a.shoulder/'summary.json')
    assert sha(a.field) == reference['field'] == sh['specification_sha256']
    assert sh['solver_success'] and sh['fixed']
    assert sha(a.shoulder/'physical.npz') == sh['quintic_sha256'] == reference['physical']
    assert sha(a.shoulder/'state.npz') == sh['raw_sha256']
    g = read(a.geometry)
    with np.load(a.field) as z:
        w, r = Q(float(z['W'])), Q(float(z['R']))
        assert g == specification(g['log_bernstein'], z['coefficients'])
        assert metric_key(g) == z['geometry'].item() == sh['annular_metric']
        assert np.array_equal(z['Hphysical'], sh['imposed_height'])
        assert max(Q(win[2]) for win in g['macro_affine']['windows']) < r
        height = [Q(0), *map(lambda x: Q(float(x)), z['Hphysical'])]
        ht = derivative(height)
        htt = [-4*i*i*v for i, v in enumerate(height)]
        pieces = []
        for slope, second in ((z['slope'], z['second']),
                              (sh['physical_slope'], sh['physical_second'])):
            p = plus([Q(float(v)) for v in slope], [w])
            radial2 = [Q(float(v)) for v in second]
            c = plus(htt, times(p, r/(1+w*w)))
            b = plus(derivative(p), times(ht, 1/r), -1)
            e = plus(product(c, radial2), product(b, b, sines=True), -1)
            pieces.append((c, e))
        numerator = plus(pieces[1][1], pieces[0][1], -1)
        denominator = pieces[1][0]
        result = bound_ratio(numerator, denominator)
        budget = Q(pair['parent']['darboux']['independent_second']['upper'])
        lower, upper = Q(result['lower']), Q(result['upper'])
        assert lower <= Q(reference['darboux']['independent_second']['upper'])
        assert upper >= Q(reference['darboux']['independent_second']['lower'])
        record = dict(field=sha(a.field), geometry=sha(a.geometry),
                      metric=metric_key(g), shoulder_raw=sh['raw_sha256'],
                      shoulder_physical=sh['quintic_sha256'],
                      shoulder_summary=sha(a.shoulder/'summary.json'),
                      paired_receipt=sha(a.paired_receipt), side=a.side,
                      source=sha(Path(__file__)),
                      dependency_sources={name: sha(Path(__import__(name).__file__))
                                          for name in ('rim_darboux_split', 'verify_35d_rim')},
                      ratio=result, frozen_parent_budget=str(budget),
                      strict_below_budget=upper<budget,
                      strict_above_budget=lower>budget,
                      scope='Exact full nonlinear polynomial ratio on the actual stored finite cap/shoulder physical traces. Fixed-g refinement and common Cartesian closure remain separate.')
    a.out.write_text(json.dumps(record, indent=2)+'\n')
    print(json.dumps(dict(field=record['field'], bounds=result['outward'],
                         below=record['strict_below_budget'], above=record['strict_above_budget'],
                         splits=result['subdivisions'])), flush=True)


if __name__ == '__main__':
    main()
