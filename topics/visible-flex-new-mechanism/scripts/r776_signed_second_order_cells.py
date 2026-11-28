"""Signed second-order source and Duhamel transfer on archived complete true cap cells.

Caller supplies the R772 verified donor and durable once(key, fn) for NEW work.
Amplitude pairs are directed interval coefficients of the R734 f(cut)=1 modes
in real cos/sin order. R772 fitted coefficients first require their actual
source normalizations. No raw log, old ODE or old full homogeneous solve.
"""
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json

from r726_closed_spinor_fourier import public
from r734_true_dyadic_tail import I, D, ZERO, ONE, HALF, MID, B, profile, hull, sym, monotone_trans, positive_power
from r772_paid_true_ray import BASE_LENGTH, REFERENCE, RATIOS, radial_seams, into_interval, values, matvec, reverse, inter


MODES = (1, 4, 5, 6)
TARGETS = MODES[1:]
ZERO_COMPLEX = (ZERO, ZERO)


def pack(pair):
    return [x.bounds() for x in pair]


def amplitude_identity(amplitudes):
    data = {str(j): pack(amplitudes[j]) for j in (2, 3)}
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def product(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def scaled(c, x):
    return c*x[0], c*x[1]


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def fourier_force(r, w, wp, modes, amplitudes):
    """True e^(i j s) coefficients; output [cos j, sin j] in real normalization."""
    m = monotone_trans(1+w*w, 'sqrt')
    mu = w*w/(m*(1+m))
    g, h, v = wp/(m*w), m/r, mu/(2-mu)-1
    first, angle, bs, bss = {}, {}, {}, {}
    for j in (2, 3):
        b, d = modes[j]
        cos, sin = amplitudes[j]
        for sign in (-1, 1):
            k = sign*j
            z = (cos/2, -sign*sin/2)
            iz = (-k*z[1], k*z[0])
            first[k] = scaled(2*d+v*b, iz)
            angle[k] = scaled(d/m+mu*b, z)
            bs[k] = scaled(b, iz)
            bss[k] = scaled(-k*k*b, z)
    result = {}
    for j in MODES:
        p, q = ZERO_COMPLEX, ZERO_COMPLEX
        for k in first:
            if j-k in first:
                p = plus(p, product(first[k], angle[j-k]))
                q = plus(q, product(bs[k], bss[j-k]))
        re, im = plus(scaled(-g, p), scaled(-h*m*v/(m+1), q))
        result[j] = 2*re, -2*im
    return m, result


@dataclass(frozen=True)
class Leaf:
    left: Fraction
    right: Fraction
    matrix: tuple
    partial: tuple


def true_leaves(paid, side, j, n, depth):
    cuts = radial_seams(BASE_LENGTH*Fraction(2)**(-n))
    prefix = f'side{side}_m{j}_n{n}'
    def visit(part, level, offset):
        key = prefix+f'_p{part}_h{level}_i{offset}'
        raw = paid(key)
        if raw is None:
            yield from visit(part, level+1, 2*offset)
            yield from visit(part, level+1, 2*offset+1)
            return
        mat = values(raw)
        a, b = cuts[part:part+2]
        delta = (b-a)/(2**level)
        # Original R734 interval_step saved 1 +/- even Peano remainder
        # and positive first moments +/- odd remainder. Every subinterval
        # has no larger moment or remainder in absolute value.
        partial = (mat[0], sym(mat[1].norm()), sym(mat[2].norm()), mat[3])
        yield Leaf(a+offset*delta, a+(offset+1)*delta, mat, partial)
    return [leaf for part in range(7) for offset in range(2**depth)
            for leaf in visit(part, depth, offset)]


def signed_field(ray, n, leaves):
    """Every point of each paid primitive, bounded independently from both ends."""
    state = ray.normalized_state(n+1)
    state = (state[0], state[1]/16)
    from_in = []
    for leaf in leaves:
        from_in.append(matvec(reverse(leaf.partial), state))
        state = matvec(reverse(leaf.matrix), state)
    state = ray.normalized_state(n)
    result = [None]*len(leaves)
    for k in reversed(range(len(leaves))):
        result[k] = tuple(inter(x, y) for x, y in zip(matvec(leaves[k].partial, state), from_in[k]))
        state = matvec(leaves[k].matrix, state)
    return result


def material(side, length, t):
    l, rho = into_interval(length), into_interval(RATIOS[side])
    delta = l/B
    h = profile(t, delta)
    def slope(z):
        if z.hi <= 0 or z.lo >= 1:
            return ZERO
        a = I(max(D(0), z.lo), min(D(1), z.hi))
        return 30*a**2*(1-a)**2
    ht = (-slope((t-HALF-delta/2)/(delta/2))/delta
          +slope((t-MID+delta)/(2*delta))/(2*delta)
          -slope((t-1+delta)/(delta/2))/delta)
    x = l*t
    w = x**5/(32*positive_power(x**2/256, h))
    wp = -side*w*((5-2*h)/x+ht*monotone_trans(256/x**2, 'ln')/l)/rho
    return rho*(B-side*x), w, wp


def native_fields(side, length, r, w, states):
    rho = into_interval(RATIOS[side])
    L, R = into_interval(length), rho*B
    m2 = 1+w*w
    m = monotone_trans(m2, 'sqrt')
    fields = {}
    for j, (F, Z) in states.items():
        k = j*j
        f = (r/R)**k*F
        H = k*f/r+side*(R/r)**k*L**4*Z/(32*rho*w)
        fields[j] = (m+1)*H/(j*w), j*m2*f/(r*w)-w*H/j
    return fields


def j1_step(r, w, wp, m, dr, q):
    """Exact triangular affine transfer for one real parity from cap towards cut.

    State (z,x)=(r mu (1-mu)Y, W d). The residual nested integral uses an
    enclosure for the partial first integral throughout this same subface.
    """
    mu = w*w/(m*(1+m))
    area = r*w*w/(m*m)*q
    coupling = (wp*w*w/((m+1)*m*m)-w/(r*(m+1)))/(r*mu/m)
    dz = dr*area
    gain = dr*coupling
    dx = dr*(w*q+coupling*hull(ZERO, dr)*area)
    return dz, gain, dx


def compose_j1(current, item):
    # x <- x + gain*z + dx. current is the earlier transfer.
    z, gain, x = current
    dz, next_gain, dx = item
    return z+dz, gain+next_gain, x+next_gain*z+dx


def _charged_cell(rays, amplitudes, side, n, subdivisions, once):
    if type(subdivisions) is not int or subdivisions <= 0:
        raise ValueError('A positive integer number of new force subdivisions is required.')
    if set(amplitudes) != {2, 3}:
        raise ValueError('Need cos/sin physical amplitudes of both true source modes.')
    ray2, ray3 = rays[side, 2], rays[side, 3]
    if not max(0, ray2.first, ray3.first) <= n < min(ray2.nstar, ray3.nstar):
        raise ValueError('Choose an archived nonnegative pure polar cell with source lines at both ends.')
    paid = ray2.paid
    depth = {2:ray2.lines[n]['depth'], 3:ray3.lines[n]['depth']}
    for j in TARGETS:
        old = paid(f'side{side}_m{j}_n{n}_accepted_line')
        if old['cell'] != n:
            raise ValueError('Wrong original higher-mode homogeneous cell.')
        depth[j] = old['depth']
    leaves = {j:true_leaves(paid, side, j, n, d) for j,d in depth.items()}
    edges = {j:[u.left for u in row] for j,row in leaves.items()}
    anchors = {2:signed_field(ray2, n, leaves[2]), 3:signed_field(ray3, n, leaves[3])}
    points = sorted({Fraction(1), *(p for row in edges.values() for p in row)})
    length = BASE_LENGTH*Fraction(2)**(-n)
    rho = into_interval(RATIOS[side])
    A = amplitude_identity(amplitudes)
    j1 = [(ZERO, ZERO, ZERO) for _ in range(2)]
    # Per target primitive, accumulate its directed inhomogeneous transfer
    # using the one true physical forcing field on the common refinement.
    source = {j:[[ZERO_COMPLEX, ZERO_COMPLEX] for _ in leaves[j]] for j in TARGETS}
    signed_hulls = {}
    for u, v in zip(points, points[1:]):
        indices = {j:bisect_right(edges[j], u)-1 for j in edges}
        fields = {j:anchors[j][indices[j]] for j in (2, 3)}
        for i in range(subdivisions):
            left = u+(v-u)*i/subdivisions
            right = u+(v-u)*(i+1)/subdivisions
            def forcing():
                t = hull(into_interval(left), into_interval(right))
                r, w, wp = material(side, length, t)
                vals = native_fields(side, length, r, w, fields)
                m, q = fourier_force(r, w, wp, vals, amplitudes)
                dt = into_interval(right-left)
                dr = -side*rho*into_interval(length)*dt
                pairs = [j1_step(r, w, wp, m, dr, x) for x in q[1]]
                out = {}
                for j in TARGETS:
                    k, R, L = j*j, rho*B, into_interval(length)
                    scale_s = r*w/(j*m*m)
                    a = (-side*rho*L*(R/r)**k*scale_s,
                         32*k*rho*rho*(r/R)**k*w*scale_s/(r*L**3))
                    kernel = leaves[j][indices[j]].partial
                    out[str(j)] = [pack(scaled(-dt, matvec(kernel, scaled(x, a)))) for x in q[j]]
                return dict(Q={str(j):pack(x) for j,x in q.items()},
                            first=[pack(z) for z in pairs], higher=out)
            ident = f'r776_v1_{A}_s{side}_n{n}_{left.numerator}_{left.denominator}_{right.numerator}_{right.denominator}'
            row = once(ident, forcing)
            for j in MODES:
                q = values(row['Q'][str(j)])
                signed_hulls[j] = q if j not in signed_hulls else tuple(hull(x,y) for x,y in zip(signed_hulls[j],q))
            for parity in range(2):
                j1[parity] = compose_j1(j1[parity], values(row['first'][parity]))
                for j in TARGETS:
                    loc = source[j][indices[j]]
                    loc[parity] = plus(loc[parity], values(row['higher'][str(j)][parity]))
    high = {}
    for j in TARGETS:
        shifts = []
        for parity in range(2):
            state = ZERO_COMPLEX
            for leaf, forcing in zip(reversed(leaves[j]), reversed(source[j])):
                state = plus(matvec(leaf.matrix, state), forcing[parity])
            shifts.append(pack((state[0], 16*state[1])))
        M = paid(f'side{side}_m{j}_n{n}_depth{depth[j]}_complete')
        high[str(j)] = dict(M=M, J=shifts)
    return dict(side=side, n=n, physical_R=into_interval(RATIOS[side]*REFERENCE).bounds(),
                native_cos_sin={str(j):pack(amplitudes[j]) for j in (2,3)}, amplitude_sha256=A,
                original_primitive_counts={str(j):len(v) for j,v in leaves.items()},
                signed_Q_range={str(j):pack(x) for j,x in signed_hulls.items()},
                new_force_faces=(len(points)-1)*subdivisions, j1_cap_toward_cut=[pack(v) for v in j1],
                higher_cut_toward_cap=high, original_full_ODE_evaluations=0)


def charged_cell(rays, amplitudes, side, n, subdivisions, once):
    """Return a durable original-cell signed response. An absent original member raises KeyError.

    once must separate scientific source and donor identities in its enclosing
    book. Its partial-face keys do not depend on how other faces were scheduled.
    """
    public()
    a = amplitude_identity(amplitudes)
    key = f'r776_cell_v1_{a}_s{side}_n{n}_ref{subdivisions}'
    return once(key, lambda: _charged_cell(rays, amplitudes, side, n, subdivisions, once))
