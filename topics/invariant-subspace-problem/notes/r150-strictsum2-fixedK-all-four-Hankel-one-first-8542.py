# Strict-sum-two fixed-K inverse fifth curve: four Hankel minors, literal one.
# Static FIRST source. No execution, import, AST or pilot was used to prepare it.
import time as _time
START = _time.monotonic()
TIME_LIMIT = 120.0
MEMORY_LIMIT = 1073741824

import signal as _signal

def _expired(_signum, _frame):
    raise TimeoutError("absolute 120-second FIRST budget exhausted")

_signal.signal(_signal.SIGALRM, _expired)
_signal.setitimer(
    _signal.ITIMER_REAL,
    max(0.001, TIME_LIMIT - (_time.monotonic() - START)),
)

import resource as _resource
_soft_as, _hard_as = _resource.getrlimit(_resource.RLIMIT_AS)
_caps = [MEMORY_LIMIT]
if _soft_as != _resource.RLIM_INFINITY:
    _caps.append(_soft_as)
if _hard_as != _resource.RLIM_INFINITY:
    _caps.append(_hard_as)
_resource.setrlimit(_resource.RLIMIT_AS, (min(_caps), _hard_as))

import sys as _sys
import json as _json
import hashlib as _hashlib
from fractions import Fraction as Q
from math import gcd as _igcd

EXPECTED = {
    "schema": "ISP-8542-fixed-K-fifth-Hankel-four-v1",
    "parentProofBlob": "394885727af71e494b5ccecceabfcc59b6c58561",
    "coefficientRing": "QQ[w]",
    "coordinateOrder": ["1", "t", "t^2", "t^3", "t^4", "t^5"],
    "K": [
        [0, 0, 0, 0, 5, -1],
        [0, 0, 0, -32, 5, -1],
        [0, 0, 54, -4, 5, 0],
        [0, -32, -4, -8, 0, 0],
        [5, 5, 5, 0, 0, 0],
        [-1, -1, 0, 0, 0, 0],
    ],
    "minorOrder": [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]],
    "fixedTarget": "1",
    "budgetSeconds": 120,
    "memoryBytes": 1073741824,
    "outerSeconds": 135,
    "allSourcesBeforeEuclid": True,
    "scanAllFourAfterConstantGcd": True,
    "coefficientPayload": "canonical exact RAM JSON; stdout profiles and hashes only",
    "nonmemberPolicy": "retain entire monic gcd and all four labels; no changed target or rerun",
    "runtime": "root-selected CPython; exact version reported; standard-library Fraction only",
}

ZERO = ()
ONE = (Q(1),)
W = (Q(0), Q(1))
CHECKS = 0
EMITTED_BYTES = 0
EVENTS = []
CERT = {
    "schema": EXPECTED["schema"],
    "parentProofBlob": EXPECTED["parentProofBlob"],
    "coefficientEncoding": "ascending coefficients; each coefficient [numeratorHex,denominatorHex]",
    "K": EXPECTED["K"],
    "minorOrder": EXPECTED["minorOrder"],
    "fixedTarget": "1",
}

def tick():
    if _time.monotonic() - START >= TIME_LIMIT:
        raise TimeoutError("absolute 120-second FIRST budget exhausted")

def check(label, value):
    global CHECKS
    tick()
    CHECKS += 1
    if not value:
        raise ArithmeticError("exact check failed: " + label)

def canon(obj):
    return _json.dumps(
        obj, sort_keys=True, ensure_ascii=True, separators=(",", ":")
    ).encode("ascii")

def emit(event, **values):
    global EMITTED_BYTES
    tick()
    obj = {"event": event, "elapsedSeconds": _time.monotonic() - START}
    obj.update(values)
    data = canon(obj) + b"\n"
    if EMITTED_BYTES + len(data) > 65536:
        raise RuntimeError("registered metadata stdout bound exceeded")
    EMITTED_BYTES += len(data)
    EVENTS.append(event)
    _sys.stdout.write(data.decode("ascii"))
    _sys.stdout.flush()

def trim(values):
    values = list(values)
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)

def const(value):
    value = Q(value)
    return ZERO if value == 0 else (value,)

def add(a, b):
    size = max(len(a), len(b))
    out = [Q(0)] * size
    for j in range(size):
        out[j] = (a[j] if j < len(a) else Q(0)) + (
            b[j] if j < len(b) else Q(0)
        )
    return trim(out)

def neg(a):
    return tuple(-x for x in a)

def sub(a, b):
    return add(a, neg(b))

def scale(a, scalar):
    scalar = Q(scalar)
    if not scalar:
        return ZERO
    return trim(x * scalar for x in a)

def mul(a, b):
    if not a or not b:
        return ZERO
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        tick()
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return trim(out)

def power(a, exponent):
    if not isinstance(exponent, int) or exponent < 0:
        raise ValueError("power exponent must be a nonnegative integer")
    out = ONE
    base = a
    remaining = exponent
    while remaining:
        tick()
        if remaining & 1:
            out = mul(out, base)
        remaining >>= 1
        if remaining:
            base = mul(base, base)
    return out

def total(polys):
    out = ZERO
    for poly in polys:
        out = add(out, poly)
    return out

def linear_combination(tags, polys):
    if len(tags) != len(polys):
        raise ValueError("tag/source length mismatch")
    return total(mul(tag, poly) for tag, poly in zip(tags, polys))

def divmod_poly(a, b):
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    remainder = list(a)
    quotient = [Q(0)] * max(0, len(a) - len(b) + 1)
    while remainder and len(remainder) >= len(b):
        tick()
        shift = len(remainder) - len(b)
        factor = remainder[-1] / b[-1]
        quotient[shift] += factor
        for j, coeff in enumerate(b):
            remainder[j + shift] -= factor * coeff
        while remainder and remainder[-1] == 0:
            remainder.pop()
    return trim(quotient), tuple(remainder)

def reverse_fixed(a, full_degree):
    if len(a) > full_degree + 1:
        raise ValueError("fixed homogeneous reversal lost a high coefficient")
    return trim(
        a[full_degree - j] if full_degree - j < len(a) else Q(0)
        for j in range(full_degree + 1)
    )

def coefficient(a, index):
    return a[index] if index < len(a) else Q(0)

def det3(columns):
    if len(columns) != 3 or any(len(col) != 3 for col in columns):
        raise ValueError("det3 requires exactly three three-entry columns")
    a, b, c = columns
    return add(
        sub(
            mul(a[0], sub(mul(b[1], c[2]), mul(b[2], c[1]))),
            mul(b[0], sub(mul(a[1], c[2]), mul(a[2], c[1]))),
        ),
        mul(c[0], sub(mul(a[1], b[2]), mul(a[2], b[1]))),
    )

def hankel_columns(vector):
    if len(vector) != 6:
        raise ValueError("Hankel source must have six coordinates")
    return [tuple(vector[row + col] for row in range(3)) for col in range(4)]

def payload(poly):
    return [[hex(x.numerator), hex(x.denominator)] for x in poly]

def qpayload(value):
    value = Q(value)
    return [hex(value.numerator), hex(value.denominator)]

def profile(poly):
    raw = canon(payload(poly))
    return {
        "degree": len(poly) - 1,
        "terms": sum(1 for x in poly if x),
        "maxNumeratorBits": max(
            (abs(x.numerator).bit_length() for x in poly), default=0
        ),
        "maxDenominatorBits": max(
            (x.denominator.bit_length() for x in poly), default=0
        ),
        "coefficientBytes": len(raw),
        "coefficientSHA256": _hashlib.sha256(raw).hexdigest(),
    }

def xgcd(a, b):
    r0, r1 = a, b
    s0, s1 = ONE, ZERO
    t0, t1 = ZERO, ONE
    divisions = []
    while r1:
        quotient, remainder = divmod_poly(r0, r1)
        check("Euclid quotient and remainder", r0 == add(mul(quotient, r1), remainder))
        divisions.append({
            "dividend": payload(r0),
            "divisor": payload(r1),
            "quotient": payload(quotient),
            "remainder": payload(remainder),
        })
        r0, r1 = r1, remainder
        s0, s1 = s1, sub(s0, mul(quotient, s1))
        t0, t1 = t1, sub(t0, mul(quotient, t1))
    if not r0:
        check("zero gcd input", not a and not b)
        return ZERO, ZERO, ZERO, {"divisions": divisions, "normalization": None}
    lead = r0[-1]
    inverse = Q(1) / lead
    check("rational leading inverse", lead * inverse == 1)
    monic = scale(r0, inverse)
    left = scale(s0, inverse)
    right = scale(t0, inverse)
    check("two-source extended gcd", monic == add(mul(left, a), mul(right, b)))
    return monic, left, right, {
        "divisions": divisions,
        "normalization": {"leading": qpayload(lead), "inverse": qpayload(inverse)},
        "left": payload(left),
        "right": payload(right),
    }

def main():
    request = _json.loads(_sys.stdin.read())
    if canon(request) != canon(EXPECTED):
        raise ValueError("stdin differs from the immutable registered input")
    CERT["input"] = request
    emit(
        "START",
        pythonVersion=_sys.version.split()[0],
        fixedTarget="1",
        budgetSeconds=TIME_LIMIT,
        memoryBytes=MEMORY_LIMIT,
        importAndDefinitionTimeIncluded=True,
        mathematicalAttempt="root-registered unique FIRST only",
    )

    powers = [ONE]
    for _ in range(5):
        powers.append(mul(powers[-1], W))
    A_w = add(powers[5], scale(powers[4], 5))
    common = add(
        sub(A_w, scale(powers[2], 40)),
        scale(W, 16),
    )
    V = [
        scale(add(common, const(112)), Q(-1, 128)),
        scale(sub(common, const(16)), Q(1, 128)),
        sub(ONE, W),
        scale(A_w, Q(-1, 32)),
        scale(
            sub(add(sub(neg(A_w), scale(powers[3], 80)), scale(W, 432)), const(432)),
            Q(1, 40),
        ),
        scale(
            sub(
                add(
                    sub(sub(scale(powers[5], 7), scale(powers[4], 5)), scale(powers[3], 80)),
                    scale(W, 432),
                ),
                const(432),
            ),
            Q(1, 8),
        ),
    ]
    fifth = [
        neg(powers[5]), scale(powers[4], 5), scale(powers[3], -10),
        scale(powers[2], 10), scale(W, -5), ONE,
    ]
    for row in range(6):
        reconstructed = total(
            scale(V[col], EXPECTED["K"][row][col]) for col in range(6)
        )
        check("fixed K times V, row " + str(row), reconstructed == fifth[row])
    CERT["actualSixCoordinates"] = [payload(v) for v in V]
    CERT["actualFifthCoefficients"] = [payload(v) for v in fifth]

    columns = hankel_columns(V)
    minors = [
        det3([columns[j] for j in indices]) for indices in EXPECTED["minorOrder"]
    ]
    V_infinity = [reverse_fixed(v, 5) for v in V]
    infinity_columns = hankel_columns(V_infinity)
    infinity_minors = [
        det3([infinity_columns[j] for j in indices])
        for indices in EXPECTED["minorOrder"]
    ]
    for index in range(4):
        check("minor degree at most fifteen", len(minors[index]) <= 16)
        check(
            "complete homogeneous chart bridge " + str(index),
            infinity_minors[index] == reverse_fixed(minors[index], 15),
        )
    leading = Q(3, 327680)
    check("first minor exact degree fifteen", len(minors[0]) == 16)
    check("actual infinity constant", coefficient(infinity_minors[0], 0) == leading)
    check("actual affine leading coefficient", minors[0][-1] == leading)
    check("actual affine zero value", coefficient(minors[0], 0) == Q(1379, 160))
    CERT["allFourActualMinors"] = [payload(p) for p in minors]
    CERT["allFourInfinityMinors"] = [payload(p) for p in infinity_minors]
    emit(
        "ALL_FOUR_SOURCES_FORMED",
        actualSixCoordinateChecks=6,
        actualHomogeneousChartChecks=4,
        affineProfiles=[profile(p) for p in minors],
        infinityProfiles=[profile(p) for p in infinity_minors],
        fixedMinorOrder=EXPECTED["minorOrder"],
        noEuclidBeforeThisEvent=True,
    )

    current = ZERO
    tags = [ZERO, ZERO, ZERO, ZERO]
    stages = []
    for index in range(4):
        previous = current
        current, left, right, euclid = xgcd(previous, minors[index])
        updated = [mul(left, old_tag) for old_tag in tags]
        updated[index] = add(updated[index], right)
        tags = updated
        check("four-label prefix reconstruction " + str(index),
              current == linear_combination(tags, minors))
        stages.append({
            "sourceIndex": index,
            "previousGcd": payload(previous),
            "actualGcd": payload(current),
            "allFourLabels": [payload(tag) for tag in tags],
            "euclid": euclid,
        })
        emit("FIXED_GCD_PREFIX", sourceIndex=index, gcdProfile=profile(current))

    check("nonzero final gcd", bool(current))
    check("final gcd monic", current[-1] == 1)
    check("final actual four-label identity", current == linear_combination(tags, minors))
    divisions = []
    for index, polynomial in enumerate(minors):
        quotient, remainder = divmod_poly(polynomial, current)
        check("all-row divisibility " + str(index), not remainder)
        check("all-row divisibility multiplication " + str(index),
              polynomial == mul(quotient, current))
        divisions.append({"sourceIndex": index, "quotient": payload(quotient)})
    target_multiplier, target_remainder = divmod_poly(ONE, current)
    check("literal one division identity",
          ONE == add(mul(target_multiplier, current), target_remainder))
    member = not target_remainder
    CERT["allFourFixedGcdStages"] = stages
    CERT["finalMonicGcd"] = payload(current)
    CERT["finalGcdFourLabels"] = [payload(tag) for tag in tags]
    CERT["allRowDivisibility"] = divisions
    CERT["literalOneDivision"] = {
        "multiplier": payload(target_multiplier),
        "remainder": payload(target_remainder),
        "member": member,
    }

    if member:
        target_tags = [mul(target_multiplier, tag) for tag in tags]
        check("literal affine one, all four sources",
              ONE == linear_combination(target_tags, minors))
        max_degree = max(len(tag) - 1 for tag in target_tags if tag)
        N = 15 + max_degree
        lifts = [reverse_fixed(tag, max_degree) for tag in target_tags]
        coordinate_power = power(W, N)
        check("literal homogeneous old chart power",
              coordinate_power == linear_combination(lifts, infinity_minors))

        psi = trim(infinity_minors[0][1:])
        check("actual infinity constant plus coordinate",
              infinity_minors[0] == add(const(leading), mul(W, psi)))
        zeta = scale(mul(W, psi), -Q(1) / leading)
        zeta_power = ONE
        geometric = ZERO
        for _ in range(N):
            tick()
            geometric = add(geometric, zeta_power)
            zeta_power = mul(zeta_power, zeta)
        geometric = scale(geometric, Q(1) / leading)
        check("complete finite geometric unit identity",
              ONE == add(mul(infinity_minors[0], geometric), zeta_power))
        multiplier = power(scale(psi, -Q(1) / leading), N)
        check("same coordinate power factor",
              zeta_power == mul(multiplier, coordinate_power))
        infinity_tags = [mul(multiplier, tag) for tag in lifts]
        infinity_tags[0] = add(infinity_tags[0], geometric)
        check("literal infinity one, all four actual homogeneous sources",
              ONE == linear_combination(infinity_tags, infinity_minors))

        denominator = 1
        for tag in target_tags + infinity_tags:
            for coeff in tag:
                denominator = denominator * coeff.denominator // _igcd(
                    denominator, coeff.denominator
                )
        integer_affine = [scale(tag, denominator) for tag in target_tags]
        integer_infinity = [scale(tag, denominator) for tag in infinity_tags]
        check("all returned cofactor denominators really cleared",
              all(c.denominator == 1 for tag in integer_affine + integer_infinity for c in tag))
        check("actual constant times affine ordinary one",
              const(denominator) == linear_combination(integer_affine, minors))
        check("actual constant times infinity ordinary one",
              const(denominator) == linear_combination(integer_infinity, infinity_minors))
        CERT["success"] = {
            "affineFourCofactors": [payload(tag) for tag in target_tags],
            "homogeneousExponent": N,
            "actualHomogeneousPowerCofactors": [payload(tag) for tag in lifts],
            "infinityConstant": qpayload(leading),
            "actualInfinityDifferenceQuotient": payload(psi),
            "finiteGeometricCofactor": payload(geometric),
            "finiteCoordinatePowerMultiplier": payload(multiplier),
            "infinityFourCofactors": [payload(tag) for tag in infinity_tags],
            "actualCofactorDenominatorLCMHex": hex(denominator),
            "integerAffineCofactors": [payload(tag) for tag in integer_affine],
            "integerInfinityCofactors": [payload(tag) for tag in integer_infinity],
        }
        emit(
            "BOTH_PRIMITIVE_CHARTS_ORDINARY_ONE",
            homogeneousExponent=N,
            affineCofactorProfiles=[profile(tag) for tag in target_tags],
            infinityCofactorProfiles=[profile(tag) for tag in infinity_tags],
            actualDenominatorBits=denominator.bit_length(),
            allFourLabelsRetained=True,
        )
    else:
        CERT["retained"] = {
            "entireMonicGcd": payload(current),
            "allOriginalFourLabels": [payload(tag) for tag in tags],
            "factorizationPerformed": False,
            "rootSelectionPerformed": False,
            "changedTargetAttempted": False,
            "primitiveInfinityConstant": qpayload(leading),
        }
        emit(
            "LITERAL_ONE_NOT_MEMBER_ENTIRE_GCD_RETAINED",
            entireGcdProfile=profile(current),
            targetRemainderProfile=profile(target_remainder),
            factorsAndMultiplicitiesNotDiscarded=True,
        )

    CERT["exactChecks"] = CHECKS
    CERT["sourceScope"] = {
        "fixedKAllFourMinorIdeal": True,
        "physicalTransport": "parent proof sections 3-11 plus the immutable FIRST definition",
        "originalComplementEmptyClaim": False,
        "newParameterFieldCasesAttempted": False,
    }
    ram = canon(CERT)
    receipt_hash = _hashlib.sha256(ram).hexdigest()
    emit(
        "FINAL",
        allFourSourcesFormed=True,
        allFourGcdStagesReturned=True,
        allFourDivisibilityChecksReturned=True,
        finalGcdProfile=profile(current),
        fixedTarget="1",
        literalOneMember=member,
        bothPrimitiveChartOrdinaryOne=member,
        entireGcdRetainedWhenNonmember=not member,
        exactChecks=CHECKS,
        certificateRAMBytes=len(ram),
        certificateRAMSHA256=receipt_hash,
        coefficientPayloadPrinted=False,
        resourceTail=False,
        restarted=False,
        originalComplementEmptyClaim=False,
    )
    _signal.setitimer(_signal.ITIMER_REAL, 0)

if __name__ == "__main__":
    main()
