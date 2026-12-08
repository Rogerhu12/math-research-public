"""Certify H_{E_{-648}}(12) and its first nonzero 11- and 13-adic digits.

Python >= 3.9, standard library. All intervals have endpoints in 10^(-220) Z.
"""
from fractions import Fraction
from math import factorial, isqrt
from hashlib import sha256

SCALE = 10**220
N = 15552
D = -648
P = 11
n = P + 1
m = 2*n + 1
CUTOFF = 10500


def point(k):
    return (k*SCALE, k*SCALE)


def rational(value):
    scaled = Fraction(value) * SCALE
    return (scaled.numerator // scaled.denominator,
            -((-scaled.numerator) // scaled.denominator))


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def minus(x, y):
    return x[0]-y[1], x[1]-y[0]


def scale(x, a, b=1):
    assert b > 0
    lo, hi = sorted((x[0]*a, x[1]*a))
    return lo//b, -((-hi)//b)


def times(x, y):
    vals = [a*b for a in x for b in y]
    return min(vals)//SCALE, -((-max(vals))//SCALE)


def over(x, y):
    assert y[0] > 0
    reciproc = (SCALE**2 // y[1], -((-SCALE**2)//y[0]))
    return times(x, reciproc)


def power(x, exponent):
    out = point(1)
    while exponent:
        if exponent % 2:
            out = times(out, x)
        x = times(x, x)
        exponent //= 2
    return out


def root_integer(a, degree):
    if degree == 2:
        return isqrt(a)
    low = 0
    high = 1 << ((a.bit_length()+degree-1)//degree)
    while high-low > 1:
        mid = (high+low)//2
        if mid**degree <= a:
            low = mid
        else:
            high = mid
    return high if high**degree <= a else low


def root(x, degree):
    assert x[0] > 0
    f = SCALE**(degree-1)
    a = root_integer(x[0]*f, degree)
    b = root_integer(x[1]*f, degree)
    return a, b + (b**degree != x[1]*f)


def arctan_reciprocal(q, count):
    y = Fraction(1, q)
    total = sum((-1)**j * y**(2*j+1)/(2*j+1) for j in range(count))
    next_term = (-1)**count * y**(2*count+1)/(2*count+1)
    return (rational(min(total,total+next_term))[0],
            rational(max(total,total+next_term))[1])


def half_beta_piece(a, b):
    # integral_0^(1/2) t^(a-1)(1-t)^(b-1)dt, before multiplying 2^-a.
    coeff = Fraction(1)
    total = Fraction(0)
    count = 770
    for j in range(count):
        total += coeff / (2**j*(a+j))
        coeff *= (j+1-b)/(j+1)
    # All coefficients are <= 1; the geometric tail bounds all remaining terms.
    return rational(total)[0], rational(total+Fraction(1,2**(count-1)))[1]


def exp_negative(x):
    assert 0 < x[0] < x[1] < SCALE
    term = point(1)
    total = term
    for j in range(1,122):
        term = scale(times(term,x),1,j)
        total = minus(total,term) if j%2 else plus(total,term)
    next_term=scale(times(term,x),1,122)
    return total[0], plus(total,next_term)[1]


def coefficient_denominator():
    # x=z^-2+sum u_j z^(6j-2); x''=6x^2 with u_1=-d/7.
    u1 = Fraction(-D,7)
    u2 = 6*u1**2/(10*9-12)
    # exp(-log(sigma(z)/z)) through degree 13.
    b6 = factorial(6)*u1/(6*5)
    b12 = factorial(12)*(u2/(12*11)+(u1/(6*5))**2/2)
    import math
    return 13*math.lcm(b6.denominator,b12.denominator)


def euler_coeffs():
    spf = [0]*(CUTOFF+1)
    for p in range(2,CUTOFF+1):
        if not spf[p]:
            for j in range(p,CUTOFF+1,p):
                if not spf[j]:
                    spf[j] = p
    a = [0]*(CUTOFF+1)
    a[1] = 1
    for p in range(5,CUTOFF+1):
        if spf[p] != p:
            continue
        if p%3 == 2:
            trace = 0
        else:
            squares = {i*i%p for i in range(1,(p+1)//2)}
            rhs = [(x*x*x+D)%p for x in range(p)]
            trace = p-2*sum(v in squares for v in rhs)-rhs.count(0)
        lower, upper = 2, trace
        for k in range(2,m+1):
            lower, upper = upper, trace*upper-p*lower
        a[p] = upper
    for j in range(2,CUTOFF+1):
        p = spf[j]
        h = j//p
        if p <= 3 or h == 1:
            continue
        a[j] = a[p]*a[h] - (p**m*a[h//p] if h%p == 0 else 0)
    return a


def gamma_polynomial(x):
    val = point(1)
    for k in range(n,0,-1):
        val = plus(point(1),scale(times(x,val),1,k))
    return val


def main():
    pi = minus(scale(arctan_reciprocal(5,180),16),
               scale(arctan_reciprocal(239,60),4))
    a, b = Fraction(1,6), Fraction(1,2)
    beta = plus(times(root(rational(Fraction(1,2)),6), half_beta_piece(a,b)),
                times(root(rational(Fraction(1,2)),2), half_beta_piece(b,a)))
    omega = over(beta,scale(root(point(-D),6),3))
    t = over(scale(pi,2),root(point(N),2))
    q = exp_negative(t)
    den = coefficient_denominator()*(72**2)**m
    # f=72 is real, hence f^m/N(f)^n=72.
    mult = scale(over(power(over(scale(pi,2),root(point(3),2)),n),
                      power(omega,m)),den*6*factorial(n)*72)
    coeffs = euler_coeffs()
    central, fixed_point = point(0), point(0)
    for j in range(CUTOFF,0,-1):
        x = scale(t,j)
        central = times(q,plus(central,scale(gamma_polynomial(x),coeffs[j],j**(n+1))))
        fixed_point = times(q,plus(fixed_point,point(coeffs[j])))
    # For central, coefficients divided by j^(n+1) have absolute value <=2.
    # The ratio of successive positive tail majorants is <=q/(1-(n+1)/j).
    j = CUTOFF+1
    ratio = scale(q,j,j-(n+1))
    assert ratio[1] < SCALE
    # Evaluate q^j by smaller blocks: plain fixed-point q^j may round to one
    # lattice unit, which remains harmless here at the displayed precision.
    start = power(q,j)
    central_tail = over(scale(times(start,gamma_polynomial(scale(t,j))),2),
                        minus(point(1),ratio))[1]
    fixed_tail = over(scale(start,2*j**(n+1)),minus(point(1),ratio))[1]
    fixed_point = plus(fixed_point,(-fixed_tail,fixed_tail))
    assert fixed_point[0] > 0 or fixed_point[1] < 0
    # The Fricke eigenfunction is nonzero at its fixed point, so FE sign is +.
    central = scale(plus(central,(-central_tail,central_tail)),2)
    total = times(mult,central)
    lo = -((-total[0])//SCALE)
    hi = total[1]//SCALE
    assert lo == hi, (lo,hi)
    h = (lo * pow(den,-1,P**4)) % P**4
    assert h == 847 and h//P**2 == 7
    value = Fraction(lo,den)
    assert value == 348136901387680204800
    assert int(value) % 13**4 == 16224
    print("p =",P,"n =",n,"primitive level =",N,"cutoff =",CUTOFF)
    print("fixed-point sign =",1 if fixed_point[0]>0 else -1,
          "fixed-point integer bracket =",fixed_point[0]//SCALE, -((-fixed_point[1])//SCALE))
    print("clearing denominator =",coefficient_denominator(),"* (72^2)^25")
    print("unique integer =",lo)
    print("H mod 11^4 =",h,"H/11^2 mod 11^2 =",h//P**2)
    print("H_D(12) =",value,"H mod 13^4 =",int(value)%13**4)
    print("coefficient SHA-256 =",sha256(("\n".join(map(str,coeffs))+"\n").encode()).hexdigest())


if __name__ == "__main__":
    main()
