"""Price the original R2118 waist by its induced Gauss curvature and arclength."""
import hashlib
import io
import json
import math
import sys
import zipfile
from pathlib import Path

import numpy as np
from flint import arb, ctx


def checked_native(path):
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60'
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        state = z.read('coupled-state.npz')
    assert hashlib.sha256(state).hexdigest() == '99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6'
    with np.load(io.BytesIO(state), allow_pickle=False) as data:
        # stage, control, radial knot, radial derivative, harmonic, coordinate
        U = data['U']
        assert U.shape[:4] == (3, 26, 353, 3) and U.shape[-2:] == (26, 3)
        return U[0, 0, 0].copy(), U[-1, -1, 0].copy()


def bounds(value):
    # All exported quantities in these sums are <100 in absolute value.
    assert abs(value) < 100
    return float(value.lower())-1e-12, float(value.upper())+1e-12


def price(row, cells, radius):
    ctx.prec = 100
    pi = arb.pi()
    dq = pi/(2*cells)
    scale = arb(str(radius))
    modes = len(row[0])
    u = [[[x if isinstance(x,arb) else arb(float(x)) for x in m] for m in jets] for jets in row]
    ds, turn = [], []
    init_curv, gauss = [100., 0.], [100., -100.]
    for j in range(cells):
        # Half-open angle cells may be treated as closed throughout.
        angle = (arb(j) + arb('.5','.5')) * dq
        S, C = [(m*angle).sin() for m in range(modes)], [(m*angle).cos() for m in range(modes)]
        Xq = -sum(m*u[0][m][0]*S[m] for m in range(1,modes))
        Yq =  sum(m*u[0][m][1]*C[m] for m in range(1,modes))
        Xqq = -sum(m*m*u[0][m][0]*C[m] for m in range(1,modes))
        Yqq = -sum(m*m*u[0][m][1]*S[m] for m in range(1,modes))
        Xrr = sum(u[2][m][0]*C[m] for m in range(modes))
        Yrr = sum(u[2][m][1]*S[m] for m in range(modes))
        Zr = sum(u[1][m][2]*C[m] for m in range(modes))
        speed2 = Xq**2+Yq**2
        assert speed2 > 0 and abs(Zr)>0
        speed = speed2.sqrt()
        det1, det2 = Xq*Yqq-Yq*Xqq, Xq*Yrr-Yq*Xrr
        curvature = det1/(speed*speed2)
        K = det1*det2/(speed2**2*Zr**2)
        rlo,rhi = bounds(curvature)
        klo,khi = bounds(K)
        init_curv = [min(init_curv[0],rlo),max(init_curv[1],rhi)]
        gauss = [min(gauss[0],klo),max(gauss[1],khi)]
        ds.append(bounds(speed*dq))
        turn.append(bounds(scale*abs(K)*speed*dq))
    remaining_lo, remaining_hi = math.fsum(z[0] for z in ds), math.fsum(z[1] for z in ds)
    length = [remaining_lo-1e-8,remaining_hi+1e-8]
    pre_lo=pre_hi=price_lo=price_hi=0.
    for d,m in zip(ds,turn):
        lo=max(0., pre_lo-1e-8, math.pi/2-(remaining_hi+1e-8)/radius-1e-8)
        remaining_lo -= d[0]
        hi=min(math.pi/2,max(0.,pre_hi+m[1]+1e-8,math.pi/2-(remaining_lo-1e-8)/radius+1e-8))
        assert lo<=hi+1e-8 and lo<=math.pi/2+1e-8
        price_lo+=d[0]*math.sin(min(lo,math.pi/2))
        price_hi+=d[1]*math.sin(hi)
        remaining_hi-=d[1]
        pre_lo+=m[0]
        pre_hi+=m[1]
    return dict(radius=radius,quadrant_length=length,source_waist_curvature=init_curv,
                gaussian_range=gauss,integrated_minimum_turn=[pre_lo-1e-8,pre_hi+1e-8],
                sharp_half_axis=[price_lo-1e-7,price_hi+1e-7])


if __name__=='__main__':
    initial, last=checked_native(sys.argv[1])
    Path('waist-jets.json').write_text(json.dumps(dict(initial=initial.tolist(),last=last.tolist())))
    for row,name in ((initial,'initial'),(last,'last')):
        result=price(row,8192,.33050)
        print('WAIST',name,json.dumps(result),flush=True)
