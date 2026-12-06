"""Price the complete horizontal reflection double directly from frozen directed disk enclosures."""
import json
from math import isqrt
from pathlib import Path

import numpy as np

S = 10_000_000
RADII = (380, 385, 390, 395, 398, 399, 400, 405, 410, 413)
GATES = ((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))


def floorroot(x):
    assert x.min() >= 0
    n = np.sqrt(x.astype(np.float64)).astype(np.int64)
    n -= (n * n > x)
    n += ((n + 1) * (n + 1) <= x)
    assert ((n * n <= x) & ((n + 1)**2 > x)).all()
    return n


def updiv(x, d):
    return -((-x) // d)


def height_interval(c, error, limit, sufficient):
    cap = limit - error if sufficient else limit + error
    rho2 = c[...,0]**2 + c[...,1]**2
    radicand = cap**2 - rho2
    if cap.min() < 0 or radicand.min() < 0:
        return [10*S, -10*S]
    span = floorroot(radicand) + int(not sufficient)
    return [int((c[...,2]-span).max()), int((c[...,2]+span).min())]


def disk():
    X, N, eX, eN, ids = [], [], [], [], []
    for f in sorted(Path('input').glob('*/source.npz')):
        with np.load(f) as data:
            assert int(data['support_scale']) == S and int(data['angular_quadrant_count'])==384
            ids.extend(data['polar_index'].tolist())
            v = data['scaled_local_xyz_n'].astype(np.int64)
            ep = data['scaled_radius_errors'].astype(np.int64)
            assert v.shape == (48,2322,6) and np.all(ep>=0)
            pr = data['price_radius'].astype(np.int64)
            assert pr.min()>=0 and pr.max()<15_000_000
            X.append(v[...,:3]); N.append(v[...,3:])
            eX.append(ep[...,0] + updiv(pr*2046, 10**6))
            eN.append(ep[...,1] + updiv(pr*2046*2415662, 10**12))
    assert sorted(ids)==list(range(384))
    return [np.concatenate(a) for a in (X,N,eX,eN)]


def main():
    X,N,eX,eN=disk()
    rows=[]
    for m in RADII:
        r=m*(S//1000)
        c={i:(1000*X+i*m*N+500)//1000 for i in (-1,0,1)}
        e={i:eX+updiv(abs(i)*m*eN,1000)+2 for i in (-1,0,1)}
        zlo={i:int((c[i][...,2]-e[i]).min()) for i in c}
        zhi={i:int((c[i][...,2]+e[i]).max()) for i in c}
        # All heights and all radii use 10^-7 of the actual unscaled physical length.
        below=min([zlo[0]]+[(zlo[a]+zlo[b]-k*r)//2 for a,b,k in GATES])
        above=max([zhi[0]]+[int(updiv(zhi[a]+zhi[b]+k*r,2)) for a,b,k in GATES])
        # Requiring every cross-component bare chord at least 2r also vacates the BLW shortcut gate.
        farbelow=zlo[0]-r
        farabove=zhi[0]+r
        for inward in (-1,1):
            low,high=height_interval(c[inward],e[inward],4*r,True)
            outside=height_interval(c[inward],e[inward],4*r,False)
            for side in ('below','above'):
                hg=[low,min(high,below)] if side=='below' else [max(low,above),high]
                far=[hg[0],min(hg[1],farbelow)] if side=='below' else [max(hg[0],farabove),hg[1]]
                row=dict(m=m,center_sign=inward,side=side,diameter_heights=[low,high],diameter_necessary=outside,
                         six_gates=hg,far_bare_and_six=far,offset_z_min=zlo,offset_z_max=zhi)
                if hg[0] <= hg[1]:
                    interval=far if far[0]<=far[1] else hg
                    h=sum(interval)//2
                    shifted=c[inward].copy(); shifted[...,2]-=h
                    size=2*r+2*int((floorroot(np.sum(shifted**2,axis=-1))+1+e[inward]).max())
                    gaps=[(zlo[a]+zlo[b]-2*h-k*r) if side=='below' else (2*h-zhi[a]-zhi[b]-k*r)
                          for a,b,k in GATES]
                    bare=(2*zlo[0]-2*h) if side=='below' else (2*h-2*zhi[0])
                    row.update(h=h,D=size,six_gaps=gaps,bare=bare)
                rows.append(row)
                print('HORIZONTAL_DOUBLE',m,inward,side,hg,far,row.get('D'),row.get('h'),flush=True)
    Path('result').mkdir(exist_ok=True)
    Path('result/complete-horizontals.json').write_text(json.dumps(rows,sort_keys=True,indent=1)+'\n')


if __name__=='__main__':
    main()
