"""R388. Outward rational bounds on the full-angle triangle negative belt."""
from fractions import Fraction as F
from math import factorial, isqrt

T = 10**12
N = 4000
H = F(3, 10)
P = F(23, 20)
dx = F(79, 100*N)

def dn(x):
    y = T*x
    return F(y.numerator//y.denominator, T)

def up(x):
    return -dn(-x)

def sqlo(x):
    y = x*T*T
    return F(isqrt(y.numerator//y.denominator), T)

def sqhi(x):
    return sqlo(x) + F(1, T)

coef = [F(1)]
for k in range(16):
    prev = coef[k-1] if k else F(0)
    coef.append((-F(3,2)*coef[k]+F(9,4)*prev)/((3*k+3)*(3*k+2)))

def endpoint(x):
    u = x**3
    z, v = F(0), F(0)
    for j in range(16, -1, -1):
        z = z*u+coef[j]
        if j:
            v = v*u+j*coef[j]
    v *= -2*x*x
    tail = F(4, factorial(16))
    return dn(z-tail), up(z+tail), max(F(0),dn(v-tail)), up(v+tail)

l, h = F(7,10), P
tilt = turn = drift = length = loss = F(0)
max_A = max_C = max_M = max_shape = max_quot = F(0)
min_C = F(1)
last = endpoint(0)
for i in range(N):
    x0, x1 = i*dx, (i+1)*dx
    nxt = endpoint(x1)
    zl, zh, vl, vh = nxt[0], last[1], last[2], nxt[3]
    last = nxt
    ql, qh = F(2,3)-x1**3, F(2,3)-x0**3
    Dl, Dh = H*H+vl*vl, H*H+vh*vh
    D0, D1 = sqlo(Dl), sqhi(Dh)
    xl, xh = sqlo(x0*ql), sqhi(x1*qh)
    vxh = F(3,2)*x1*qh*zh
    B2 = up(vh*vxh/Dl)
    B1neg = max(F(0), up(3*x1*x1/(4*ql) + B2 - 1/(4*x1)))
    L, U = dn(l-20*dx), up(h+20*dx)
    assert 0 < L < 1 < U
    common = B1neg*(U-L)
    lo_rate = up(common + F(2,5)*B2)
    hi_rate = up(common + B2*(U**3-U))
    assert max(lo_rate, hi_rate) < 20
    l, h = dn(l-dx*lo_rate), up(h+dx*hi_rate)
    frac = up((U-L)/(U+L))
    speed = up(F(3,2)*D1/(zl*zl))
    n = up(H*xh*zh*zh/Dl)
    A = up(U*H*x1*qh*zh**3/(Dl*D0))
    C = up(H*zh/(D0*L))
    Cmin = dn(H*zl/(D1*U))
    M = up(n*frac)
    min_C = min(min_C, Cmin)
    max_A, max_C, max_M = max(max_A,A), max(max_C,C), max(max_M,M)
    max_shape = max(max_shape, A+M, C+M)
    tilt = up(tilt + dx*U*H*vxh/Dl)
    turn = up(turn + dx*F(3,2)*xh*H*frac/D0)
    drift = up(drift + dx*speed*tilt)
    length = up(length + dx*speed)
    eta = up(turn/(1-tilt*tilt/2))
    horizontal = dn((Cmin-2*eta*M-eta*eta*A)/(1+eta*eta))
    assert horizontal > 0
    max_quot = max(max_quot, up(n*n/horizontal))
    loss = dn(loss + dx*F(3,2)*xl*H/sqhi(H*H+(1-P*P)*vl*vl))

assert n*n < F(48,100)
assert l > F(34,100) and h < F(159,100)
assert loss > F(504,1000) and length < F(405,1000)
assert tilt < F(751,1000) and turn < F(145,1000) and drift < F(143,1000)
assert max_A < F(28,10) and max_C < F(216,100) and max_M < F(45,100)
assert min_C > F(43,100) and max_shape < F(32,10) and max_quot < F(305,100)
print("cells", N, "scale", T, "x_end", F(79,100))
print("R L outside:", float(l), float(h), "integrated circular loss >=", float(loss))
print("length tilt turn drift upper:", *(float(x) for x in (length,tilt,turn,drift)))
print("A |C| |M| upper, |C| lower:", *(float(x) for x in (max_A,max_C,max_M,min_C)))
print("shape and |K/k_horizontal| upper:", float(max_shape), float(max_quot))
