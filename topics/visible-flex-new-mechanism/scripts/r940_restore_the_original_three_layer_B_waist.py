"""Restore the exact initial B jets using the original R2710 signed checker."""
import json
import math
from pathlib import Path

import coupled as src
from flint import arb, ctx

from waist import price


def initial_b():
    ctx.prec = 640
    side, time = 0, 0.
    # These are the three physical initial words actually selected by raw_layers()[0].
    # Calling its unmodified implementation also checks the positive-time archives.
    cols = src.raw_layers()[0]
    assert len(cols) == 3
    spl = [src.shape(side,*col) for col in cols]
    spectral = src.spectral_position(side,time,src.load_inputs())
    d = arb(1)/8192
    assert d < src.q(src.xk[1]) and all(d<knots[1] for knots,L,v in spl)
    modes = max(26, max(m+1 for _,m in spectral), max(2*L for _,L,_ in spl))
    row = [[[arb(0) for _ in range(3)] for _ in range(modes)] for _ in range(3)]
    # The R2710 native(time=0) return is exactly the first control row at the waist.
    for j in range(3):
        for m in range(26):
            for h in range(3):
                row[j][m][h] = src.q(src.U0[0,0,0,j,m,h])
    for (h,m), poly in spectral.items():
        for j in range(3):
            row[j][m][h] += poly[j]*math.factorial(j)
    for knots,L,v in spl:
        F = src.spline(knots,L,v,arb(0),d)
        for h in range(3):
            for i in range(L):
                m=2*i+int(h!=2)
                for j in range(3):
                    row[j][m][h] += math.factorial(j)*F[j,h*L+i]/d**j
    assert all(abs(row[j][m][h].rad())<arb('1e-24')
               for j in range(3) for m in range(modes) for h in range(3))
    return row


if __name__ == '__main__':
    row = initial_b()
    Path('waist-jets-B.json').write_text(json.dumps([[[str(x) for x in v] for v in layer] for layer in row]))
    print('B_AXES', [str(sum(row[0][m][0] for m in range(len(row[0])))),
                     str(sum(row[0][m][1]*([0,1,0,-1][m%4]) for m in range(len(row[0]))))],flush=True)
    print('WAIST B',json.dumps(price(row,8192,.3300)),flush=True)
