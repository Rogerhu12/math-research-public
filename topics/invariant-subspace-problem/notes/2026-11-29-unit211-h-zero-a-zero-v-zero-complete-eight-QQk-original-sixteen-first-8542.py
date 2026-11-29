#!/usr/bin/env python3
"""ONE FIRST input: unit211 a=h=v=0, complete eight values over QQ[k].
No old source, coefficients, gcd, field tail, or mathematical subprocess.
All 12 raw values, 3 raw V moments, and v are ordinary polynomial sources.
Absolute 120 s / 1 GiB begins before importing flint. Outer budget 135 s.
The caller alone executes this frozen source. No preflight/pilot is intended.
"""
import hashlib, json, resource, signal, time
START = time.perf_counter()
DEADLINE = START + 120
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
signal.setitimer(signal.ITIMER_REAL, 120)
from flint import fmpq, fmpq_poly

STAT = {
    "exactUnivariateDivisions": 0, "parameterPolynomialReturns": 0,
    "rawValueParameterReturns": 0, "coordinateReturns": 0,
    "eightValueTwelveTagReturns": 0, "jointEuclidEdges": 0,
    "jointBezoutReturns": 0, "paidDenominatorReturns": 0,
    "ordinaryTwelveReturn": 0, "ordinarySixteenReturns": 0,
    "ordinaryCommonCancellationReturns": 0, "factorProductReturns": 0,
}
AXES = ("v", "lambda", "c", "w", "A1", "z", "H", "t")
DIM = len(AXES)
ZERO_EXP = (0,) * DIM
RAW_NAMES = ("E0", "E1_true_dual", "EB", "EC", "FN", "FP", "F1",
             "PB", "NB", "PC_minus_k3P0", "NC_minus_lambda_k2P0", "NV")
SEED_INDICES = (1, 2, 3, 6, 7, 8, 9, 10)
SEED_NAMES = tuple(RAW_NAMES[i] for i in SEED_INDICES)

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("the one absolute 120-second budget")

def say(stage, **kw):
    kw.update(stage=stage, seconds=time.perf_counter()-START,
              statistics=dict(STAT))
    print(json.dumps(kw, sort_keys=True, separators=(",", ":")), flush=True)

def UP(x=0):
    if isinstance(x, fmpq_poly):
        return x
    return fmpq_poly([fmpq(x)])

UZ, UO, UK = UP(0), UP(1), fmpq_poly([0, 1])

def exact(a, b):
    tick()
    a, b = UP(a), UP(b)
    assert b
    q, r = divmod(a, b)
    assert not r and q*b == a
    STAT["exactUnivariateDivisions"] += 1
    return q

def lc(a):
    assert a
    return a[int(a.degree())]

def monic(a):
    return a/lc(a) if a else UZ

def lcm(a, b):
    return exact(a, a.gcd(b))*b if a and b else UZ

def udata(a):
    a = UP(a)
    return [str(a[i]) for i in range(int(a.degree())+1)] if a else []

def up(a):
    a = UP(a)
    cs = udata(a)
    return {"degree": int(a.degree()) if a else -1,
            "terms": sum(bool(a[i]) for i in range(len(cs))),
            "sha256": hashlib.sha256(
                json.dumps(cs, separators=(",", ":")).encode()).hexdigest()}

class R:
    """Exact QQ(k), with monic denominator. No multivariate inverses."""
    __slots__ = ("n", "d")
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, R):
            assert d is None
            self.n, self.d = n.n, n.d
            return
        n, d = UP(n), UO if d is None else UP(d)
        assert d
        if not n:
            self.n, self.d = UZ, UO
            return
        if reduce:
            g = n.gcd(d)
            n, d = exact(n, g), exact(d, g)
        a = lc(d)
        self.n, self.d = n/a, d/a
    def __bool__(self):
        return bool(self.n)
    def __neg__(self):
        return R(-self.n, self.d, False)
    def __add__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        other = R(other)
        if not self:
            return other
        if not other:
            return self
        g = self.d.gcd(other.d)
        a, b = exact(self.d, g), exact(other.d, g)
        return R(self.n*b+other.n*a, a*other.d)
    __radd__ = __add__
    def __sub__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        return self + (-R(other))
    def __rsub__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        return R(other) + (-self)
    def __mul__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        other = R(other)
        if not self or not other:
            return R()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return R(exact(self.n, g)*exact(other.n, h),
                 exact(self.d, h)*exact(other.d, g), False)
    __rmul__ = __mul__
    def __truediv__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        other = R(other)
        assert other
        return self * R(other.d, other.n, False)
    def __rtruediv__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        return R(other)/self
    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return R(self.n**n, self.d**n, False)
    def __eq__(self, other):
        if hasattr(other, "p4"):
            return NotImplemented
        other = R(other)
        return self.n*other.d == other.n*self.d

def rp(a):
    a = R(a)
    return {"numerator": up(a.n), "denominator": up(a.d)}

class M:
    """Ordinary polynomial in the eight named axes, coefficients in QQ(k)."""
    __slots__ = ("p4",)
    def __init__(self, x=0):
        if isinstance(x, M):
            self.p4 = dict(x.p4)
        elif isinstance(x, dict):
            self.p4 = {}
            for e, c in x.items():
                assert len(e) == DIM and all(int(j) == j and j >= 0 for j in e)
                c = R(c)
                if c:
                    self.p4[tuple(e)] = c
        else:
            c = R(x)
            self.p4 = {ZERO_EXP: c} if c else {}
    def __bool__(self):
        return bool(self.p4)
    def __neg__(self):
        return M({e: -c for e, c in self.p4.items()})
    def __add__(self, other):
        other = M(other)
        out = dict(self.p4)
        for e, c in other.p4.items():
            q = out.get(e, R()) + c
            if q:
                out[e] = q
            else:
                out.pop(e, None)
        return M(out)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-M(other))
    def __rsub__(self, other):
        return M(other) + (-self)
    def __mul__(self, other):
        other = M(other)
        if not self or not other:
            return M()
        out = {}
        for ea, a in self.p4.items():
            for eb, b in other.p4.items():
                e = tuple(ea[i]+eb[i] for i in range(DIM))
                out[e] = out.get(e, R()) + a*b
        return M(out)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = R(other)
        assert other
        return M({e: c/other for e, c in self.p4.items()})
    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        a, b = M(1), self
        while n:
            if n & 1:
                a = a*b
            n //= 2
            if n:
                b = b*b
        return a
    def __eq__(self, other):
        return not (self-M(other))
    def scalar(self):
        assert all(e == ZERO_EXP for e in self.p4)
        return self.p4.get(ZERO_EXP, R())
    def degree(self, axis):
        return max((e[axis] for e in self.p4), default=-1)

def var(i):
    e = [0]*DIM
    e[i] = 1
    return M({tuple(e): R(1)})

def mp(a):
    a = M(a)
    h = hashlib.sha256()
    kn = kd = -1
    terms = 0
    for e, c in sorted(a.p4.items()):
        h.update(json.dumps([list(e), udata(c.n), udata(c.d)],
                            separators=(",", ":")).encode())
        h.update(b"\n")
        kn, kd = max(kn, int(c.n.degree())), max(kd, int(c.d.degree()))
        terms += sum(bool(c.n[i]) for i in range(int(c.n.degree())+1))
    return {"axisDegrees": [a.degree(i) for i in range(DIM)],
            "outerTerms": len(a.p4), "coefficientNumeratorTerms": terms,
            "maxKdegreeNumerator": kn, "maxKdegreeDenominator": kd,
            "sha256": h.hexdigest()}

def split(a, axis, value):
    """a = reduced + (x_axis-value)*ordinary_quotient, exactly."""
    tick()
    a, value = M(a), M(value)
    assert value.degree(axis) <= 0
    powers = [M(1)]
    for _ in range(max(a.degree(axis), 0)):
        powers.append(powers[-1]*value)
    reduced, quotient = M(), M()
    x = var(axis)
    xp = [M(1)]
    for _ in range(max(a.degree(axis), 0)):
        xp.append(xp[-1]*x)
    for e, c in a.p4.items():
        n = e[axis]
        rest = list(e)
        rest[axis] = 0
        term = M({tuple(rest): c})
        reduced += term*powers[n]
        for j0 in range(n):
            quotient += term*xp[j0]*powers[n-1-j0]
    assert a == reduced+(x-value)*quotient
    return reduced, quotient

def zero_tags(n=12):
    return [M() for _ in range(n)]

def basis_tag(i, value=1, n=12):
    ans = zero_tags(n)
    ans[i] = M(value)
    return ans

def tagadd(a, b):
    assert len(a) == len(b)
    return [x+y for x, y in zip(a, b)]

def tagsub(a, b):
    assert len(a) == len(b)
    return [x-y for x, y in zip(a, b)]

def tagscale(a, b):
    b = M(b)
    return [b*x for x in a]

def tagged(a, raw):
    assert len(a) == len(raw)
    return sum((x*y for x, y in zip(a, raw)), M())

# These are necessary parameter definitions from the published v=0 paper.
# No old head-factor gcd/certificate or older source is reconstructed.
k = R(UK)
j = k-2
lam = (2*k-3)/(2*j)
c = (2*k-3)/(2*k*j**3)
b = 1-c
d = c-b
B = b*c
u = -d
T = B-u*u
w = c*k*(k-1)*(k-3)
Ck = c*k
ell = 1-2*lam
assert T == 5*B-1 and Ck == lam-w

# The fixed backup target uses only these paid WEIGHT atoms.
# Geometric t*, r*, J_B*, etc. are retained but are NOT extra backup atoms.
PAID = [
    ("k", k), ("k_minus_2", j), ("k_minus_1", k-1),
    ("k_minus_3", k-3), ("b", b), ("c", c), ("d", d),
    ("u_on_v0", u), ("T0_on_v0", T), ("lambda", lam), ("w", w),
    ("k_minus_2lambda", k-2*lam),
    ("new_v0_NV_head_k_plus_ell", k+ell),
    ("new_v0_NV_head_bk_minus_1", b*k-1),
]
S = UO
for atom_name, atom in PAID:
    assert atom
    S *= atom.n
assert S
PAID_SEEN = set()

def paid_denominator(poly, reason):
    """Prove actual poly divides a positive power of the fixed literal S."""
    poly = UP(poly)
    assert poly
    key = tuple(udata(poly))
    if key in PAID_SEEN:
        return
    rem = monic(poly)
    layers = 0
    while int(rem.degree()) > 0:
        tick()
        g = rem.gcd(S)
        if int(g.degree()) <= 0:
            say("unresolved-unpaid-denominator", reason=reason,
                actualDenominator=up(poly), unpaidPart=up(rem),
                physicalExclusion=False, frozenAllRemaining=True)
            raise SystemExit(0)
        rem = exact(rem, g)
        layers += 1
    if layers:
        assert not divmod(S**layers, poly)[1]
    else:
        assert int(poly.degree()) == 0
    PAID_SEEN.add(key)
    STAT["paidDenominatorReturns"] += 1

def paid_r(a, reason):
    paid_denominator(R(a).d, reason)
    return R(a)

def paid_m(a, reason):
    for cc in M(a).p4.values():
        paid_denominator(cc.d, reason)
    return M(a)

for name, atom in PAID:
    paid_denominator(atom.d, "weight atom "+name)

vv, ll, cc, ww, AA, zz, HH, tt = [var(i) for i in range(DIM)]
bb = 1-cc
dd = cc-bb
BB = bb*cc
uu = vv-dd
pp = vv+bb
qq = vv-cc
rr = zz*pp+HH
ss = zz*qq+HH
g0 = (M(), M(), pp, qq)
g1 = (M(), AA, rr, ss)
gB = (pp, rr, M(), tt)
gC = (qq, ss, tt, M())
one = (M(1), M(), M(1), M(1))

def va(x, y):
    return tuple(a+b0 for a, b0 in zip(x, y))

def vs(a, x):
    return tuple(M(a)*z0 for z0 in x)

def vm(x, y):
    return (x[0]*y[0], x[0]*y[1]+x[1]*y[0],
            x[2]*y[2], x[3]*y[3])

def tr(x):
    return x[1]+bb*x[2]+cc*x[3]

def dg(x):
    return va(va(vs(x[1], g0), vs(x[0], g1)),
              va(vs(bb*x[2], gB), vs(cc*x[3], gC)))

dvec = dg(one)
twof = tr(dvec)
ff = twof/2
assert dvec[0] == uu
assert dvec[1] == AA+bb*rr+cc*ss
assert dvec[2] == rr+cc*tt and dvec[3] == ss+bb*tt

def P(x):
    x2 = vm(x, x)
    return (tr(vm(x2, x))-3*tr(x)*tr(x2)+2*tr(x)**3)/2

def N(x):
    x2 = vm(x, x)
    dminusf = va(dvec, vs(-ff, one))
    return (tr(vm(dminusf, x2))/2
            -tr(x)*tr(vm(dvec, x))+ff*tr(x)**2
            +tr(vm(x, dg(x)))/4)

def mean_simple(x, dx):
    return tr(vm(x, x))-2*tr(vm(dvec, x))-2*dx**2+4*ff*dx

P0 = BB*dd/2
assert P(g0) == P0
N0 = N(g0)
E0 = mean_simple(g0, dvec[0])
E1 = (2*tr(vm(g0, g1))-2*tr(vm(dvec, g1))
      -4*dvec[0]*dvec[1]+4*ff*dvec[1])
EB, EC = mean_simple(gB, dvec[2]), mean_simple(gC, dvec[3])
P1 = (tr(vm(vm(g0, g0), g1))-tr(g1)*tr(vm(g0, g0))
      -2*tr(g0)*tr(vm(g0, g1))+2*tr(g0)**2*tr(g1))*fmpq(3, 2)
N1 = N(va(g0, g1))-N0-N(g1)
V = (M(1), ww, M(), M(k))
RAW_FULL = [
    E0, E1, EB, EC, N0-ll*P0, P1-3*ww*P0,
    N1-2*ll*ww*P0, P(gB), N(gB),
    P(gC)-k**3*P0, N(gC)-ll*k**2*P0, N(V),
]
MOM = [ww+cc*k-ll, 2*ww+cc*k*k-2*ll**2,
       3*ww+cc*k**3-4*ll**3]
FULL_SOURCES = RAW_FULL+MOM+[vv]
FULL_NAMES = RAW_NAMES+("M1", "M2", "M3", "v")

# Ordinary moment parameter DAG, with no lambda or new-head inverse
# remaining in the following cleared identities.
Dlambda = 2*j*ll*(k-2*ll)
Dpar = k*j*Dlambda
Qmoment = [M(k*(3-2*k)), M(k*k-3), M(2-k)]
TL = [-k*j*x for x in Qmoment]
TC = [(-2*Dlambda if i == 0 else
       Dlambda if i == 1 else M())
      -2*(ll+lam-1)*Qmoment[i] for i in range(3)]
TW = [(Dpar if i == 0 else M())-k*TC[i]+TL[i]
      for i in range(3)]
PARAM_TAGS = (TL, TC, TW)
PARAM_RESIDUALS = (ll-lam, cc-c, ww-w)
for residual, tag in zip(PARAM_RESIDUALS, PARAM_TAGS):
    assert Dpar*residual == tagged(tag, MOM)
    STAT["parameterPolynomialReturns"] += 1

PARAM_SUBS = ((0, R()), (1, lam), (2, c), (3, w))
RAW = []
PARAM_QUOTS = []
for F0 in RAW_FULL:
    cur, qs = F0, []
    for axis, value in PARAM_SUBS:
        cur, qi = split(cur, axis, value)
        qs.append(qi)
    assert F0-cur == (vv*qs[0]+(ll-lam)*qs[1]
                     +(cc-c)*qs[2]+(ww-w)*qs[3])
    RAW.append(cur)
    PARAM_QUOTS.append(qs)
    STAT["rawValueParameterReturns"] += 1
for m0 in MOM:
    cur = m0
    for axis, value in PARAM_SUBS:
        cur, _ = split(cur, axis, value)
    assert not cur

say("full-originals-and-parameter-DAG",
    axes=list(AXES), rawNames=list(RAW_NAMES),
    sourceCountWithMomentsAndFace=len(FULL_SOURCES),
    parameterDAGCommonDenominator=mp(Dpar),
    prescribedSeedOrder=list(SEED_NAMES),
    literalPaidS=up(S),
    paidAtoms=[{"name": name, **rp(atom)} for name, atom in PAID],
    specializedOriginals=[mp(x) for x in RAW])

Astar = paid_r(2*B*d*Ck/T, "Astar")
zstar = paid_r(lam+Ck, "zstar")
H0 = paid_r(-Astar+T*(1-2*zstar)/(2*d), "H0")
Hstar = M(H0)-B*tt
RA, RZ, RH = AA-Astar, zz-zstar, HH-Hstar
TAG_A = tagadd(basis_tag(4, 4/T), basis_tag(5, -fmpq(4, 3)/T))
TAG_Z = tagadd(basis_tag(4, 4/(B*d)),
              basis_tag(5, -fmpq(2, 3)/(B*d)))
TAG_H = tagadd(tagsub(basis_tag(0, 1/(2*u)), TAG_A),
              tagscale(TAG_Z, T/u))
for residual, tag in ((RA, TAG_A), (RZ, TAG_Z), (RH, TAG_H)):
    assert tagged(tag, RAW) == residual
    STAT["coordinateReturns"] += 1

# Reduce the one actual NV definition; the two head units are paid by the
# cited paper, not by repeating its head-zero certificates here.
NVline = RAW[11]
NVq = []
for axis, value in ((4, Astar), (5, zstar), (6, Hstar)):
    NVline, q0 = split(NVline, axis, value)
    NVq.append(q0)
assert NVline.degree(7) <= 1
NVconst, NVt = NVline.p4.get(ZERO_EXP, R()), R()
te = [0]*DIM
te[7] = 1
NVt = NVline.p4.get(tuple(te), R())
assert NVline == M(NVconst)+NVt*tt
NVhead = 2*B*(k+ell)*(b*k-1)
assert 4*NVt == NVhead and NVt
tstar = paid_r(-NVconst/NVt, "actual tstar")
TAG_T = basis_tag(11, 1/NVt)
for q0, tag in zip(NVq, (TAG_A, TAG_Z, TAG_H)):
    TAG_T = tagsub(TAG_T, tagscale(tag, q0/NVt))
assert tagged(TAG_T, RAW) == tt-tstar
STAT["coordinateReturns"] += 1
say("four-coordinate-ordinary-returns",
    Astar=rp(Astar), zstar=rp(zstar), H0=rp(H0),
    completeNVconstant=rp(NVconst), completeNVtHead=rp(NVt),
    tstar=rp(tstar), noGeometricTstarNumeratorInBackup=True)

COORD_SUBS = ((4, Astar, TAG_A), (5, zstar, TAG_Z),
              (6, Hstar, TAG_H), (7, tstar, TAG_T))
VALUES, VALUE_TAGS = [], []
for number, raw_index in enumerate(SEED_INDICES):
    cur = RAW[raw_index]
    tag = basis_tag(raw_index)
    for axis, value, source_tag in COORD_SUBS:
        cur, q0 = split(cur, axis, value)
        tag = tagsub(tag, tagscale(source_tag, q0))
    value = cur.scalar()
    paid_r(value, "complete value "+SEED_NAMES[number])
    for x0 in tag:
        paid_m(x0, "twelve tag "+SEED_NAMES[number])
    assert tagged(tag, RAW) == M(value)
    STAT["eightValueTwelveTagReturns"] += 1
    VALUES.append(value)
    VALUE_TAGS.append(tag)
    say("complete-eight-value-original-return", index=number,
        name=SEED_NAMES[number], value=rp(value),
        allTwelveTags=[mp(x0) for x0 in tag])

# One fixed QQ[k] joint Euclid. All eight values already exist.
def xgcd_once(a, b0, joint_index):
    a, b0 = UP(a), UP(b0)
    r0, r1 = a, b0
    s0, s1, t0, t1 = UO, UZ, UZ, UO
    edge = 0
    while r1:
        tick()
        q0, r2 = divmod(r0, r1)
        ns, nt = s0-q0*s1, t0-q0*t1
        assert r2 == ns*a+nt*b0
        r0, r1, s0, s1, t0, t1 = r1, r2, s1, ns, t1, nt
        edge += 1
        STAT["jointEuclidEdges"] += 1
        say("new-single-QQk-euclid-edge", jointIndex=joint_index,
            edge=edge, newDegree=int(r1.degree()) if r1 else -1)
    if not r0:
        return UZ, UZ, UZ
    aa = lc(r0)
    g0, s0, t0 = r0/aa, s0/aa, t0/aa
    assert g0 == s0*a+t0*b0
    return g0, s0, t0

g = UZ
GTAG = [UZ for _ in VALUES]
NUMS = [x0.n for x0 in VALUES]
for index, numerator in enumerate(NUMS):
    tick()
    gg, aa, bb0 = xgcd_once(g, numerator, index)
    GTAG = [aa*x0 for x0 in GTAG]
    GTAG[index] += bb0
    g = gg
    assert g == sum((a0*b0 for a0, b0 in zip(GTAG, NUMS)), UZ)
    STAT["jointBezoutReturns"] += 1
    say("new-single-QQk-joint-return", index=index,
        name=SEED_NAMES[index], completeJointGcd=up(g))

if not g:
    say("finished-unresolved-zero-eight-core", allEightValuesZero=True,
        entireParameterLineRetained=True, physicalExclusion=False,
        noFurtherTargetAttempted=True)
    raise SystemExit(0)

# Exactly the two pre-registered unit targets; no extra target is searched.
unit_target = int(g.degree()) == 0
backup_exponent = 0
backup_member = None
if unit_target:
    chosen = UO
    quotient = exact(UO, g)
    kind = "first-target-one"
else:
    backup_exponent = int(g.degree())
    literal_backup = S**backup_exponent
    quotient, remainder = divmod(literal_backup, g)
    backup_member = not bool(remainder)
    if backup_member:
        chosen, kind, unit_target = literal_backup, "fixed-S-power", True
    else:
        # g is the computed generator, recorded as a necessary scalar;
        # it is NOT an additional unit-target attempt.
        chosen, quotient, kind = g, UO, "necessary-complete-gcd-only"

OMEGA = zero_tags()
for aa, value, tag in zip(GTAG, VALUES, VALUE_TAGS):
    OMEGA = tagadd(OMEGA, tagscale(tag, R(quotient*aa*value.d)))
assert tagged(OMEGA, RAW) == M(chosen)
STAT["ordinaryTwelveReturn"] += 1
say("selected-target-twelve-original-return",
    firstTargetMember=int(g.degree()) == 0,
    fixedBackupExponent=backup_exponent, fixedBackupMember=backup_member,
    selectedKind=kind, literalSelectedTarget=up(chosen),
    allTwelveMultipliers=[mp(x0) for x0 in OMEGA])

# Actual parameter lift: no skipped weight or moment tags.
VP = [M(), M(), M(), M()]
for om, qs in zip(OMEGA, PARAM_QUOTS):
    for h0 in range(4):
        VP[h0] += om*qs[h0]
BIG = [Dpar*om for om in OMEGA]
for h0 in range(3):
    BIG.append(-sum((VP[i+1]*PARAM_TAGS[i][h0] for i in range(3)), M()))
BIG.append(-Dpar*VP[0])
target = Dpar*M(chosen)
assert tagged(BIG, FULL_SOURCES) == target
STAT["ordinarySixteenReturns"] += 1

# Clear only the denominators of the FINAL combined sixteen multipliers.
den = UO
for om in BIG:
    for a0 in om.p4.values():
        paid_denominator(a0.d, "final sixteen actual multiplier")
        den = lcm(den, a0.d)
for a0 in target.p4.values():
    paid_denominator(a0.d, "final actual target")
    den = lcm(den, a0.d)
BIG = [M({e: R(exact(a0.n*exact(den, a0.d), UO)))
          for e, a0 in om.p4.items()}) for om in BIG]
target = target*R(den)
assert all(a0.d == UO for om in BIG+[target] for a0 in om.p4.values())

# A common pure-k factor is cancelled only across the target and ALL 16
# actual polynomial multiplier coefficients, never across selected tags.
common = UZ
for om in [target]+BIG:
    for a0 in om.p4.values():
        common = a0.n if not common else common.gcd(a0.n)
common = monic(common)
assert common
if int(common.degree()) > 0:
    BIG = [M({e: R(exact(a0.n, common))
              for e, a0 in om.p4.items()}) for om in BIG]
    target = M({e: R(exact(a0.n, common))
                for e, a0 in target.p4.items()})
assert tagged(BIG, FULL_SOURCES) == target
STAT["ordinaryCommonCancellationReturns"] += 1
STAT["ordinarySixteenReturns"] += 1
assert all(a0.d == UO for om in FULL_SOURCES+BIG+[target]
           for a0 in om.p4.values())

# The final target factors into the literal old lambda(k-2lambda) and
# an actual pure-k polynomial. This equality is checked after cancellation.
pure_target = exact(den*2*UK*(UK-2)**2*chosen, common)
assert target == ll*(k-2*ll)*M(R(pure_target))
if unit_target:
    paid_denominator(pure_target, "actual final unit target")

say("ordinary-sixteen-terminal",
    selectedKind=kind, sourceNames=list(FULL_NAMES),
    finalActualPureKDenominator=up(den),
    commonAllSixteen=up(common),
    finalOrdinaryTarget=mp(target),
    finalPureKTarget=up(pure_target),
    allOrdinaryMultipliers=[mp(x0) for x0 in BIG],
    completeOrdinaryReturn=True,
    physicalExclusion=unit_target)

if unit_target:
    say("finished-entire-v-zero-exclusion",
        characteristicZero=True, namedAequalsHequalsVzeroExcluded=True,
        fixedBackupExponent=backup_exponent,
        allOriginalMomentsAndFaceReturned=True,
        retainedWholeFactors=[], noOldMathematicsReplayed=True)
    raise SystemExit(0)

# Exact complete remaining support, preserving original multiplicities.
# This is factorization of the NEW joint generator, not any old tail.
good = g
layers = []
while int(good.degree()) > 0:
    tick()
    gg = good.gcd(S)
    if int(gg.degree()) <= 0:
        break
    layers.append(up(gg))
    good = exact(good, gg)
good = monic(good)
assert int(good.degree()) > 0
ptgood = pure_target
while int(ptgood.degree()) > 0:
    gg = ptgood.gcd(S)
    if int(gg.degree()) <= 0:
        break
    ptgood = exact(ptgood, gg)
assert monic(ptgood) == good
fconst, factors = good.factor()
product = UP(fconst)
rows = []
for ii, (phi, multiplicity) in enumerate(factors):
    multiplicity = int(multiplicity)
    product *= phi**multiplicity
    rows.append({"index": ii, "factor": up(phi),
                 "multiplicity": multiplicity,
                 "wholeQQFactorRetained": True})
assert product == good
STAT["factorProductReturns"] += 1
say("finished-unresolved-complete-v-zero-core",
    characteristicZero=True, physicalExclusion=False,
    firstTargetMember=False, fixedBackupExponent=backup_exponent,
    fixedBackupMember=False, completeJointGcd=up(g),
    removedPaidPrimaryLayers=layers, retainedPolynomial=up(good),
    retainedWholeFactors=rows,
    allRootsAndMultiplicitiesRetained=True,
    noRootChosen=True, noFurtherComputationAuthorized=True,
    noOldMathematicsReplayed=True)
