"""Exact rational local projection bounds conditional on actual point boxes and reach.

No geometric point or normal is generated here. Coordinates are centers of
verified boxes, not asserted exact surface points. True curved-rim gluing and
the global degree checks are separate. Outputs are Fractions; serialize actual
per-face data into scientific artifacts rather than repository reports.
"""
from fractions import Fraction
from math import isqrt
from itertools import combinations


def rational(x):
    """Float centers are interpreted as their exact binary rational values."""
    return x if isinstance(x, Fraction) else Fraction(x)


def sqrt_bracket(x, bits=96):
    x = rational(x)
    if x < 0 or bits < 16:
        raise ValueError("Nonnegative radicand and at least sixteen bits required")
    den = 1 << int(bits)
    n = isqrt((x.numerator << (2 * int(bits))) // x.denominator)
    lo = Fraction(n, den)
    return lo, lo if lo * lo == x else Fraction(n + 1, den)


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), Fraction(0))


def subtract(x, y):
    return tuple(a - b for a, b in zip(x, y))


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1],
            x[2] * y[0] - x[0] * y[2],
            x[0] * y[1] - x[1] * y[0])


def polygon_quadratic_max(a, b, c, inverse_gram):
    """Exact max on |u0|<=a, |u1|<=b, |u0-u1|<=c, including degeneracy."""
    a, b, c = map(rational, (a, b, c))
    if min(a, b, c) < 0:
        raise ValueError("Band widths must be nonnegative")
    rows = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))
    bounds = (a, a, b, b, c, c)
    vertices = set()
    for i, j in combinations(range(6), 2):
        x, y = rows[i], rows[j]
        det = x[0] * y[1] - x[1] * y[0]
        if not det:
            continue
        u = ((bounds[i] * y[1] - x[1] * bounds[j]) / det,
             (x[0] * bounds[j] - bounds[i] * y[0]) / det)
        if all(dot(row, u) <= bound for row, bound in zip(rows, bounds)):
            vertices.add(u)
    if not vertices:
        raise ArithmeticError("A nonempty bounded band polygon lost all vertices")
    q00, q01, q11 = inverse_gram
    values = [(q00 * u[0]**2 + 2 * q01 * u[0] * u[1] + q11 * u[1]**2, u)
              for u in vertices]
    value, maximizer = max(values)
    return value, maximizer, tuple(sorted(vertices))


def face_box_certificate(vertices, errors, reach, regions=None, bits=96):
    """Bound one affine face, optionally in polygonal barycentric subregions.

    vertices: three rational 3D centers.
    errors: three certified Euclidean point-error radii.
    reach: the positive radius assumed or independently proved.
    regions: each region is a list of rational barycentric triples. Its convex
      hull is the requested subregion. A caller claiming a full-face bound must
      separately verify that these regions cover the entire triangle.
    """
    V = tuple(tuple(map(rational, v)) for v in vertices)
    e = tuple(map(rational, errors))
    r = rational(reach)
    if len(V) != 3 or any(len(v) != 3 for v in V) or len(e) != 3:
        raise ValueError("Exactly three three-dimensional centers and errors required")
    if r <= 0 or min(e) < 0:
        raise ValueError("Positive reach and nonnegative certified errors required")
    E0, E1 = subtract(V[1], V[0]), subtract(V[2], V[0])
    g00, g01, g11 = dot(E0, E0), dot(E0, E1), dot(E1, E1)
    det = g00 * g11 - g01 * g01
    if det <= 0:
        raise ValueError("The comparison triangle must be nondegenerate")
    Q = (g11 / det, -g01 / det, g00 / det)
    normal = cross(E0, E1)
    H2 = max((sqrt_bracket(dot(subtract(V[i], V[j]),
                                    subtract(V[i], V[j])), bits)[1] + e[i] + e[j])**2
             for i, j in combinations(range(3), 2))
    book = dict(status="not_certified", reach=r, true_edge_square_upper=H2,
                oriented_normal=normal, normal_square=dot(normal, normal),
                comparison_gram=(g00, g01, g11), comparison_vertices=V, cells=[])
    if H2 >= r * r:
        book["reason"] = "True-edge bound is not strictly below reach"
        return book
    variance = H2 / 3
    sqrt_lower = sqrt_bracket(r * r - variance, bits)[0]
    eta = max(e) + variance / (r + sqrt_lower)
    book["distance_upper"] = eta
    if eta >= r:
        book["reason"] = "Neighborhood bound is not strictly below reach"
        return book
    if regions is None:
        regions = [((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        book["whole_face_covered_by_default"] = True
    else:
        book["whole_face_covered_by_default"] = False
    for region in regions:
        bary = [tuple(map(rational, lam)) for lam in region]
        if not bary or any(len(lam) != 3 or min(lam) < 0 or sum(lam) != 1 for lam in bary):
            raise ValueError("Each region vertex must be a barycentric triple")
        Y = [tuple(sum((lam[j] * V[j][k] for j in range(3)), Fraction(0))
                   for k in range(3)) for lam in bary]
        R = [max(sqrt_bracket(dot(subtract(V[i], y),
                                 subtract(V[i], y)), bits)[1] for y in Y) + e[i] + eta
             for i in range(3)]
        bound = lambda i, j: (R[i]**2 + R[j]**2) / (2 * r) + e[i] + e[j]
        a, b, c = bound(1, 0), bound(2, 0), bound(1, 2)
        q, maximizer, corners = polygon_quadratic_max(a, b, c, Q)
        cell = dict(sine_square_upper=q, band_widths=(a, b, c),
                    maximizing_band_vertex=maximizer, band_vertices=corners,
                    barycentric_region=tuple(bary))
        book["cells"].append(cell)
        if q >= 1:
            cell["status"] = "not_certified"
            continue
        cosine = sqrt_bracket(1 - q, bits)[0]
        if cosine <= 0:
            cell["status"] = "not_certified"
            continue
        cell.update(status="certified", cosine_lower=cosine,
                    energy_factor_upper=(r + eta) / ((r - eta) * cosine))
    if not book["cells"]:
        raise ValueError("At least one region is required")
    if any(cell["status"] != "certified" for cell in book["cells"]):
        book["reason"] = "At least one local angle bound reaches a right angle"
        return book
    book.update(status="certified", reason="Conditional local bounds only",
                sine_square_upper=max(c["sine_square_upper"] for c in book["cells"]),
                energy_factor_upper=max(c["energy_factor_upper"] for c in book["cells"]))
    return book


def stencil_face_certificate(face, stencil_vertices, stencil_errors, regions=None, bits=96):
    """Use a nearby true-point stencil to control a potentially skinny face.

    The face must already have a valid distance-to-surface bound, even if its
    own three-point angle bound failed. Stencil points have their own verified
    errors and need not be vertices of the comparison face. Coverage of supplied
    barycentric regions remains a separate caller obligation.
    """
    r = face["reach"]
    if "distance_upper" not in face or face["distance_upper"] >= r:
        raise ValueError("A certified neighborhood of the face is required first")
    eta, V = face["distance_upper"], face["comparison_vertices"]
    C = tuple(tuple(map(rational, v)) for v in stencil_vertices)
    e = tuple(map(rational, stencil_errors))
    if len(C) != 3 or any(len(v) != 3 for v in C) or len(e) != 3 or min(e) < 0:
        raise ValueError("Three true-point boxes with nonnegative errors required")
    E0, E1 = subtract(C[1],C[0]), subtract(C[2],C[0])
    g00, g01, g11 = dot(E0,E0), dot(E0,E1), dot(E1,E1)
    det = g00*g11-g01*g01
    if det <= 0:
        raise ValueError("The normal stencil must be nondegenerate")
    Q = (g11/det,-g01/det,g00/det)
    n = cross(E0,E1)
    nn = dot(n,n)*face["normal_square"]
    nd = abs(dot(n,face["oriented_normal"]))
    cb = nd/sqrt_bracket(nn,bits)[1]
    sb = sqrt_bracket(1-nd*nd/nn,bits)[1]
    book = dict(face,status="not_certified",cells=[],method="external_true_point_stencil",
                stencil_vertices=C,stencil_errors=e,stencil_normal=n,
                plane_angle_cosine_lower=cb,plane_angle_sine_upper=sb)
    if regions is None:
        regions = [((1,0,0),(0,1,0),(0,0,1))]
        book["whole_face_covered_by_default"] = True
    else:
        book["whole_face_covered_by_default"] = False
    for region in regions:
        bary = [tuple(map(rational,lam)) for lam in region]
        if not bary or any(len(lam)!=3 or min(lam)<0 or sum(lam)!=1 for lam in bary):
            raise ValueError("Each region vertex must be a barycentric triple")
        Y = [tuple(sum((lam[j]*V[j][k] for j in range(3)),Fraction(0))
                   for k in range(3)) for lam in bary]
        R = [max(sqrt_bracket(dot(subtract(C[i],y),subtract(C[i],y)),bits)[1]
                 for y in Y)+e[i]+eta for i in range(3)]
        band = lambda i,j:(R[i]**2+R[j]**2)/(2*r)+e[i]+e[j]
        a,b,c = band(1,0),band(2,0),band(1,2)
        q,point,corners = polygon_quadratic_max(a,b,c,Q)
        cell = dict(status="not_certified",stencil_sine_square_upper=q,
                    band_widths=(a,b,c),maximizing_band_vertex=point,
                    band_vertices=corners,barycentric_region=tuple(bary))
        book["cells"].append(cell)
        if q>=1:
            continue
        cosine = cb*sqrt_bracket(1-q,bits)[0]-sb*sqrt_bracket(q,bits)[1]
        if cosine<=0:
            continue
        cell.update(status="certified",cosine_lower=cosine,
                    sine_square_upper=1-cosine*cosine,
                    energy_factor_upper=(r+eta)/((r-eta)*cosine))
    if not book["cells"]:
        raise ValueError("At least one region is required")
    if any(cell["status"]!="certified" for cell in book["cells"]):
        book["reason"]="The stencil does not certify every requested face subregion"
        return book
    book.update(status="certified",reason="Conditional local bounds from separate point boxes",
                sine_square_upper=max(c["sine_square_upper"] for c in book["cells"]),
                energy_factor_upper=max(c["energy_factor_upper"] for c in book["cells"]))
    return book


def oriented_adjacent_face_test(face0, face1, bits=96):
    """Sufficient beta+theta0+theta1<pi, using no trigonometric roundoff.

    Both full shared-edge angle bounds must already be certified. This function
    propagates an existing sign; it does not supply an orientation anchor or
    verify global degree and vertex links.
    """
    if face0["status"] != "certified" or face1["status"] != "certified":
        return dict(status="not_certified", reason="A face angle is unverified")
    q0, q1 = face0["sine_square_upper"], face1["sine_square_upper"]
    numerator = dot(face0["oriented_normal"], face1["oriented_normal"])
    product = face0["normal_square"] * face1["normal_square"]
    lo, hi = sqrt_bracket(product, bits)
    if lo <= 0:
        return dict(status="not_certified", reason="Normal product lower bound vanished")
    cosine_lower = numerator / (hi if numerator >= 0 else lo)
    threshold_upper = (sqrt_bracket(q0 * q1, bits)[1]
                       - sqrt_bracket((1 - q0) * (1 - q1), bits)[0])
    return dict(status="certified" if cosine_lower > threshold_upper else "not_certified",
                adjacent_cosine_lower=cosine_lower,
                required_cosine_upper=threshold_upper,
                margin_lower=cosine_lower-threshold_upper)
