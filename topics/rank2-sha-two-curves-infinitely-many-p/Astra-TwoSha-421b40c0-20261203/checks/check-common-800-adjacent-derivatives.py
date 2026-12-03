from math import gcd, isqrt

SCALE = 1 << 60
STEPS = 16

def ceil_ratio(n, d):
    return (n + d - 1) // d

def jacobi(a, n):
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0

def verify(d, expected_low, expected_high):
    max_n = 20 * d
    last = STEPS * (max_n + 1)
    # h=x/STEPS lies between lower_num/base and upper_num/base.
    base = 10000 * d * STEPS
    lower_num, upper_num = 11107, 11108
    lo = [SCALE]
    hi = [SCALE]
    for _ in range(last):
        lo.append(lo[-1] * (base - upper_num) // base)
        hi.append(ceil_ratio(hi[-1] * base, base + lower_num))
    # Monotonicity of exp(-u)/u. Use right sums below, left sums above.
    eint_lo = [0] * (max_n + 1)
    eint_hi = [0] * (max_n + 1)
    low_sum = 0
    high_sum = ceil_ratio(hi[last] * base, last * lower_num)
    for idx in range(last - 1, 0, -1):
        low_sum += lo[idx + 1] // (idx + 1)
        high_sum += ceil_ratio(hi[idx], idx)
        if idx % STEPS == 0:
            eint_lo[idx // STEPS] = low_sum
            eint_hi[idx // STEPS] = high_sum
    coeff = [0] * (max_n + 1)
    for y in range(-isqrt(max_n), isqrt(max_n) + 1):
        if y % 2:
            continue
        limit = isqrt(max_n - y*y)
        for x in range(-limit, limit + 1):
            if x % 2 == 0 or (x + y) % 4 != 1:
                continue
            n = x*x + y*y
            if gcd(n, d) == 1:
                coeff[n] += x
    lower = upper = 0
    for n, a in enumerate(coeff[1:], 1):
        if a == 0:
            continue
        a *= jacobi(d, n)
        low_val, high_val = eint_lo[n], eint_hi[n]
        if a < 0:
            low_val, high_val = high_val, low_val
        lower += (a * low_val) // n
        upper += -((-a * high_val) // n)
    # |a_n|/n <=2, E1(nx)<=exp(-nx)/(nx), and
    # 1/(1-exp(-x)) <= (1+x)/x <= (B+l)/l for x>=l/B.
    b, l = 10000*d, lower_num
    tail = ceil_ratio(2 * hi[last] * b * (b + l), (max_n+1)*l*l)
    lower = 2 * (lower - tail)
    upper = 2 * (upper + tail)
    print(d, lower, upper, 'in units of', SCALE)
    assert expected_low * SCALE < lower and upper < expected_high * SCALE

verify(685, 12, 14)
verify(1095, 6, 8)
