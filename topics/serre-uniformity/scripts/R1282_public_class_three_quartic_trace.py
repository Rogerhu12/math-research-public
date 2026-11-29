"""Exact paper-table check for R1282. Run only in the public repository Actions."""
import hashlib
import json
import os
from pathlib import Path
from math import gcd, isqrt

# First and subsequent auxiliary split primes, in the order used by the proof.
AUXILIARIES = {
    23: (2,), 31: (2,), 59: (3,), 83: (3,), 107: (3, 11),
    139: (5,), 211: (5,), 283: (7, 11), 307: (7,), 331: (5,),
    379: (5,), 499: (5,), 547: (11,), 643: (7, 23), 883: (13, 17),
    907: (13, 19, 23),
}
BOUND = 4 * 13**3


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def pure_norm(discriminant, q):
    """Choose the positive trace and positive coefficient modulo conjugation/sign."""
    candidates = []
    for y in range(1, isqrt(4 * q**3 // discriminant) + 1):
        square = 4 * q**3 - discriminant * y**2
        trace = isqrt(square)
        if trace**2 != square or (trace - y) % 2:
            continue
        # alpha = (trace-y)/2 + y*(1+sqrt(-D))/2 in the integral basis.
        if gcd(gcd((trace - y) // 2, y), q) == 1:
            candidates.append((trace, y))
    assert len(candidates) == 1, (discriminant, q, candidates)
    return candidates[0]


def survives(discriminant, q, trace, y, p):
    if q == p or q % p == 1:
        return True  # Never exclude the residual or the possible split Tate case.
    targets = {trace**2 % p}
    if p % 12 == 7:
        targets.add(discriminant * y**2 % p)
    limit = isqrt(4 * q)
    for a in range(-limit, limit + 1):
        if (a**3 - 3 * q * a)**2 % p in targets:
            return True
    return False


def main():
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public":
        raise SystemExit("This mathematical program runs only in the public repository Actions.")
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if source_hash != os.environ.get("SERRE_EXPECTED_SCRIPT_SHA256"):
        raise SystemExit("The pinned script digest does not match.")
    print("source_sha256=" + source_hash)
    print("source_commit=" + os.environ["SERRE_SOURCE_COMMIT"])
    print("run_id=" + os.environ["GITHUB_RUN_ID"])
    primes = [p for p in range(38, BOUND + 1) if p % 3 == 1 and prime(p)]
    certificate = []
    remaining = []
    for discriminant, qs in AUXILIARIES.items():
        assert discriminant % 4 == 3 and prime(discriminant)
        assert 4 * qs[0] < discriminant and qs[0] <= 13
        candidates = [p for p in primes
                      if pow(-discriminant, (p - 1) // 2, p) == p - 1]
        stages = []
        for q in qs:
            assert prime(q)
            split = (discriminant % 8 == 7 if q == 2 else
                     pow(-discriminant, (q - 1) // 2, q) == 1)
            assert split
            trace, y = pure_norm(discriminant, q)
            retained = [p for p in candidates
                        if survives(discriminant, q, trace, y, p)]
            stages.append({"q": q, "T": trace, "Y": y, "p": retained})
            candidates = retained
        certificate.append({"D": discriminant, "stages": stages})
        remaining.extend((discriminant, p) for p in candidates)
    encoded = json.dumps(certificate, sort_keys=True, separators=(",", ":"))
    print(encoded)
    print("certificate_sha256=" + hashlib.sha256(encoded.encode("ascii")).hexdigest())
    print("bound=", BOUND, "discriminants=", len(certificate), "survivors=", remaining)
    assert not remaining, "The listed local witnesses leave the displayed candidates."


if __name__ == "__main__":
    main()
