"""Full compact material chain at the matched R596 field.

The plan stores one run of equal-width physical panels for each original
coefficient cell / directed-box intersection. Bounds use exact rationals.
The original cubics supply the signed zero-end and endpoint operators.
"""
import argparse
import hashlib
import json
import math
import struct
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def up(a):
    return math.nextafter(float(a), math.inf)


def load_zip(path):
    with ZipFile(path) as arc:
        names = [n for n in arc.namelist() if n.rsplit('/', 1)[-1] == 'rows.bin']
        if len(names) != 1:
            raise ValueError('ambiguous physical bank')
        return arc.read(names[0])


def cells(buf):
    if buf[:10] != b'MTERM001\x08\x04':
        raise ValueError('invalid material bank')
    pos = 10
    while pos < len(buf):
        start = pos
        l, r, *eps = struct.unpack_from('<10d', buf, pos)
        pos += 80
        blocks = []
        for j in range(32):
            size, = struct.unpack_from('<H', buf, pos)
            pos += 2
            if size > 709:
                raise ValueError('invalid Fourier width')
            if j < 16:
                blocks.append(np.frombuffer(buf, '<f8', count=size, offset=pos))
            pos += 8 * size
        if pos > len(buf) or not l < r or min(eps) < 0:
            raise ValueError('invalid signed cell')
        yield start, F(l), F(r), list(map(F, eps[:4])), blocks


def constants(row, radii):
    l, r, p, lo, hi, dr, ds, dg, dv, d, s, g, v = row
    q = F(1, 2 ** int(p)) / F('3.14159')
    b = 61440 * q
    # The unrestricted Fourier multiplier bound includes both continuum tails.
    er = [delta + F('8.63')*rad + F('1e-15')
          for delta, rad in zip((dr, ds, dg, dv), radii)]
    ed, es, eg, ev = er
    dz = ed + 2*es*b + eg*b*b + ev*q*q
    a, c = lo-dz, hi+dz
    if a <= 0 or c > 16*a:
        raise ValueError('Chebyshev interval exceeds condition 16')
    poly = 2 * F(3,5)**64
    defect = poly + (1+poly)*dz/a
    trace = max(ed+es, eg+es, ev)
    cross = ed+es*b + es+eg*b + ev*q
    k = d+s*b + s+g*b + v*q
    # K0 differs from K by cross. The two unfoldings use the same Hilbert norm.
    schur = trace + (cross*(2*k+cross) + (k+cross)**2*defect)/lo
    return dz, defect, trace, cross, schur


def signed_moments(src_left, src_right, left, right):
    u, v = ((2*x-src_left-src_right)/(src_right-src_left) for x in (left,right))
    # Integrate each stored cubic against 1, t-4.29, (t-4.29)^2 exactly.
    shift = (src_left+src_right)/2 - F(4.29)
    scale = (src_right-src_left)/2
    primitive = [(v**n-u**n)*scale/n for n in range(1,7)]
    return [[sum(math.comb(j,k)*shift**(j-k)*scale**k*primitive[s+k]
                 for k in range(j+1)) for s in range(4)] for j in range(3)]


def add_centers(total, size, coeffs, weights):
    # Individual errors use six elementary operations at most before the
    # serial accumulation. Absolute mass also bounds conversion of the weights.
    for j in range(3):
        for i in range(4):
            for k in range(4):
                a = coeffs[4*i+k]
                w = float(weights[j][k])
                term = a*w
                total[j,i,:len(a)] += term
                size[j,i] += 2*abs(w)*(float(np.max(abs(a))) if len(a) else 0.)


def write_plan(directory, plan_path, out):
    source = json.loads(plan_path.read_text())
    tape = [list(map(F, row)) for row in source]
    left, final = F(4.29), F(7.11)
    plan, count = [], Counter()
    max_price = [F(0)] * 5
    total = np.zeros((3,4,709)); size = np.zeros((3,4))
    boxes = 0
    cursor = left
    originals = 0
    for path in sorted(directory.glob('bank-*.zip')):
        buf = load_zip(path)
        for offset, l, r, radii, coeffs in cells(buf):
            if r <= left or l >= final:
                continue
            begin, end = max(l,left), min(r,final)
            if begin != cursor:
                raise ValueError('original material cells do not tile the clock')
            originals += 1
            add_centers(total, size, coeffs, signed_moments(l,r,begin,end))
            while cursor < end:
                while boxes < len(tape) and tape[boxes][1] <= cursor:
                    boxes += 1
                row = tape[boxes]
                if not row[0] <= cursor < row[1]:
                    raise ValueError('missing current closure')
                stop = min(end,row[1])
                n = math.ceil((stop-cursor)*2**int(row[2]))
                values = constants(row,radii)
                max_price = list(map(max, max_price, values))
                # Endpoints are binary64 data from the original clock/boxes.
                # Piece j has endpoints a+(b-a)j/n over the rationals.
                plan.append([path.name,offset,float(cursor),float(stop),n,boxes,
                             *map(up,values)])
                count[int(row[2])] += n
                cursor = stop
        if cursor == final:
            break
    if cursor != final:
        raise ValueError('missing end of signed bank')
    out.mkdir(exist_ok=True,parents=True)
    (out/'compact-runs.json').write_text(json.dumps(plan,separators=(',',':'))+'\n')
    total.astype('<f8').tofile(out/'compact-polynomial-centers.bin')
    # Each entry serially adds at most 4*originals rounded products. Roundoff
    # envelope for the absolute-mass accumulation itself is absorbed by 2.
    eps = up(F(16*originals+32,2**52)*F(float(np.max(size)))+F('1e-290'))
    report = dict(cells=originals,runs=len(plan),panels=sum(count.values()),
                  by_power=dict(count),upper=list(map(up,max_price)),
                  moment_abs_roundoff=eps,mean=total[0,:,0].tolist(),
                  files={f.name:hashlib.sha256(f.read_bytes()).hexdigest()
                         for f in sorted(out.iterdir()) if f.is_file()})
    (out/'compact-report.json').write_text(json.dumps(report)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for name in ('bank','plan','out'):
        p.add_argument(name,type=Path)
    args = p.parse_args()
    write_plan(args.bank,args.plan,args.out)
