"""Bound all-space derivatives of every post-parallel world map at every intermediate time."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import numpy as np


def read(name):
    files = list(Path('.').rglob(name))
    if len(files) != 1:
        raise ValueError((name, files))
    return np.load(files[0], allow_pickle=False)


def exact(x):
    return Q(*float(x).as_integer_ratio())


def upper_norm(vector):
    square = sum(exact(x) ** 2 for x in vector)
    den = 2 ** 48
    num, rem = divmod(square.numerator * den ** 2, square.denominator)
    root = isqrt(num)
    return Q(root + int(root ** 2 != num or rem != 0), den)


def fields(kind, width, direction, axis=None):
    n = upper_norm(direction)
    if kind == 'gaussian':
        return n * Q(607, 1000) / width, n / width ** 2
    if kind == 'pin':
        return n * Q(21, 10) / width, n * 10 / width ** 2
    e = upper_norm(axis)
    if kind == 'linear':
        return n * e * Q(5, 4), n * e * Q(71, 5) / width
    if kind == 'quadratic':
        return n * e ** 2 * Q(39, 100) * width, n * e ** 2 * Q(51, 5)
    raise ValueError(kind)


def pack(terms):
    return tuple(sum(abs(c) * jet[i] for c, jet in terms) for i in range(2))


def stage(data, name, controls, pin_count):
    width = exact(1.13)
    rows = []
    for k, co in enumerate(controls):
        axes = data[f'{name}{k}_1']
        normals = data[f'{name}{k}_2']
        squared = data[f'{name}{k}_3']
        if len(co) != len(axes) + 3 * pin_count:
            raise ValueError(('control count', name, len(co), len(axes), pin_count))
        terms = [(exact(w), fields('quadratic' if q else 'linear', width, n, e))
                 for w, n, e, q in zip(co, normals, axes, squared)]
        for i, w in enumerate(co[len(axes):]):
            terms.append((exact(w), fields('pin', exact(1.40), np.eye(3)[i % 3])))
        rows.append(pack(terms))
    return rows


def main():
    a = read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')
    raw = read('released-endpoint-parabolic-shape-controls.npz')
    model = read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    one = read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    two = read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    three = read('world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz')
    # Exact rational squared tests for maxima of the three polynomial cutoffs.
    assert Q(2) * Q(8, 9) ** 4 < Q(5, 4)
    assert (Q(1, 11) * Q(10, 11) ** 10) < Q(19, 100) ** 2
    assert (25 * Q(3, 11) ** 3 * Q(8, 11) ** 8) < Q(1, 5) ** 2
    assert 10 * Q(1, 3) * Q(8, 9) ** 4 < Q(21, 10)
    # e > sum_{k=0}^7 1/k! > (1000/607)^2
    from math import factorial
    assert sum(Q(1, factorial(k)) for k in range(8)) > Q(1000, 607) ** 2
    tables = {}
    tables['gaussian'] = [pack([(exact(c), fields('gaussian', exact(1.45), n))
                                for c, n in zip(co, ns)])
                           for co, ns in zip(a['coef'], a['world_directions'])]
    tables['curvature repair'] = [
        pack([(exact(c), fields('quadratic', exact(.55), n, e))
              for c, n, e in zip(co, ns, es)])
        for co, ns, es in zip(a['repair_proposal'], a['focal_normals'], a['focal_tangents'])]
    tables['released endpoints'] = []
    for j, factor in enumerate(model['physical_steps']):
        s = str(j)
        tables['released endpoints'].append(pack([
            (exact(factor) * exact(c), fields('quadratic', exact(raw['width']), n, e))
            for c, n, e in zip(raw['coeff' + s], raw['normals' + s], raw['tangents' + s])]))
    w1 = one['raw_world_delta'].reshape(9, -1)
    tables['first world'] = [[v * abs(exact(one['accepted_step'])) for v in row]
                             for row in stage(one, 'world_fields_', w1, 0)]
    tables['second world'] = stage(two, 'stage_world_', two['physical_coeff'], 2)
    tables['third world'] = stage(three, 'field_', three['world_controls'], 2)
    out = {}
    for name, data in tables.items():
        upper = [max(row[i] for row in data) for i in range(2)]
        out[name] = dict(time_knots=len(data),gradient_lt_one=upper[0] < 1,
                         exact_bounds=list(map(str, upper)),
                         maxima_in_millionths=[-((-a.numerator*10**6)//a.denominator) for a in upper],
                         all_knots=[[str(v) for v in row] for row in data])
    out['all_ambient_factors_diffeomorphic'] = all(rec['gradient_lt_one'] for rec in out.values())
    Path('complete-three-stage-world-derivative-enclosures.json').write_text(json.dumps(out, indent=2))
    print('RESULT ' + json.dumps({k: (v if isinstance(v, bool) else v['maxima_in_millionths'])
                                 for k,v in out.items()}), flush=True)


if __name__ == '__main__':
    main()
