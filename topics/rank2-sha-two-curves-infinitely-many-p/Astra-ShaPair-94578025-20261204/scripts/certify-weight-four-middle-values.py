"""Verify the two nonzero weight-four midpoints using rational arithmetic only."""
from fractions import Fraction as F
from math import factorial, isqrt


def quadratic_sign(n, prime):
    value = pow(n % prime, (prime - 1) // 2, prime)
    return -1 if value == prime - 1 else value


def taylor(x, degree):
    return sum((-x) ** j / factorial(j) for j in range(degree + 1))


def check(d, prime_factors, fricke_bounds, central_bounds):
    limit = 20 * d
    scale = 10**17
    lower_x = F(11107, 10000 * d)
    upper_x = F(11108, 10000 * d)
    exp_lower = int(scale * taylor(upper_x, 9))
    exp_upper = 1 + int(scale * taylor(lower_x, 8))
    coeff = [0] * (limit + 1)
    bound = isqrt(limit)
    for u in range(-bound, bound + 1):
        for v in range(-bound, bound + 1):
            n = u*u + v*v
            if n <= limit and u % 2 == 1 and v % 2 == 0 and (u+v) % 4 == 1:
                coeff[n] += u**3 - 3*u*v*v
    # All represented norms are 1 modulo 4. Quadratic reciprocity therefore
    # gives the Jacobi symbol (d/n) as the product of (n/l) for l dividing d.
    for n in range(1, limit + 1, 2):
        for prime in prime_factors:
            coeff[n] *= quadratic_sign(n, prime)
    qlo = qhi = scale
    flo = fhi = 0
    llo = lhi = F(0)
    for n in range(1, limit + 1):
        qlo = qlo * exp_lower // scale
        qhi = (qhi * exp_upper + scale - 1) // scale
        products = [coeff[n] * qlo, coeff[n] * qhi]
        flo += min(products)
        fhi += max(products)
        products = [F(2 * coeff[n] * q, scale * n*n) * (1+n*x)
                    for q in (qlo, qhi) for x in (lower_x, upper_x)]
        llo += min(products)
        lhi += max(products)
    y = F(qhi, scale)
    q = F(exp_upper, scale)
    f_tail = 2*y*(limit**2*q/(1-q) + 2*limit*q/(1-q)**2
                  + q*(1+q)/(1-q)**3)
    l_tail = 4*y*((1+limit*upper_x)*q/(1-q) + upper_x*q/(1-q)**2)
    result = (F(flo, scale)-f_tail, F(fhi, scale)+f_tail,
              llo-l_tail, lhi+l_tail)
    assert fricke_bounds[0] < result[0] <= result[1] < fricke_bounds[1]
    assert central_bounds[0] < result[2] <= result[3] < central_bounds[1]
    print(d, 'Fricke', fricke_bounds, 'central', central_bounds, 'verified')


check(137, [137], (-8028, -8015), (F(915, 1000), F(917, 1000)))
check(219, [3, 73], (30470, 30504), (F(7251, 1000), F(7253, 1000)))

