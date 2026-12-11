"""Check the conductor-67 annular obstruction for the marked coefficient-225 curve.

Run with sage -python.  This program computes at one prime and one ray level.
"""
import hashlib
import json
from math import factorial

from sage.all import EllipticCurve, GF, PolynomialRing, ZZ, binomial, prime_range


Q = 67
C = 225
MOD = 90
BASE = GF(Q)
S_RING = PolynomialRing(BASE, "s")
S = S_RING.gen()
OLD_UNITS = 648
RAY_SIZE = 737


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def digest(values):
    data = json.dumps(values, sort_keys=True, separators=(",", ":")).encode("ascii")
    return hashlib.sha256(data).hexdigest()


def mul_old(pair, other):
    x, y = pair
    z, w = other
    return ((x * z - y * w) % MOD, (x * w + y * z - y * w) % MOD)


def extend(group, generator):
    if generator in group:
        return group
    cosets = set(group)
    g = generator
    while g not in group:
        cosets.update(mul_old(t, g) for t in group)
        g = mul_old(g, generator)
    return cosets


def old_image():
    group = {(1, 0)}
    used = []
    for ell_sage in prime_range(7, 1000):
        ell = int(ell_sage)
        if ell % 3 == 2:
            candidates = [((-ell) % MOD, 0)]
        else:
            curve = EllipticCurve(GF(ell), [0, C])
            tr = ell + 1 - int(curve.cardinality())
            y2 = 4 * ell - tr * tr
            root = ZZ(y2 // 3).isqrt()
            require(3 * root * root == y2 and (tr + root) % 2 == 0,
                    "split Frobenius polynomial is not an Eisenstein norm")
            # O_K=Z[w], w^2+w+1=0.  Both conjugate prime ideals occur.
            x = int((tr + root) // 2)
            y = int(root)
            candidates = [(x % MOD, y % MOD), ((x-y) % MOD, (-y) % MOD)]
        for generator in candidates:
            previous = len(group)
            group = extend(group, generator)
            if len(group) != previous:
                used.append((ell, list(generator), len(group)))
        require(len(group) <= OLD_UNITS, "old image too large")
        if len(group) == OLD_UNITS:
            break
    require(len(group) == OLD_UNITS, "old generators did not exhaust conductor 90")
    rotations = [(1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1)]
    require(len({mul_old(h, r) for h in group for r in rotations}) == 6 * OLD_UNITS,
            "the marked complement to the rotations failed")
    return group, used


def finite_root(poly, name):
    if poly.degree() == 1:
        return BASE, -poly[0] / poly[1]
    field = GF(Q ** int(poly.degree()), name=name, modulus=poly.monic())
    return field, field.gen()


def old_points():
    curve = EllipticCurve(BASE, [0, C])
    old_poly = curve.division_polynomial(MOD, two_torsion_multiplicity=0)
    # Delete imprimitive roots before factoring. The delta condition is tested on the point.
    for smaller in (45, 18):
        rem = old_poly.gcd(curve.division_polynomial(smaller, two_torsion_multiplicity=0))
        old_poly = old_poly // rem
    group, proof = old_image()
    for fac, exponent in old_poly.factor():
        require(exponent == 1, "old division polynomial is not separable on this range")
        field, x = finite_root(fac, "x90")
        d = x ** 3 + field(C)
        if not d:
            continue
        # This quadratic twist represents the original (x,sqrt(d)) without adjoining sqrt(d).
        twist = EllipticCurve(field, [0, field(C) * d ** 3])
        point = twist(d*x, d**2)
        if MOD*point != twist(0) or 45*point == twist(0) or 18*point == twist(0):
            continue
        cut = 30*point
        if cut == twist(0) or not cut[0]:
            continue
        omega = next(z for z in BASE if z != 1 and z**3 == 1)
        wpoint = twist(field(omega)*point[0], point[1])
        multiples = [j*point for j in range(MOD)]
        wmultiples = [j*wpoint for j in range(MOD)]
        pairs = {}
        for i, j in group:
            b = multiples[i] + wmultiples[j]
            s = b[0]**3/d**3
            h = b[0]**2*b[1]/d**4
            require(s not in pairs and h != 0, "wrong primitive orbit or branch point")
            pairs[s] = h
        return field, pairs, proof
    raise ArithmeticError("no O_K-primitive conductor-90 point")


def base_scalar(x):
    if x.parent() is BASE:
        return BASE(x)
    p = x.polynomial()
    require(p.degree() <= 0, "coefficient failed descent to F_67")
    return BASE(p[0])


def old_rational():
    field, pairs, generators = old_points()
    poles = list(pairs)
    weights = [pairs[s] for s in poles]
    # A common nonzero factor has no effect on the positive logarithmic derivatives.
    test_weights = list(weights)
    for index in range(OLD_UNITS):
        scalar = sum(test_weights, field(0))
        if scalar:
            break
        test_weights = [h*s for h, s in zip(test_weights, poles)]
    else:
        raise ArithmeticError("zero old residue function")
    pairs = {s: h/scalar for s, h in pairs.items()}
    require(all(pairs[s**Q] == h**Q for s, h in pairs.items()), "old Frobenius phase failed")

    numer, denom = S_RING.zero(), S_RING.one()
    remaining = set(poles)
    while remaining:
        root = next(iter(remaining))
        orbit = [root]
        z = root**Q
        while z != root:
            orbit.append(z)
            z = z**Q
        remaining.difference_update(orbit)
        e = len(orbit)
        if e == 1:
            poly = S-base_scalar(root)
        else:
            poly = S_RING(root.minpoly().list())
        require(poly.degree() == e, "old orbit polynomial degree")
        sample = pairs[root]
        tr = []
        over = int(field.degree()) // e
        require(e*over == int(field.degree()) and over % Q != 0, "bad descent degree")
        for _ in range(e):
            # The ambient trace repeats this orbit over times.
            total = sample if field is BASE else sample.trace()
            tr.append(BASE(total)/BASE(over))
            sample *= root
        part = S_RING([sum((poly[i+j+1]*tr[j] for j in range(e-i)), BASE(0))
                       for i in range(e)])
        require(part(root) == pairs[root]*poly.derivative()(root), "old residue sign")
        numer, denom = numer*poly+part*denom, denom*poly
    require(denom.degree() == OLD_UNITS and denom.gcd(denom.derivative()).is_one()
            and numer.gcd(denom).is_one(), "the 648 original simple poles failed")
    return numer, denom, generators, index


def compress(poly, power):
    coeffs = poly.list()
    require(all(not c or i % power == 0 for i, c in enumerate(coeffs)), "bad quotient power")
    return S_RING([BASE(c) for c in coeffs[::power]])


def make_ray():
    curve = EllipticCurve(BASE, [0, C])
    kernel = compress(compress(curve.division_polynomial(Q), Q), 3).monic()
    require(kernel.degree() == 11 and kernel.gcd(kernel.derivative()).is_one(), "etale kernel")
    q_map = curve.multiplication_by_m(Q, x_only=True)
    vn = compress(q_map.numerator(), Q)
    vd = compress(q_map.denominator(), Q)
    num, den = compress(vn**3, 3), compress(vd**3, 3)
    require(max(num.degree(), den.degree()) == Q and num.gcd(den).is_one(), "Verschiebung degree")
    deg = int(kernel.degree())
    primitive = sum((kernel[i]*num**i*den**(deg-i) for i in range(deg+1)),
                    S_RING.zero()).monic()
    require(primitive.degree() == RAY_SIZE and primitive.gcd(kernel).is_one()
            and primitive.gcd(primitive.derivative()).is_one(), "second etale ray")
    factor = min((f for f, _ in primitive.factor()), key=lambda f: f.degree())
    field, point = finite_root(factor, "s67")
    require(den(point) and not kernel(num(point)/den(point)), "selected ray point does not map to first kernel")
    return curve, field, point, primitive


def ray_values(numer, denom):
    curve, field, point, primitive = make_ray()
    q2 = Q*Q
    for a in range(2, 20):
        if (pow(a, 6*RAY_SIZE, q2) == 1 and
                all(pow(a, 6*RAY_SIZE//l, q2) != 1 for l in (11, Q))):
            break
    else:
        raise ArithmeticError("no small generator of the quotient")
    amap = curve.multiplication_by_m(a, x_only=True)
    num = compress(amap.numerator()**3, 3)
    den = compress(amap.denominator()**3, 3)
    orbit, z = [], point
    for _ in range(RAY_SIZE):
        orbit.append(z)
        require(den(z), "Lattes denominator vanished")
        z = num(z)/den(z)
    require(z == point and len(set(orbit)) == RAY_SIZE, "incomplete primitive marked orbit")
    # One evaluation per Frobenius orbit; the original numerator and denominator descended.
    values = {}
    for z in orbit:
        if z in values:
            continue
        require(denom(z), "old pole met the study ray")
        value = numer(z)/denom(z)
        initial = z
        while z not in values:
            values[z] = value
            z, value = z**Q, value**Q
        require(z == initial and values[z] == value, "field orbit did not close")
    require(len(values) == RAY_SIZE, "Frobenius changed the primitive marked set")
    return field, [values[z] for z in orbit], int(a), primitive


def wild_masses(field, values, generator, shift=0, coordinate_multiplier=1):
    masses = [field(0) for _ in range(Q)]
    counts = [0] * Q
    x, q2 = 1, Q*Q
    for i in range(RAY_SIZE):
        # x = Teich(x) * (1+q)^v mod q^2.
        exponent = ((pow(x, Q-1, q2)-1)//Q * (-coordinate_multiplier)) % Q
        masses[exponent] += values[(i+shift) % RAY_SIZE]
        counts[exponent] += 1
        x = (x*generator) % q2
    require(counts == [11]*Q, "tame/wild orbit multiplicities")
    return masses


def evaluate_jet(field, masses):
    coefficients = [
        sum((field(binomial(i, j))*masses[i] for i in range(j, Q)), field(0))
        for j in range(Q)
    ]
    require(not coefficients[0], "the full primitive marked shell must sum to zero")
    first = next((j for j, c in enumerate(coefficients) if c), Q)
    if first + 58 >= Q:
        return first, None
    u = [coefficients[first + j]/coefficients[first] for j in range(59)]
    # Logarithm in T=X-1 followed by the Stirling operator.
    logu = [field(0)]
    for k in range(1, 59):
        v = sum((i*logu[i]*u[k-i] for i in range(1, k)), field(0))
        logu.append(u[k] - v/field(k))
    stirling = [1]
    for row in range(1, 59):
        stirling = [0] + [((stirling[i] if i < row else 0)*i + stirling[i-1]) % Q
                          for i in range(1, row+1)]
    fac, result = 1, field(0)
    for k in range(1, 59):
        fac = (fac*k) % Q
        result += field(fac*stirling[k])*logu[k]

    # Independently use the finite moments in the X-monomial basis and cumulants.
    monomials = [
        sum(((-1)**(i-j)*field(binomial(i, j))*u[i] for i in range(j, 59)), field(0))
        for j in range(59)
    ]
    moments = [sum((field(pow(i, k, Q))*monomials[i] for i in range(59)), field(0))
               for k in range(59)]
    require(moments[0] == 1, "log normalization")
    cumulants = [field(0)]
    for k in range(1, 59):
        lower = sum((field(binomial(k-1, j-1))*cumulants[j]*moments[k-j]
                     for j in range(1, k)), field(0))
        cumulants.append(moments[k]-lower)
    require(result == cumulants[58], "independent cumulant and Stirling computations disagree")
    # A third computation starts with the original 67 masses, before extracting T^first.
    # In the additive coordinate z, the discarded factor is ((exp(z)-1)/z)^first.
    # Its logarithm contributes first*B_58/58, which is zero in characteristic 67.
    raw = [sum((field(pow(i, k, Q))*masses[i] for i in range(Q)), field(0))
           for k in range(first+59)]
    require(all(not c for c in raw[:first]) and raw[first], "additive order")
    normalized = [raw[first+j]*field(factorial(j)*factorial(first)) /
                  (raw[first]*field(factorial(first+j))) for j in range(59)]
    direct = [field(0)]
    for k in range(1, 59):
        direct.append(normalized[k] - sum(
            (field(binomial(k-1, j-1))*direct[j]*normalized[k-j] for j in range(1,k)),
            field(0)))
    require(result == direct[58], "original-mass additive cumulant disagrees")
    return first, int(base_scalar(result))


def coeff_digest(poly):
    return digest([int(c) for c in poly.list()])


def main():
    numer, denom, generators, normalizer = old_rational()
    field, values, generator, primitive = ray_values(numer, denom)
    first, check = evaluate_jet(field, wild_masses(field, values, generator))
    record = dict(study_prime=Q, old_generators=generators, old_orbit=OLD_UNITS,
                  old_normalizer_index=normalizer, old_numer_sha256=coeff_digest(numer),
                  old_denom_sha256=coeff_digest(denom), ray_poly_sha256=coeff_digest(primitive),
                  ray_size=RAY_SIZE, ray_field_degree=int(field.degree()), ray_generator=generator,
                  first_nonzero_within_level=(int(first) if first < Q else None))
    if check is None:
        record["status"] = "inconclusive: the second layer does not contain the full jet"
    else:
        moved = evaluate_jet(field, wild_masses(field, values, generator, shift=1))
        reparam = evaluate_jet(field, wild_masses(field, values, generator,
                                                  coordinate_multiplier=2))
        require(moved == (first, check), "marking translation changed the tested logarithm")
        require(reparam == (first, (pow(2, 58, Q)*check) % Q),
                "generator transformation disagrees with the Bernoulli correction")
        record.update(derivative=check, moved_mark=moved[1], reparametrized=reparam[1],
                      status=("nonzero: cofinite exterior support at this study prime" if check
                              else "inconclusive: the tested residue is zero"))
    print(json.dumps(record, sort_keys=True))


if __name__ == "__main__":
    main()
