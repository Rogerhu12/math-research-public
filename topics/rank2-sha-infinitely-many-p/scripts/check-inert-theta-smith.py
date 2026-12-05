#!/usr/bin/env python3
"""Independent Abel-jet checks of the two inert Smith layers and central minors."""

import argparse
import importlib.util
import json
from math import factorial
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("theta_toda", HERE / "check-entire-theta-toda.py")
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def rank_mod(matrix, q):
    a = [[v % q for v in row] for row in matrix]
    rank = 0
    for column in range(len(a[0]) if a else 0):
        pivot_row = next((i for i in range(rank, len(a)) if a[i][column]), None)
        if pivot_row is None:
            continue
        a[rank], a[pivot_row] = a[pivot_row], a[rank]
        inverse = pow(a[rank][column], -1, q)
        for i in range(rank + 1, len(a)):
            multiple = a[i][column] * inverse % q
            if multiple:
                a[i][column:] = [(x - multiple*y) % q
                                 for x, y in zip(a[i][column:], a[rank][column:])]
        rank += 1
        if rank == len(a):
            break
    return rank


def two_smith_layers(matrix, q):
    """Unimodular elimination over Z/q^2, then rank of the divided Schur block."""
    modulus = q*q
    a = [[v % modulus for v in row] for row in matrix]
    size = len(a)
    units = 0
    while units < size:
        pivot = next(((i, j) for i in range(units, size)
                      for j in range(units, size) if a[i][j] % q), None)
        if pivot is None:
            break
        i, j = pivot
        a[units], a[i] = a[i], a[units]
        for row in a:
            row[units], row[j] = row[j], row[units]
        inverse = pow(a[units][units], -1, modulus)
        for i in range(units + 1, size):
            multiple = a[i][units] * inverse % modulus
            if multiple:
                for j in range(units + 1, size):
                    a[i][j] = (a[i][j] - multiple*a[units][j]) % modulus
            a[i][units] = 0
        units += 1
    residual = []
    for row in a[units:]:
        if any(v % q for v in row[units:]):
            raise ArithmeticError("remaining block is not q-divisible")
        residual.append([v//q for v in row[units:]])
    first = rank_mod(residual, q)
    return units, first, size-units-first


def emit(record):
    print(json.dumps(record, sort_keys=True, separators=(",", ":")), flush=True)


def check_source(name, primes, max_degree):
    # This calls only x''=6x^2 and (log sigma)''=-x; it never calls Toda.
    jets = BASE.raw_jets(BASE.SOURCES[name], max_degree)
    for q in primes:
        j1 = (q*q-1)//6 - (q if name == "S" else 0)
        j2 = (2*q*q-5*q-1)//6 if name == "S" else (2*q*q-2)//6
        sixth = jets[::6]
        if sixth[j1] % q == 0 or any(v % q for v in sixth[j1+1:]):
            raise ArithmeticError(f"mod q endpoint failed for {name}, {q}")
        if BASE.valuation(sixth[j2], q) != 1 or any(v % (q*q) for v in sixth[j2+1:]):
            raise ArithmeticError(f"mod q^2 endpoint failed for {name}, {q}")
        size = (q*q+q)//6
        matrix = [[sixth[i+j] for j in range(size)] for i in range(size)]
        units, first, later = two_smith_layers(matrix, q)
        expected_first = (7*q-5)//6 if name == "S" else 0
        if units != j1+1 or first != expected_first:
            raise ArithmeticError(f"Smith layer mismatch for {name}, {q}")
        emit({"type":"smith", "source":name, "q":q, "size":size,
              "last_nonzero_mod_q":j1, "last_nonzero_mod_q2":j2,
              "valuation_zero":units, "valuation_one":first, "valuation_at_least_two":later})
        if name == "S":
            width = (q+1)//6+1
            center = q*q-1
            block = [[jets[center+6*(i+j-width+1)] for j in range(width)]
                     for i in range(width)]
            if any(v % q for row in block for v in row):
                raise ArithmeticError("central block lost its baseline")
            central_raw_v = BASE.valuation(jets[q+1], q)
            central_taylor_v = central_raw_v - BASE.valuation(factorial(q+1), q)
            determinant_v = BASE.valuation(BASE.bareiss(block), q)
            if determinant_v is None:
                raise ArithmeticError("tested central block is zero")
            required = width if central_taylor_v == 0 else width+2
            if determinant_v < required or (central_taylor_v == 0 and determinant_v != width):
                raise ArithmeticError("conditional central determinant bound failed")
            emit({"type":"central_minor", "source":name, "q":q, "center":center,
                  "width":width, "central_raw_v":central_raw_v,
                  "central_taylor_v":central_taylor_v, "determinant_v":determinant_v,
                  "required_lower_bound":required})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--primes", type=int, nargs="+", default=[23, 29])
    args = parser.parse_args()
    if any(q <= 17 or q % 6 != 5 or any(q%d == 0 for d in range(2, int(q**0.5)+1))
           for q in args.primes):
        parser.error("use good inert primes greater than 17")
    max_degree = max(2*q*q+2*q for q in args.primes)
    emit({"type":"parameters", "primes":args.primes, "max_degree":max_degree,
          "curve_b":17, "raw_source_scaling":7,
          "method":"independent exact Abel jets; elimination modulo q squared"})
    for name in BASE.SOURCES:
        check_source(name, args.primes, max_degree)


if __name__ == "__main__":
    main()
