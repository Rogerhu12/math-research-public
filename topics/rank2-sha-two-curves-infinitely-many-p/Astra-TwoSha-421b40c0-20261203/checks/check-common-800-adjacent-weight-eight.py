from math import gcd, isqrt

S = 1 << 100
B0 = 10000
lp, up = 11107, 11108

def ceil(n, d):
    return -((-n)//d)

def jacobi(a, n):
    a %= n
    res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0

def verify(d):
    N = 40*d
    den = B0*d
    coeff = [0]*(N+1)
    for v in range(-isqrt(N), isqrt(N)+1):
        if v % 2:
            continue
        lim = isqrt(N-v*v)
        for u in range(-lim, lim+1):
            n = u*u+v*v
            if u % 2 and (u+v) % 4 == 1 and gcd(n,d)==1:
                coeff[n] += u**7-21*u**5*v*v+35*u**3*v**4-7*u*v**6
    lo = hi = S
    lower = upper = 0
    for n in range(1,N+1):
        # q bounds from exp(-x) between 1-x and 1/(1+x).
        lo = lo*(den-up)//den
        hi = ceil(hi*den,den+lp)
        if not coeff[n]:
            continue
        a = coeff[n]*jacobi(d,n)
        # 6 den^3 * P3(n*x), P3(y)=1+y+y^2/2+y^3/6.
        yl, yu = n*lp, n*up
        small = lo*(6*den**3+6*den**2*yl+3*den*yl**2+yl**3)
        large = hi*(6*den**3+6*den**2*yu+3*den*yu**2+yu**3)
        div = 6*den**3*n**4
        if a<0:
            small, large = large, small
        lower += a*small//div
        upper += ceil(a*large,div)
    # Scaled |tail|, with hi/S >= exp(-Nx) and 1/x <= den/lp.
    y = N*up
    num = 2*hi*(24*den**3+18*den**2*y+6*den*y**2+y**3)
    tail = ceil(num,6*lp*den**2)
    lower,upper = 2*(lower-tail),2*(upper+tail)
    print(d, lower, upper, 'in units of', S)
    if d == 685:
        assert S < 20*lower and 100*upper < 13*S
    else:
        assert S < 3*lower and 5*upper < 2*S

for d in (685,1095):
    verify(d)
