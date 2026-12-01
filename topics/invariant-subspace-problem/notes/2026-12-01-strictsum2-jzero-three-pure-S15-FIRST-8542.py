#!/usr/bin/env python3
"""ONE FIRST: strict sum-two, exact p=0/RNC-head/J0=0, three pure rows.

This source has fixed internal parameters and does not read stdin.
No exploratory branch, factorization, prime search, restart, or alternate target.
All coefficient payloads stay in RAM; stdout contains bounded summaries/hashes.
The physical unquotiented transport is the pinned pure proof, not a claim that
this scalar program re-expands all K/Gamma/scale coordinates.
"""
import time
RUN_T0 = time.monotonic()

import sys
import signal
import resource
import json
import hashlib
import math
from itertools import permutations
from fractions import Fraction

SECONDS = 120.0
MEMORY_BYTES = 1024 * 1024 * 1024
STDOUT_LIMIT = 65536
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def timeout_handler(_signum, _frame):
    raise TimeoutError("absolute single-FIRST 120 second budget")


signal.signal(signal.SIGALRM, timeout_handler)
_old_soft, _old_hard = resource.getrlimit(resource.RLIMIT_AS)
_new_hard = MEMORY_BYTES if _old_hard == resource.RLIM_INFINITY else min(
    MEMORY_BYTES, _old_hard
)
resource.setrlimit(resource.RLIMIT_AS, (_new_hard, _new_hard))
signal.setitimer(
    signal.ITIMER_REAL, max(0.001, SECONDS - (time.monotonic() - RUN_T0))
)

FIXED_PARAMETERS = {
    "version": "strictsum2-J0-three-pure-rows-S15-FIRST-v2-correct-ME",
    "coefficientRing": "QQ[omega]",
    "secondFormalVariable": "A",
    "rawOrder": ["R16", "D14", "N34"],
    "rawDegrees": [16, 14, 34],
    "target": "literal S^15",
    "supportOrder": [
        "omega", "lambda", "v", "1+2omega", "Psi", "Theta",
        "12omega^2-4omega+11", "ell1", "ell0", "rho_ell"
    ],
    "supportDegree": 36,
    "power": 15,
    "targetDegree": 540,
    "seconds": 120,
    "memoryBytes": MEMORY_BYTES,
    "outerSeconds": 135,
    "stdin": "not read; all parameters fixed in this source",
    "scope": "strictsum2, complement Ui=2m, exact p=0, ten RNC heads=0, J0=0",
    "excludedOldEntrypoints": [
        "3897/general-six", "3971", "4049/S960", "4123/wholeQQn-PID",
        "4075/three-plus-two", "all other resource-frozen tails"
    ],
}
PROOF_PINS = {
    "wholeFandGram": "22c5227142df52c9fcbc4f4a33543fd3d60211be",
    "firstQuadraticExcluded": "0a283dda7008e5149306f95cbdf2f54d58fa7af2",
    "ThetaWholeUnit": "5e47c568b98f21fbf922ebbc3ac7b07813ea28b2",
    "C0AndTrueMean": "70b1a6712dddef87b01d4474dfe2e022d95f6750",
    "linearHeadAndThreePureRows": "22bf413d87b5c8e25e4c3e1b4f94d49d19c4a45e",
}
STATE = {"checks": 0, "stdoutBytes": 0, "events": 0, "certRecords": 0}
CERT = hashlib.sha256()
CERT_BYTES = 0


def guard():
    if time.monotonic() - RUN_T0 >= SECONDS:
        raise TimeoutError("absolute single-FIRST 120 second budget")


def emit(stage, **fields):
    guard()
    item = {"stage": stage, "elapsed": time.monotonic() - RUN_T0, **fields}
    line = json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n"
    raw = line.encode("utf-8")
    if STATE["stdoutBytes"] + len(raw) > STDOUT_LIMIT:
        raise RuntimeError("fixed stdout summary budget exceeded")
    STATE["stdoutBytes"] += len(raw)
    STATE["events"] += 1
    sys.stdout.write(line)
    sys.stdout.flush()


def framed_bytes(hasher, value):
    raw = value.encode("ascii")
    prefix = str(len(raw)).encode("ascii") + b":"
    hasher.update(prefix)
    hasher.update(raw)
    return len(prefix) + len(raw)


def hash_poly_into(hasher, poly):
    count = framed_bytes(hasher, "poly")
    count += framed_bytes(hasher, str(len(poly)))
    for value in poly:
        count += framed_bytes(hasher, str(value.numerator))
        count += framed_bytes(hasher, str(value.denominator))
    return count


def hash_biv_into(hasher, poly):
    count = framed_bytes(hasher, "A-coefficients")
    count += framed_bytes(hasher, str(len(poly)))
    for value in poly:
        count += hash_poly_into(hasher, value)
    return count


def record_poly(label, poly):
    global CERT_BYTES
    CERT_BYTES += framed_bytes(CERT, label)
    CERT_BYTES += hash_poly_into(CERT, poly)
    STATE["certRecords"] += 1


def record_biv(label, poly):
    global CERT_BYTES
    CERT_BYTES += framed_bytes(CERT, label)
    CERT_BYTES += hash_biv_into(CERT, poly)
    STATE["certRecords"] += 1


def profile(poly):
    h = hashlib.sha256()
    size = hash_poly_into(h, poly)
    return {
        "degree": len(poly) - 1,
        "terms": sum(bool(c) for c in poly),
        "sha256": h.hexdigest(),
        "canonicalBytes": size,
        "maxNumeratorBits": max((abs(c.numerator).bit_length() for c in poly), default=0),
        "maxDenominatorBits": max((c.denominator.bit_length() for c in poly), default=0),
    }


def check(label, condition):
    guard()
    STATE["checks"] += 1
    if not condition:
        raise AssertionError(label)


def ptrim(values):
    values = list(values)
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


ZERO = ()
ONE = (Fraction(1),)
W = (Fraction(0), Fraction(1))


def pc(value):
    value = Fraction(value)
    return (value,) if value else ZERO


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim(
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(n)
    )


def pneg(a):
    return tuple(-c for c in a)


def psub(a, b):
    return padd(a, pneg(b))


def pscale(a, scalar):
    scalar = Fraction(scalar)
    if not scalar or not a:
        return ZERO
    return ptrim(c * scalar for c in a)


def pmul(a, b):
    if not a or not b:
        return ZERO
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if i % 16 == 0:
            guard()
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return ptrim(out)


def ppow(a, exponent):
    if exponent < 0:
        raise ValueError("negative polynomial exponent")
    out = ONE
    base = a
    k = exponent
    while k:
        guard()
        if k & 1:
            out = pmul(out, base)
        k >>= 1
        if k:
            base = pmul(base, base)
    return out


def pmany(*items):
    out = ONE
    for item in items:
        out = pmul(out, item)
    return out


def psum(items):
    out = ZERO
    for item in items:
        out = padd(out, item)
    return out


def pdivmod(dividend, divisor):
    if not divisor:
        raise ZeroDivisionError("zero polynomial divisor")
    if len(dividend) < len(divisor):
        return ZERO, dividend
    rem = list(dividend)
    quot = [Fraction(0)] * (len(dividend) - len(divisor) + 1)
    while rem and len(rem) >= len(divisor):
        guard()
        shift = len(rem) - len(divisor)
        coefficient = rem[-1] / divisor[-1]
        quot[shift] += coefficient
        for j, value in enumerate(divisor):
            rem[shift + j] -= coefficient * value
        while rem and rem[-1] == 0:
            rem.pop()
    return ptrim(quot), tuple(rem)


def btrim(values):
    values = list(values)
    while values and not values[-1]:
        values.pop()
    return tuple(values)


BZ = ()
BO = (ONE,)
BA = (ZERO, ONE)


def bc(poly):
    return (poly,) if poly else BZ


def badd(a, b):
    n = max(len(a), len(b))
    return btrim(padd(
        a[i] if i < len(a) else ZERO,
        b[i] if i < len(b) else ZERO
    ) for i in range(n))


def bneg(a):
    return tuple(pneg(c) for c in a)


def bsub(a, b):
    return badd(a, bneg(b))


def bmul(a, b):
    if not a or not b:
        return BZ
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = padd(out[i + j], pmul(x, y))
    return btrim(out)


def bscale(a, scalar):
    return btrim(pmul(c, scalar) for c in a)


def bpow(a, exponent):
    out = BO
    base = a
    k = exponent
    while k:
        if k & 1:
            out = bmul(out, base)
        k >>= 1
        if k:
            base = bmul(base, base)
    return out


def bsum(items):
    out = BZ
    for item in items:
        out = badd(out, item)
    return out


def bcoeff(a, index):
    return a[index] if index < len(a) else ZERO


def pdet(matrix):
    n = len(matrix)
    if n == 0:
        return ONE
    out = ZERO
    for perm in permutations(range(n)):
        inversions = sum(
            perm[i] > perm[j] for i in range(n) for j in range(i + 1, n)
        )
        term = pmany(*(matrix[i][perm[i]] for i in range(n)))
        out = psub(out, term) if inversions & 1 else padd(out, term)
    return out


def adj_first_column(matrix):
    n = len(matrix)
    out = []
    for j in range(n):
        minor = [
            [matrix[r][c] for c in range(n) if c != j]
            for r in range(1, n)
        ]
        value = pdet(minor)
        out.append(pneg(value) if j & 1 else value)
    return tuple(out)


def xgcd(a, b, label):
    r0, r1 = a, b
    s0, s1 = ONE, ZERO
    t0, t1 = ZERO, ONE
    step = 0
    while r1:
        guard()
        quotient, remainder = pdivmod(r0, r1)
        s2 = psub(s0, pmul(quotient, s1))
        t2 = psub(t0, pmul(quotient, t1))
        check(label + ":division", r0 == padd(pmul(quotient, r1), remainder))
        check(label + ":local-cofactor", remainder == padd(pmul(s2, a), pmul(t2, b)))
        record_poly(label + ":q:" + str(step), quotient)
        record_poly(label + ":r:" + str(step), remainder)
        record_poly(label + ":s:" + str(step), s2)
        record_poly(label + ":t:" + str(step), t2)
        r0, r1 = r1, remainder
        s0, s1 = s1, s2
        t0, t1 = t1, t2
        step += 1
    if not r0:
        return ZERO, ZERO, ZERO, step
    inverse_lc = Fraction(1) / r0[-1]
    d = pscale(r0, inverse_lc)
    s = pscale(s0, inverse_lc)
    t = pscale(t0, inverse_lc)
    check(label + ":monic-cofactor", d == padd(pmul(s, a), pmul(t, b)))
    record_poly(label + ":monic-gcd", d)
    record_poly(label + ":left", s)
    record_poly(label + ":right", t)
    return d, s, t, step


def main():
    guard()
    parameter_sha = hashlib.sha256(json.dumps(
        {"parameters": FIXED_PARAMETERS, "proofPins": PROOF_PINS},
        sort_keys=True, separators=(",", ":")
    ).encode("utf-8")).hexdigest()
    emit("START", parameters=FIXED_PARAMETERS, proofPins=PROOF_PINS,
         parameterSHA256=parameter_sha)
    lmb = padd(ONE, W)
    v = psub(ONE, pscale(W, 2))
    v2, v4 = ppow(v, 2), ppow(v, 4)
    w2, w3, w4 = ppow(W, 2), ppow(W, 3), ppow(W, 4)
    l2 = ppow(lmb, 2)
    psi = psum([pscale(w2, 16), pscale(W, -8), pc(3)])
    theta = psum([pscale(w2, 16), pscale(W, -16), pc(3)])

    q2 = pmul(psi, theta)
    q1 = pscale(pmul(W, psub(pmul(psi, v), pscale(pmul(W, lmb), 4))), 8)
    q0 = pscale(pmul(w2, padd(pscale(l2, 2), psi)), 8)
    u2 = psum([pscale(w3, -512), pscale(w2, 320), pscale(W, -224), pc(24)])
    u1 = psum([
        pscale(w4, 64), pscale(w3, 64), pscale(w2, -4), pscale(W, -4), pc(27)
    ])
    u0 = psum([pscale(w4, 368), pscale(w3, -32), pscale(w2, 44), pscale(W, 12)])
    Q = btrim([q0, q1, q2])
    U = btrim([u0, u1, u2])

    ell1 = psub(pmul(q2, u1), pmul(u2, q1))
    ell0 = psub(pmul(q2, u0), pmul(u2, q0))
    ell2 = psub(pmul(q1, u0), pmul(q0, u1))
    L = btrim([ell0, ell1])

    Fnum = btrim([
        pmul(W, padd(pscale(v2, 3), pscale(l2, 8))),
        pscale(pmul(lmb, psi), -2),
    ])
    qe2_num = psum([
        ppow(psi, 2),
        pscale(pmul(W, psum([ONE, pscale(W, 12), pscale(w2, 8)])), 16),
        pscale(pmul(W, psi), -24),
    ])
    E = bsum([
        bscale(
            bmul(Fnum, badd(bc(W), bscale(BA, pc(2)))),
            pscale(pmul(W, v2), 96),
        ),
        bscale(bpow(BA, 2), pscale(pmany(W, lmb, v4), 1152)),
        bscale(BA, pscale(pmul(w2, v4), -576)),
        bc(pscale(pmul(w2, v4), 324)),
        bscale(bpow(BA, 2), pscale(pmany(lmb, v2, qe2_num), 12)),
        bscale(BA, pscale(pmany(
            W, lmb, v2, psum([pscale(psi, 5), pscale(W, -56), pscale(w2, -32)])
        ), 48)),
        bc(pscale(pmany(w2, lmb, v2, psub(pc(4), w2)), 192)),
    ])

    # These complete literal rows come from the corrected ten-entry trace proof.
    # The earlier unexecuted v1 mean expression is withdrawn.
    Ehat = btrim([
        ptrim(Fraction(c) for c in (0, 0, 91, 44, 124, 144)),
        ptrim(Fraction(c) for c in (0, 60, -244, 144, 192, -256)),
        ptrim(Fraction(c) for c in (9, -95, 312, -224, -384, 256)),
    ])
    VE = btrim([
        ptrim(Fraction(c) for c in (0, 0, 91, 4, 156)),
        ptrim(Fraction(c) for c in (0, 60, -268, 288, -32)),
        ptrim(Fraction(c) for c in (9, -104, 384, -448)),
    ])
    check("correct-mean-all-coefficients", E == bscale(Ehat, pscale(v2, 12)))
    check("correct-mean-leading-cancellation", VE == bsub(Ehat, bscale(Q, W)))

    Znum = badd(Fnum, bc(pscale(v2, 3)))
    Rnum = btrim([pscale(pmul(W, lmb), 4), psi])
    Hnum = btrim([
        psub(pscale(w2, 4), pscale(W, 14)),
        psub(pscale(W, 16), psi),
    ])
    product_left = badd(
        bscale(Fnum, pc(2)),
        bc(pscale(pmul(v2, padd(pc(3), pscale(W, 2))), 3))
    )
    product_right = badd(
        bscale(Fnum, pc(4)),
        bc(pscale(pmul(v2, padd(pc(9), pscale(W, 4))), 3))
    )
    Sstar = bsum([
        bscale(bpow(Znum, 2), pscale(pmul(w3, lmb), 64)),
        bscale(Znum, pscale(pmany(w4, lmb, v2), 96)),
        bc(pscale(pmany(w4, lmb, v4, padd(pscale(W, 4), ONE)), 72)),
        bscale(bmul(bmul(Rnum, product_left), product_right), pneg(w2)),
        bscale(bmul(bpow(Rnum, 2), Hnum), pscale(pmul(l2, v2), 3)),
    ])

    columns4 = (Q, bmul(BA, Q), U, bmul(BA, U))
    matrix4 = [[bcoeff(col, i) for col in columns4] for i in range(4)]
    R16 = pdet(matrix4)
    adj4 = adj_first_column(matrix4)
    R_Q = btrim([adj4[0], adj4[1]])
    R_U = btrim([adj4[2], adj4[3]])

    columns3 = (Q, U, E)
    matrix3 = [[bcoeff(col, i) for col in columns3] for i in range(3)]
    D14 = pdet(matrix3)
    adj3 = adj_first_column(matrix3)

    sj = [bcoeff(Sstar, i) for i in range(4)]
    ell1sq, ell1cube = ppow(ell1, 2), ppow(ell1, 3)
    ell0sq, ell0cube = ppow(ell0, 2), ppow(ell0, 3)
    N34 = psum([
        pmul(sj[0], ell1cube),
        pneg(pmany(sj[1], ell0, ell1sq)),
        pmany(sj[2], ell0sq, ell1),
        pneg(pmul(sj[3], ell0cube)),
    ])
    VS = btrim([
        psum([pmul(sj[1], ell1sq), pneg(pmany(sj[2], ell1, ell0)),
              pmul(sj[3], ell0sq)]),
        psub(pmul(sj[2], ell1sq), pmany(sj[3], ell1, ell0)),
        pmul(sj[3], ell1sq),
    ])

    # All three actual input polynomials exist before any gcd or target operation.
    RAW = (R16, D14, N34)
    expected_heads = (
        Fraction(2**25 * 3**2 * 5 * 7),
        Fraction(-(2**20 * 3 * 5 * 17)),
        Fraction(2**53 * 3**3 * 5 * 7 * 23),
    )
    for i, row in enumerate(RAW):
        check("raw-degree-" + str(i), len(row) - 1 == (16, 14, 34)[i])
        check("raw-head-" + str(i), row[-1] == expected_heads[i])
        check("raw-integer-" + str(i), all(c.denominator == 1 for c in row))
        record_poly("RAW:" + FIXED_PARAMETERS["rawOrder"][i], row)

    check("L-literal", L == bsub(bscale(U, q2), bscale(Q, u2)))
    check("R16-determinant-identity", R16 == psub(ppow(ell0, 2), pmul(ell1, ell2)))
    check("R16-actual-adjugate", bc(R16) == badd(bmul(R_Q, Q), bmul(R_U, U)))
    check("D14-actual-adjugate", bc(D14) == bsum(
        bscale(col, coef) for col, coef in zip(columns3, adj3)
    ))
    corrected_matrix3 = [
        [bcoeff(col, i) for col in (Q, U, VE)] for i in range(3)
    ]
    check("D14-degree-drop-literal-factor", D14 == pscale(
        pmul(v2, pdet(corrected_matrix3)), 12
    ))
    check("N34-positive-difference", bc(N34) == bsub(
        bscale(Sstar, ell1cube), bmul(L, VS)
    ))
    e2, e1 = bcoeff(E, 2), bcoeff(E, 1)
    m1 = psub(pmul(q2, e1), pmul(e2, q1))
    check("D14-signed-ordinary-bridge", bscale(E, pmul(ell1, q2)) == bsum([
        bc(pneg(pmul(q2, D14))), bscale(Q, pmul(ell1, e2)), bscale(L, m1)
    ]))
    check("R16-return-Q", bscale(Q, ell1sq) == badd(
        bc(pmul(q2, R16)),
        bmul(L, btrim([
            psub(pmul(q1, ell1), pmul(q2, ell0)), pmul(q2, ell1)
        ]))
    ))
    for label, value in (
        ("Q", Q), ("Ustar", U), ("Estar", E), ("Ehat", Ehat), ("VE", VE),
        ("Sstar", Sstar),
        ("R16-to-Q", R_Q), ("R16-to-Ustar", R_U), ("N34-VS", VS)
    ):
        record_biv(label, value)
    for i, value in enumerate(adj3):
        record_poly("D14-adj:" + str(i), value)

    rho_ell = psub(pscale(pmany(W, lmb, ell1), 4), pmul(psi, ell0))
    dt_numerator = psum([pscale(w2, 12), pscale(W, -4), pc(11)])
    supports = (
        W, lmb, v, padd(ONE, pscale(W, 2)), psi, theta,
        dt_numerator, ell1, ell0, rho_ell
    )
    S = pmany(*supports)
    check("support-degree", len(S) - 1 == 36)
    check("support-leading", S[-1] == Fraction(2**55 * 3 * 11 * 23))
    for name, value in zip(FIXED_PARAMETERS["supportOrder"], supports):
        record_poly("support:" + name, value)
    record_poly("support:S", S)
    emit("ALL_THREE_FORMED", rows=[profile(p) for p in RAW], support=profile(S),
         degreeChecks=True, allThreeBeforeGcd=True, ordinaryInputBridges=True)

    gcd_poly = ZERO
    tags = (ZERO, ZERO, ZERO)
    scans = []
    for i, row in enumerate(RAW):
        d, left, right, steps = xgcd(gcd_poly, row, "scan-" + str(i))
        updated = [pmul(left, tag) for tag in tags]
        updated[i] = padd(updated[i], right)
        tags = tuple(updated)
        gcd_poly = d
        check("all-raw-tags-after-scan-" + str(i), gcd_poly == psum(
            pmul(coef, raw) for coef, raw in zip(tags, RAW)
        ))
        for j, coef in enumerate(tags):
            record_poly("scan-" + str(i) + ":RAW-tag-" + str(j), coef)
        scans.append({"index": i, "degree": len(gcd_poly) - 1, "steps": steps})
        emit("GCD_SCAN", index=i, row=FIXED_PARAMETERS["rawOrder"][i],
             gcd=profile(gcd_poly), divisions=steps)

    check("nonzero-gcd", bool(gcd_poly))
    divisibility = []
    for i, row in enumerate(RAW):
        quotient, remainder = pdivmod(row, gcd_poly)
        check("allrows-divisibility-" + str(i), not remainder)
        check("allrows-literal-return-" + str(i), row == pmul(quotient, gcd_poly))
        record_poly("allrows:quotient-" + str(i), quotient)
        record_poly("allrows:remainder-" + str(i), remainder)
        divisibility.append(True)
    emit("ALL_ROWS_DIVIDED", flags=divisibility, fixedScans=len(scans))

    target = ppow(S, 15)
    check("literal-fixed-target-degree", len(target) - 1 == 540)
    target_q, target_rem = pdivmod(target, gcd_poly)
    target_tags = tuple(pmul(target_q, tag) for tag in tags)
    check("target-gcd-division", target == padd(pmul(target_q, gcd_poly), target_rem))
    check("target-three-raw-identity", psub(target, target_rem) == psum(
        pmul(coef, raw) for coef, raw in zip(target_tags, RAW)
    ))
    target_member = not target_rem
    record_poly("fixed-target:S^15", target)
    record_poly("fixed-target:quotient", target_q)
    record_poly("fixed-target:remainder", target_rem)
    for i, coef in enumerate(target_tags):
        record_poly("fixed-target:RAW-cofactor-" + str(i), coef)
    emit("FIXED_TARGET", target="literal S^15", member=target_member,
         targetProfile=profile(target), remainder=profile(target_rem))

    cr, cd, cn = target_tags
    # Expanded actual return to the four integer parent rows, including all signs.
    four_tags = (
        bsum([bscale(R_Q, cr), bc(pmul(cd, adj3[0])),
              bscale(VS, pmul(cn, u2))]),
        bsum([bscale(R_U, cr), bc(pmul(cd, adj3[1])),
              bscale(VS, pneg(pmul(cn, q2)))]),
        bc(pmul(cd, adj3[2])),
        bc(pmul(cn, ell1cube)),
    )
    parent_rows = (Q, U, E, Sstar)
    returned = bsum(bmul(c, p) for c, p in zip(four_tags, parent_rows))
    check("actual-four-parent-rows", returned == bc(psub(target, target_rem)))
    for i, coef in enumerate(four_tags):
        record_biv("actual-parent-cofactor-" + str(i), coef)

    denominator = 1
    for poly in target_tags:
        for coefficient in poly:
            denominator = math.lcm(denominator, coefficient.denominator)
    for biv in four_tags:
        for poly in biv:
            for coefficient in poly:
                denominator = math.lcm(denominator, coefficient.denominator)
    integer_raw_tags = tuple(pscale(c, denominator) for c in target_tags)
    integer_four_tags = tuple(bscale(c, pc(denominator)) for c in four_tags)
    check("all-integer-raw-cofactors", all(
        value.denominator == 1 for poly in integer_raw_tags for value in poly
    ))
    check("all-integer-parent-cofactors", all(
        value.denominator == 1
        for biv in integer_four_tags for poly in biv for value in poly
    ))
    scaled_left = pscale(psub(target, target_rem), denominator)
    check("integer-left-coefficients", all(c.denominator == 1 for c in scaled_left))
    check("integer-three-source-identity", scaled_left == psum(
        pmul(c, p) for c, p in zip(integer_raw_tags, RAW)
    ))
    check("integer-four-parent-identity", bc(scaled_left) == bsum(
        bmul(c, p) for c, p in zip(integer_four_tags, parent_rows)
    ))
    record_poly("actual-common-QQ-denominator", pc(denominator))
    for i, coef in enumerate(integer_raw_tags):
        record_poly("integer-RAW-cofactor-" + str(i), coef)
    for i, coef in enumerate(integer_four_tags):
        record_biv("integer-parent-cofactor-" + str(i), coef)
    emit("ORDINARY_RETURN", allThreeRaw=True, allFourParentRows=True,
         integerDenominator=profile(pc(denominator)),
         coefficientsStored="RAM only; no coefficient payload written")

    emit("FINAL", sourceVersion=FIXED_PARAMETERS["version"], scans=scans,
         allRowsDivisible=True, target="literal S^15",
         targetMember=target_member,
         entireOriginalJ0FaceExcludedByPinnedPureTransport=target_member,
         retainedNecessaryQuotient=not target_member,
         gcd=profile(gcd_poly), resourceTail=False,
         checks=STATE["checks"], certificateRecords=STATE["certRecords"],
         certificateBytes=CERT_BYTES, certificateSHA256=CERT.hexdigest(),
         maxRSSKiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         machineScope="literal three univariate and four integer parent-row identities",
         physicalScope="pinned ordinary parent transports; not re-expanded by this scalar run")


try:
    main()
except BaseException as exc:
    # No retry, no alternate target, no continuation after this receipt.
    summary = {
        "stage": "FAILED",
        "elapsed": time.monotonic() - RUN_T0,
        "errorType": type(exc).__name__,
        "error": str(exc)[:240],
        "checks": STATE["checks"],
        "certificateRecords": STATE["certRecords"],
        "resourceTail": isinstance(exc, (TimeoutError, MemoryError)),
        "unfinishedTail": True,
        "maxRSSKiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "noRestart": True,
    }
    try:
        line = json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n"
        if STATE["stdoutBytes"] + len(line.encode("utf-8")) <= STDOUT_LIMIT:
            sys.stdout.write(line)
            sys.stdout.flush()
    except BaseException:
        pass
    raise
finally:
    signal.setitimer(signal.ITIMER_REAL, 0.0)
