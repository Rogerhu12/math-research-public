"""Certify the four fixed central factors of the actual eighth jets."""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt

S = 1 << 150
D0 = 10**15
L = 1110720734539591
U = L + 1


def ceiling(a, b):
    return -((-a) // b)


def atan_partial(q, terms):
    return sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(terms))


pi_lo = 16*atan_partial(5, 30)-4*atan_partial(239, 31)
pi_hi = 16*atan_partial(5, 31)-4*atan_partial(239, 30)
assert 8*F(L, D0)**2 < pi_lo**2 < pi_hi**2 < 8*F(U, D0)**2


def exp_partial(x, degree):
    return sum((-x)**i/factorial(i) for i in range(degree+1))


def polynomial(y, den, degree, integrated):
    total = 0
    for k in range(degree+1):
        multiplicity = degree+1-k if integrated else 1
        total += multiplicity*(factorial(degree)//factorial(k))*y**k*den**(degree-k)
    return total


def verify(d, m, factors):
    # Central value of weight 2m+2, sign +1.
    N = 74*d
    D = D0*d
    lo_exp = int(S*exp_partial(F(U,D), 11))
    hi_exp = int(S*exp_partial(F(L,D), 10)) + 1
    assert 0 < lo_exp <= hi_exp < S
    coeff = [0]*(N+1)
    k = 2*m+1
    for v in range(-isqrt(N), isqrt(N)+1, 1):
        if v%2:
            continue
        top = isqrt(N-v*v)
        for u in range(-top, top+1):
            n=u*u+v*v
            if u%2 and (u+v)%4 == 1 and gcd(n,d) == 1:
                coeff[n] += sum((-1)**j*comb(k,2*j)*u**(k-2*j)*v**(2*j)
                                for j in range(m+1))
    low = high = 0
    a_low = a_high = S
    for n in range(1,N+1):
        a_low = a_low*lo_exp//S
        a_high = ceiling(a_high*hi_exp,S)
        a = coeff[n]
        if not a:
            continue
        for prime in factors:
            a *= 1 if pow(n, (prime-1)//2,prime) == 1 else -1
        vlow = a_low * polynomial(n*L,D,m,False)
        vhigh = a_high * polynomial(n*U,D,m,False)
        if a<0:
            vlow,vhigh=vhigh,vlow
        den = factorial(m)*D**m*n**(m+1)
        low += 2*a*vlow//den
        high += ceiling(2*a*vhigh,den)
    # Since |a_n|/n^(m+1) <= 2, bound integral of the decreasing e^-x P_m.
    tail = ceiling(4*a_high*polynomial(N*U,D,m,True)*D,
                   L*factorial(m)*D**m)
    low -= tail
    high += tail
    print(d, m, low*10**6//S, ceiling(high*10**6,S), 'in millionths')
    assert low>0

for d,m,primes in [(137,8,[137]),(219,8,[3,73]),(685,7,[5,137]),(1095,7,[3,5,73])]:
    verify(d,m,primes)
