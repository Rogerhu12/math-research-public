"""Lower and upper exact flat-H1 trace Grams of six distributed physical observations."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded


GRID = 2**80
XGRID = 2**40
PGRID = 2**38
QMIN = F('57.19330967')


def ceildiv(a, b):
    return -((-a) // b)


def tanh_bounds(y0, y1):
    if y0 >= 50*GRID:
        return GRID-(GRID >> 68), GRID
    if not 0 <= y0 <= y1 <= 51*GRID:
        raise ValueError('invalid tanh argument')
    lo, hi = y0 // 64, ceildiv(y1, 64)
    a = b = l = h = GRID
    for j in range(1, 32):
        a = a*lo // (GRID*j)
        b = ceildiv(b*hi, GRID*j)
        l += a
        h += b
    h += 1
    for _ in range(6):
        l = l*l // GRID
        h = ceildiv(h*h, GRID)
    return (l-GRID)*GRID // (l+GRID), min(GRID, ceildiv((h-GRID)*GRID, h+GRID))


def forms(widths, j):
    rad = (1+9*j*j)*GRID**2
    lo = isqrt(rad)
    hi = lo + (lo*lo != rad)
    den = 2 if j == 0 else 4
    dl = np.zeros(len(widths)+1, object)
    du = dl.copy()
    room = dl.copy()
    el, eu = [], []
    for i, h in enumerate(widths):
        a, b = tanh_bounds(lo*h.numerator//h.denominator, ceildiv(hi*h.numerator, h.denominator))
        sl, su = lo*a//(den*GRID), ceildiv(hi*b, den*GRID)
        tl, tu = lo*GRID//(den*b), ceildiv(hi*GRID, den*a)
        dl[i:i+2] += sl+tl
        du[i:i+2] += su+tu
        room[i:i+2] += 2*min(sl, tl)
        el.append(sl-tl)
        eu.append(su-tu)
    return dl, np.asarray(el, object), du, np.asarray(eu, object), min(room)


def mult(diag, off, x):
    kx = diag[:,None]*x
    kx[1:] += off[:,None]*x[:-1]
    kx[:-1] += off[:,None]*x[1:]
    return kx


def pd(a):
    z = [row.copy() for row in a]
    for i in range(len(z)):
        pivot = z[i][i]
        if pivot <= 0:
            return False
        for j in range(i+1, len(z)):
            f = z[j][i]/pivot
            for k in range(i+1, len(z)):
                z[j][k] -= f*z[i][k]
    return True


def eig_floor(a):
    n = len(a)
    lo, hi = 0, 2*n*10**9
    while lo+1 < hi:
        mid = (lo+hi)//2
        shifted = [[a[i][j] - (F(mid, 10**9) if i==j else 0) for j in range(n)] for i in range(n)]
        if pd(shifted):
            lo=mid
        else:
            hi=mid
    return str(F(lo, 10**9))


def price(p, q, time):
    widths=[F(float(b))-F(float(a)) for a,b in zip(time,time[1:])]
    h, modes, d = p.shape
    nlo = np.zeros((d,d),object)
    nup = nlo.copy()
    err = F(0)
    for j in range(modes):
        dl, el, du, eu, floor = forms(widths,j)
        v=p[:,j,:].astype(object)
        band = np.zeros((3,h))
        band[1] = np.asarray(dl,float)/GRID
        band[0,1:] = np.asarray(el,float)/GRID
        band[2,:-1] = band[0,1:]
        state = solve_banded((1,1),band,np.asarray(v,float)/PGRID)
        if np.max(abs(state))*XGRID >= 2**52:
            raise ValueError('trial rounding')
        x=np.rint(state*XGRID).astype(np.int64).astype(object)
        b=v*(GRID*XGRID//PGRID)
        kxl,kxu=mult(dl,el,x),mult(du,eu,x)
        rhs=x.T@b+b.T@x
        nlo+=rhs-x.T@kxu
        nup+=rhs-x.T@kxl
        residual=b-kxl
        top=sum(z*z for z in residual.flat)
        err+=F(ceildiv(top*2**100,floor*GRID*XGRID**2),2**100)
    b=GRID*XGRID**2
    low=[[F(int(nlo[i,j]),b) for j in range(d)] for i in range(d)]
    up=[[F(int(nup[i,j]),b)+(err if i==j else 0) for j in range(d)] for i in range(d)]
    cross=[[sum((F(float(x))*int(y) for x,y in zip(q[:,:,i].flat,p[:,:,j].flat) if y),F(0))/PGRID
            for j in range(d)] for i in range(2)]
    all_low=[[QMIN if i==j else F(0) for j in range(2)]+cross[i] for i in range(2)]
    all_low += [[cross[i][j] for i in range(2)]+low[j] for j in range(d)]
    width=max(sum(abs(up[i][j]-low[i][j]) for j in range(d)) for i in range(d))
    return dict(traceFloor=eig_floor(low),completeFloor=eig_floor(all_low),
                traceWidth=str(width),upperResidual=str(err),cross=[[str(z) for z in row] for row in cross],
                traceLower=[[str(z) for z in row] for row in low], traceUpper=[[str(z) for z in row] for row in up])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('proposals',type=Path);ap.add_argument('sha');ap.add_argument('out',type=Path)
    args=ap.parse_args()
    if hashlib.sha256(args.proposals.read_bytes()).hexdigest() != args.sha:
        raise ValueError('different proposals')
    with np.load(args.proposals, allow_pickle=False) as z:
        result={s:price(z[s],z['q'],z['time']) for s in ('domain','range')}
    result['input']=args.sha
    args.out.write_text(json.dumps(result,sort_keys=True)+'\n')
    print({k:(v['traceFloor'],v['completeFloor'],float(F(v['traceWidth']))) for k,v in result.items() if isinstance(v,dict)})
