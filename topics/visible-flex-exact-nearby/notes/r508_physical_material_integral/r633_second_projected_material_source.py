"""The complete projected source of the smooth second material test.

The bound includes the native potential. The separate angular return and
the replacement from the true inverse Hessian are not included.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

from r633_first_projected_material_source import (
    GEOMETRY, INPUT, OMEGA, POINTS, R, SMOOTH, norm, price, rat, root)

RAW = [
    ['2.140900e-7', '2.294374e-7'],
    ['2.760519e-7', '2.521524e-7'],
]
# Direct square sums of the value slot in the original physical coefficient
# enclosure. These are not inferred by inverting an abstract weak norm.
POTENTIAL_L2 = [
    ['8.119081e-5', '1.049918e-4'],
    ['1.113e-4', '1.002e-4'],
]
ADJOINT_MEMBER = '432ea424618de3ee72054905900f3773cafea7935b8b9640220d4f9864315451'
ADJOINT_PRICE = 'e0b1da138df1bc3baef7f0e5ec09d9e78733a6a877cb2f83c18a5acc82e94791'
H1_FACTOR = list(map(F, ['.067040387', '.068187057']))
L2_FACTOR = list(map(F, ['.000023775356', '.000022834084']))
TARGETS = list(map(F, ['1.923055e-17', '1.892919e-17']))


def main(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != INPUT:
        raise ValueError('different complete actual-response measurements')
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    table = {row['cell']: row for row in rows}
    if len(rows) != 18 or sorted(table) != list(range(3031,3040))+list(range(3076,3085)):
        raise ValueError('incomplete original patches')
    patches = []
    for side, first in enumerate((3031,3076)):
        part = [table[i] for i in range(first, first+9)]
        nodes = [rat(min(p['l'] for p in part[0]['physicalPieces']))]
        for row in part:
            if rat(min(p['l'] for p in row['physicalPieces'])) != nodes[-1]:
                raise ValueError('noncontiguous physical cover')
            nodes.append(rat(max(p['r'] for p in row['physicalPieces'])))
        if not F('4.54') < nodes[0] < nodes[-1] < F('6.86'):
            raise ValueError('not inside the constant type cutoff')
        w, iw, u, amin, amax, J, W, K, lt, la = map(F, GEOMETRY[side])
        point = [F(x)*F('1.00001') for x in POINTS[side]]
        U, da, Ut, Ua = map(F, SMOOTH[side])
        U *= 1+da
        gradient = w*norm(point[1:3])
        htt = w*w*point[3]+u*w*point[1]
        hta = w*w*point[4]+u*w*point[2]
        haa = w*w*point[5]+u*w*point[1]
        dc = max(F(3,2)/(nodes[3]-nodes[0]), F(3,2)/(nodes[9]-nodes[6]))
        l2 = U*gradient
        h1 = norm([OMEGA*l2,
                   (dc*U+Ut)*gradient+2*U*norm([htt,hta]),
                   Ua*gradient+2*U*norm([hta,haa])])
        ph = root(amax/amin)*(h1+norm([lt,la])*l2)
        pl = root(amax/amin)*l2
        if not ph < H1_FACTOR[side] or not pl < L2_FACTOR[side]:
            raise ArithmeticError('printed test factors do not enclose the exact calculation')
        patches.append(dict(first=first,end=first+9,
            gradient=gradient,cutDerivative=dc,psiL2Factor=l2,psiH1Factor=h1,
            phiL2Factor=pl,phiH1Factor=ph))
    tests = []
    for q in range(2):
        raw = [F(RAW[i][q])*H1_FACTOR[i] for i in range(2)]
        pot = [F(POTENTIAL_L2[i][q])*L2_FACTOR[i] for i in range(2)]
        square = R*R*sum((a+b)**2 for a,b in zip(raw,pot))
        if not square < TARGETS[q]**2:
            raise ArithmeticError('strict published joint source bound failed')
        tests.append(dict(rawWeak=price(R*norm(raw)),
            potential=price(R*norm(pot)),joint=price(root(square)),
            strictBound=str(TARGETS[q])))
    output = dict(input=INPUT,adjointMember=ADJOINT_MEMBER,
        adjointPrice=ADJOINT_PRICE,omega=int(OMEGA),
        scope='smooth second projected source on both actual nine-cell patches',
        patches=[{k:(v if isinstance(v,int) else price(v)) for k,v in p.items()}
                 for p in patches],tests=tests)
    print(json.dumps(output,sort_keys=True,indent=2))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    main(parser.parse_args().source)
