"""Integrate the signed 709-harmonic bank on the actual interior-anchor panel."""
import hashlib
import json
import math
import struct
import sys
from fractions import Fraction as Q
from pathlib import Path


def coefficients(data):
    if data[:10] != b'MTERM001\x08\x04':
        raise ValueError('wrong field bank')
    pos = 10
    while pos < len(data):
        l, r, *errors = struct.unpack_from('<10d', data, pos)
        pos += 80
        blocks = []
        for _ in range(32):
            size, = struct.unpack_from('<H', data, pos)
            pos += 2
            if size > 709:
                raise ValueError('unexpected coefficient count')
            blocks.append(struct.unpack_from(f'<{size}d', data, pos))
            pos += size * 8
        yield Q(l), Q(r), errors[:4], blocks[:16]
    if pos != len(data):
        raise ValueError('bad bank length')


def one(directory, stem):
    hits = list(directory.rglob(stem))
    if len(hits) != 1:
        raise ValueError(f'{stem}: {len(hits)} matches')
    return hits[0]


def main(area, out):
    head = json.loads(one(area, 'directional-head.json').read_text())
    if head['state'] != '27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':
        raise ValueError('wrong reference field')
    mid = Q(head['grid'][head['anchor']])
    if not Q('5.24488') < mid < Q('5.24490'):
        raise ValueError('wrong interior anchor')
    width = Q(1, 65536)
    left, right = mid-width/2, mid+width/2
    cells = sorted(row for row in coefficients(one(area, 'rows.bin').read_bytes())
                   if row[0] < right and left < row[1])
    cursor, weights = left, []
    for l, r, errors, pieces in cells:
        if l > cursor or r <= cursor:
            raise ValueError('uncovered panel')
        stop = min(r, right)
        a, b = (cursor-left)/width, (stop-left)/width
        u, v = (2*left-l-r)/(r-l), 2*width/(r-l)
        moment = [(b**k-a**k)/k for k in range(1, 17)]
        weights.append([[sum(math.comb(s,i)*u**(s-i)*v**i*moment[k+i]
                             for i in range(s+1)) for s in range(4)] for k in range(13)])
        cursor = stop
    if cursor != right:
        raise ValueError('incomplete panel')
    radii = [max(c[2][i] for c in cells) for i in range(4)]
    file = out/'anchor-moments.bin'
    roundoff = []
    with file.open('wb') as stream:
        for k in range(13):
            for f in range(4):
                exact = [Q(0)]*709
                for c, w in zip(cells, weights):
                    for s in range(4):
                        for j, value in enumerate(c[3][4*f+s]):
                            exact[j] += w[k][s]*Q(value)
                row = list(map(float, exact))
                err = max(abs(x-Q(y)) for x,y in zip(exact,row))
                roundoff.append(math.nextafter(float(err), math.inf))
                stream.write(struct.pack('<709d', *row))
    # Cross-check the four signed material means and two nonconstant harmonics.
    data = file.read_bytes()
    sample = [list(struct.unpack_from('<3d', data, 8*709*i)) for i in range(4)]
    report = dict(anchor=float(mid),panel=[float(left),float(right)],width=float(width),
                  bankCells=len(cells),bankRadii=radii,roundoff=roundoff,
                  shape=[13,4,709],sample=sample,sha256=hashlib.sha256(data).hexdigest())
    (out/'anchor-moments.json').write_text(json.dumps(report)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    main(Path(sys.argv[1]), dest)
