#!/usr/bin/env python3
"""One first ordinary return for the actual whole affine D K4 model.

The entire three-mean quotient is the proved same-point quadratic model.
No pilot, root sampling, mathematical preflight, or old-target replay.
All three actual means and all five common-m N/P combinations are formed
before Euclid. Theta is an exact combination of the same actual means.
All denominator units have original sources stated in the frozen input.
Only small metadata is printed; no reconstructible data file is written.
"""
from __future__ import annotations

import signal
import resource

signal.alarm(120)
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))

import hashlib
import json
import math
import time
from fractions import Fraction as Q

START = time.perf_counter()
VERSION = "8542-affine-D-whole-quadratic-nine-original-sources-v1"
ZERO = ()
ONE = (1,)


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def padd(a, b):
    c = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return trim(c)


def pneg(a):
    return tuple(-v for v in a)


def psub(a, b):
    return padd(a, pneg(b))


def pscale(a, s):
    return trim([s * v for v in a])


def pmul(a, b):
    if not a or not b:
        return ZERO
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] += x * y
    return trim(c)


def ppow(a, n):
    assert isinstance(n, int) and n >= 0
    r = ONE
    while n:
        if n & 1:
            r = pmul(r, a)
        n >>= 1
        if n:
            a = pmul(a, a)
    return r


def content(a):
    g = 0
    for x in a:
        g = math.gcd(g, abs(int(x)))
    return g


def primitive(a):
    a = trim(a)
    if not a:
        return ZERO
    g = content(a)
    if a[-1] < 0:
        g = -g
    return tuple(int(x) // g for x in a)


def prem_primitive(a, b):
    """Primitive pseudo-remainder; only used to compute a QQ gcd."""
    assert b
    r = primitive(a)
    b = primitive(b)
    while r and len(r) >= len(b):
        shift = len(r) - len(b)
        lead = r[-1]
        rr = [b[-1] * v for v in r]
        for j, v in enumerate(b):
            rr[j + shift] -= lead * v
        r = primitive(rr)
    return r


def pgcd(a, b):
    a, b = primitive(a), primitive(b)
    while b:
        a, b = b, prem_primitive(a, b)
    return primitive(a)


def pexact(a, b):
    """Exact ZZ division, with a multiplication check."""
    assert b
    r = list(a)
    out = [0] * max(0, len(a) - len(b) + 1)
    while r and len(r) >= len(b):
        i = len(r) - len(b)
        q, rem = divmod(r[-1], b[-1])
        if rem:
            raise ArithmeticError("nonintegral exact polynomial quotient")
        out[i] = q
        for j, v in enumerate(b):
            r[j + i] -= q * v
        r = list(trim(r))
    if r:
        raise ArithmeticError("nonzero exact polynomial remainder")
    out = trim(out)
    if pmul(out, b) != trim(a):
        raise ArithmeticError("exact quotient multiplication failed")
    return out


class Rat:
    """Canonical QQ(b) element, with primitive integer polynomial gcd."""
    __slots__ = ("num", "den")

    def __init__(self, n=0, d=1):
        if isinstance(n, Rat) and d == 1:
            self.num, self.den = n.num, n.den
            return
        if isinstance(n, Q):
            if d != 1:
                raise TypeError("Fraction initializer with second denominator")
            n, d = n.numerator, n.denominator
        n = (int(n),) if isinstance(n, int) else trim(n)
        d = (int(d),) if isinstance(d, int) else trim(d)
        if not d:
            raise ZeroDivisionError("zero rational denominator")
        if not n:
            self.num, self.den = ZERO, ONE
            return
        g = pgcd(n, d)
        if len(g) > 1:
            n, d = pexact(n, g), pexact(d, g)
        c = math.gcd(content(n), content(d))
        if c > 1:
            n = tuple(v // c for v in n)
            d = tuple(v // c for v in d)
        if d[-1] < 0:
            n, d = pneg(n), pneg(d)
        self.num, self.den = trim(n), trim(d)

    @staticmethod
    def coerce(v):
        if isinstance(v, Rat):
            return v
        if isinstance(v, (int, Q)):
            return Rat(v)
        return NotImplemented

    def __add__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        if not self.num:
            return other
        if not other.num:
            return self
        return Rat(padd(pmul(self.num, other.den),
                        pmul(other.num, self.den)),
                   pmul(self.den, other.den))

    __radd__ = __add__

    def __neg__(self):
        return Rat(pneg(self.num), self.den)

    def __sub__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return self + (-other)

    def __rsub__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return other + (-self)

    def __mul__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        if not self.num or not other.num:
            return Rat(0)
        return Rat(pmul(self.num, other.num), pmul(self.den, other.den))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        if not other.num:
            raise ZeroDivisionError("division by zero rational")
        return Rat(pmul(self.num, other.den), pmul(self.den, other.num))

    def __rtruediv__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return other / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return Rat(ppow(self.num, n), ppow(self.den, n))

    def __eq__(self, other):
        other = self.coerce(other)
        if other is NotImplemented:
            return False
        return self.num == other.num and self.den == other.den


def qdivrem(a, b):
    """Ordinary polynomial division over QQ."""
    a = trim([Q(x) for x in a])
    b = trim([Q(x) for x in b])
    if not b:
        raise ZeroDivisionError("QQ polynomial division by zero")
    r = list(a)
    out = [Q(0)] * max(0, len(a) - len(b) + 1)
    while r and len(r) >= len(b):
        i = len(r) - len(b)
        v = r[-1] / b[-1]
        out[i] += v
        for j, w in enumerate(b):
            r[i + j] -= v * w
        r = list(trim(r))
    return trim(out), trim(r)


def qxgcd(a, b):
    a, b = trim([Q(x) for x in a]), trim([Q(x) for x in b])
    ua, va, ub, vb = (Q(1),), ZERO, ZERO, (Q(1),)
    while b:
        q, r = qdivrem(a, b)
        a, b = b, r
        ua, ub = ub, psub(ua, pmul(q, ub))
        va, vb = vb, psub(va, pmul(q, vb))
    if not a:
        return ZERO, ZERO, ZERO
    s = Q(1) / a[-1]
    return pscale(a, s), pscale(ua, s), pscale(va, s)


def q_to_rat(a):
    if not a:
        return Rat(0)
    d = 1
    for v in a:
        d = math.lcm(d, Q(v).denominator)
    return Rat(tuple(int(Q(v) * d) for v in a), d)


def sha_poly(a):
    data = [[Q(x).numerator, Q(x).denominator] for x in a]
    return hashlib.sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()


def support_paid(a, paid):
    """Exact iterative divisor proof; no factorization or new inversion."""
    r = primitive(a)
    steps = []
    while len(r) > 1:
        g = pgcd(r, paid)
        if len(g) <= 1:
            return False, steps, r
        r = pexact(r, g)
        steps.append(len(g) - 1)
    return True, steps, r


def emit(stage, **items):
    print(json.dumps({"stage": stage,
                      "seconds": time.perf_counter() - START,
                      **items}, separators=(",", ":")), flush=True)



# Exact recovery from the proved WHOLE affine original three-mean quotient.
# chi is formal throughout: never choose one complex root.
chi = Rat((0, 1))
Cchi = 2*chi**2+1
R = (9-5*chi)/17
d = (8+5*chi)/34
n = (26-5*chi)/34
HH = 1+2*d
u = (17-4*chi)/9
z = 3*d*u/(4*n**2)
p = R*chi
h = n*R*(chi-1)/(3*d*u)
tt = z*h
k = R*(5*d-2)/(6*d)
ellcoef = -n*R/3
F = n*(4*d-1)/(6*d)
JJ = -n*p/(3*d)
w = h+JJ
Theta = (161-45*chi)*Cchi

# The six factors are original d,n,R,1+2d,u units and the explicitly
# paid linear head 161-45*chi. The latter has the ordinary source
# (161-45*chi)(161+45*chi)+(2025/2)*Cchi=53867/2.
PAID_BASE = ((8+5*chi)*(26-5*chi)*(9-5*chi)*(25+5*chi)
             *(17-4*chi)*(161-45*chi))
if PAID_BASE.den != ONE:
    raise ArithmeticError("paid base is not a polynomial")
paid_base = PAID_BASE.num
if ((161-45*chi)*(161+45*chi)+Q(2025,2)*Cchi
        != Rat(Q(53867,2))):
    raise ArithmeticError("explicit linear-head ordinary payment failed")

# SAME physical point algebra, not a second selected root or a free triple.
REDUCTION = (z, -(u+2*z*n), u+1)

class Elem:
    __slots__ = ("c",)

    def __init__(self, v=0):
        if isinstance(v, Elem):
            self.c = v.c
            return
        if isinstance(v, (tuple, list)):
            if len(v) > 3:
                raise ValueError("unreduced point-algebra input")
            c = [Rat(x) for x in v]
            c += [Rat(0)] * (3-len(c))
        else:
            c = [Rat(v), Rat(0), Rat(0)]
        self.c = tuple(c)

    def __add__(self, other):
        other = Elem(other)
        return Elem([x+y for x, y in zip(self.c, other.c)])

    __radd__ = __add__

    def __neg__(self):
        return Elem([-x for x in self.c])

    def __sub__(self, other):
        return self + (-Elem(other))

    def __rsub__(self, other):
        return Elem(other) + (-self)

    def __mul__(self, other):
        other = Elem(other)
        cc = [Rat(0) for _ in range(5)]
        for i, x in enumerate(self.c):
            for j, y in enumerate(other.c):
                cc[i+j] = cc[i+j] + x*y
        for j in (4, 3):
            lead = cc[j]
            for r in range(3):
                cc[j-3+r] = cc[j-3+r] + lead*REDUCTION[r]
        return Elem(cc[:3])

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat.coerce(other)
        if other is NotImplemented:
            raise TypeError("only scalar division in point algebra")
        return Elem([v/other for v in self.c])

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out, base = Elem(1), self
        while n:
            if n & 1:
                out = out * base
            n >>= 1
            if n:
                base = base * base
        return out


def from_basis(c0, c1, c2):
    # c0+c1*x+c2*(x^2-x), in the SAME original algebra.
    return Elem((c0, c1-c2, c2))


def basis_coeff(a):
    return (a.c[0], a.c[1]+a.c[2], a.c[2])


def mmul(a, bb):
    return [[sum(a[i][r]*bb[r][j] for r in range(len(bb)))
             for j in range(len(bb[0]))] for i in range(len(a))]


def mvec(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]



x = Elem((0,1,0))
ee = x*x-x

# True Gram kernel from the proved zero-diagonal weighted self-adjoint
# matrix. No transpose is substituted for a physical adjoint.
Gkernel = [
    [(R+chi)/n, -R*(d+2)/(3*d)-2*chi, 2*n*chi/(3*d)],
    [-R*(d+2)/(3*d)-2*chi, 4*n*chi+4*n*R/(3*d),
     2*h-4*n**2*chi/(3*d)],
    [2*n*chi/(3*d), 2*h-4*n**2*chi/(3*d), 2*chi/z],
]
Htri = [
    [n, Rat(Q(1,2)), Rat(0)],
    [Rat(Q(1,2)), Rat(Q(1,2)), Rat(0)],
    [Rat(0), Rat(0), -z*R/2],
]
M = mmul(Gkernel,Htri)
Dfull = [
    [M[0][0], M[0][1], M[0][2], d],
    [M[1][0], M[1][1], M[1][2], -2*d*n/3],
    [M[2][0], M[2][1], M[2][2], Rat(0)],
    [2*n/3, HH/6, Rat(0), Rat(0)],
]
Hfull = [row+[Rat(0)] for row in Htri]
Hfull.append([Rat(0),Rat(0),Rat(0),d])
HD = mmul(Hfull,Dfull)
alpha,xi,eta = [
    from_basis(*row) for row in Gkernel
]
zet = 1-2*n*x/3
Ured = u**2-u-2*z*n

# All physical row moments, with the SAME D component and weight d.
Qzero = n*alpha**2+alpha*xi+xi**2/2-z*R*eta**2/2
Qv = (alpha+xi)**2/2-z*R*xi*eta-u*z*R*eta**2/2
Qe = (-z*R*alpha*eta-z*R*xi**2/2-u*z*R*xi*eta
      -z*R*Ured*eta**2/2)

dvec = [k+d,-n/3,h,2*n/3]
ddvec = mvec(Dfull,dvec)
di = from_basis(*dvec[:3])
Ddi = from_basis(*ddvec[:3])
Eraw = Qzero+d*zet**2-2*Ddi-2*di**2+4*F*di
Ecoeff = basis_coeff(Eraw)

# The already-paid D mean is kept as an exact source identity.
beta = -2*n/3
EDraw = n+beta+beta**2/2-2*ddvec[3]-2*dvec[3]**2+4*F*dvec[3]
if EDRaw != Rat(0):
    raise ArithmeticError("the actual D-mean identity failed")

mu = n*alpha+xi/2+d*zet
s2 = Qzero+d*zet**2
tau_dX = ((k+d)*(n*alpha+xi/2)-n*(alpha+xi)/6
          -h*z*R*eta/2+d*(2*n/3)*zet)
tau_dminusFX2 = ((k+d-F)*Qzero-n*Qv/3+h*Qe
                 +d*(2*n/3-F)*zet**2)
row = [alpha,xi,eta,zet]
tau_XDX = Elem(0)
for i in range(4):
    tau_XDX = tau_XDX+HD[i][i]*row[i]**2
    for j in range(i+1,4):
        tau_XDX = tau_XDX+(HD[i][j]+HD[j][i])*row[i]*row[j]
Nraw = tau_dminusFX2/2-mu*tau_dX+F*mu**2+tau_XDX/4

s3 = (n*alpha**3+Q(3,2)*alpha**2*xi+Q(3,2)*alpha*xi**2
      +xi**3/2-Q(3,2)*z*R*(alpha*eta**2+xi**2*eta
                             +u*xi*eta**2)
      -z*R*Ured*eta**3/2+d*zet**3)
Praw = s3/2-Q(3,2)*mu*s2+mu**3
N0,N1,N2 = basis_coeff(Nraw)
P0,P1,P2 = basis_coeff(Praw)

names = [
    "actual_mean_constant",
    "actual_mean_v",
    "actual_mean_e",
    "actual_H_constant",
    "actual_H_v_minus_e",
    "actual_C_constant_minus_2z_Hv",
    "actual_C_v_minus_2(1-2zn)_Hv",
    "actual_C_e_minus_2(u+1)_Hv",
    "Theta_original_mean_combination",
]
sources = [
    *Ecoeff,
    N0,
    N1-N2,
    P0-2*z*N1,
    P1-2*(1-2*z*n)*N1,
    P2-2*(u+1)*N1,
    Theta,
]

# Exact ordinary lift: Theta=306*L=306*(m_src-q)/(d*R).
# q=24*d*Q2; m_src=(12*d*n/R)*(tau(vE)-4*u*Q2).
# This uses the actual E coefficients, not a copied scalar formula.
q_mean_tags = [3*d*n,3*d/2,Rat(0)]
m_mean_tags = [
    12*d*n/R*(Q(1,2)-u*n/2),
    12*d*n/R*(Q(1,2)-u/4),
    Rat(0),
]
theta_mean_tags = [
    306*(m_mean_tags[i]-q_mean_tags[i])/(d*R)
    for i in range(3)
]
if sum(theta_mean_tags[i]*Ecoeff[i] for i in range(3)) != Theta:
    raise ArithmeticError("Theta did not return to the SAME three actual means")

# These three extra units retain their actual original sources:
# det(M)=2*a*b_wt*c*G_AB*G_AC*G_BC;
# disc(F3)=the squared product of paid actual neighbor differences;
# N1=-4*m_orig^3 modulo the original H_v node.
detM = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
        -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
        +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
ca,cb,cc = -(u+1),u+2*z*n,-z
disc = ca**2*cb**2-4*cb**3-4*ca**3*cc-27*cc**2+18*ca*cb*cc
unit_names = ["det_actual_internal_matrix","disc_actual_point_cubic",
              "actual_Nv_paid_by_Hv_and_m"]
unit_values = [detM,disc,N1]

summary = []
for name, src in zip(names, sources):
    ok, steps, residue = support_paid(src.den, paid_base)
    if not ok:
        emit("UNPAID_DENOMINATOR", name=name,
             residual_degree=len(residue)-1,
             residual_sha256=sha_poly(residue))
        raise SystemExit(1)
    summary.append({
        "name": name,
        "num_degree": len(src.num)-1,
        "den_degree": len(src.den)-1,
        "num_terms": sum(v != 0 for v in src.num),
        "den_terms": sum(v != 0 for v in src.den),
        "num_sha256": sha_poly(src.num),
        "den_sha256": sha_poly(src.den),
        "paid_divisor_degrees": steps,
    })
unit_summary = []
W = paid_base
for name, unit in zip(unit_names, unit_values):
    ok, steps, residue = support_paid(unit.den, paid_base)
    if not ok:
        emit("UNPAID_UNIT_DENOMINATOR", name=name,
             residual_degree=len(residue)-1,
             residual_sha256=sha_poly(residue))
        raise SystemExit(1)
    if not unit.num:
        emit("INCONCLUSIVE", reason="paid original unit has zero image; "
             "requires a direct original-unit proof, no vacuous W=0 target",
             unit=name)
        raise SystemExit(0)
    W = pmul(W, primitive(unit.num))
    unit_summary.append({
        "name": name,
        "num_degree": len(unit.num)-1,
        "den_degree": len(unit.den)-1,
        "num_sha256": sha_poly(unit.num),
        "den_sha256": sha_poly(unit.den),
        "paid_divisor_degrees": steps,
    })

# This checkpoint is BEFORE any joint Euclid.  All nine sources are present.
emit("ALL_NINE_ORIGINAL_SOURCES_READY", version=VERSION,
     source_count=len(sources), sources=summary, units=unit_summary,
     theta_degree=len(Theta.num)-1, theta_actual_mean_lift_exact=True,
     actual_D_mean_zero_exact=True, linear_head_payment_exact=True,
     paid_product_degree=len(W)-1, paid_product_sha256=sha_poly(W))

nums = [s.num for s in sources]
g = ZERO
tags = [ZERO for _ in nums]
for i, num in enumerate(nums):
    new_g, aa, bb = qxgcd(g, num)
    tags = [pmul(aa, tag) for tag in tags]
    tags[i] = padd(tags[i], bb)
    g = new_g

# Check the SINGLE complete joint Bezout identity before target lifting.
back_g = ZERO
for tag, num in zip(tags, nums):
    back_g = padd(back_g, pmul(tag, num))
if back_g != g:
    raise ArithmeticError("complete nine-source gcd multiplication failed")

degree_g = len(g)-1
if not g:
    emit("INCONCLUSIVE", reason="all nine sources vanish identically",
         gcd_degree=-1)
    raise SystemExit(0)

gint = q_to_rat(g).num
ok, support_steps, uncovered = support_paid(gint, W)
g_small = None
if len(g) <= 21 and all(max(abs(Q(v).numerator).bit_length(),
                            Q(v).denominator.bit_length()) <= 4096 for v in g):
    g_small = [[Q(v).numerator, Q(v).denominator] for v in g]
emit("COMPLETE_JOINT_GCD_READY", gcd_degree=degree_g,
     gcd_sha256=sha_poly(g), gcd_ascending=g_small,
     paid_support_divisor_degrees=support_steps,
     paid_support_complete=ok)
if not ok:
    emit("INCONCLUSIVE", reason="joint gcd retains a factor outside all "
         "prepaid original units", uncovered_degree=len(uncovered)-1,
         uncovered_sha256=sha_poly(uncovered),
         source_count=len(sources), mathematical_retries=0)
    raise SystemExit(0)

# One frozen target: W^deg(g), with W made only from the fixed paid units.
target = ppow(W, degree_g)
lift, remainder = qdivrem(target, g)
if remainder:
    raise ArithmeticError("fixed paid-unit target is not divisible by gcd")
final_tags = [pmul(lift, tag) for tag in tags]
ordinary = ZERO
for tag, num in zip(final_tags, nums):
    ordinary = padd(ordinary, pmul(tag, num))
if ordinary != tuple(Q(v) for v in target):
    raise ArithmeticError("fixed ordinary nine-numerator return failed")

# Multiply back the SAME rational original sources, with their exact
# denominator factors.  Zero multipliers remain explicit in final metadata.
rational_return = Rat(0)
for tag, src in zip(final_tags, sources):
    rational_return += q_to_rat(tag)*Rat(src.den)*src
if rational_return != Rat(target):
    raise ArithmeticError("same original rational-source return failed")


# Eliminate the ninth tag through its explicit actual-mean cofactor.
# Then clear all paid denominators and multiply back the EIGHT raw original
# numerator tags.  This is the final ordinary physical-source return.
physical_tags = [
    q_to_rat(final_tags[i])*Rat(sources[i].den) for i in range(8)
]
theta_multiplier = q_to_rat(final_tags[8])*Rat(Theta.den)
for i in range(3):
    physical_tags[i] += theta_multiplier*theta_mean_tags[i]
physical_return = sum(physical_tags[i]*sources[i] for i in range(8))
if physical_return != Rat(target):
    raise ArithmeticError("Theta-eliminated eight-source rational return failed")

cleared_coeff = [
    Rat(physical_tags[i].num, pmul(physical_tags[i].den, sources[i].den))
    for i in range(8)
]
common_den = ONE
for coeff in cleared_coeff:
    ok, _, _ = support_paid(coeff.den, paid_base)
    if not ok:
        raise ArithmeticError("unpaid denominator in final physical cofactor")
    gd = pgcd(common_den, coeff.den)
    common_den = pmul(common_den, pexact(coeff.den, gd))
physical_poly_tags = [
    pmul(pexact(common_den, coeff.den), coeff.num) for coeff in cleared_coeff
]
physical_target = pmul(common_den, target)
physical_ordinary = ZERO
for tag, src in zip(physical_poly_tags, sources[:8]):
    physical_ordinary = padd(physical_ordinary, pmul(tag, src.num))
if physical_ordinary != physical_target:
    raise ArithmeticError("full eight-source ordinary multiplication failed")

receipt = {
    "status": "SUCCESS",
    "version": VERSION,
    "source_count": len(sources),
    "source_order": names,
    "gcd_degree": degree_g,
    "gcd_sha256": sha_poly(g),
    "target": "fixed_paid_product_W_to_gcd_degree",
    "target_exponent": degree_g,
    "target_degree": len(target)-1,
    "target_sha256": sha_poly(target),
    "ordinary_numerator_return_exact": True,
    "same_original_rational_return_exact": True,
    "all_denominators_paid": True,
    "theta_actual_mean_lift_exact": True,
    "eight_original_ordinary_return_exact": True,
    "physical_target_degree": len(physical_target)-1,
    "physical_target_sha256": sha_poly(physical_target),
    "physical_clearing_unit_degree": len(common_den)-1,
    "physical_clearing_unit_sha256": sha_poly(common_den),
    "physical_eight_multipliers": [
        {"name": name, "degree": len(tag)-1,
         "sha256": sha_poly(tag), "zero": not bool(tag)}
        for name, tag in zip(names[:8], physical_poly_tags)
    ],
    "multipliers": [
        {"name": name, "degree": len(tag)-1,
         "sha256": sha_poly(tag), "zero": not bool(tag)}
        for name, tag in zip(names, final_tags)
    ],
    "mathematical_retries": 0,
    "seconds": time.perf_counter()-START,
    "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
}
print(json.dumps(receipt, separators=(",", ":")), flush=True)
signal.alarm(0)
