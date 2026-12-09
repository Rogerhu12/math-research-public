"""Find complete quadratic and cubic cosets of positive-rank-two Mordell twists.

Input is the pinned public Cremona database allgens directory, with the
minimal models, ranks and Mordell-Weil generators published for each curve.
"""

import ast
import json
import sys
from collections import defaultdict
from pathlib import Path


def prime_divisors(n):
    primes = []
    trial = 2
    while trial * trial <= n:
        if n % trial == 0:
            primes.append(trial)
            while n % trial == 0:
                n //= trial
        trial = 3 if trial == 2 else trial + 2
    if n > 1:
        primes.append(n)
    return primes


def mordell_coefficient(ainvs, bad_primes):
    a1, a2, a3, a4, a6 = ainvs
    b2, b4, b6 = a1*a1+4*a2, a1*a3+2*a4, a3*a3+4*a6
    if b2*b2 != 24*b4:
        return None
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    coefficient = -54*c6
    for prime in {2, 3, *bad_primes}:
        sixth = prime**6
        while coefficient % sixth == 0:
            coefficient //= sixth
    return coefficient


def main(directory):
    curves = {}
    for file in sorted(Path(directory).glob("allgens.*")):
        with file.open() as stream:
            for row in stream:
                conductor, iso, number, raw, rank, data = row.split(maxsplit=5)
                ainvs = ast.literal_eval(raw)
                a1, a2, a3, a4, _ = ainvs
                if (a1*a1 + 4*a2)**2 != 24*(a1*a3+2*a4):
                    continue
                primes = prime_divisors(int(conductor))
                coefficient = mordell_coefficient(ainvs, primes)
                label = conductor + iso + number
                assert coefficient not in curves, (coefficient, label)
                curves[coefficient] = (int(rank), label, primes, raw, data.strip())

    print("Distinct j=0 models", len(curves))
    for step in (2, 3):
        cosets = defaultdict(dict)
        for coefficient, (rank, label, primes, _, _) in curves.items():
            if rank < 2:
                continue
            for prime in primes:
                if prime < 5:
                    continue
                prime_free, exponent = coefficient, 0
                while prime_free % prime == 0:
                    prime_free //= prime
                    exponent += 1
                key = (prime, prime_free, exponent % step)
                cosets[key][exponent] = (coefficient, rank, label)
        complete = []
        for (prime, base, offset), group in sorted(cosets.items()):
            members = [base*prime**i for i in range(offset, 6, step)]
            if all(b in curves and curves[b][0] >= 2 for b in members):
                record = {"prime":prime, "base":base, "exponents":list(range(offset, 6, step)),
                          "members":[[b, curves[b][0], curves[b][1]] for b in members]}
                complete.append(record)
        print("Complete cosets, step", step, "count", len(complete))
        for record in complete:
            print(json.dumps(record, separators=(",", ":")))

    print("Certified common-frame input models")
    for b in (37, 37**3, 37**5, 73, 109**2, -648):
        print(b, curves[b])


if __name__ == "__main__":
    main(sys.argv[1])
