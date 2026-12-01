"""Certified energy gaps from two ordinary center shots with signed zero counts."""
from fractions import Fraction as Q
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box, DEN, ONE, ZERO
from r935_whole_regular_meridian_wronskians_from_both_analytic_endpoints import engine, plus, scaled, times


def differential(b, z, gamma):
    variable = [Box.exact(z), ONE]
    square = times(variable, variable)
    p = times(plus([ONE], scaled(square, -1)), plus([b], scaled(square, 1-b)))
    dp = [j*v for j, v in enumerate(p) if j]
    ddp = [j*v for j, v in enumerate(dp) if j]
    H = plus(scaled(times(p, ddp), 2), scaled(times(dp, dp), -1))
    return (scaled(times(p, p), 4), [ZERO], scaled(H, gamma)), H[0]


def lower_abs(v):
    return max(v.a, -v.b, 0)


def sign(v):
    return 1 if v.a > 0 else (-1 if v.b < 0 else 0)


def hull(a, b):
    return Box(min(a.a, b.a), max(a.b, b.b))


def transition(b, k, gamma, z, size, state, cfg):
    denominator, ratio, oriented = state
    poly, _ = differential(b, z, gamma)
    matrix = None
    for factor in cfg['analytic_radius_factors']:
        try:
            radius = Q(factor)*size
            f, df = engine(poly, [ONE, ZERO], False, size, radius, cfg['terms'])
            g, dg = engine(poly, [ZERO, ONE], False, size, radius, cfg['terms'])
            matrix = ((f, k*g), (df/k, dg))
            break
        except ValueError:
            continue
    if matrix is None:
        raise ValueError('no certified local Taylor radius')
    ends = []
    for endpoint in (ratio.a, ratio.b):
        r = Box(endpoint)
        ends.append([row[denominator] + row[1-denominator]*r for row in matrix])
    ranges = [hull(ends[0][i], ends[1][i]) for i in range(2)]
    i = max(range(2), key=lambda j: lower_abs(ranges[j]))
    if sign(ranges[i]) == 0:
        raise ValueError('neither projective chart covers this entire step')
    # For each b the exact Mobius map is monotone on the enclosed incoming ratio.
    left = ends[0][1-i]/ends[0][i]
    right = ends[1][1-i]/ends[1][i]
    return i, hull(left, right), oriented*sign(ranges[i])


def shot(b, k, eigenvalue, cfg):
    gamma = Q(k*k-1)/(1-eigenvalue)
    pplus = 1/Q(b.a, DEN)-2
    z = Q(0)
    state = (0, ZERO, 1)
    last_z = z
    last_sign = 1
    count = 0
    nodes = []
    changes = []
    failures = []
    h0 = Q(1, cfg['steps_per_unit'])
    while z < Q(cfg['last_center']):
        h = min(h0, Q(cfg['last_center'])-z)
        while True:
            try:
                new = transition(b, k, gamma, z, h, state, cfg)
                break
            except ValueError as ex:
                failures.append([str(z), str(h), str(ex)])
                if h <= Q(1, cfg['smallest_step_denominator']):
                    return dict(proved=False, exception=str(ex), last_z=str(z), refinements=failures)
                h /= 2
        z += h
        state = new
        i, r, orientation = state
        fsign = orientation if i == 0 else orientation*sign(r)
        # No interval between distinct zeros can have gamma*(rho''/rho)_+*length^2 < pi^2.
        if gamma*pplus*(z-last_z)**2 >= 9:
            return dict(proved=False, exception='two zero crossings cannot be excluded in a sign gap',
                        last_z=str(z), previous_known_sign_position=str(last_z), refinements=failures)
        if fsign:
            if fsign != last_sign:
                changes.append([str(last_z), str(z)])
                count += 1
            last_z, last_sign = z, fsign
        _, H = differential(b, z, gamma)
        nodes.append([str(z), i, r.serialized(), orientation, fsign])
        if H.b < 0 and r.a > 0 and fsign:
            return dict(proved=True, lambda_value=str(eigenvalue), radial_frequency=k, endpoint=str(z),
                        signed_H=H.serialized(), final_projective_state=nodes[-1], zeros=count,
                        zero_brackets=changes, verified_centers=len(nodes), directed_trajectory=nodes, refinements=failures)
    return dict(proved=False, lambda_value=str(eigenvalue), exception='growth cone not reached',
                last_z=str(z), zeros_seen=count, last_projective_state=nodes[-1], refinements=failures)


def spectrum(b, k, cfg, save):
    attempts = []
    for width in cfg['gap_radii']:
        delta = Q(width)
        if not 0 < delta < 1:
            raise ValueError('positive energy gap radius below one required')
        left = shot(b, k, -delta, cfg)
        right = shot(b, k, delta, cfg)
        both = left['proved'] and right['proved']
        expected = 1 if k == 3 else 0
        same = both and right['zeros'] - left['zeros'] == expected
        row = dict(delta=str(delta), left=left, right=right, expected_index_jump=expected, verified_index_jump=bool(same))
        attempts.append(row)
        save(k, attempts)
        if same:
            return dict(k=k, proved=True, inverse_norm_upper=str(1/delta),
                        interval_away_from_the_known_ground=(k == 3),
                        tested_energy_interval=[str(-delta),str(delta)], attempts=attempts)
    return dict(k=k, proved=False, attempts=attempts)
