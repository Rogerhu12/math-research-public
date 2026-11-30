#!/usr/bin/env python3
"""FIRST: true u=0 original seven seeds, all 14x98 columns, literal z^14.

The original D pair gives the published universal free-seven algebra;
the paid mean head then gives the universal monic b^2/free-fourteen algebra.
This source first forms all original four-point functions and all thirteen
original scalar/coefficient sources. It forms the complete seven new
positive-multiple seeds and every one of their fourteen basis multiples.
The only generic target is literal z^14 over QQ(n,beta). If returned, all
original multipliers are combined before their actual denominators and
common content are cleared. Only a necessary pure-(n,beta) cover is sought.
There is no projection, factorization, parameter field, sample, pilot,
old h=0/c=0 reconstruction, old generic target, or second target.
Root registers and invokes this immutable source once.
"""
import time
START = time.perf_counter()
DEADLINE = START + 120
import resource
import signal
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
signal.setitimer(signal.ITIMER_REAL, 120)
import hashlib
import json
import sys
from collections import defaultdict

def emit(stage, **data):
    data.update(stage=stage, seconds=time.perf_counter()-START)
    print(json.dumps(data, sort_keys=True, separators=(",", ":")), flush=True)

emit("START", target="literal z^14 in the complete seven-seed/free14 ideal",
     newTargetInvocation=1, innerSeconds=120, addressSpaceBytes=1024**3,
     outerSeconds=135, python=sys.version.split()[0],
     allOriginalSourcesBeforeGeneric=True, expectedColumnCount=98,
     priorMathematicalTargetsReconstructed=False,
     projectionOrFactorOrWholeParameterFieldsInScope=False)

import flint
from flint import fmpq, fmpq_mpoly_ctx

STAT = dict(exactPolynomialDivisions=0, paidDenominatorReturns=0,
            rawPhysicalReturns=0, restoredOriginalReturns=0,
            monicOriginalRules=0, ordinaryNormalForms=0,
            allOriginalColumns=0, genericColumnsProcessed=0,
            genericTargetCoordinateReturns=0, terminalOriginalReturns=0,
            oldSupportPositiveDivisions=0)
CTX = fmpq_mpoly_ctx.get(
    ("n", "beta", "alpha", "z", "b", "lam", "J", "m"), "lex")
NP, BP, AP, ZP, IP, LP, JP, MP = CTX.gens()
ONE, ZERO = CTX.constant(1), CTX.constant(0)
BASE_END = 2

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("absolute 120 second source budget")

def poly(value):
    return value if hasattr(value, "to_dict") else CTX.constant(value)

def exact(a, b):
    tick()
    a, b = poly(a), poly(b)
    assert b
    if b == ONE:
        return a
    q, rem = divmod(a, b)
    assert not rem and q*b == a
    STAT["exactPolynomialDivisions"] += 1
    return q

def profile(value):
    p = poly(value)
    rows = [(list(map(int, ex)), str(co))
            for ex, co in sorted(p.to_dict().items())]
    raw = json.dumps(rows, separators=(",", ":")).encode()
    return dict(degrees=list(map(int, p.degrees())) if p else [-1]*8,
                totalDegree=int(p.total_degree()) if p else -1,
                terms=len(rows), sha256=hashlib.sha256(raw).hexdigest())

def only_variables(p, allowed):
    return all(all(not ex[j] for j in range(8) if j not in allowed)
               for ex in p.to_dict())

class Rat:
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n = poly(n)
        d = ONE if d is None else poly(d)
        assert d
        if not n:
            self.n, self.d = ZERO, ONE
            return
        if reduce and d != ONE:
            g = n.gcd(d)
            n, d = exact(n, g), exact(d, g)
        lc = d.coefficient(0)
        self.n, self.d = n/lc, d/lc

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return Rat(-self.n, self.d, False)

    def __add__(self, other):
        if getattr(other, "_coefficient_extension", False):
            return NotImplemented
        other = Rat(other)
        if not self:
            return other
        if not other:
            return self
        if self.d == other.d:
            return Rat(self.n+other.n, self.d)
        g = self.d.gcd(other.d)
        a, b = exact(self.d, g), exact(other.d, g)
        return Rat(self.n*b+other.n*a, a*other.d)

    __radd__ = __add__

    def __sub__(self, other):
        if getattr(other, "_coefficient_extension", False):
            return NotImplemented
        return self + (-Rat(other))

    def __rsub__(self, other):
        return Rat(other) + (-self)

    def __mul__(self, other):
        if getattr(other, "_coefficient_extension", False):
            return NotImplemented
        other = Rat(other)
        if not self or not other:
            return Rat()
        if self.d == ONE and other.d == ONE:
            return Rat(self.n*other.n, ONE, False)
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return Rat(exact(self.n, g)*exact(other.n, h),
                   exact(self.d, h)*exact(other.d, g), False)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if getattr(other, "_coefficient_extension", False):
            return NotImplemented
        other = Rat(other)
        assert other
        return self * Rat(other.d, other.n, False)

    def __rtruediv__(self, other):
        return Rat(other) / self

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        return Rat(self.n**power, self.d**power, False)

    def __eq__(self, other):
        if getattr(other, "_coefficient_extension", False):
            return NotImplemented
        other = Rat(other)
        return self.n*other.d == other.n*self.d

def sr(values):
    return sum(values, Rat())

def rp(value):
    value = Rat(value)
    return dict(numerator=profile(value.n), denominator=profile(value.d))

def eq(a, b):
    assert Rat(a) == Rat(b)
    STAT["rawPhysicalReturns"] += 1

n, beta, alpha, z, b, lam, jj, m = map(
    Rat, (NP, BP, AP, ZP, IP, LP, JP, MP))
d, R, c = 1-n, 2*n-1, 3-2*n
a = -d/(2*n)
mu = n*alpha+beta/2
mh = 4*n*beta-c
lam0 = R*a
w0 = alpha*(R*n*alpha+R*beta-d**2/n)
omega = z/2+w0
j0 = beta*b+omega
PAID_PARAMETER = n*d*R*mh
assert PAID_PARAMETER.d == ONE
PAID_SUPPORT = PAID_PARAMETER.n*ZP
PAID_CACHE = set()

def paid_den(den):
    den = poly(den)
    key = str(den)
    if key in PAID_CACHE:
        return
    left = den
    while int(left.total_degree()) > 0:
        tick()
        g = left.gcd(PAID_SUPPORT)
        if int(g.total_degree()) <= 0:
            break
        left = exact(left, g)
    assert int(left.total_degree()) == 0, (
        "unpaid original denominator", profile(left))
    PAID_CACHE.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid(value):
    value = Rat(value)
    paid_den(value.d)
    return value

def base(value):
    value = Rat(value)
    assert only_variables(value.n, {0, 1})
    assert only_variables(value.d, {0, 1})
    return value

# The original three neighbors; not independently selected cubic roots.
class Tri:
    _coefficient_extension = True
    def __init__(self, a0=0, a1=0, a2=0):
        if isinstance(a0, Tri):
            self.c = a0.c
        else:
            self.c = (Rat(a0), Rat(a1), Rat(a2))

    def __bool__(self):
        return any(bool(x) for x in self.c)

    def __neg__(self):
        return Tri(*[-x for x in self.c])

    def __add__(self, other):
        other = Tri(other)
        return Tri(*[self.c[i]+other.c[i] for i in range(3)])

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-Tri(other))

    def __rsub__(self, other):
        return Tri(other) + (-self)

    def __mul__(self, other):
        tick()
        other = Tri(other)
        x0, x1, x2 = self.c
        y0, y1, y2 = other.c
        cross = x1*y2+x2*y1
        return Tri(x0*y0+z*(cross-x2*y2),
                   x0*y1+x1*y0+x1*y1-2*z*n*cross+z*x2*y2,
                   x0*y2+x2*y0+x1*y1-2*z*n*x2*y2)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Rat(other)
        return Tri(*[x/other for x in self.c])

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out, val = Tri(1), self
        while power:
            if power & 1:
                out = out*val
            power //= 2
            if power:
                val = val*val
        return out

    def __eq__(self, other):
        other = Tri(other)
        return all(x == y for x, y in zip(self.c, other.c))

def st(values):
    return sum(values, Tri())

def scalar(value):
    value = Tri(value)
    assert not value.c[1] and not value.c[2]
    return value.c[0]

def tau_tri(value):
    value = Tri(value)
    return n*value.c[0]+value.c[1]/2

TB = [Tri(1), Tri(0, 1), Tri(0, 0, 1)]
vv, ee = TB[1], TB[2]
assert vv*vv == vv+ee
assert vv*ee == z-2*z*n*vv
assert ee*ee == -z+z*vv-2*z*n*ee
T = Tri(alpha, beta, 1)
H = [[n, Rat(1)/2, Rat(0)],
     [Rat(1)/2, Rat(1)/2, Rat(0)],
     [Rat(0), Rat(0), -z*R/2]]
HI = [[2/R, -2/R, Rat(0)],
      [-2/R, 4*n/R, Rat(0)],
      [Rat(0), Rat(0), -2/(z*R)]]
vartheta = jj/z-d
x11 = -2*z*n*lam+z*R*vartheta
XX = [
    [lam, (lam+R*b)/2, -z*R*vartheta/2],
    [(lam+R*b)/2, x11, (-x11-z*lam)/2],
    [-z*R*vartheta/2, (-x11-z*lam)/2, 2*z*n*x11-z*R*b],
]
AM = [[sr(HI[i][k]*XX[k][j] for k in range(3))
       for j in range(3)] for i in range(3)]
KM = [[sr(AM[i][k]*HI[k][j] for k in range(3))
       for j in range(3)] for i in range(3)]
for i in range(3):
    for j in range(3):
        eq(sr(H[i][k]*HI[k][j] for k in range(3)), int(i == j))
        eq(KM[i][j], KM[j][i])
DM = [list(AM[i])+[d*T.c[i]] for i in range(3)]
DM.append([mu, (alpha+beta)/2, -z*R/2, Rat(0)])
FF = lam/2+d*mu

def full(values):
    assert len(values) == 4
    return [Tri(x) for x in values]

def fa(x, y):
    return [x[i]+y[i] for i in range(4)]

def fs(x, scalar0):
    return [v*scalar0 for v in x]

def fm(x, y):
    x0, x1, x2, xD = x
    y0, y1, y2, yD = y
    cross = x1*y2+x2*y1
    return [x0*y0+z*(cross-x2*y2),
            x0*y1+x1*y0+x1*y1-2*z*n*cross+z*x2*y2,
            x0*y2+x2*y0+x1*y1-2*z*n*x2*y2,
            xD*yD]

def dt(x):
    return [st(x[j]*DM[i][j] for j in range(4)) for i in range(4)]

def ft(x):
    return x[0]*n+x[1]/2+x[3]*d

FONE = full([1, 0, 0, 1])
DVEC = dt(FONE)
eq(scalar(ft(DVEC))/2, FF)

def raw_N(x):
    tx = ft(x)
    x2 = fm(x, x)
    return (ft(fm(fa(DVEC, fs(FONE, -FF)), x2))/2
            -tx*ft(fm(DVEC, x))+FF*tx**2
            +ft(fm(x, dt(x)))/4)

def raw_P(x):
    tx = ft(x)
    x2 = fm(x, x)
    return ft(fm(x2, x))/2-Rat(3)*tx*ft(x2)/2+tx**3

ROW = [st(TB[i]*KM[i][j] for i in range(3)) for j in range(3)]+[T]
DROW = full([alpha, beta, 1, 0])
NROW, PROW = raw_N(ROW), raw_P(ROW)
ND, PD = scalar(raw_N(DROW)), scalar(raw_P(DROW))
NW = scalar(raw_N(full([0, 1, 0, 0])))
eTRI = ft(fm(ROW, ROW))
eD = scalar(ft(fm(DROW, DROW)))
EVEC = fa(fa(full(list(eTRI.c)+[eD]), fs(dt(DVEC), -2)),
          fa(fs(fm(DVEC, DVEC), -2), fs(DVEC, 4*FF)))
E0, E1, E2, ED = [scalar(x) for x in EVEC]
M0 = n*E0+E1/2-3*d*ED
M1 = (E0+E1)/(2*R)
M2 = 2*z*n**2*E0/R+z*n*E1/R-z*E2/2-2*z*n*d*ED/R
WRAW = [NROW.c[0], NROW.c[1]-NROW.c[2],
        PROW.c[0]-2*z*NROW.c[1],
        PROW.c[1]-2*(1-2*z*n)*NROW.c[1],
        PROW.c[2]-2*NROW.c[1]]
SCALE = 4*m**3
RAW_NAMES = ["N_zero_node", "mean_D", "mean_triangle_1",
             "mean_triangle_v", "mean_triangle_e", "P_D", "N_D",
             "same_m_N_constant", "same_m_N_v", "same_m_N_e",
             "same_m_P_constant", "same_m_P_v", "same_m_P_e"]
RAW = [NW, ED, E0, E1, E2, PD, ND,
       NROW.c[0], NROW.c[1]+SCALE, NROW.c[2]+SCALE,
       PROW.c[0]+2*SCALE*z,
       PROW.c[1]+2*SCALE*(1-2*z*n), PROW.c[2]+2*SCALE]
assert len(RAW) == 13
for value in RAW:
    paid(value)
eq(NW, -z*n*(lam-lam0)/2)
eq(ED, R*(jj-j0)-2*d*alpha*(lam-lam0))
assert st(KM[i][j]*TB[i]*TB[j] for i in range(3) for j in range(3)) == Tri()
STAT["rawPhysicalReturns"] += 1
emit("ALL_THIRTEEN_TRUE_ORIGINAL_SOURCES_READY",
     flintVersion=getattr(flint, "__version__", "unknown"),
     sources=[dict(name=name, **rp(value))
              for name, value in zip(RAW_NAMES, RAW)],
     sameMScale="4*m^3", fourthPointAndTrueCross=True,
     allOriginalSourcesFormed=True, statistics=dict(STAT))

def zero_tags():
    return [Rat() for _ in RAW]

def unit_tag(i):
    out = zero_tags()
    out[i] = Rat(1)
    return out

def tag_add(x, y):
    return [x[i]+y[i] for i in range(len(RAW))]

def tag_scale(x, scalar0):
    return [q*scalar0 for q in x]

def tag_sum(items):
    out = zero_tags()
    for scalar0, tag in items:
        out = tag_add(out, tag_scale(tag, scalar0))
    return out

def original_return(value, tags):
    assert len(tags) == len(RAW)
    assert sr(tags[i]*RAW[i] for i in range(len(RAW))) == value
    STAT["restoredOriginalReturns"] += 1

COMPRESSED = [NW, ED, M0, M1, M2, PD, ND]+WRAW
CTAGS = [unit_tag(0), unit_tag(1),
         tag_sum([(n,unit_tag(2)), (Rat(1)/2,unit_tag(3)),
                  (-3*d,unit_tag(1))]),
         tag_sum([(1/(2*R),unit_tag(2)), (1/(2*R),unit_tag(3))]),
         tag_sum([(2*z*n**2/R,unit_tag(2)), (z*n/R,unit_tag(3)),
                  (-z/2,unit_tag(4)), (-2*z*n*d/R,unit_tag(1))]),
         unit_tag(5), unit_tag(6), unit_tag(7),
         tag_sum([(1,unit_tag(8)), (-1,unit_tag(9))]),
         tag_sum([(1,unit_tag(10)), (-2*z,unit_tag(8))]),
         tag_sum([(1,unit_tag(11)), (-2*(1-2*z*n),unit_tag(8))]),
         tag_sum([(1,unit_tag(12)), (-2,unit_tag(8))])]
for value, tags in zip(COMPRESSED, CTAGS):
    original_return(value, tags)

def substitute_lj(value, lvalue, jvalue):
    value = Rat(value)
    assert only_variables(value.d, {0,1,2,3,4,7})
    groups = defaultdict(dict)
    for ex, co in value.n.to_dict().items():
        ex = tuple(map(int, ex))
        newex = ex[:5]+(0,0,ex[7])
        groups[(ex[5],ex[6])][newex] = co
    out = Rat()
    for (li,ji), terms in groups.items():
        out += Rat(CTX.from_dict(terms), value.d)*(lvalue**li)*(jvalue**ji)
    return out

RESTORED, RTAGS = [], []
for value, tags in zip(COMPRESSED, CTAGS):
    step = substitute_lj(value, lam0, jj)
    restored = substitute_lj(step, lam0, j0)
    dl = (value-step)/(lam-lam0)
    dj = (step-restored)/(jj-j0)
    paid(dl)
    paid(dj)
    rtags = tag_add(tags, tag_sum([
        (2*dl/(z*n)+4*d*alpha*dj/(z*n*R), unit_tag(0)),
        (-dj/R, unit_tag(1))]))
    original_return(restored, rtags)
    for item in rtags:
        paid(item)
    RESTORED.append(restored)
    RTAGS.append(rtags)
assert not RESTORED[0] and not RESTORED[1]

# New sparse true P/N values. J is now restored, with the ordinary tags above.
JJ = j0
KN = [
    [4*(JJ-b)/R, 2*a+2*(2*n+1)*b/R-8*n*JJ/R, 2*a],
    [2*a+2*(2*n+1)*b/R-8*n*JJ/R,
     -4*a-8*n*b/R+16*n**2*JJ/R, 2*JJ/z],
    [2*a, 2*JJ/z, 4*(2*n*JJ-b)/(z*R)],
]
NN = [[Rat() for _ in range(4)] for _ in range(4)]
entries = {
    (0,0):2*c*d*a-4*d**2*mu,
    (0,1):c*b-2*d**2*alpha,
    (0,2):-c*JJ+d*z,
    (0,3):-4*d**2*a-2*d*R*mu,
    (1,1):Rat(0),
    (1,2):z*((4*d-1)*a-4*n*b-2*d*beta),
    (1,3):-d*(2*b+R*alpha),
    (2,2):z*(8*n*JJ-c*a-2*d**2*alpha+d*beta),
    (2,3):d*(2*JJ-z),
    (3,3):4*d*n*mu-2*d*R*a,
}
for (i,j), value in entries.items():
    NN[i][j] = NN[j][i] = value
G0 = Tri(KN[0][0], KN[0][1], 2*a)
G1 = Tri(z*KN[0][1], z*KN[1][1], 2*JJ)
G2 = Tri(2*a*z, 2*JJ, 4*(2*n*JJ-b)/R)
X0 = G0-T
U12 = (4*d-1)*a-4*n*b-2*d*beta
U22 = 8*n*JJ-c*a-2*d**2*alpha+d*beta
NHAT = (z*(NN[0][0]*G0**2+2*NN[0][3]*G0*T+NN[3][3]*T**2)
        +2*NN[0][1]*G0*G1+2*NN[0][2]*G0*G2
        +2*U12*G1*G2+U22*G2**2
        +2*NN[1][3]*G1*T+2*NN[2][3]*G2*T)
PHAT = (-4*n*d*z**2*X0**3-6*d*z*X0**2*G1
        -6*d*z*X0*G2**2-6*G1**2*G2
        +3*G1*G2**2+4*n*z*G2**3)
for i in range(3):
    eq(NHAT.c[i], 8*z*substitute_lj(NROW.c[i], lam0, j0)/R)
    eq(PHAT.c[i], 8*z**2*substitute_lj(PROW.c[i], lam0, j0)/R)

ell = (3*d*alpha+3*beta**2-Rat(3)*beta/2)/(2*n)
ralpha = d*(2*n*alpha+3*beta)/(2*n)
LL = (8*n**2*R*alpha*(n*alpha+beta)
      +n*(-10*d**2+6*d-1)*alpha
      +2*n*(2*n+1)*beta**2-(5*n**2-5*n+3)*beta+d*c/2)
KK = c*d**2+2*n*(d**2+3*d-1)*beta+2*n**2*(2*d**2+2*d-1)*alpha
AZ = 8*n**3*R
QZ = z**2-ell*z-alpha**2*ralpha
NU = LL*z+alpha**2*KK
QB = (RESTORED[2]-4*n*RESTORED[3])/(-2*mh)
p0 = (4*n*w0-c*d**2*(1-beta)/n-2*n*d*c*alpha)/mh
p1 = 2*n*c/mh
q0 = d**2*alpha*(n**2*R*c*alpha+n*R*(3-n)*beta-c*d**2)/(n**2*mh)
q1 = d*(2-R*c-4*n**2*beta)/(2*n*mh)
eq(QB, b**2+(p0+p1*z)*b+q0+q1*z)
qBtags = tag_scale(tag_add(RTAGS[2], tag_scale(RTAGS[3], -4*n)), -1/(2*mh))
qZtags = tag_scale(unit_tag(5), 2/(n*R))
Qval = R*(z+2*alpha*(n*alpha+beta))/4
kappa = c*alpha-4*n*z
Delta = (d*c*alpha**2-8*d*n*z*alpha
         +z*(2*n*beta**2-c*beta+c/2)+4*n**2*z**2)
nutags = tag_sum([(8*n/R, unit_tag(6)), (-8*n/R, unit_tag(5)),
                 (2*n*kappa/R, unit_tag(1)),
                 (-4*Delta/(z*R), unit_tag(0))])
QVALUES, QTAGS = [QB,QZ,NU], [qBtags,qZtags,nutags]
for value,tags in zip(QVALUES,QTAGS):
    original_return(value,tags)
    for tag in tags:
        paid(tag)

A1 = (2*beta-1)*mh
A2 = c*beta*(beta-1)-2*n*R*z
L1 = RESTORED[3]-A1*QB
L2 = RESTORED[4]-A2*QB
POS_VALUES = [NHAT.c[0], NHAT.c[1]-NHAT.c[2],
              PHAT.c[0]-2*z**2*NHAT.c[1],
              PHAT.c[1]-2*z*(1-2*z*n)*NHAT.c[1],
              PHAT.c[2]-2*z*NHAT.c[1]]
SEED_NAMES = ["mean_L1","mean_L2","true_N_constant","true_N_v_minus_e",
              "true_P_constant_same_m","true_P_v_same_m","true_P_e_same_m"]
SEEDS = [L1,L2]+POS_VALUES
SEED_TAGS = [tag_add(RTAGS[3],tag_scale(qBtags,-A1)),
             tag_add(RTAGS[4],tag_scale(qBtags,-A2))]
for j in range(5):
    factor = 8*z/R if j < 2 else 8*z**2/R
    eq(POS_VALUES[j], factor*RESTORED[7+j])
    SEED_TAGS.append(tag_scale(RTAGS[7+j], factor))
for value,tags in zip(SEEDS,SEED_TAGS):
    paid(value)
    assert only_variables(value.d,{0,1}), (
        "positive-multiple value retained nonparameter denominator",rp(value))
    original_return(value,tags)
    for tag in tags:
        paid(tag)
emit("ALL_SEVEN_POSITIVE_MULTIPLE_ORIGINAL_SOURCES_READY",
     sources=[dict(name=name,**rp(value)) for name,value in zip(SEED_NAMES,SEEDS)],
     definingOriginalSources=[rp(q) for q in QVALUES],
     ordinaryOriginalSourceCount=13, sevenSeedCount=7,
     allOriginalNodeValuesFormed=True, allRestoreQuotientsReturned=True,
     genericStarted=False, statistics=dict(STAT))

# Sparse polynomials in (alpha,z,b) over QQ(n,beta).
# No parameter head is inverted by the monic rules.
class Poly:
    _coefficient_extension = True
    def __init__(self,value=0):
        if isinstance(value,Poly):
            self.c = dict(value.c)
        elif isinstance(value,dict):
            self.c = {tuple(ex):base(co) for ex,co in value.items() if Rat(co)}
        else:
            value = base(value)
            self.c = {(0,0,0):value} if value else {}

    def __bool__(self):
        return bool(self.c)

    def __neg__(self):
        return Poly({ex:-co for ex,co in self.c.items()})

    def __add__(self,other):
        other = Poly(other)
        out = dict(self.c)
        for ex,co in other.c.items():
            value = out.get(ex,Rat())+co
            if value:
                out[ex] = value
            else:
                out.pop(ex,None)
        return Poly(out)

    __radd__ = __add__

    def __sub__(self,other):
        return self+(-Poly(other))

    def __rsub__(self,other):
        return Poly(other)+(-self)

    def __mul__(self,other):
        tick()
        other = Poly(other)
        out = {}
        for ex,co in self.c.items():
            for ey,cy in other.c.items():
                ez = tuple(ex[i]+ey[i] for i in range(3))
                value = out.get(ez,Rat())+co*cy
                if value:
                    out[ez] = value
                else:
                    out.pop(ez,None)
        return Poly(out)

    __rmul__ = __mul__

    def __truediv__(self,other):
        other = base(other)
        assert other
        return Poly({ex:co/other for ex,co in self.c.items()})

    def __pow__(self,power):
        assert isinstance(power,int) and power >= 0
        out,val = Poly(1),self
        while power:
            if power & 1:
                out = out*val
            power //= 2
            if power:
                val = val*val
        return out

    def __eq__(self,other):
        other = Poly(other)
        keys = set(self.c)|set(other.c)
        return all(self.c.get(ex,Rat())==other.c.get(ex,Rat()) for ex in keys)

def from_rat(value):
    value = Rat(value)
    assert only_variables(value.d,{0,1}), ("nonbase polynomial denominator",rp(value))
    assert only_variables(value.n,{0,1,2,3,4})
    grouped = defaultdict(dict)
    for ex,co in value.n.to_dict().items():
        ex = tuple(map(int,ex))
        key = (ex[2],ex[3],ex[4])
        be = (ex[0],ex[1],0,0,0,0,0,0)
        grouped[key][be] = co
    return Poly({key:Rat(CTX.from_dict(terms),value.d)
                 for key,terms in grouped.items()})

def to_rat(value):
    value = Poly(value)
    if not value:
        return Rat()
    den = ONE
    for co in value.c.values():
        den = exact(den,den.gcd(co.d))*co.d
    num = ZERO
    for ex,co in value.c.items():
        num += co.n*exact(den,co.d)*(AP**ex[0])*(ZP**ex[1])*(IP**ex[2])
    return Rat(num,den)

def ps(values):
    return sum(values,Poly())

def mon(ex,co=1):
    return Poly({tuple(ex):co})

def mon_order(ex):
    return (ex[2],2*ex[0]+3*ex[1],ex[1],ex[0])

def pprofile(value):
    return rp(to_rat(value))

def alpha_divrem(value,divisor):
    value,divisor = Poly(value),Poly(divisor)
    assert divisor and all(ex[1]==ex[2]==0 for ex in divisor.c)
    assert all(ex[1]==ex[2]==0 for ex in value.c)
    top = max(divisor.c,key=lambda ex:ex[0])
    assert divisor.c[top] == 1
    original,quot,rem = value,Poly(),value
    while rem:
        lead = max(rem.c,key=lambda ex:ex[0])
        if lead[0] < top[0]:
            break
        term = mon((lead[0]-top[0],0,0),rem.c[lead])
        quot += term
        rem -= term*divisor
    assert quot*divisor+rem == original
    return quot,rem

PQ = list(map(from_rat,QVALUES))
PSEEDS = list(map(from_rat,SEEDS))
pL = from_rat(LL)
pal, pzz, pbb = mon((1,0,0)),mon((0,1,0)),mon((0,0,1))
VP = from_rat((alpha**2*KK+ell*LL)/(d*AZ))
SP,VREM = alpha_divrem(VP,pL/AZ)
assert not SP or max(ex[0] for ex in SP.c) <= 1
assert not VREM or max(ex[0] for ex in VREM.c) < 2
q5_z = -pL/(d*AZ)
q5_nu = pzz/(d*AZ)-SP/AZ
PQ5 = q5_z*PQ[1]+q5_nu*PQ[2]
assert PQ5.c.get((5,0,0),Rat()) == 1
assert max(PQ5.c,key=mon_order) == (5,0,0)
assert all((ex[2]==0 and
            ((ex[1]==0 and ex[0]<=5) or (ex[1]==1 and ex[0]<=1)))
           for ex in PQ5.c)
RULES = [
    ((0,0,2),PQ[0],[Poly(1),Poly(),Poly()],"monic_b2"),
    ((0,2,0),PQ[1],[Poly(),Poly(1),Poly()],"original_PD_z2"),
    ((2,1,0),PQ[2]/AZ,[Poly(),Poly(),Poly(1)/AZ],"original_ND_alpha2_z"),
    ((5,0,0),PQ5,[Poly(),q5_z,q5_nu],"ordinary_D_alpha5"),
]
for lead,rule,tags,name in RULES:
    assert max(rule.c,key=mon_order) == lead
    assert rule.c[lead] == 1
    assert ps(tags[i]*PQ[i] for i in range(3)) == rule
    for coefficient in rule.c.values():
        paid(coefficient)
    STAT["monicOriginalRules"] += 1
E7 = [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(0,1,0),(1,1,0)]
E14 = E7+[(ex[0],ex[1],1) for ex in E7]
BASIS_INDEX = {ex:i for i,ex in enumerate(E14)}
assert len(BASIS_INDEX) == 14

def normal_form(value):
    original = Poly(value)
    rem,rest = Poly(),Poly(value)
    quot = [Poly(),Poly(),Poly()]
    while rest:
        tick()
        top = max(rest.c,key=mon_order)
        co = rest.c[top]
        chosen = None
        for lead,rule,tags,name in RULES:
            if all(top[i]>=lead[i] for i in range(3)):
                chosen = (lead,rule,tags)
                break
        if chosen is None:
            term = mon(top,co)
            rem += term
            rest -= term
        else:
            lead,rule,tags = chosen
            term = mon(tuple(top[i]-lead[i] for i in range(3)),co)
            rest -= term*rule
            quot = [quot[j]+term*tags[j] for j in range(3)]
    assert all(ex in BASIS_INDEX for ex in rem.c)
    assert rem+ps(quot[i]*PQ[i] for i in range(3)) == original
    STAT["ordinaryNormalForms"] += 1
    return rem,quot

def coordinates(value):
    value = Poly(value)
    assert all(ex in BASIS_INDEX for ex in value.c)
    return [value.c.get(ex,Rat()) for ex in E14]

emit("UNIVERSAL_FREE_FOURTEEN_MONIC_RULES_READY",
     originalDefiningPolynomials=[pprofile(q) for q in PQ],
     ordinaryAlphaFiveRule=pprofile(PQ5),
     basisPowers=[list(ex) for ex in E14], monicRules=4,
     actualOriginalRules=3, unknownHeadInverse=False,
     allSevenSeedsAlreadyFormed=True, statistics=dict(STAT))

COLUMNS, COLUMN_QUOTIENTS, COLUMN_LABELS = [],[],[]
for si,seed in enumerate(PSEEDS):
    begin = len(COLUMNS)
    for bi,ex in enumerate(E14):
        value = mon(ex)*seed
        rem,quot = normal_form(value)
        COLUMNS.append(coordinates(rem))
        COLUMN_QUOTIENTS.append(quot)
        COLUMN_LABELS.append((si,bi))
        STAT["allOriginalColumns"] += 1
    emit("COMPLETE_SEED_BASIS_MULTIPLES_RETURNED",
         seedIndex=si, seedName=SEED_NAMES[si],
         firstColumn=begin, completedColumns=len(COLUMNS),
         ordinaryOriginalBasisMultiples=14,
         coordinateNonzeroCounts=[sum(bool(x) for x in COLUMNS[j])
                                  for j in range(begin,len(COLUMNS))],
         statistics=dict(STAT))
assert len(COLUMNS) == len(COLUMN_QUOTIENTS) == len(COLUMN_LABELS) == 98
emit("ALL_NINETY_EIGHT_ORIGINAL_COLUMNS_READY",
     rows=14, columns=98, actualSeedCount=7,
     allOrdinaryRuleQuotientsReturned=True, genericStarted=False,
     statistics=dict(STAT))

# Fixed generic column order. All columns already exist.
# Only the target z^14 is considered; no alternate target or reordered search.
def sparse_add_scaled(out, other, scale):
    for key,value in other.items():
        new = out.get(key,Rat())+scale*value
        if new:
            out[key] = new
        else:
            out.pop(key,None)

PIVOTS = {}
for j,column in enumerate(COLUMNS):
    tick()
    vec = list(column)
    combination = {j:Rat(1)}
    for pivot in sorted(PIVOTS):
        basis_vec,basis_comb = PIVOTS[pivot]
        if vec[pivot]:
            factor = vec[pivot]
            vec = [vec[i]-factor*basis_vec[i] for i in range(14)]
            sparse_add_scaled(combination,basis_comb,-factor)
    STAT["genericColumnsProcessed"] += 1
    if any(vec):
        pivot = next(i for i in range(14) if vec[i])
        leading = vec[pivot]
        vec = [value/leading for value in vec]
        combination = {key:value/leading for key,value in combination.items()}
        assert vec[pivot] == 1
        PIVOTS[pivot] = (vec,combination)
        emit("GENERIC_COMPLETE_COLUMN_PREFIX",
             processedColumns=j+1, rank=len(PIVOTS),
             newPivotRow=pivot, sourceColumnLabel=list(COLUMN_LABELS[j]),
             allNinetyEightColumnsPreviouslyFormed=True,
             targetAlreadyReturned=False, statistics=dict(STAT))

TARGET_POLY = pzz**14
TARGET_REM, TARGET_QUOT = normal_form(TARGET_POLY)
target_vec = coordinates(TARGET_REM)
residual = list(target_vec)
solution = {}
for pivot in sorted(PIVOTS):
    basis_vec,basis_comb = PIVOTS[pivot]
    if residual[pivot]:
        factor = residual[pivot]
        residual = [residual[i]-factor*basis_vec[i] for i in range(14)]
        sparse_add_scaled(solution,basis_comb,factor)

if any(residual):
    emit("FINAL", status="NO_LITERAL_Z14_GENERIC_RETURN",
         rows=14, columns=98, fullGenericRank=len(PIVOTS),
         processedColumns=STAT["genericColumnsProcessed"],
         residualCoordinateProfiles=[
             dict(index=i,**rp(value)) for i,value in enumerate(residual) if value],
         allSevenSeedsAndAllOriginalColumnsReturned=True,
         necessaryPureParameterCoverReturned=False,
         completeOriginalGraphRetained=True,
         noAlternateTargetTried=True, noProjectionOrFactorOrFields=True,
         ordinaryISPCompleted=False, statistics=dict(STAT))
    signal.setitimer(signal.ITIMER_REAL,0)
    raise SystemExit(0)

for i in range(14):
    assert sr(weight*COLUMNS[j][i] for j,weight in solution.items()) == target_vec[i]
    STAT["genericTargetCoordinateReturns"] += 1

SEED_MULT = [Poly() for _ in SEEDS]
DEF_MULT = list(TARGET_QUOT)
for j,weight in solution.items():
    si,bi = COLUMN_LABELS[j]
    SEED_MULT[si] += mon(E14[bi],weight)
    for qi in range(3):
        DEF_MULT[qi] -= COLUMN_QUOTIENTS[j][qi]*weight
assert (ps(SEED_MULT[i]*PSEEDS[i] for i in range(7))
        +ps(DEF_MULT[i]*PQ[i] for i in range(3))) == TARGET_POLY
emit("LITERAL_Z14_FOURTEEN_COORDINATES_AND_ORDINARY_RULE_RETURN",
     fullGenericRank=len(PIVOTS), target="z^14",
     processedColumns=98, nonzeroColumnMultipliers=len(solution),
     nonzeroSeedMultipliers=[i for i,value in enumerate(SEED_MULT) if value],
     nonzeroDefiningMultipliers=[i for i,value in enumerate(DEF_MULT) if value],
     allFourteenCoordinatesReturned=True,
     ordinaryOriginalMergeStillPending=True, statistics=dict(STAT))

FINAL_TAGS = zero_tags()
for value,tags in zip(SEED_MULT,SEED_TAGS):
    if value:
        FINAL_TAGS = tag_add(FINAL_TAGS,tag_scale(tags,to_rat(value)))
for value,tags in zip(DEF_MULT,QTAGS):
    if value:
        FINAL_TAGS = tag_add(FINAL_TAGS,tag_scale(tags,to_rat(value)))
assert sr(FINAL_TAGS[i]*RAW[i] for i in range(13)) == z**14
STAT["terminalOriginalReturns"] += 1

# Clear the actual denominators of the final thirteen original-numerator
# multipliers. This includes each original raw value's actual denominator.
NUMERATOR_TAGS = [FINAL_TAGS[i]/Rat(RAW[i].d) for i in range(13)]
FINAL_DEN = ONE
for value in NUMERATOR_TAGS:
    FINAL_DEN = exact(FINAL_DEN,FINAL_DEN.gcd(value.d))*value.d
ORDINARY = [value.n*exact(FINAL_DEN,value.d) for value in NUMERATOR_TAGS]
TARGET = FINAL_DEN*(ZP**14)
assert sum((ORDINARY[i]*RAW[i].n for i in range(13)),ZERO) == TARGET
STAT["terminalOriginalReturns"] += 1

COMMON = ZERO
for value in ORDINARY:
    if value:
        monic = value/value.coefficient(0)
        COMMON = monic if not COMMON else COMMON.gcd(monic)
assert COMMON
ORDINARY = [exact(value,COMMON) if value else ZERO for value in ORDINARY]
TARGET = exact(TARGET,COMMON)
assert sum((ORDINARY[i]*RAW[i].n for i in range(13)),ZERO) == TARGET
STAT["terminalOriginalReturns"] += 1

assert TARGET and only_variables(TARGET,{0,1,3})
z_powers = {int(ex[3]) for ex in TARGET.to_dict()}
assert len(z_powers) == 1
zpower = next(iter(z_powers))
PARAMETER = exact(TARGET,ZP**zpower)
assert only_variables(PARAMETER,{0,1})
REMOVED = ONE
COVER = PARAMETER
while int(COVER.total_degree()) > 0:
    tick()
    common_paid = COVER.gcd(PAID_PARAMETER.n)
    if int(common_paid.total_degree()) <= 0:
        break
    COVER = exact(COVER,common_paid)
    REMOVED *= common_paid
    STAT["oldSupportPositiveDivisions"] += 1
assert PARAMETER == REMOVED*COVER
lc = COVER.coefficient(0)
COVER = COVER/lc
ORDINARY = [value/lc for value in ORDINARY]
LITERAL_UNIT = (ZP**zpower)*REMOVED
paid_den(LITERAL_UNIT)
assert sum((ORDINARY[i]*RAW[i].n for i in range(13)),ZERO) == LITERAL_UNIT*COVER
STAT["terminalOriginalReturns"] += 1

# Return every actual original denominator to its true rational original.
RATIONAL_ORIGINAL_MULT = [ORDINARY[i]*RAW[i].d for i in range(13)]
assert sr(Rat(RATIONAL_ORIGINAL_MULT[i])*RAW[i] for i in range(13)) == Rat(LITERAL_UNIT*COVER)
STAT["terminalOriginalReturns"] += 1
assert only_variables(COVER,{0,1})
assert int(COVER.total_degree()) == 0 or int(COVER.gcd(PAID_PARAMETER.n).total_degree()) == 0
emit("PURE_PARAMETER_COVER_COMPLETE_THIRTEEN_ORIGINAL_RETURN",
     targetOldUnit=profile(LITERAL_UNIT), necessaryCover=profile(COVER),
     originalFinalDenominator=profile(FINAL_DEN),
     allOriginalMultiplierCommonContent=profile(COMMON),
     paidParameterPartRemoved=profile(REMOVED), zPower=zpower,
     ordinaryNumeratorMultipliers=[
         dict(name=RAW_NAMES[i],**profile(ORDINARY[i])) for i in range(13)],
     actualOriginalDenominatorMultipliers=[
         dict(name=RAW_NAMES[i],**profile(RATIONAL_ORIGINAL_MULT[i]))
         for i in range(13)],
     allThirteenNumeratorsAndActualDenominatorsReturned=True,
     unknownParameterDenominatorFacesRetainedInCover=True,
     genericTarget="literal z^14", statistics=dict(STAT))
emit("FINAL", status="COMPLETE_NECESSARY_PURE_N_BETA_COVER",
     target="z^14", rows=14, columns=98, seeds=7, originals=13,
     fullGenericRank=len(PIVOTS), allNinetyEightColumnsReturned=True,
     allFinalOriginalMultipliersReturned=True,
     necessaryCover=profile(COVER),
     constantCover=int(COVER.total_degree())==0,
     parameterProjectionPerformed=False, coverFactorizationPerformed=False,
     parameterFieldsProcessed=0, noOldTargetReplayed=True,
     ordinaryISPCompleted=False, statistics=dict(STAT))
signal.setitimer(signal.ITIMER_REAL,0)
