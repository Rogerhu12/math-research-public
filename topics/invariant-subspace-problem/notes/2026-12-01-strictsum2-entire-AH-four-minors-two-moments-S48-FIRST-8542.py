#!/usr/bin/env python3
"""ONE FIRST. Entire strict-sum-two AH, four minors plus two true moment rows.
No stdin, pilot, factor search, root choice, alternate target, or restart.
All polynomial and ordinary-certificate payloads remain in RAM.
"""
import time
RUN_T0 = time.monotonic()
import sys
import signal
import resource
import json
import hashlib
import heapq
import math
from itertools import combinations
from flint import fmpq, fmpq_mpoly_ctx

SECONDS = 900.0
MEMORY_BYTES = 6 * 1024 * 1024 * 1024
STDOUT_LIMIT = 65536
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def timed_out(_signum, _frame):
    raise TimeoutError("single FIRST absolute 900 second budget")


signal.signal(signal.SIGALRM, timed_out)
_old_soft, _old_hard = resource.getrlimit(resource.RLIMIT_AS)
_hard = MEMORY_BYTES if _old_hard == resource.RLIM_INFINITY else min(
    MEMORY_BYTES, _old_hard
)
resource.setrlimit(resource.RLIMIT_AS, (_hard, _hard))
signal.setitimer(signal.ITIMER_REAL, max(0.001, SECONDS-(time.monotonic()-RUN_T0)))

PARAMETERS = {
    "version": "strictsum2-entire-AH-four-minors-two-true-moments-S48-v1",
    "coefficientRing": "QQ[w,nu]",
    "fixedK": "same 6 by 6 K0, ascending quintic coefficient basis",
    "rawOrder": ["M012", "M013", "M023", "M123", "NK", "NQ"],
    "supportOrder": [
        "w", "bw", "Delta", "Knum", "rhoNumerator",
        "C1hat", "quadraticDiscriminantNumerator",
        "trueMomentHankelNumerator", "quarticDiscriminantResultant",
        "allFourKValueResultant"
    ],
    "target": "the actual product of all ten supports, to power 48",
    "power": 48,
    "AHLengthBound": 48,
    "algorithm": [
        "all six original polynomials formed before any ideal computation",
        "all ten actual polynomial support factors formed",
        "fixed graded-lex Buchberger for all four AH minors",
        "full final S-pair verification and all four generator reductions",
        "entire standard-monomial AH basis, no field or component selection",
        "all two-times-d true-source multiplication columns formed first",
        "all columns scanned by exact QQ Gaussian elimination",
        "one S^48 target, ordinary actual-expression DAG, all six labels",
        "full residual quotient multiplication by w and nu"
    ],
    "monomialOrder": "graded lex: compare (total degree, nu exponent, w exponent)",
    "seconds": 900,
    "memoryBytes": MEMORY_BYTES,
    "outerSeconds": 960,
    "stdin": "not read; all parameters are fixed here",
    "excludedOldEntrypoints": [
        "3897/general-six", "3971", "3988", "4049/S960",
        "4075/three-plus-two", "4123/wholeQQn-PID",
        "4231/four-fifth-power-Hankel-one", "4267/J0-three-pure-S15",
        "all other resource-frozen targets"
    ]
}
PROOF_PINS = {
    "full48": "50ac4c2c0aa2778eecbfdc6286973666e66e127e",
    "twoTrueMomentsAndWholeXiRecovery": "399731b5d7db3d8fcbaeb73ae96d57689e991d59",
    "trueFourKAndAllRemainingSources": "74ffa8f0790dc3e94021f552ab2a7d62a4de7994",
    "sixOriginalMoments": "0b194b04e817516b93cac9265ffe626e4698aa9f",
}
STATE = {"checks": 0, "events": 0, "stdoutBytes": 0, "stage": "START"}
CTX = fmpq_mpoly_ctx.get(("w", "nu"), "lex")
W, NU = CTX.gens()
ZERO, ONE = CTX.constant(0), CTX.constant(1)
QZERO, QONE = fmpq(0), fmpq(1)


def guard():
    if time.monotonic()-RUN_T0 >= SECONDS:
        raise TimeoutError("single FIRST absolute 900 second budget")


def emit(stage, **fields):
    guard()
    STATE["stage"] = stage
    obj = {"stage": stage, "elapsed": time.monotonic()-RUN_T0, **fields}
    line = json.dumps(obj, sort_keys=True, separators=(",", ":"))+"\n"
    n = len(line.encode("utf-8"))
    if STATE["stdoutBytes"]+n > STDOUT_LIMIT:
        raise RuntimeError("fixed stdout summary bound exceeded")
    STATE["stdoutBytes"] += n
    STATE["events"] += 1
    print(line, end="", flush=True)


def require(ok, label):
    guard()
    STATE["checks"] += 1
    if not ok:
        raise ArithmeticError(label)


def pc(x):
    return CTX.constant(x)


def mono(m, c=QONE):
    return CTX.from_dict({tuple(m): c}) if c else ZERO


def mkey(m):
    return (m[0]+m[1], m[1], m[0])


def divides(a, b):
    return a[0] <= b[0] and a[1] <= b[1]


def lm_lc(p):
    d = p.to_dict()
    if not d:
        raise ArithmeticError("leading term of zero")
    m = max(d, key=mkey)
    return m, d[m]


# Immutable, content-addressed QQ polynomial leaves.
POLYS = []
POLY_ENCODINGS = []
POLY_DIGESTS = []
POLY_BY_HASH = {}
POLY_BY_OBJECT = {}


def pid(p):
    guard()
    oid = id(p)
    if oid in POLY_BY_OBJECT:
        return POLY_BY_OBJECT[oid]
    enc = [[list(m), str(c)] for m, c in sorted(p.to_dict().items())]
    raw = json.dumps(enc, separators=(",", ":")).encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    if sha in POLY_BY_HASH:
        j = POLY_BY_HASH[sha]
        require(POLYS[j] == p, "polynomial hash collision")
    else:
        j = len(POLYS)
        POLYS.append(p)
        POLY_ENCODINGS.append(enc)
        POLY_DIGESTS.append(sha)
        POLY_BY_HASH[sha] = j
    if POLYS[j] is p:
        POLY_BY_OBJECT[oid] = j
    return j


def profile(p):
    j = pid(p)
    return {
        "polynomialId": j, "terms": len(POLY_ENCODINGS[j]),
        "degrees": list(p.degrees()) if p else [-1, -1],
        "totalDegree": int(p.total_degree()) if p else -1,
        "sha256": POLY_DIGESTS[j],
    }


# Coefficient DAG: every leaf and actual operand is bound; no implicit witness.
EXPRS = []
EXPR_INDEX = {}


def enode(kind, *data):
    key = (kind,)+tuple(data)
    if key not in EXPR_INDEX:
        EXPR_INDEX[key] = len(EXPRS)
        EXPRS.append(key)
    return EXPR_INDEX[key]


def epoly(p):
    return enode("QQ_polynomial", pid(p))


E0, E1 = epoly(ZERO), epoly(ONE)
EM1 = epoly(-ONE)


def eadd(a, b):
    if a == E0:
        return b
    if b == E0:
        return a
    return enode("add", min(a, b), max(a, b))


def emul(a, b):
    if a == E0 or b == E0:
        return E0
    if a == E1:
        return b
    if b == E1:
        return a
    return enode("multiply", min(a, b), max(a, b))


def eneg(a):
    return emul(EM1, a)


def esub(a, b):
    return eadd(a, eneg(b))


T0 = (E0,)*6


def tunit(i):
    return tuple(E1 if j == i else E0 for j in range(6))


def tadd(a, b):
    return tuple(eadd(x, y) for x, y in zip(a, b))


def tsub(a, b):
    return tuple(esub(x, y) for x, y in zip(a, b))


def tscale(t, e):
    return tuple(emul(e, x) for x in t)


RECORDS = []


def record(kind, **fields):
    j = len(RECORDS)
    RECORDS.append({"kind": kind, **fields})
    return j


def checked_eq(a, b, label, **fields):
    require(a == b, label)
    return record("exact_QQ_polynomial_identity",
                  label=label, left=pid(a), right=pid(b), **fields)


def madd(a, b):
    return [[x+y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), ZERO)
             for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def check_matrix(a, b, label):
    require(len(a) == len(b), label+" row count")
    for i, (ra, rb) in enumerate(zip(a, b)):
        require(len(ra) == len(rb), label+" column count")
        for j, (x, y) in enumerate(zip(ra, rb)):
            checked_eq(x, y, label+":"+str(i)+":"+str(j))


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def exact_quotient(n, d, label):
    require(bool(d), label+" nonzero polynomial divisor")
    q, r = divmod(n, d)
    require(not r, label+" exact polynomial quotient")
    checked_eq(q*d, n, label, numerator=pid(n),
               divisor=pid(d), quotient=pid(q))
    return q


def determinant(a, label):
    # Bareiss divisions are exact polynomial identities in QQ[w,nu].
    # They do not localize a physical fiber or invert a parameter head.
    n = len(a)
    require(all(len(row) == n for row in a), label+" square")
    if n == 0:
        return ONE
    m = [row[:] for row in a]
    old = ONE
    sign = 1
    for k in range(n-1):
        guard()
        r = next((r for r in range(k, n) if m[r][k]), None)
        if r is None:
            record("determinant_zero_column", label=label, index=k,
                   entries=tuple(tuple(pid(x) for x in row) for row in m))
            return ZERO
        if r != k:
            m[k], m[r] = m[r], m[k]
            sign = -sign
            record("determinant_row_swap", label=label, left=k, right=r)
        pivot = m[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                num = pivot*m[i][j]-m[i][k]*m[k][j]
                m[i][j] = exact_quotient(num, old, label+":Bareiss")
        for i in range(k+1, n):
            m[i][k] = ZERO
        old = pivot
    ans = m[-1][-1] if sign == 1 else -m[-1][-1]
    record("determinant_complete", label=label, size=n, result=pid(ans),
           input=tuple(tuple(pid(x) for x in row) for row in a))
    return ans


def trim_t(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a


def tpoly_add(a, b):
    return trim_t([(a[i] if i < len(a) else ZERO)
                   +(b[i] if i < len(b) else ZERO)
                   for i in range(max(len(a), len(b)))])


def tpoly_mul(a, b):
    if not a or not b:
        return []
    c = [ZERO]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = c[i+j]+x*y
    return trim_t(c)


def tpoly_scale(a, q):
    return trim_t([x*q for x in a])


def check_tpoly(a, b, label):
    a, b = trim_t(a), trim_t(b)
    require(len(a) == len(b), label+" degree")
    for i, (x, y) in enumerate(zip(a, b)):
        checked_eq(x, y, label+":"+str(i))


def sylvester(f, g):
    m, n = len(f)-1, len(g)-1
    require(m >= 0 and n >= 0, "fixed resultant degrees")
    fd, gd = list(reversed(f)), list(reversed(g))
    rows = []
    for i in range(n):
        rows.append([ZERO]*i+fd+[ZERO]*(n-1-i))
    for i in range(m):
        rows.append([ZERO]*i+gd+[ZERO]*(m-1-i))
    return rows


def nf_poly(p, basis, label):
    """p = remainder + sum(q_i*basis_i), including all six original tags."""
    guard()
    if not p:
        rec = record("normal_form", label=label, input=pid(p),
                     remainder=pid(ZERO), reducers=(), tags=T0)
        return ZERO, T0, rec
    constant = next((i for i, g in enumerate(basis) if g["lm"] == (0, 0)), None)
    if constant is not None:
        g = basis[constant]
        q = p*pc(QONE/g["lc"])
        checked_eq(q*g["p"], p, label+":constant-reducer")
        tags = tscale(g["tags"], epoly(q))
        rec = record("normal_form", label=label, input=pid(p),
                     remainder=pid(ZERO),
                     reducers=((constant, pid(q), pid(g["p"]), tuple(g["tags"])),),
                     tags=tags)
        return ZERO, tags, rec
    work = dict(p.to_dict())
    heap = [(-sum(m), -m[1], -m[0]) for m in work]
    heapq.heapify(heap)
    rem = {}
    qdict = [dict() for _ in basis]
    steps = 0
    while work:
        guard()
        while heap:
            _, nb, na = heapq.heappop(heap)
            lead = (-na, -nb)
            if lead in work:
                break
        else:
            raise ArithmeticError("normal-form heap lost a nonzero term")
        coeff = work[lead]
        gi = next((i for i, g in enumerate(basis) if divides(g["lm"], lead)), None)
        if gi is None:
            rem[lead] = rem.get(lead, QZERO)+coeff
            del work[lead]
        else:
            g = basis[gi]
            shift = (lead[0]-g["lm"][0], lead[1]-g["lm"][1])
            qc = coeff/g["lc"]
            qq = qdict[gi]
            qq[shift] = qq.get(shift, QZERO)+qc
            if not qq[shift]:
                del qq[shift]
            for m, c in g["terms"]:
                mm = (m[0]+shift[0], m[1]+shift[1])
                before = work.get(mm, QZERO)
                after = before-qc*c
                if after:
                    work[mm] = after
                    if not before:
                        heapq.heappush(heap, (-sum(mm), -mm[1], -mm[0]))
                elif before:
                    del work[mm]
        steps += 1
    r = CTX.from_dict(rem) if rem else ZERO
    qpolys = [CTX.from_dict(d) if d else ZERO for d in qdict]
    rebuilt = r
    tags = T0
    used = []
    for i, (q, g) in enumerate(zip(qpolys, basis)):
        if q:
            rebuilt = rebuilt+q*g["p"]
            tags = tadd(tags, tscale(g["tags"], epoly(q)))
            used.append((i, pid(q), pid(g["p"]), tuple(g["tags"])))
    checked_eq(rebuilt, p, label+":complete-division")
    require(all(not any(divides(g["lm"], m) for g in basis)
                for m in r.to_dict()), label+":fully-reduced")
    rec = record("normal_form", label=label, input=pid(p), remainder=pid(r),
                 reducers=tuple(used), tags=tuple(tags), elementarySteps=steps)
    return r, tags, rec


def make_basis_entry(p, tags, origin):
    lm, lc = lm_lc(p)
    c = QONE/lc
    monic = p*pc(c)
    ntags = tscale(tags, epoly(pc(c)))
    checked_eq(monic*pc(lc), p, "basis-monic-normalization",
               inputTags=tuple(tags), outputTags=tuple(ntags), origin=origin)
    d = monic.to_dict()
    ml, cl = lm_lc(monic)
    require(cl == QONE, "monic basis coefficient")
    return {"p": monic, "tags": tuple(ntags), "lm": ml, "lc": cl,
            "terms": tuple(sorted(d.items())), "origin": origin}


def spair(ga, gb):
    lm = (max(ga["lm"][0], gb["lm"][0]), max(ga["lm"][1], gb["lm"][1]))
    ma = mono((lm[0]-ga["lm"][0], lm[1]-ga["lm"][1]), QONE/ga["lc"])
    mb = mono((lm[0]-gb["lm"][0], lm[1]-gb["lm"][1]), QONE/gb["lc"])
    p = ma*ga["p"]-mb*gb["p"]
    tags = tsub(tscale(ga["tags"], epoly(ma)),
                tscale(gb["tags"], epoly(mb)))
    rec = record("S_pair", left=pid(ga["p"]), right=pid(gb["p"]),
                 multiplierLeft=pid(ma), multiplierRight=pid(mb),
                 output=pid(p), leftTags=tuple(ga["tags"]),
                 rightTags=tuple(gb["tags"]), outputTags=tuple(tags))
    checked_eq(p, ma*ga["p"]-mb*gb["p"], "S-pair-actual-QQ")
    return p, tags, rec


def whole_groebner(raw):
    basis = []
    queue = []
    pairs = 0

    def append_entry(g):
        j = len(basis)
        require(not any(divides(h["lm"], g["lm"]) for h in basis),
                "strict leading-ideal increase")
        basis.append(g)
        for i in range(j):
            l = (max(basis[i]["lm"][0], g["lm"][0]),
                 max(basis[i]["lm"][1], g["lm"][1]))
            heapq.heappush(queue, (sum(l), l[1], l[0], i, j))

    for i in range(4):
        p = raw[i]
        r, red, rec = nf_poly(p, basis, "AH-initial-"+str(i))
        if r:
            append_entry(make_basis_entry(r, tsub(tunit(i), red), rec))
    while queue and not any(g["lm"] == (0, 0) for g in basis):
        guard()
        _, _, _, i, j = heapq.heappop(queue)
        p, tags, origin = spair(basis[i], basis[j])
        r, red, rec = nf_poly(p, basis, "AH-pair-"+str(i)+"-"+str(j))
        if r:
            append_entry(make_basis_entry(r, tsub(tags, red), (origin, rec)))
        pairs += 1
        if pairs % 128 == 0:
            emit("AH_GROEBNER_PROGRESS", processedPairs=pairs,
                 basisRows=len(basis), queuedPairs=len(queue))
    # A literal constant basis row is a structural unit certificate.
    # It does not license treating a canonical zero support as the true support.
    for i, j in combinations(range(len(basis)), 2):
        p, _, _ = spair(basis[i], basis[j])
        r, _, _ = nf_poly(p, basis, "AH-final-pair-"+str(i)+"-"+str(j))
        require(not r, "all final Buchberger pairs reduce to zero")
    for i in range(4):
        r, _, _ = nf_poly(raw[i], basis, "AH-original-generator-"+str(i))
        require(not r, "all four original AH generators reduce to zero")
    record("entire_AH_Groebner_basis", rows=tuple(
        (pid(g["p"]), tuple(g["tags"]), g["lm"]) for g in basis),
        processedPairs=pairs,
        order=PARAMETERS["monomialOrder"])
    return basis


def standard_monomials(basis):
    if any(g["lm"] == (0, 0) for g in basis):
        return []
    wx = [g["lm"][0] for g in basis if g["lm"][1] == 0]
    ny = [g["lm"][1] for g in basis if g["lm"][0] == 0]
    require(bool(wx) and bool(ny), "whole AH is zero dimensional")
    mw, mn = min(wx), min(ny)
    mons = [(a, b) for a in range(mw) for b in range(mn)
            if not any(divides(g["lm"], (a, b)) for g in basis)]
    mons.sort(key=mkey)
    require(len(mons) <= 48, "proved full AH length bound")
    require(mons and mons[0] == (0, 0), "nonzero AH contains its unit")
    return mons


def sym_inverse(n):
    # Sym^n([[0,1],[-1,w]]) in ascending homogeneous coefficient coordinates.
    return [[pc(math.comb(n-r, j)*(-1)**j)*W**(n-r-j)
             if j <= n-r else ZERO for j in range(n+1)]
            for r in range(n+1)]


def sym_forward(n):
    rows = [[ZERO]*(n+1) for _ in range(n+1)]
    for r in range(n+1):
        for a in range(r+1):
            rows[r][n-r+a] = pc(math.comb(r, a)*(-1)**(r-a))*W**a
    return rows


def original_inputs():
    K0_int = [
        [0,0,0,0,5,-1], [0,0,0,-32,5,-1], [0,0,54,-4,5,0],
        [0,-32,-4,-8,0,0], [5,5,5,0,0,0], [-1,-1,0,0,0,0]
    ]
    K0 = [[pc(x) for x in row] for row in K0_int]
    pairs = [
        [(1,128),(-1,128),(0,1),(1,32),(1,40),(-7,8)],
        [(-1,128),(1,128),(0,1),(-1,32),(-1,40),(-1,8)],
        [(0,1),(0,1),(0,1),(0,1),(1,5),(1,1)],
        [(1,32),(-1,32),(0,1),(0,1),(0,1),(0,1)],
        [(1,40),(-1,40),(1,5),(0,1),(-54,25),(-54,5)],
        [(-7,8),(-1,8),(1,1),(0,1),(-54,5),(-54,1)]
    ]
    J0 = [[pc(fmpq(a,b)) for a,b in row] for row in pairs]
    check_matrix(matmul(K0, J0), eye(6), "fixed-K0-inverse")
    S5, I5 = sym_forward(5), sym_inverse(5)
    check_matrix(matmul(S5,I5), eye(6), "actual-Sym5-inverse")
    K = matmul(matmul(transpose(S5),K0),S5)
    J = matmul(matmul(I5,J0),transpose(I5))
    check_matrix(matmul(K,J), eye(6), "actual-Kw-inverse")
    check_matrix(K, transpose(K), "actual-Kw-symmetric")
    u = [J[r][0] for r in range(6)]
    v = [J[r][1] for r in range(6)]
    b = [v[r]+NU*u[r] for r in range(6)]
    coeff = [
        (pc(math.comb(4,r))*(-W)**(4-r) if r <= 4 else ZERO)
        -NU*pc(math.comb(5,r))*(-W)**(5-r)
        for r in range(6)
    ]
    V0 = [sum((J0[r][j]*coeff[j] for j in range(6)),ZERO) for r in range(6)]
    check_matrix(matmul(S5,[[x] for x in b]),[[x] for x in V0],
                 "actual-b-to-original-L4M")
    inds = list(combinations(range(4),3))
    H0 = [[V0[r+c] for c in range(4)] for r in range(3)]
    Hb = [[b[r+c] for c in range(4)] for r in range(3)]
    I2,I3 = sym_inverse(2),sym_inverse(3)
    check_matrix(Hb,matmul(matmul(I2,H0),transpose(I3)),
                 "whole-Hankel-Sym2-Sym3")
    minors = [det3([[H0[r][c] for c in ii] for r in range(3)]) for ii in inds]
    bminors = [det3([[Hb[r][c] for c in ii] for r in range(3)]) for ii in inds]
    for a,ii in enumerate(inds):
        cof = [det3([[I3[r][c] for c in jj] for r in ii]) for jj in inds]
        checked_eq(bminors[a],sum((cof[j]*minors[j] for j in range(4)),ZERO),
                   "actual-current-minor-original-four",
                   currentMinor=a, coefficients=tuple(pid(x) for x in cof))
    Delta = b[0]*b[2]-b[1]*b[1]
    SN = b[0]*b[3]-b[1]*b[2]
    PN = b[1]*b[3]-b[2]*b[2]
    recnum = [Delta*b[r+2]-SN*b[r+1]+PN*b[r] for r in range(4)]
    checked_eq(recnum[0],ZERO,"literal-first-recurrence")
    checked_eq(recnum[1],ZERO,"literal-second-recurrence")
    checked_eq(recnum[2],bminors[0],"third-recurrence-original-minor")
    checked_eq(recnum[3],bminors[1],"fourth-recurrence-original-minor")
    k = [K[5][r] for r in range(6)]
    h = [K[4][r] for r in range(6)]
    aw,bw = 12-6*W-2*W**2,W*(W-2)*(W+6)
    checked_eq(k[3],W*bw,"actual-k3")
    checked_eq(k[2],W*aw,"actual-k2")
    checked_eq(k[4],ZERO,"actual-k4")
    checked_eq(k[5],ZERO,"actual-k5")
    checked_eq(h[4],-2*k[3],"actual-h4")
    checked_eq(h[5],ZERO,"actual-h5")
    checked_eq(sum((b[r]*k[r] for r in range(6)),ZERO),ZERO,"actual-B-k")
    checked_eq(sum((b[r]*h[r] for r in range(6)),ZERO),ZERO,"actual-B-h")
    K0n = Delta**2*k[0]-PN*Delta*k[2]-SN*PN*k[3]
    K1n = Delta**2*k[1]+SN*Delta*k[2]+(SN**2-PN*Delta)*k[3]
    H0n = (Delta**3*h[0]-PN*Delta**2*h[2]-SN*PN*Delta*h[3]
           -PN*(SN**2-PN*Delta)*h[4])
    H1n = (Delta**3*h[1]+SN*Delta**2*h[2]
           +(SN**2-PN*Delta)*Delta*h[3]
           +(SN**3-2*SN*PN*Delta)*h[4])
    Qc = [PN,-SN,Delta]
    Qk = [Delta*k[2]+SN*k[3],Delta*k[3]]
    Qh = [Delta**2*h[2]+SN*Delta*h[3]+(SN**2-PN*Delta)*h[4],
          Delta**2*h[3]+SN*Delta*h[4],Delta**2*h[4]]
    check_tpoly(tpoly_scale(k[:4],Delta**2),
                tpoly_add(tpoly_mul(Qc,Qk),[K0n,K1n]),"true-k-short-division")
    check_tpoly(tpoly_scale(h[:5],Delta**3),
                tpoly_add(tpoly_mul(Qc,Qh),[H0n,H1n]),"true-h-short-division")
    Kn = b[2]*K1n+b[1]*K0n
    Hn = b[2]*H1n+b[1]*H0n
    D = Delta*Kn
    L = 2*k[3]*D
    G = [Hn*k[r]-D*h[r] for r in range(5)]
    checked_eq(G[4],L,"true-monic-quartic-numerator")
    A = bw*D
    R = (6*aw-2*NU*bw)*D-3*bw*Hn
    N = [A*v[r]+R*u[r] for r in range(6)]
    rhoN = R-NU*A
    U = [
        L*N[3]+G[3]*N[2]+G[2]*N[1]+G[1]*N[0],
        L*N[2]+G[3]*N[1]+G[2]*N[0],
        L*N[1]+G[3]*N[0],
        L*N[0]
    ]
    C0n = Delta**2*U[0]-PN*Delta*U[2]-SN*PN*U[3]
    C1n = Delta**2*U[1]+SN*Delta*U[2]+(SN**2-PN*Delta)*U[3]
    QC = [Delta*U[2]+SN*U[3],Delta*U[3]]
    check_tpoly(tpoly_scale(U,Delta**2),
                tpoly_add(tpoly_mul(Qc,QC),[C0n,C1n]),
                "true-C4-short-division")
    Bden = L*A*Delta**2
    NK = sum((G[r]*u[r+1] for r in range(5)),ZERO)
    NQ = Delta*C0n**2+SN*C0n*C1n+PN*C1n**2
    raw = minors+[NK,NQ]
    require(len(raw)==6,"all six original rows formed")
    record("entire_raw_input", order=tuple(PARAMETERS["rawOrder"]),
           original=tuple(pid(x) for x in raw),
           trueMomentDenominators=(pid(L),pid(Delta*Bden**2)),
           numeratorDefinitions={
               "Delta":pid(Delta),"SN":pid(SN),"PN":pid(PN),
               "Knum":pid(Kn),"Hnum":pid(Hn),"D":pid(D),"L":pid(L),
               "A":pid(A),"R":pid(R),"N":tuple(pid(x) for x in N),
               "G":tuple(pid(x) for x in G),"U":tuple(pid(x) for x in U),
               "C0hat":pid(C0n),"C1hat":pid(C1n),"B":pid(Bden)
           })
    emit("ALL_SIX_ORIGINAL_ROWS_FORMED",
         rows=[profile(p) for p in raw], checks=STATE["checks"])
    HN = determinant([[N[r+c] for c in range(3)] for r in range(3)],
                     "true-rest-moment-Hankel")
    GP = [pc(i)*G[i] for i in range(1,5)]
    DG = determinant(sylvester(G,GP),"true-quartic-discriminant-resultant")
    RGK = determinant(sylvester(G,k[:4]),"all-four-true-k-values-resultant")
    supports = [W,bw,Delta,Kn,rhoN,C1n,SN**2-4*PN*Delta,HN,DG,RGK]
    require(len(supports)==10,"all ten support factors")
    record("entire_actual_support_input",
           order=tuple(PARAMETERS["supportOrder"]),
           factors=tuple(pid(p) for p in supports),
           scalingDenominators=(pid(A**3),pid(L**7),pid(L**3)),
           oldPaidLabels=(
               "marked-w","marked-bw","actual-DeltaB/d1^2",
               "eta_k-times-Delta^3","rho_star-minus-nu",
               "C1-times-B","Q-root-difference-square",
               "product-c_j-times-rest-Vandermonde-square",
               "all-four-position-Vandermonde-square",
               "product-actual-U_j/Gamma_j"))
    emit("ALL_TEN_TRUE_SUPPORT_FACTORS_FORMED",
         factors=[profile(p) for p in supports], checks=STATE["checks"])
    return raw,supports,L,Delta*Bden**2


def expr_power(a, n):
    z = E1
    b = a
    k = n
    while k:
        if k & 1:
            z = emul(z,b)
        k >>= 1
        if k:
            b = emul(b,b)
    return z


def cp_poly(p, basis, label):
    r, err, rec = nf_poly(p,basis,label)
    x = epoly(p)
    record("certified_actual_polynomial", actualExpression=x,
           actualPolynomial=pid(p), normalPolynomial=pid(r),
           errorTags=tuple(err), normalFormRecord=rec)
    return {"x":x,"p":r,"err":tuple(err)}


def cp_mul(a,b,basis,label):
    p = a["p"]*b["p"]
    r,red,rec = nf_poly(p,basis,label)
    x = emul(a["x"],b["x"])
    # Actual left expression, not its canonical representative, multiplies errB.
    err = tadd(tadd(tscale(b["err"],a["x"]),
                    tscale(a["err"],epoly(b["p"]))),red)
    record("certified_actual_product",
           actualLeft=a["x"],actualRight=b["x"],actualOutput=x,
           normalLeft=pid(a["p"]),normalRight=pid(b["p"]),
           normalProduct=pid(p),normalOutput=pid(r),
           leftError=tuple(a["err"]),rightError=tuple(b["err"]),
           divisionError=tuple(red),outputError=tuple(err),
           normalFormRecord=rec,
           identity="xL*xR-rOut=xL*(xR-rR)+rR*(xL-rL)+(rL*rR-rOut)")
    return {"x":x,"p":r,"err":tuple(err)}


def cp_power(a,n,basis):
    result = cp_poly(ONE,basis,"power-unit")
    base = a
    re,be,k = 0,1,n
    steps = []
    while k:
        if k & 1:
            result = cp_mul(result,base,basis,"target-power-product")
            steps.append(("multiply",re,be,re+be,result["x"]))
            re += be
        k >>= 1
        if k:
            base = cp_mul(base,base,basis,"target-power-square")
            steps.append(("square",be,be,2*be,base["x"]))
            be *= 2
    require(re==n,"target exponent exactly fixed")
    require(result["x"]==expr_power(a["x"],n),
            "target actual-expression identity")
    record("fixed_binary_power",baseActual=a["x"],exponent=n,
           actualTarget=result["x"],normalTarget=pid(result["p"]),
           errorTags=tuple(result["err"]),steps=tuple(steps))
    return result


def vec(p,mons,index):
    out = [QZERO]*len(mons)
    for m,c in p.to_dict().items():
        require(m in index,"canonical monomial belongs to full AH basis")
        out[index[m]]=c
    return out


def vpoly(v,mons):
    return CTX.from_dict({m:c for m,c in zip(mons,v) if c})


def qstr(v):
    return tuple(str(x) for x in v)


def combine_columns(coeff,columns,d):
    out = [QZERO]*d
    for a,col in zip(coeff,columns):
        if a:
            out=[x+a*y for x,y in zip(out,col)]
    return out


def span_tags(coeff,column_tags):
    out=T0
    for a,t in zip(coeff,column_tags):
        if a:
            out=tadd(out,tscale(t,epoly(pc(a))))
    return out


def span_project(v,pivots,count):
    r=list(v)
    co=[QZERO]*count
    for p in sorted(pivots):
        z=r[p]
        if z:
            row=pivots[p]
            r=[x-z*y for x,y in zip(r,row["v"])]
            co=[x+z*y for x,y in zip(co,row["c"])]
    return r,co


def full_span(columns):
    d=len(columns[0]) if columns else 0
    count=len(columns)
    pivots={}
    for j,col in enumerate(columns):
        r,used=span_project(col,pivots,count)
        e=[QZERO]*count
        e[j]=QONE
        c=[x-y for x,y in zip(e,used)]
        p=next((i for i,x in enumerate(r) if x),None)
        if p is not None:
            z=r[p]
            r=[x/z for x in r]
            c=[x/z for x in c]
            require(p not in pivots,"new exact QQ pivot")
            require(combine_columns(c,columns,d)==r,
                    "actual full-column pivot combination")
            pivots[p]={"v":tuple(r),"c":tuple(c)}
        record("fixed_QQ_column_scan",index=j,pivot=p,
               residual=qstr(r),originalColumnCombination=qstr(c))
    for j,col in enumerate(columns):
        rem,c=span_project(col,pivots,count)
        require(not any(rem),"all columns retained in completed span")
        require(combine_columns(c,columns,d)==list(col),
                "all full-column return identities")
    record("full_QQ_column_span",dimension=d,columns=count,
           pivots=tuple((p,qstr(pivots[p]["v"]),qstr(pivots[p]["c"]))
                        for p in sorted(pivots)))
    return pivots


def qmm(a,b):
    if not a:
        return []
    n=len(a)
    return [[sum((a[i][k]*b[k][j] for k in range(n)),QZERO)
             for j in range(n)] for i in range(n)]


def residual_quotient(basis,mons,index,pivots,columns,column_tags):
    d=len(mons)
    free=[i for i in range(d) if i not in pivots]
    matrices=[]
    matrix_records=[]
    for name,variable in (("w",W),("nu",NU)):
        cols=[]
        for j in free:
            actual=variable*mono(mons[j])
            rp,red,nfrec=nf_poly(actual,basis,"quotient-"+name+"-column")
            rv=vec(rp,mons,index)
            rem,coeff=span_project(rv,pivots,len(columns))
            rebuild=combine_columns(coeff,columns,d)
            require([x-y for x,y in zip(rv,rebuild)]==rem,
                    "full quotient projection equality")
            tags=tadd(red,span_tags(coeff,column_tags))
            reduced=vpoly(rem,mons)
            checked_eq(rp-reduced,
                       sum((pc(a)*vpoly(v,mons) for a,v in zip(coeff,columns)),ZERO),
                       "quotient-actual-span-polynomial")
            rr=record("quotient_multiplication_column",
                      variable=name,basisMonomial=mons[j],
                      actualPolynomial=pid(actual),
                      quotientRepresentative=pid(reduced),
                      originalSixTags=tuple(tags),normalFormRecord=nfrec,
                      spanCoefficients=qstr(coeff))
            matrix_records.append(rr)
            cols.append([rem[i] for i in free])
        matrices.append([list(row) for row in zip(*cols)] if cols else [])
        # Verify the completed span is an ideal, including all nil directions.
        for p in sorted(pivots):
            actual=variable*vpoly(pivots[p]["v"],mons)
            rp,red,nfrec=nf_poly(actual,basis,"ideal-stability-"+name)
            rem,coeff=span_project(vec(rp,mons,index),pivots,len(columns))
            require(not any(rem),"completed column span is an ideal")
            record("full_span_ideal_stability",variable=name,pivot=p,
                   actualPolynomial=pid(actual),normalFormRecord=nfrec,
                   normalError=tuple(red),spanCoefficients=qstr(coeff),
                   originalSixTags=tuple(tadd(red,span_tags(coeff,column_tags))))
    require(qmm(matrices[0],matrices[1])==qmm(matrices[1],matrices[0]),
            "entire quotient multiplication matrices commute")
    e=[QZERO]*d
    if d:
        e[index[(0,0)]]=QONE
    one_rem,_=span_project(e,pivots,len(columns))
    if free:
        require(any(one_rem),"nonzero quotient has its true unit")
    data={"dimension":len(free),"basisMonomials":tuple(mons[i] for i in free),
          "unit":qstr([one_rem[i] for i in free]),
          "multiplicationW":tuple(qstr(row) for row in matrices[0]),
          "multiplicationNu":tuple(qstr(row) for row in matrices[1]),
          "columnRecords":tuple(matrix_records)}
    record("entire_residual_quotient_algebra",**data)
    return data


def certificate_hash(terminal):
    cert={
        "parameters":PARAMETERS,"proofPins":PROOF_PINS,
        "polynomialLeaves":POLY_ENCODINGS,
        "polynomialLeafSHA256":POLY_DIGESTS,
        "coefficientDAG":EXPRS,"ordinaryRecords":RECORDS,
        "terminal":terminal
    }
    encoder=json.JSONEncoder(sort_keys=True,separators=(",",":"))
    dig=hashlib.sha256()
    size=0
    for part in encoder.iterencode(cert):
        guard()
        b=part.encode("utf-8")
        dig.update(b)
        size+=len(b)
    return size,dig.hexdigest()


def finish(terminal):
    for j,node in enumerate(EXPRS):
        require(node[0] in ("QQ_polynomial","add","multiply"),
                "fixed coefficient-DAG node type")
        if node[0]=="QQ_polynomial":
            require(len(node)==2 and 0<=node[1]<len(POLYS),
                    "actual polynomial leaf is bound")
        else:
            require(len(node)==3 and 0<=node[1]<j and 0<=node[2]<j,
                    "all actual coefficient operands precede their node")
    require(all(0<=x<len(EXPRS) for x in terminal["originalSixCofactors"]),
            "all six terminal coefficient nodes are bound")
    record("terminal_actual_source_binding",
           rawPolynomials=tuple(terminal["rawPolynomialIds"]),
           actualTargetExpression=terminal["actualTargetExpression"],
           originalSixCofactors=tuple(terminal["originalSixCofactors"]),
           originalSixMeaning=tuple(PARAMETERS["rawOrder"]),
           numeratorDenominatorParents=tuple(terminal["actualMomentDenominators"]),
           pureParentCofactors=tuple(terminal["pureParentCofactors"]),
           targetMember=terminal["targetMember"],
           canonicalRemainder=terminal["remainderPolynomial"],
           finalExpandedTarget=False,
           semanticScope="finite ordinary DAG; every QQ normal-form and span edge checked")
    size,sha=certificate_hash(terminal)
    emit("FINAL",
         targetMember=terminal["targetMember"],
         target="actual S^48",AHDimension=terminal["AHDimension"],
         fullColumnCount=terminal["fullColumnCount"],
         fullColumnScanCount=terminal["fullColumnScanCount"],
         spanRank=terminal["spanRank"],
         residualQuotientDimension=terminal["residualQuotientDimension"],
         zeroAHStructuralOne=terminal["zeroAHStructuralOne"],
         actualSupportLiteralZero=terminal["actualSupportLiteralZero"],
         exactChecks=STATE["checks"],ordinaryRecords=len(RECORDS),
         polynomialLeaves=len(POLYS),coefficientDAGNodes=len(EXPRS),
         coefficientPayloadExported=False,expandedFinalTarget=False,
         finiteOrdinaryDAGComplete=True,allSixOriginalLabelsBound=True,
         allActualDenominatorsBound=True,resourceTail=False,
         ramCertificateBytes=size,ramCertificateSHA256=sha,
         syntacticallyNonzeroOriginalTagNodes=[
             i for i,e in enumerate(terminal["originalSixCofactors"]) if e!=E0])
    signal.setitimer(signal.ITIMER_REAL,0.0)


def main():
    emit("START",parameters=PARAMETERS,proofPins=PROOF_PINS)
    raw,supports,denK,denQ=original_inputs()
    source_ids=tuple(pid(p) for p in raw)
    actualS=E1
    for p in supports:
        actualS=emul(actualS,epoly(p))
    actualTarget=expr_power(actualS,48)
    record("fixed_true_support_product",
           factors=tuple(epoly(p) for p in supports),
           actualSupportExpression=actualS,
           actualTargetExpression=actualTarget,exponent=48)
    basis=whole_groebner(raw)
    mons=standard_monomials(basis)
    d=len(mons)
    emit("ENTIRE_AH_ALGEBRA",dimension=d,basisRows=len(basis),
         standardMonomials=[list(m) for m in mons],checks=STATE["checks"])
    if d==0:
        r,unit_tags,unit_rec=nf_poly(ONE,basis,"independent-zero-AH-original-one")
        require(not r,"zero AH returns original literal one")
        record("zero_AH_structural_original_one",
               actualOne=pid(ONE),originalFourTags=tuple(unit_tags),
               independentNormalFormRecord=unit_rec)
        # The independent original 1 certificate is multiplied by the TRUE
        # support expression. Canonical S=0 is never called an original unit.
        tags=tscale(unit_tags,actualTarget)
        record("zero_AH_true_target_positive_multiply",
               independentOneRecord=unit_rec,
               independentOneTags=tuple(unit_tags),
               actualTargetExpression=actualTarget,
               targetTags=tuple(tags),
               identity="actual target times the original structural 1 certificate")
        parent=list(tags)
        parent[4]=emul(parent[4],epoly(denK))
        parent[5]=emul(parent[5],epoly(denQ))
        terminal={
            "rawPolynomialIds":source_ids,"actualTargetExpression":actualTarget,
            "actualSupportExpression":actualS,"originalSixCofactors":tuple(tags),
            "actualMomentDenominators":(pid(denK),pid(denQ)),
            "pureParentCofactors":tuple(parent),"targetMember":True,
            "AHDimension":0,"fullColumnCount":0,"fullColumnScanCount":0,
            "spanRank":0,"residualQuotientDimension":0,
            "zeroAHStructuralOne":True,"zeroAHOneRecord":unit_rec,
            "actualSupportLiteralZero":any(not p for p in supports),
            "remainderPolynomial":pid(ZERO),
        }
        emit("ENTIRE_TWO_TIMES_ZERO_COLUMNS",columns=0,complete=True)
        finish(terminal)
        return
    index={m:i for i,m in enumerate(mons)}
    erows=[]
    for i in (4,5):
        rp,red,rec=nf_poly(raw[i],basis,"true-row-"+str(i))
        tags=tsub(tunit(i),red)
        record("true_row_normal_form",rawSource=i,actualRaw=pid(raw[i]),
               canonicalRow=pid(rp),originalSixTags=tuple(tags),
               normalFormRecord=rec)
        erows.append((rp,tags))
    colpolys=[]
    coltags=[]
    for row,(rp,tags) in enumerate(erows):
        for m in mons:
            mm=mono(m)
            p=mm*rp
            rr,red,rec=nf_poly(p,basis,"entire-moment-multiplication-column")
            tt=tsub(tscale(tags,epoly(mm)),red)
            colpolys.append(rr)
            coltags.append(tuple(tt))
            record("entire_true_moment_column",row=row,monomial=m,
                   actualProduct=pid(p),normalPolynomial=pid(rr),
                   originalSixTags=tuple(tt),normalFormRecord=rec)
    require(len(colpolys)==2*d,"all two-times-d columns formed before elimination")
    columns=[vec(p,mons,index) for p in colpolys]
    emit("ALL_TRUE_MOMENT_COLUMNS_FORMED",AHDimension=d,columns=len(columns),
         maximumColumns=96,checks=STATE["checks"])
    pivots=full_span(columns)
    emit("ALL_TRUE_MOMENT_COLUMNS_SCANNED",columns=len(columns),
         rank=len(pivots),necessaryQuotientDimension=d-len(pivots),
         checks=STATE["checks"])
    cps=cp_poly(ONE,basis,"support-initial-unit")
    for i,p in enumerate(supports):
        cp=cp_poly(p,basis,"true-support-factor-"+str(i))
        cps=cp_mul(cps,cp,basis,"true-support-product")
    require(cps["x"]==actualS,"support DAG is actual ten-factor product")
    target=cp_power(cps,48,basis)
    require(target["x"]==actualTarget,"terminal target is true S^48")
    tv=vec(target["p"],mons,index)
    residual,coeff=span_project(tv,pivots,len(columns))
    returned=combine_columns(coeff,columns,d)
    require([x-y for x,y in zip(tv,returned)]==residual,
            "one target complete exact QQ column return")
    remp=vpoly(residual,mons)
    checked_eq(target["p"]-remp,
               sum((pc(a)*p for a,p in zip(coeff,colpolys)),ZERO),
               "fixed-target-polynomial-span-return")
    tags=tadd(target["err"],span_tags(coeff,coltags))
    member=not any(residual)
    record("unique_fixed_target_return",
           actualTargetExpression=actualTarget,
           canonicalTarget=pid(target["p"]),canonicalRemainder=pid(remp),
           actualTargetError=tuple(target["err"]),
           fullColumnCoefficients=qstr(coeff),
           originalSixCofactors=tuple(tags),member=member,
           identity="actual S^48 = canonical remainder + six original rows times these DAG cofactors")
    quotient=residual_quotient(basis,mons,index,pivots,columns,coltags)
    parent=list(tags)
    # Multiply TRUE polynomial denominators, never their normal forms.
    parent[4]=emul(parent[4],epoly(denK))
    parent[5]=emul(parent[5],epoly(denQ))
    terminal={
        "rawPolynomialIds":source_ids,"actualTargetExpression":actualTarget,
        "actualSupportExpression":actualS,"originalSixCofactors":tuple(tags),
        "actualMomentDenominators":(pid(denK),pid(denQ)),
        "pureParentCofactors":tuple(parent),"targetMember":member,
        "AHDimension":d,"fullColumnCount":2*d,"fullColumnScanCount":2*d,
        "spanRank":len(pivots),"residualQuotientDimension":quotient["dimension"],
        "zeroAHStructuralOne":False,
        "actualSupportLiteralZero":any(not p for p in supports),
        "remainderPolynomial":pid(remp),"fullQuotient":quotient
    }
    emit("UNIQUE_TARGET_COMPLETE",member=member,
         remainder=profile(remp),checks=STATE["checks"])
    finish(terminal)


if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        signal.setitimer(signal.ITIMER_REAL,0.0)
        failure={"stage":"FAILED","lastCompletedStage":STATE["stage"],
                 "elapsed":time.monotonic()-RUN_T0,
                 "errorType":type(exc).__name__,"error":str(exc)[:1200],
                 "checks":STATE["checks"],"resourceTail":True,
                 "noRestart":True,"noAlternateTarget":True}
        line=json.dumps(failure,sort_keys=True,separators=(",",":"))+"\n"
        if STATE["stdoutBytes"]+len(line.encode("utf-8"))<=STDOUT_LIMIT:
            print(line,end="",flush=True)
        print(type(exc).__name__+": "+str(exc)[:1200],file=sys.stderr,flush=True)
        raise
