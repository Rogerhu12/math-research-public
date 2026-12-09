"""Enclose the raw angular part of the two compact material adjoints on the original Gauss clock."""
import argparse
import gzip
import hashlib
import io
import json
import math
import zipfile
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

GEOMETRY = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
GAUSS = '2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
MOMENTS = '432ea424618de3ee72054905900f3773cafea7935b8b9640220d4f9864315451'
# The JSON supplies the previously certified typed part on each original window.
REPORT = 'e0b1da138df1bc3baef7f0e5ec09d9e78733a6a877cb2f83c18a5acc82e94791'
UP = Q(1000001, 1000000)


def member(path, name, expected):
    with zipfile.ZipFile(path) as archive:
        entries = [entry for entry in archive.infolist() if entry.filename == name]
        if len(entries) != 1:
            raise ValueError(f'expected exactly one {name}')
        data = archive.read(entries[0])
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f'different {name}')
    return data


def positive_definite(matrix):
    work = [row[:] for row in matrix]
    for k in range(len(work)):
        pivot = work[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, len(work)):
            for j in range(i, len(work)):
                value = work[i][j] - work[i][k] * work[j][k] / pivot
                work[i][j] = value
                work[j][i] = value
    return True


def decay_ratio(left, right, pieces, old):
    # All coefficients are exact rationals in x=(t-left)/(right-left).
    # The Hilbert mass H on P6 and its F^2-weighted version M share the basis.
    moments = [Q(0) for _ in range(13)]
    cursor = left
    for lo, hi, bound in pieces:
        a = max(left, lo)
        b = min(right, hi)
        if a >= b:
            continue
        if a != cursor:
            raise ValueError('gap or overlap in the real Gauss clock')
        cursor = b
        x = (a-left)/(right-left)
        y = (b-left)/(right-left)
        relative = min(Q(1), (bound+Q('1.885e-9'))/old)
        for n in range(13):
            moments[n] += relative**2 * (y**(n+1)-x**(n+1)) / (n+1)
    if cursor != right:
        raise ValueError('incomplete material cell')
    h = [[Q(1, i+j+1) for j in range(7)] for i in range(7)]
    m = [[moments[i+j] for j in range(7)] for i in range(7)]
    # A floating estimate only chooses the initial trial. Certification is
    # exact rational elimination of lambda H - M. The pointwise bound 1
    # is separately rigorous even in the semidefinite constant case.
    from scipy.linalg import eigvalsh
    guess = float(eigvalsh(np.array(m, float), np.array(h, float))[-1])
    cert = max(1, math.ceil((guess*1.00001 + 1e-13)*10**12))
    while cert < 10**12:
        bound = Q(cert, 10**12)
        if positive_definite([[bound*h[i][j]-m[i][j] for j in range(7)] for i in range(7)]):
            return bound
        cert = min(10**12, math.ceil(cert * 1.02) + 1)
    return Q(1)


def sqrt_up(value):
    scale = 10**24
    root = math.isqrt(value.numerator*scale**2//value.denominator)
    return Q(root+1, scale)


def upper_print(value):
    return math.nextafter(float(value), math.inf)


def measure(geometry, clock, signed):
    geom = json.loads(gzip.decompress(member(geometry, 'full-material-coefficient-budgets.json.gz', GEOMETRY)))
    gauss = np.load(io.BytesIO(member(clock, 'negative-gauss-time-budgets.npz', GAUSS)))
    rows = np.load(io.BytesIO(member(signed, 'signed-original-adjoint-local-rows.npz', MOMENTS)))
    report = json.loads(member(signed, 'local-adjoint-source-prices.json', REPORT))
    nodes = rows['nodes']
    if report['signedMember'] != MOMENTS or not np.array_equal(geom['nodes'], nodes):
        raise ValueError('material mesh or signed moments differ')
    left, right = gauss['left'], gauss['right']
    if len(left) != 12877 or gauss['width_X'][0] != 0 or not np.array_equal(right[:-1],left[1:]):
        raise ValueError('different negative clock')
    output = []
    for start in (3031, 3076):
        end = start + 9
        slots = rows[f'slotErrorSquared_{start}'][2, :, 1, :]
        ratios = []
        amps = []
        for i in range(start,end):
            lo, hi = map(Q, nodes[i:i+2])
            ids = np.flatnonzero((left < nodes[i+1]) & (right > nodes[i]))
            parts = [(Q(left[k]), Q(right[k]), Q(gauss['upper'][0,k])) for k in ids]
            old = Q(geom['rows'][i]['F'][1])
            ratios.append(decay_ratio(lo, hi, parts, old))
            g = geom['rows'][i]['G']
            amin, amax = Q(g['amin']), Q(g['Amax'])
            amps.append((amax-amin)/(amax+amin))
        for a, b in [(start,end),(start+4,start+5)]:
            base = next(row for row in report['rows'] if row['first']==a and row['end']==b)
            price = []
            pi_lower = Q('3.1415926535897')
            derivative_factor = 1062*(Q(nodes[b])-Q(nodes[a]))/pi_lower
            for k in range(2):
                # Every radial coefficient of the original q_theta lies in P6.
                sq = sum(ratios[i-start]*Q(slots[i-start,k]) for i in range(a,b))
                ordinary = sqrt_up(sq)*UP
                derivative = ordinary*derivative_factor
                raw = Q(base['typedPhysicalDual'][k])*UP + min(ordinary, derivative)
                raw_t = Q(base['typedDerivativeDual'][k])*UP + derivative
                price.append([upper_print(x) for x in (ordinary, derivative, raw, raw_t)])
            idx = slice(a-start,b-start)
            output.append(dict(first=a, end=b, ratioSquaredUp=[upper_print(v) for v in ratios[idx]],
                               deltaUp=max(upper_print(v) for v in amps[idx]), prices=price))
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ('geometry','clock','signed'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    print(json.dumps(measure(args.geometry,args.clock,args.signed),indent=2,allow_nan=False))
