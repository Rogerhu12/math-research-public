#!/usr/bin/env python3
"""ONE NEW FIRST: entire unit211 a=h=0 true NV head Hcal=0.
Complete twelve original values, three V moments, and Hcal: sixteen tags.
First 4+4 coefficient projection R(k); all QQ factors and full u primaries.
New true monic t^2, complete nine-original finite ideal, fixed targets 1
then the literal paid geometric numerator product to the full dimension.
No old v=0 value calculation, old projection, frozen field tail, or pilot.
One absolute 120 seconds / 1 GiB begins before flint import; outer 135.
The caller alone executes this frozen input.
"""
import hashlib, json, resource, signal, time
START = time.perf_counter()
DEADLINE = START + 120
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
signal.setitimer(signal.ITIMER_REAL, 120)
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx

STAT = {
    "exactProducts": 0, "oldDenominatorProducts": 0,
    "parameterDAGReturns": 0, "parameterOriginalReturns": 0,
    "samePointCoordinateReturns": 0, "samePointOriginalReturns": 0,
    "geometricUnitImageReturns": 0,
    "newMonicTwoReturns": 0, "newProjectionCoordinates": 0,
    "newGlobalOrdinarySixteen": 0, "factorProductReturns": 0,
    "wholeFieldInverses": 0, "wholeUPolyDivisions": 0,
    "wholePrimaryProducts": 0, "wholeMonicReductions": 0,
    "wholeOriginalColumns": 0, "wholeBasisReturns": 0,
    "wholeTargetReturns": 0, "wholeDenominatorPowers": 0,
    "wholeOrdinarySixteenPlusPhi": 0, "ordinaryCommonReturns": 0,
}
AXES = ("k", "u", "lambda", "c", "w", "A1", "z", "H", "t")
DIM = len(AXES)
CTX = fmpq_mpoly_ctx.get(AXES, "lex")
GEN = CTX.gens()
ZERO, ONE = CTX.constant(0), CTX.constant(1)
ZEXP = (0,)*DIM
RAW_NAMES = ("E0", "E1_true_dual", "EB", "EC", "FN", "FP", "F1",
             "PB", "NB", "PC_minus_k3P0", "NC_minus_lambda_k2P0",
             "NV", "M1", "M2", "M3", "true_Hcal")
SEED_INDICES = (1, 2, 3, 6, 7, 8, 9, 10, 11)

def tick():
    if time.perf_counter() >= DEADLINE:
        raise TimeoutError("one absolute 120-second mathematical budget")

def say(stage, **kw):
    kw.update(stage=stage, seconds=time.perf_counter()-START,
              statistics=dict(STAT))
    print(json.dumps(kw, sort_keys=True, separators=(",", ":")), flush=True)

def freeze(reason, **kw):
    say("new_entire_Hcal_input_frozen", reason=reason,
        allUnreturnedRemainderRetained=True, entireHcalExcluded=False, **kw)
    raise SystemExit(0)

def poly(v=0):
    return v if hasattr(v, "to_dict") else CTX.constant(v)

def exact(a, b):
    tick()
    q, r = divmod(a, b)
    assert not r and q*b == a
    STAT["exactProducts"] += 1
    return q

def pp(v):
    v = poly(v)
    data = sorted((tuple(map(int, e)), str(c)) for e, c in v.to_dict().items())
    return {"degrees": list(map(int, v.degrees())) if v else [-1]*DIM,
            "totalDegree": int(v.total_degree()) if v else -1,
            "terms": len(data),
            "sha256": hashlib.sha256(
                json.dumps(data, separators=(",", ":")).encode()).hexdigest()}

class R:
    """Exact rational functions in the declared ordinary QQ axes."""
    __slots__ = ("n", "d")
    def __init__(self, n=0, d=None, reduce=True):
        if isinstance(n, R):
            assert d is None
            self.n, self.d = n.n, n.d
            return
        n, d = poly(n), ONE if d is None else poly(d)
        assert d
        if not n:
            self.n, self.d = ZERO, ONE
            return
        if reduce:
            g = n.gcd(d)
            n, d = exact(n, g), exact(d, g)
        a = d.coefficient(0)
        self.n, self.d = n/a, d/a
    def __bool__(self):
        return bool(self.n)
    def __neg__(self):
        return R(-self.n, self.d, False)
    def __add__(self, other):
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
        return self + (-R(other))
    def __rsub__(self, other):
        return R(other) + (-self)
    def __mul__(self, other):
        other = R(other)
        if not self or not other:
            return R()
        g, h = self.n.gcd(other.d), other.n.gcd(self.d)
        return R(exact(self.n, g)*exact(other.n, h),
                 exact(self.d, h)*exact(other.d, g), False)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = R(other)
        assert other
        return self*R(other.d, other.n, False)
    def __rtruediv__(self, other):
        return R(other)/self
    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return R(self.n**n, self.d**n, False)
    def __eq__(self, other):
        other = R(other)
        return self.n*other.d == other.n*self.d

def rp(v):
    v = R(v)
    return {"numerator": pp(v.n), "denominator": pp(v.d)}

def sumR(v):
    return sum(v, R())

def degree(v, axis):
    v = R(v)
    assert all(not int(e[axis]) for e in v.d.to_dict())
    return max((int(e[axis]) for e in v.n.to_dict()), default=-1)

def coeff(v, axis, power):
    v = R(v)
    assert all(not int(e[axis]) for e in v.d.to_dict())
    out = {}
    for ex, c0 in v.n.to_dict().items():
        if int(ex[axis]) == power:
            e = list(map(int, ex))
            e[axis] = 0
            out[tuple(e)] = c0
    return R(CTX.from_dict(out), v.d)

def split(v, axis, value):
    """v = reduced + (axis-value)*ordinary quotient; no axis denominator."""
    tick()
    v, value = R(v), R(value)
    assert degree(value, axis) <= 0
    assert all(not int(e[axis]) for e in v.d.to_dict())
    x = R(GEN[axis])
    nmax = max(degree(v, axis), 0)
    vp, xp = [R(1)], [R(1)]
    for _ in range(nmax):
        vp.append(vp[-1]*value)
        xp.append(xp[-1]*x)
    reduced, quotient = R(), R()
    for ex, c0 in v.n.to_dict().items():
        n = int(ex[axis])
        rest = list(map(int, ex))
        rest[axis] = 0
        term = R(CTX.from_dict({tuple(rest): c0}), v.d)
        reduced += term*vp[n]
        for h0 in range(n):
            quotient += term*xp[h0]*vp[n-1-h0]
    assert v == reduced+(x-value)*quotient
    return reduced, quotient

def ztag():
    return [R() for _ in RAW_NAMES]

def unit_tag(i):
    out = ztag()
    out[i] = R(1)
    return out

def ta(a, b):
    return [x+y for x, y in zip(a, b)]

def ts(a, c0):
    c0 = R(c0)
    return [c0*x for x in a]

def raw_return(value, tag):
    assert len(tag) == len(RAW_NAMES)
    assert sumR(tag[i]*RAW[i] for i in range(len(RAW))) == value

k, u, la, cr, wr, Ar, zr, Hr, tr = [R(v) for v in GEN]
br = 1-cr
dr = cr-br
Br = br*cr
pr, qr = u+cr, u-br
rr, sr = pr*zr+Hr, qr*zr+Hr
Tr, vr = Br-u*u, u+dr
P0r = Br*dr/2
rows = [[R(), R(), pr, qr], [R(), Ar, rr, sr],
        [pr, rr, R(), tr], [qr, sr, tr, R()]]
one = [R(1), R(), R(1), R(1)]

def va(x, y):
    return [x[i]+y[i] for i in range(4)]

def vm(x, y):
    return [x[0]*y[0], x[0]*y[1]+x[1]*y[0],
            x[2]*y[2], x[3]*y[3]]

def trace(x):
    return x[1]+br*x[2]+cr*x[3]

def DK(x):
    return [x[1]*rows[0][i]+x[0]*rows[1][i]
            +br*x[2]*rows[2][i]+cr*x[3]*rows[3][i]
            for i in range(4)]

dvec = DK(one)
Fraw = trace(dvec)

def P(x):
    x2 = vm(x, x)
    tx = trace(x)
    return (trace(vm(x2, x))-3*tx*trace(x2)+2*tx**3)/2

def N(x):
    x2 = vm(x, x)
    tx = trace(x)
    return (2*trace(vm(dvec, x2))-Fraw*trace(x2)
            -4*tx*trace(vm(dvec, x))+2*Fraw*tx*tx
            +trace(vm(x, DK(x))))/4

def mean(x):
    tx = trace(x)
    return trace(vm(x, x))-2*trace(vm(dvec, x))-2*tx*tx+2*Fraw*tx

E0 = mean(rows[0])
E1 = (2*trace(vm(rows[0], rows[1]))-2*trace(vm(dvec, rows[1]))
      -4*trace(rows[0])*trace(rows[1])+2*Fraw*trace(rows[1]))
EB, EC = mean(rows[2]), mean(rows[3])
P0 = P(rows[0])
assert P0 == P0r
P1 = (3*trace(vm(vm(rows[0], rows[0]), rows[1]))
      -3*trace(rows[1])*trace(vm(rows[0], rows[0]))
      -6*trace(rows[0])*trace(vm(rows[0], rows[1]))
      +6*trace(rows[0])**2*trace(rows[1]))/2
N1 = N(va(rows[0], rows[1]))-N(rows[0])-N(rows[1])
FN, FP, F1 = N(rows[0])-la*P0, P1-3*wr*P0, N1-2*la*wr*P0
PB, NB = P(rows[2]), N(rows[2])
CP, CN = P(rows[3])-k**3*P0, N(rows[3])-la*k*k*P0
NV = N([R(1), wr, R(), k])
M1 = wr+cr*k-la
M2 = 2*wr+cr*k*k-2*la*la
M3 = 3*wr+cr*k**3-4*la**3
ellr = 1-2*la
Ckr = cr*k
Kcr = k+ellr
Lcr = ellr+Ckr*Kcr
Ecr = 1-2*Ckr*Kcr
Hraw = (u*Tr*Kcr*(br*k-1)
        +vr*(2*k*u*Tr*Kcr-Tr*Lcr-u*dr*Ecr))
RAW = [E0, E1, EB, EC, FN, FP, F1, PB, NB, CP, CN, NV,
       M1, M2, M3, Hraw]
assert len(RAW) == 16 and all(v.d == ONE for v in RAW)
STAT["parameterOriginalReturns"] += 1

# Only necessary definitions from the published three-moment DAG.
j = k-2
lam = (2*k-3)/(2*j)
c = (2*k-3)/(2*k*j**3)
b, d = 1-c, 2*c-1
B = b*c
w = c*k*(k-1)*(k-3)
Ck = c*k
ell = 1-2*lam
Kcal = k+ell
Lcal = ell+Ck*Kcal
Ecal = 1-2*Ck*Kcal
z0 = lam+Ck
Bcal = Kcal*z0+w
Mcal = z0*Lcal+w*(1+ell+Ck)
p, q = u+c, u-b
T, v = B-u*u, u+d
Pzero = B*d/2
Hcal = (u*T*Kcal*(b*k-1)
        +v*(2*k*u*T*Kcal-T*Lcal-u*d*Ecal))
Jcal = (2*B*d*Ck*Ecal*u+Lcal*(2*Ck-ell)*T*T
        +2*Mcal*u*u*T-2*b*Ck*Bcal*u*T)
Dlambda = 2*j*la*(k-2*la)
qmom_tag = ztag()
qmom_tag[12] = k*(3-2*k)
qmom_tag[13] = k*k-3
qmom_tag[14] = 2-k
qmom = sumR(qmom_tag[i]*RAW[i] for i in range(16))
assert qmom == la*(k-2*la)*(2*(1-la)*k+4*la-3)
dl_tag = ts(qmom_tag, -1/Dlambda)
dc_tag = ta(unit_tag(13), ts(unit_tag(12), -2))
dc_tag = ta(dc_tag, ts(dl_tag, 2*(la+lam-1)))
dc_tag = ts(dc_tag, 1/(k*j))
dw_tag = ta(unit_tag(12), ta(ts(dc_tag, -k), dl_tag))
PARAM_TAGS = [dl_tag, dc_tag, dw_tag]
PARAM_AXES = [2, 3, 4]
PARAM_VALUES = [lam, c, w]
for ax, vv, tags in zip(PARAM_AXES, PARAM_VALUES, PARAM_TAGS):
    raw_return(R(GEN[ax])-vv, tags)
    STAT["parameterDAGReturns"] += 1

CANON, CTAGS = [], []
for i0, f0 in enumerate(RAW):
    value, tag = f0, unit_tag(i0)
    for ax, vv, pt in zip(PARAM_AXES, PARAM_VALUES, PARAM_TAGS):
        value, quotient = split(value, ax, vv)
        tag = ta(tag, ts(pt, -quotient))
    raw_return(value, tag)
    CANON.append(value)
    CTAGS.append(tag)
    STAT["parameterOriginalReturns"] += 1
assert not CANON[12] and not CANON[13] and not CANON[14]
assert CANON[15] == Hcal

Ast = 2*B*d*(Ck-v*tr)/T
zst = lam+Ck-2*v*tr
Hst = u*d*tr-Ast-T*(1-2*zst-2*d*tr)/(2*u)
rst, sst = p*zst+Hst, q*zst+Hst
Adiff_tag = ts(ta(ts(CTAGS[4], 4), ts(CTAGS[5], -R(4)/3)), 1/T)
zdiff_tag = ts(ta(ts(CTAGS[4], 4), ts(CTAGS[5], -R(2)/3)), 1/(B*d))
Hdiff_tag = ta(ts(CTAGS[0], 1/(2*u)),
               ta(ts(Adiff_tag, -1), ts(zdiff_tag, T/u)))
COORD_AXES = (5, 6, 7)
COORD_VALUES = (Ast, zst, Hst)
COORD_TAGS = (Adiff_tag, zdiff_tag, Hdiff_tag)
for ax, vv, tags in zip(COORD_AXES, COORD_VALUES, COORD_TAGS):
    raw_return(R(GEN[ax])-vv, tags)
    STAT["samePointCoordinateReturns"] += 1

LINE, LTAGS = [], []
for i0 in range(12):
    value, tag = CANON[i0], list(CTAGS[i0])
    for ax, vv, dt in zip(COORD_AXES, COORD_VALUES, COORD_TAGS):
        value, quotient = split(value, ax, vv)
        tag = ta(tag, ts(dt, -quotient))
    raw_return(value, tag)
    assert all(not any(int(e[a]) for a in range(2, 8))
               for e in value.n.to_dict())
    assert all(not any(int(e[a]) for a in range(2, 9))
               for e in value.d.to_dict())
    LINE.append(value)
    LTAGS.append(tag)
    STAT["samePointOriginalReturns"] += 1
assert not LINE[0] and not LINE[4] and not LINE[5]
assert 4*u*T*LINE[11] == Jcal+2*B*Hcal*tr

# Complete new monic t^2 from the published three true quadratic heads.
Sp, Rp = p+q, p*q
Dn = T-2*u*v
Wslope = -B*d*Dn/(u*T)
h1 = 2*Rp+Wslope
Kh = -u*u*Sp+2*B*Rp/u+2*B*d
alphaD = -(Rp-B*Sp*Sp/(2*T))/(Rp*Rp)
betaD = u*u/(4*d*Rp*Rp)
alphaH = (2*T-Kh*Sp*Sp/(4*v*Rp))/(u*u)
betaH = Kh/(8*u*v*Rp)
Ke = betaD+alphaD*Dn*betaH
OmegaB, OmegaC = Ke/c, -Ke/b
Omega1 = 2*T*alphaD*alphaH/(B*d)
qt = OmegaB*LINE[2]+OmegaC*LINE[3]+Omega1*LINE[6]
qt_tag = ta(ts(LTAGS[2], OmegaB),
            ta(ts(LTAGS[3], OmegaC), ts(LTAGS[6], Omega1)))
raw_return(qt, qt_tag)
assert degree(qt, 8) == 2 and coeff(qt, 8, 2) == 1
assert all(degree(LINE[i], 8) <= 2 for i in (2, 3, 6))
STAT["newMonicTwoReturns"] += 1
qu = -Hcal/(2*k*Kcal)
qu_tag = ts(CTAGS[15], -1/(2*k*Kcal))
raw_return(qu, qu_tag)
assert degree(qu, 1) == 4 and coeff(qu, 1, 4) == 1
assert degree(qu, 8) <= 0
Jtag = ta(ts(LTAGS[11], 4*u*T), ts(CTAGS[15], -2*B*tr))
raw_return(Jcal, Jtag)

# Every declared support is a true old unit in this precise original chart.
WEIGHT_ATOMS = [
    ("k", k), ("k_minus_1", k-1), ("k_minus_2", j),
    ("k_minus_3", k-3), ("b", b), ("c", c), ("d", d),
    ("lambda", lam), ("w", w), ("k_minus_2lambda", k-2*lam),
    ("Hcal_conditional_Kcal", Kcal), ("Hcal_conditional_Lcal", Lcal),
]
U_ATOMS = [("u", u), ("T", T), ("v", v), ("p", p), ("q", q)]
SU = u*T*v*p*q
GLOBAL_PAID = Dlambda.n
WEIGHT_PAID = ONE
for name, atom in WEIGHT_ATOMS:
    assert atom
    assert all(not any(int(e[a]) for a in range(1, DIM))
               for e in atom.n.to_dict())
    WEIGHT_PAID *= atom.n
    GLOBAL_PAID *= atom.n
for name, atom in U_ATOMS:
    assert atom
    GLOBAL_PAID *= atom.n
# Denominator factors of all old canonical atoms are also verified, not inverted blindly.
PAID_SEEN = set()
def pay_den(poly0, reason):
    p0 = poly(poly0)
    assert p0
    key = str(p0)
    if key in PAID_SEEN:
        return
    rem, layers = p0, 0
    while int(rem.total_degree()) > 0:
        tick()
        g0 = rem.gcd(GLOBAL_PAID)
        if int(g0.total_degree()) <= 0:
            freeze("unpaid_actual_global_denominator", reasonDetail=reason,
                   denominator=pp(p0), unpaid=pp(rem))
        rem = exact(rem, g0)
        layers += 1
    assert rem and not divmod(GLOBAL_PAID**layers, p0)[1]
    PAID_SEEN.add(key)
    STAT["oldDenominatorProducts"] += 1

for name, atom in WEIGHT_ATOMS+U_ATOMS:
    pay_den(atom.d, "old-atom-"+name)
for i0 in SEED_INDICES:
    pay_den(LINE[i0].d, "complete-original-line-"+RAW_NAMES[i0])
pay_den(qt.d, "new-monic-t-two")
pay_den(qu.d, "true-monic-u-four")

# Literal geometric unit images. No unknown head/norm enters this product.
Xb = p-rst-c*tr
Jb = Xb*Xb+2*b*tr*Xb+rst*rst+B*tr*tr
Thetab = d*(2*rst*Xb-2*c*rst*tr-c*d*tr*tr)
Lb, Ub = 2*Xb+tr, Ast+2*c*sst
GEOM_ATOMS = [("t", tr), ("A1", Ast), ("r", rst), ("J_B", Jb),
              ("Theta_B", Thetab), ("L_B", Lb), ("U_B", Ub),
              ("ps_minus_qr", Hst), ("uA_plus_Bdt", u*Ast+B*d*tr)]
Xbraw = pr-rr-cr*tr
GEOM_RAW_ATOMS = [
    ("t", tr), ("A1", Ar), ("r", rr),
    ("J_B", Xbraw*Xbraw+2*br*tr*Xbraw+rr*rr+Br*tr*tr),
    ("Theta_B", dr*(2*rr*Xbraw-2*cr*rr*tr-cr*dr*tr*tr)),
    ("L_B", 2*Xbraw+tr), ("U_B", Ar+2*cr*sr),
    ("ps_minus_qr", Hr), ("uA_plus_Bdt", u*Ar+Br*dr*tr)]
GEOM_LITERAL = ONE
GEOM_UNIT_TAGS = []
for (name, atom), (rawname, original_atom) in zip(GEOM_ATOMS, GEOM_RAW_ATOMS):
    assert name == rawname and atom
    value, image_tag = original_atom, ztag()
    for ax, vv, pt in zip(PARAM_AXES, PARAM_VALUES, PARAM_TAGS):
        value, quotient = split(value, ax, vv)
        image_tag = ta(image_tag, ts(pt, quotient))
    for ax, vv, dt in zip(COORD_AXES, COORD_VALUES, COORD_TAGS):
        value, quotient = split(value, ax, vv)
        image_tag = ta(image_tag, ts(dt, quotient))
    assert value == atom
    raw_return(original_atom-atom, image_tag)
    GEOM_UNIT_TAGS.append(image_tag)
    STAT["geometricUnitImageReturns"] += 1
    pay_den(atom.d, "actual-geometric-unit-image-"+name)
    GEOM_LITERAL *= atom.n

say("new_Hcal_complete_raw_and_true_monic_models",
    originalNames=list(RAW_NAMES), allSixteenRaw=[rp(x) for x in RAW],
    parameterDAGComplete=True, allTwelveSamePointValues=[rp(x) for x in LINE],
    samePointOriginalTagProfiles=[[rp(x) for x in z] for z in LTAGS],
    trueMonicU=rp(qu), trueMonicT=rp(qt),
    trueMonicTOriginalTags=[rp(x) for x in qt_tag],
    oldPureWeightSupport=pp(WEIGHT_PAID), literalSu=rp(SU),
    literalGeometricNumeratorProduct=pp(GEOM_LITERAL),
    geometricOldUnitImageTags=[[rp(x) for x in z] for z in GEOM_UNIT_TAGS],
    noVZeroOldValuesComputed=True, noOldFrozenTargetContinued=True)

def unip(p0):
    p0 = poly(p0)
    assert all(not any(int(e[a]) for a in range(1, DIM))
               for e in p0.to_dict())
    n = max((int(e[0]) for e in p0.to_dict()), default=-1)
    data = [fmpq(0)]*(n+1)
    for e, c0 in p0.to_dict().items():
        data[int(e[0])] = c0
    out = fmpq_poly(data)
    assert sum((poly(out[i])*GEN[0]**i for i in range(n+1)), ZERO) == p0
    return out

def up(v):
    data = [str(v[i]) for i in range(int(v.degree())+1)] if v else []
    return {"degree": int(v.degree()) if v else -1,
            "terms": sum(bool(v[i]) for i in range(len(data))),
            "sha256": hashlib.sha256(
                json.dumps(data, separators=(",", ":")).encode()).hexdigest()}

def liftup(v):
    return sum((poly(v[i])*GEN[0]**i
                for i in range(int(v.degree())+1)), ZERO)

Dk = 2*k*j**3
ProjP = Dk**5*Hcal
ProjQ = Dk**7*Jcal
assert ProjP.d == ONE and ProjQ.d == ONE
assert degree(ProjP, 1) <= 4 and degree(ProjQ, 1) <= 4
PCOEFF = [unip(coeff(ProjP, 1, i).n) for i in range(5)]
QCOEFF = [unip(coeff(ProjQ, 1, i).n) for i in range(5)]
UZ, UO = fmpq_poly([]), fmpq_poly([1])
MATRIX = [[UZ for _ in range(8)] for _ in range(8)]
for jj in range(4):
    for ii in range(5):
        MATRIX[ii+jj][jj] = PCOEFF[ii]
        MATRIX[ii+jj][4+jj] = QCOEFF[ii]

def det_polynomial(matrix):
    n0 = len(matrix)
    if n0 == 0:
        return UO
    aa = [list(row) for row in matrix]
    prev, sign0 = UO, 1
    for hh in range(n0-1):
        tick()
        pivot = next((rr0 for rr0 in range(hh, n0) if aa[rr0][hh]), None)
        if pivot is None:
            return UZ
        if pivot != hh:
            aa[pivot], aa[hh] = aa[hh], aa[pivot]
            sign0 = -sign0
        piv = aa[hh][hh]
        for rr0 in range(hh+1, n0):
            for cc0 in range(hh+1, n0):
                aa[rr0][cc0] = exact(
                    piv*aa[rr0][cc0]-aa[rr0][hh]*aa[hh][cc0], prev)
            aa[rr0][hh] = UZ
        prev = piv
    return aa[-1][-1]*sign0

Rsupport = det_polynomial(MATRIX)
omega = []
for jj in range(8):
    minor = [row[:jj]+row[jj+1:] for row in MATRIX[1:]]
    omega.append(det_polynomial(minor)*((-1)**jj))
for ii in range(8):
    assert sum((MATRIX[ii][jj]*omega[jj] for jj in range(8)), UZ) == (
        Rsupport if ii == 0 else UZ)
    STAT["newProjectionCoordinates"] += 1
AR = sumR(R(liftup(omega[i]))*u**i for i in range(4))
BR = sumR(R(liftup(omega[4+i]))*u**i for i in range(4))
assert AR*ProjP+BR*ProjQ == R(liftup(Rsupport))
Rtag = ta(ts(CTAGS[15], AR*Dk**5), ts(Jtag, BR*Dk**7))
raw_return(R(liftup(Rsupport)), Rtag)

def ordinary_finish(target, tags, phi=None, reason="", extra=None):
    """Actual full ordinary QQ return. Phi is explicit, never a chosen root."""
    target = R(target)
    tags = [R(x) for x in tags]
    den = target.d
    for value in tags:
        pay_den(value.d, reason+"-actual-multiplier")
        den = exact(den, den.gcd(value.d))*value.d
    pay_den(target.d, reason+"-actual-target")
    pay_den(den, reason+"-actual-LCM")
    out = [exact(den, z.d)*z.n for z in tags]
    target_num = exact(den, target.d)*target.n
    difference = target_num-sum((out[i]*RAW[i].n for i in range(16)), ZERO)
    if phi is None:
        assert not difference
        phitag = ZERO
    else:
        phitag = exact(difference, liftup(phi))
        assert sum((out[i]*RAW[i].n for i in range(16)), ZERO)+phitag*liftup(phi) == target_num
    common = target_num
    for pol0 in out+([phitag] if phi is not None else []):
        common = common.gcd(pol0)
    assert common
    out2 = [exact(z, common) for z in out]
    target2 = exact(target_num, common)
    phitag2 = exact(phitag, common) if phi is not None else ZERO
    if phi is None:
        assert sum((out2[i]*RAW[i].n for i in range(16)), ZERO) == target2
        STAT["newGlobalOrdinarySixteen"] += 1
    else:
        assert sum((out2[i]*RAW[i].n for i in range(16)), ZERO)+phitag2*liftup(phi) == target2
        STAT["wholeOrdinarySixteenPlusPhi"] += 1
    assert common*target2 == target_num
    assert all(common*out2[i] == out[i] for i in range(16))
    STAT["ordinaryCommonReturns"] += 1
    say("new_actual_ordinary_sixteen_return" if phi is None
        else "new_actual_ordinary_sixteen_plus_whole_phi_return",
        reason=reason, literalTarget=rp(target),
        actualDenLCM=pp(den), commonAllOriginals=pp(common),
        actualOrdinaryTarget=pp(target2),
        allSixteenOrdinaryMultipliers=[pp(z) for z in out2],
        wholePhi=up(phi) if phi is not None else None,
        actualOrdinaryPhiMultiplier=pp(phitag2) if phi is not None else None,
        noUnknownNormOrHeadInverse=True, **(extra or {}))

if not Rsupport:
    freeze("fixed_new_projection_zero", fixedCapacity=[4, 4],
           allEightCofactorCoordinatesReturned=True)
ordinary_finish(R(liftup(Rsupport)), Rtag, reason="first-fixed-4-plus-4-projection")
assert int(Rsupport.degree()) <= 200
say("new_fixed_eight_column_Hcal_projection",
    fixedCapacity=[4, 4], projection=up(Rsupport),
    determinantDegreeBound=200,
    allEightCofactors=[up(x) for x in omega],
    ordinarySixteenIdentityAlreadyReturned=True)
if int(Rsupport.degree()) == 0:
    assert Rsupport[0]
    say("new_entire_Hcal_constant_original_unit",
        entireHcalExcluded=True, wholeAHZeroExcluded=False,
        originalISPClaim=False, allOriginalSixteenReturned=True)
    raise SystemExit(0)
facconst, fact0 = Rsupport.factor()
FACTORS = sorted([(p0, int(m0)) for p0, m0 in fact0],
                 key=lambda z: (int(z[0].degree()), str(z[0])))
product = fmpq_poly([facconst])
for phi0, mult0 in FACTORS:
    product *= phi0**mult0
    STAT["factorProductReturns"] += 1
assert product == Rsupport
say("new_complete_QQ_Hcal_support_factors",
    support=up(Rsupport), constant=str(facconst),
    wholeFactors=[{"profile":up(x), "multiplicity":m} for x, m in FACTORS],
    allPrimaryMultiplicitiesRetained=True)

def solve_whole_field(phi0, multiplicity, index):
    """All roots and all u primary thickness over the entire QQ number field."""
    phi = phi0*(fmpq(1)/phi0[int(phi0.degree())])
    nd = int(phi.degree())
    assert nd > 0
    KZ, KO = fmpq_poly([]), fmpq_poly([1])
    KK = fmpq_poly([0, 1]) % phi

    def K(x=0):
        return (x if isinstance(x, fmpq_poly) else fmpq_poly([x])) % phi

    def ka(a, b):
        return (a+b) % phi

    def km(a, b):
        return (a*b) % phi

    def ki(a):
        tick()
        a = K(a)
        assert a
        aa, bb = phi, a
        s0, s1 = KZ, KO
        while bb:
            quotient, rem = divmod(aa, bb)
            assert aa == quotient*bb+rem
            aa, bb = bb, rem
            s0, s1 = s1, s0-quotient*s1
        assert int(aa.degree()) == 0 and aa[0]
        out = (s0*(fmpq(1)/aa[0])) % phi
        assert km(out, a) == KO
        STAT["wholeFieldInverses"] += 1
        return out

    # A whole pure-weight zero field is handled by a literal previously
    # paid atom, with an actual ordinary sixteen-plus-phi return.
    for name, atom in WEIGHT_ATOMS:
        num = unip(atom.n)
        if not K(num):
            ordinary_finish(R(atom.n), ztag(), phi,
                "whole-field-old-weight-atom",
                {"factorIndex": index, "multiplicity": multiplicity,
                 "wholeFieldDegree": nd, "literalPaidAtom": name,
                 "allEmbeddingsRetainedUntilThisPaidReturn": True})
            return {"index": index, "status": "closed-old-weight",
                    "factor": up(phi), "multiplicity": multiplicity,
                    "literalPaidAtom": name}

    class KP:
        """Ordinary K[u,t]; this is not a quotient or a domain in u."""
        __slots__ = ("c",)
        def __init__(self, value=0):
            if isinstance(value, KP):
                self.c = dict(value.c)
            elif isinstance(value, dict):
                self.c = {}
                for ex, cc in value.items():
                    assert len(ex) == 2 and min(ex) >= 0
                    vv = K(cc)
                    if vv:
                        self.c[tuple(map(int, ex))] = vv
            else:
                vv = K(value)
                self.c = {(0, 0): vv} if vv else {}
        def __bool__(self):
            return bool(self.c)
        def __neg__(self):
            return KP({e: -c0 for e, c0 in self.c.items()})
        def __add__(self, other):
            other = KP(other)
            out = dict(self.c)
            for e, c0 in other.c.items():
                out[e] = ka(out.get(e, KZ), c0)
            return KP(out)
        __radd__ = __add__
        def __sub__(self, other):
            return self + (-KP(other))
        def __rsub__(self, other):
            return KP(other) + (-self)
        def __mul__(self, other):
            other = KP(other)
            out = {}
            for e, a0 in self.c.items():
                for f0, b0 in other.c.items():
                    z = (e[0]+f0[0], e[1]+f0[1])
                    out[z] = ka(out.get(z, KZ), km(a0, b0))
            return KP(out)
        __rmul__ = __mul__
        def __pow__(self, n):
            assert isinstance(n, int) and n >= 0
            out, base = KP(1), self
            while n:
                tick()
                if n & 1:
                    out = out*base
                n //= 2
                if n:
                    base = base*base
            return out
        def __eq__(self, other):
            return self.c == KP(other).c
        def scale(self, cc):
            cc = K(cc)
            return KP({e: km(v0, cc) for e, v0 in self.c.items()})
        def deg(self, axis):
            return max((e[axis] for e in self.c), default=-1)
        def coeff(self, axis, power):
            out = {}
            for e, c0 in self.c.items():
                if e[axis] == power:
                    ex = list(e)
                    ex[axis] = 0
                    out[tuple(ex)] = c0
            return KP(out)

    UU, TT = KP({(1, 0): KO}), KP({(0, 1): KO})
    KPZERO, KPONE = KP(), KP(1)
    kpowers = [KO]
    def cvpoly(value):
        out = {}
        for ex, cc in poly(value).to_dict().items():
            ex = tuple(map(int, ex))
            assert not any(ex[a] for a in range(2, 8))
            while len(kpowers) <= ex[0]:
                kpowers.append(km(kpowers[-1], KK))
            ee = (ex[1], ex[8])
            out[ee] = ka(out.get(ee, KZ), km(K(cc), kpowers[ex[0]]))
        return KP(out)

    def kp(value):
        value = KP(value)
        data = [(list(e), [str(c0[i]) for i in range(int(c0.degree())+1)])
                for e, c0 in sorted(value.c.items())]
        return {"uDegree": value.deg(0), "tDegree": value.deg(1),
                "geometricTerms": len(data),
                "sha256": hashlib.sha256(
                    json.dumps(data, separators=(",", ":")).encode()).hexdigest()}

    def lift(value):
        data = {}
        for (iu, it), cc in KP(value).c.items():
            for ik in range(int(cc.degree())+1):
                if cc[ik]:
                    ex = [0]*DIM
                    ex[0], ex[1], ex[8] = ik, iu, it
                    data[tuple(ex)] = cc[ik]
        return CTX.from_dict(data)

    def fracparts(value):
        value = R(value)
        nn, dd = cvpoly(value.n), cvpoly(value.d)
        assert dd.deg(1) <= 0
        if not dd:
            freeze("actual_denominator_zero_in_whole_field",
                   factorIndex=index, wholeFactor=up(phi),
                   actualDenominator=pp(value.d))
        return nn, dd

    def udiv(a, b0):
        a, b0 = KP(a), KP(b0)
        assert a.deg(1) <= 0 and b0.deg(1) <= 0 and b0
        before, rem, quotient = a, a, KP()
        db = b0.deg(0)
        ilc = ki(b0.c[(db, 0)])
        while rem and rem.deg(0) >= db:
            tick()
            dr = rem.deg(0)
            term = KP({(dr-db, 0): km(rem.c[(dr, 0)], ilc)})
            rem, quotient = rem-term*b0, quotient+term
        assert before == quotient*b0+rem
        STAT["wholeUPolyDivisions"] += 1
        return quotient, rem

    def uexact(a, b0):
        quotient, rem = udiv(a, b0)
        assert not rem
        return quotient

    def umonic(a):
        a = KP(a)
        assert a and a.deg(1) <= 0
        return a.scale(ki(a.c[(a.deg(0), 0)]))

    def uxgcd(a, b0):
        aa, bb = KP(a), KP(b0)
        s0, s1, t0, t1 = KP(1), KP(), KP(), KP(1)
        while bb:
            tick()
            quotient, rem = udiv(aa, bb)
            aa, bb = bb, rem
            s0, s1 = s1, s0-quotient*s1
            t0, t1 = t1, t0-quotient*t1
        assert aa
        invlead = ki(aa.c[(aa.deg(0), 0)])
        aa, s0, t0 = aa.scale(invlead), s0.scale(invlead), t0.scale(invlead)
        assert s0*KP(a)+t0*KP(b0) == aa
        return aa, s0, t0

    def ugcd(a, b0):
        aa, bb = KP(a), KP(b0)
        while bb:
            _, rem = udiv(aa, bb)
            aa, bb = bb, rem
        return umonic(aa) if aa else KP()

    # q_u has no u denominator; all degree drops of an old leading unit
    # were already handled as whole old-weight fields above.
    qun, qud = fracparts(qu)
    assert qud.deg(0) == 0 and qud.deg(1) <= 0
    quK = qun.scale(ki(qud.c[(0, 0)]))
    assert quK.deg(0) == 4 and quK.coeff(0, 4) == KP(1)
    sun, sud = fracparts(SU)
    assert sud.deg(0) == 0
    SuK = sun.scale(ki(sud.c[(0, 0)]))
    assert SuK and SuK.deg(1) <= 0
    Su4 = SuK**4
    bad = ugcd(quK, Su4)
    good = uexact(quK, bad)
    assert good == umonic(good)
    payment4 = uexact(Su4, bad)
    assert Su4*good == payment4*quK
    STAT["wholePrimaryProducts"] += 1
    du = good.deg(0)
    say("new_whole_field_complete_u_primary_payment",
        factorIndex=index, factor=up(phi), multiplicity=multiplicity,
        wholeFieldDegree=nd, entireMonicQuartic=kp(quK),
        literalOldSu=kp(SuK), badFullPrimary=kp(bad),
        retainedWholeU=kp(good), oldPositivePower=4,
        exactOldSuPowerOverBad=kp(payment4),
        completePrimaryProductReturned=True,
        noUFactorizationOrEmbeddingSelection=True)

    if du == 0:
        assert good == KP(1)
        tag = ts(qu_tag, R(lift(payment4)))
        ordinary_finish(SU**4, tag, phi,
            "entire-u-quartic-supported-on-old-unit-zero",
            {"factorIndex": index, "multiplicity": multiplicity,
             "wholeFieldDegree": nd, "wholeUFreeDegree": 0,
             "literalSuPower": 4})
        return {"index": index, "status": "closed-old-u-primary",
                "factor": up(phi), "multiplicity": multiplicity}
    assert 1 <= du <= 4

    def ureduce(value):
        """Ordinary K[u,t] division by the monic entire good-u relation."""
        before, rem, quotient = KP(value), KP(value), KP()
        while rem and rem.deg(0) >= du:
            tick()
            power = rem.deg(0)
            term = rem.coeff(0, power)*(UU**(power-du))
            rem, quotient = rem-term*good, quotient+term
            assert rem.deg(0) < power
        assert before == rem+quotient*good
        return rem, quotient

    inverse_cache = {}
    def project_fraction(value):
        nn, dd = fracparts(value)
        key = str(sorted((e, str(c0)) for e, c0 in dd.c.items()))
        if key not in inverse_cache:
            g0, inverse, relation = uxgcd(dd, good)
            if g0 != KP(1):
                freeze("old_u_denominator_not_unit_in_retained_whole_u",
                       factorIndex=index, denominator=kp(dd),
                       retainedWholeU=kp(good), unpaidGcd=kp(g0))
            inverse, _ = ureduce(inverse)
            assert not ureduce(dd*inverse-KP(1))[0]
            inverse_cache[key] = inverse
        valueA, _ = ureduce(nn*inverse_cache[key])
        difference = dd*valueA-nn
        rem, witness = ureduce(difference)
        assert not rem and difference == good*witness
        return valueA, nn, dd, witness

    qA, Nq, Dq, Qdiff = project_fraction(qt)
    assert qA.deg(1) == 2 and qA.coeff(1, 2) == KP(1)
    assert Dq*qA-Nq == good*Qdiff
    dimension = 2*du
    field_values, numerators, denominators, witnesses = [], [], [], []
    for rawindex in SEED_INDICES:
        valueA, nn, dd, ww = project_fraction(LINE[rawindex])
        field_values.append(valueA)
        numerators.append(nn)
        denominators.append(dd)
        witnesses.append(ww)
    assert len(field_values) == 9

    def reduce_monic(value):
        before, rem, tq = KP(value), KP(value), KP()
        while rem and rem.deg(1) >= 2:
            tick()
            power = rem.deg(1)
            term = rem.coeff(1, power)*(TT**(power-2))
            rem, tq = rem-term*qA, tq+term
            assert rem.deg(1) < power
            STAT["wholeMonicReductions"] += 1
        rem, uq = ureduce(rem)
        assert before == rem+tq*qA+uq*good
        return rem, tq, uq

    def vector(value):
        value = KP(value)
        assert value.deg(0) < du and value.deg(1) < 2
        out = [KZ for _ in range(dimension)]
        for (iu, it), cc in value.c.items():
            out[it*du+iu] = cc
        assert sum((KP({(i % du, i // du): cc})
                    for i, cc in enumerate(out)), KP()) == value
        return out

    monomials = [UU**i*TT**j0 for j0 in range(2) for i in range(du)]
    columns, vectors = [], []
    for original_index in range(9):
        for monomial in monomials:
            value, tq, uq = reduce_monic(monomial*field_values[original_index])
            assert monomial*field_values[original_index] == value+tq*qA+uq*good
            columns.append(value)
            vectors.append(vector(value))
            STAT["wholeOriginalColumns"] += 1
    assert len(columns) == 9*dimension

    def expression_add(expr, other, scale):
        out = dict(expr)
        for j0, cc in other.items():
            out[j0] = ka(out.get(j0, KZ), km(scale, cc))
        return {j0: cc for j0, cc in out.items() if cc}

    basis = {}
    for jj, col in enumerate(vectors):
        current, expr = list(col), {jj: KO}
        for pivot in sorted(basis):
            alpha = current[pivot]
            if alpha:
                bv, be = basis[pivot]
                current = [ka(current[i], -km(alpha, bv[i]))
                           for i in range(dimension)]
                expr = expression_add(expr, be, -alpha)
        pivot = next((i for i, cc in enumerate(current) if cc), None)
        if pivot is None:
            assert all(sum((km(cc, vectors[j0][i]) for j0, cc in expr.items()),
                           KZ) % phi == KZ for i in range(dimension))
            continue
        invpivot = ki(current[pivot])
        current = [km(cc, invpivot) for cc in current]
        expr = {j0: km(cc, invpivot) for j0, cc in expr.items()}
        for i in range(dimension):
            assert sum((km(cc, vectors[j0][i]) for j0, cc in expr.items()),
                       KZ) % phi == current[i]
        assert current[pivot] == KO
        basis[pivot] = (current, expr)
        STAT["wholeBasisReturns"] += 1
    say("new_whole_field_complete_nine_original_finite_ideal",
        factorIndex=index, factor=up(phi), multiplicity=multiplicity,
        wholeFieldDegree=nd, retainedWholeUDegree=du,
        genuineFreeKDimension=dimension, QQEnvironmentDimension=nd*dimension,
        completeOriginalColumnCount=len(columns), originalIdealRank=len(basis),
        samePointNineValues=[kp(x) for x in field_values],
        allOriginalBasisColumns=[kp(x) for x in columns],
        trueMonicT=kp(qA), trueMonicTDenominator=kp(Dq),
        monicRepresentativeDifferenceWitness=kp(Qdiff),
        allRootsAndGoodUThicknessRetained=True, noNormInverse=True)

    def membership(target_normal):
        current, expr = vector(target_normal), {}
        for pivot in sorted(basis):
            alpha = current[pivot]
            if alpha:
                bv, be = basis[pivot]
                current = [ka(current[i], -km(alpha, bv[i]))
                           for i in range(dimension)]
                expr = expression_add(expr, be, alpha)
        if any(current):
            return None, current
        assert sum((columns[j0].scale(cc) for j0, cc in expr.items()), KP()) == target_normal
        return expr, current

    def power_normal(value, exponent):
        out = KP(1)
        base = reduce_monic(value)[0]
        for _ in range(exponent):
            out = reduce_monic(out*base)[0]
        return out

    geomK = cvpoly(GEOM_LITERAL)
    fixed_targets = (0, dimension)
    chosen = None
    failed = []
    for target_power in fixed_targets:
        normal = KP(1) if target_power == 0 else power_normal(geomK, target_power)
        expression, leftover = membership(normal)
        if expression is not None:
            chosen = (target_power, expression)
            STAT["wholeTargetReturns"] += 1
            break
        failed.append(target_power)
        say("new_whole_field_fixed_target_not_member",
            factorIndex=index, factor=up(phi),
            fixedTargetPower=target_power, genuineFreeDimension=dimension,
            wholeRemainder=[up(cc) for cc in leftover],
            noClaimOfPhysicalExistence=True)
    if chosen is None:
        freeze("both_predeclared_complete_original_targets_not_members",
               factorIndex=index, factor=up(phi), multiplicity=multiplicity,
               retainedWholeU=kp(good), genuineFreeDimension=dimension,
               originalIdealRank=len(basis), failedTargetPowers=failed)

    target_power, expression = chosen
    targetK = KP(1) if target_power == 0 else geomK**target_power
    multipliers = [KP() for _ in range(9)]
    for column_index, cc in expression.items():
        original_index, monomial_index = divmod(column_index, dimension)
        multipliers[original_index] += monomials[monomial_index].scale(cc)
    assert not reduce_monic(
        targetK-sum((multipliers[i]*field_values[i] for i in range(9)), KP()))[0]

    # Merge all nine originals BEFORE any final denominator clearing.
    Dcommon = KP(1)
    for dd in denominators:
        gg = ugcd(Dcommon, dd)
        Dcommon = uexact(Dcommon, gg)*dd
    numerator_difference = Dcommon*targetK
    for i0 in range(9):
        numerator_difference -= multipliers[i0]*uexact(Dcommon, denominators[i0])*numerators[i0]
    zero_rem, Qt, Qg = reduce_monic(numerator_difference)
    assert not zero_rem
    assert numerator_difference == Qt*qA+Qg*good
    WW = Dq*Qg+Qt*Qdiff
    assert Dq*numerator_difference == Qt*Nq+good*WW

    # Pay precisely the ACTUAL u denominator by a positive literal old Su
    # power. The exponent is denominator payment, not a new membership target.
    Dactual = Dq*Dcommon
    rem, power = umonic(Dactual), 0
    while rem.deg(0) > 0:
        tick()
        gg = ugcd(rem, SuK)
        if gg.deg(0) <= 0:
            freeze("actual_u_denominator_has_unpaid_support",
                   factorIndex=index, actualDenominator=kp(Dactual),
                   unpaidPart=kp(rem), oldLiteralSu=kp(SuK))
        rem = uexact(rem, gg)
        power += 1
    YY = uexact(SuK**power, Dactual)
    assert YY*Dactual == SuK**power
    STAT["wholeDenominatorPowers"] += 1

    # Su^4*good=(Su^4/bad)*q_u preserves all removed primary thickness.
    tags = ztag()
    first_scale = SuK**(4+power)
    for i0, rawindex in enumerate(SEED_INDICES):
        tags = ta(tags, ts(LTAGS[rawindex],
                          R(lift(first_scale*multipliers[i0]))))
    tags = ta(tags, ts(qt_tag, R(lift(Qt*Su4*YY*Dq))))
    tags = ta(tags, ts(qu_tag, R(lift(WW*YY*payment4))))
    literal_target = SU**(4+power)*R(GEOM_LITERAL)**target_power
    ordinary_finish(literal_target, tags, phi,
        "complete-nine-original-finite-ideal",
        {"factorIndex": index, "multiplicity": multiplicity,
         "wholeFieldDegree": nd, "retainedWholeUDegree": du,
         "genuineFreeKDimension": dimension,
         "originalColumnCount": len(columns),
         "originalIdealRank": len(basis),
         "fixedFiniteTargetPower": target_power,
         "failedEarlierFixedTargets": failed,
         "literalOldSuPower": 4+power,
         "actualUCommonDenominator": kp(Dcommon),
         "actualUFullDenominator": kp(Dactual),
         "actualPositiveDenominatorQuotient": kp(YY),
         "completeMonicAndGoodRelationMultipliers": [kp(Qt), kp(Qg), kp(WW)],
         "completeFiniteNineMultipliers": [kp(x) for x in multipliers],
         "ordinaryTargetUsesLiteralOldAtomsNotNormalForm": True,
         "allEmbeddingsAndAllUPrimaryThicknessCovered": True})
    return {"index": index, "status": "closed", "factor": up(phi),
            "multiplicity": multiplicity, "retainedWholeUDegree": du,
            "freeKDimension": dimension, "finiteTargetPower": target_power,
            "literalSuPower": 4+power}

ANSWERS = []
for index, (phi, multiplicity) in enumerate(FACTORS):
    tick()
    ANSWERS.append(solve_whole_field(phi, multiplicity, index))
assert len(ANSWERS) == len(FACTORS)
assert all(x["status"].startswith("closed") for x in ANSWERS)
# The factor product was returned exactly. Each ordinary field identity
# has literal old-unit target T_i = I_i + phi_i Q_i. Thus phi_i is a unit
# in the original localized quotient, also on every phi_i-primary
# thickness. Raising these identities to the REGISTERED multiplicities
# and multiplying is the ordinary finite CRT/unit DAG; no selected root
# or bare reduced-variety inference is used.
say("new_entire_Hcal_complete_sixteen_original_outcome",
    completeWholeFieldResults=ANSWERS, retained=[],
    projection=up(Rsupport), allPrimaryMultiplicitiesRetained=True,
    ordinaryUnitProductDAG=[
        {"index": i, "multiplicity": mult,
         "rule": "literal_old_unit_target_equals_original_ideal_plus_phi_multiplier"}
        for i, (_, mult) in enumerate(FACTORS)],
    completeOrdinarySixteenAndPhiReturns=True,
    entireHcalExcluded=True, wholeAHZeroExcluded=False,
    physicalPositionAndU0StillRequired=True, originalISPClaim=False,
    noOldFrozenTargetContinued=True, mathematicalBudgetSeconds=120)
