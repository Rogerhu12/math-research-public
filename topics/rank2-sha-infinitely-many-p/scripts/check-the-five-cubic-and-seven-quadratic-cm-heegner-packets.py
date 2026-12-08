"""Exact sign certificates for the real quadratic ring-class constituent at 7."""

def coefficients(d, conductor, limit):
    smallest = [0] * (limit + 1)
    values = [0] * (limit + 1)
    values[1] = 1
    for p in range(2, limit + 1):
        if smallest[p]:
            continue
        for n in range(p, limit + 1, p):
            if not smallest[n]:
                smallest[n] = p
        if conductor % p and p % 3 == 1:
            squares = {v*v % p for v in range(1, p)}
            total = 0
            for x in range(p):
                y2 = (x*x*x + d) % p
                if y2:
                    total += 1 if y2 in squares else -1
            values[p] = -total
    for n in range(2, limit + 1):
        p = smallest[n]
        if n != p:
            m = n // p
            values[n] = values[p] * values[m]
            if conductor % p and m % p == 0:
                values[n] -= p * values[m // p]
    return values


def lower_bound(values, low, high):
    # A fixed point lower enclosure for sum values[n] y^(n-1)/n.
    scale = 10**10
    value = 0
    for n in range(len(values) - 1, 0, -1):
        endpoint = high if value < 0 else low
        value = (value * endpoint) // 1000 + (scale * values[n]) // n
    return value


def check_quadratic_seven():
    limit = 2500
    scale = 10**10
    # Deligne and d(n)<=2 sqrt(n) give |a_n|<=2n. Tail <1/1000.
    assert 2 * 1000**2 * 993**limit < 7 * 1000**limit
    for d, conductor, end in ((222264, 762048, 993),
                              (24696, 762048, 993),
                              (2744, 28224, 964)):
        values = coefficients(d, conductor, limit)
        bounds = [lower_bound(values, i, i+1) for i in range(end)]
        if d == 24696:
            assert 7 * min(bounds[:980]) > scale + 7*scale//1000
            assert 25 * min(bounds) > -scale + 25*scale//1000
        else:
            assert 5 * min(bounds) > 4 * scale + 5*scale//1000
        print(d, min(bounds), min(bounds[:980]))




def check_cubic_five():
    limit = 2500
    scale = 10**10
    assert 2 * 1000**2 * 993**limit < 7 * 1000**limit
    for d, conductor, end in ((-1800, 388800, 990),
                              (-16200, 388800, 990),
                              (-200, 43200, 971)):
        values = coefficients(d, conductor, limit)
        bounds = [lower_bound(values, i, i+1) for i in range(end)]
        if d == -200:
            assert 10 * min(bounds[:940]) > 3*scale + 10*scale//1000
            assert 50 * min(bounds) > -scale + 50*scale//1000
        else:
            assert 5 * min(bounds) > 4*scale + 5*scale//1000
        print(d, min(bounds), min(bounds[:940]))


def multiply(A, B):
    a,b,c,d = A
    e,f,g,h = B
    return tuple(x % 5 for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def cubic_cuspidal_character(M):
    a,b,c,d = M
    trace = (a+d) % 5
    det = (a*d-b*c) % 5
    assert det
    discriminant = (trace**2 - 4*det) % 5
    if not discriminant:
        return 4 if b == c == 0 and a == d else -1
    if discriminant in (1,4):
        return 0
    return -2 if trace == 0 else 1


def check_gram():
    torus = [(1,0,0,1)] + [(a,2,1,a) for a in range(5)]
    split = [(a,0,0,1) for a in range(1,5)]
    points = [(i,1) for i in range(5)] + [(1,0)]
    data = {}
    for i, u in enumerate(points):
        for j, v in enumerate(points[i+1:], i+1):
            h = (u[0],v[0],u[1],v[1])
            adj = tuple(x % 5 for x in (h[3],-h[1],-h[2],h[0]))
            data[i,j] = sum(cubic_cuspidal_character(
                multiply(multiply(multiply(t,h),s),adj))
                for t in torus for s in split)
    assert data[0,2] == 12 and data[0,5] == 0
    assert sorted(data.values()) == [0]*3+[3]*6+[12]*6
    print("torus projector numerators over 24:", sorted(data.items()))


if __name__ == "__main__":
    check_quadratic_seven()
    check_cubic_five()
    check_gram()
