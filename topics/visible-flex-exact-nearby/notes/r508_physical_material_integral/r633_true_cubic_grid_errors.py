"""Reprice the stored cubic matrix against the physical R497 field on fine angular grids."""
import argparse
import bisect
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from material_terminal_directed import Basis
from material_terminal_slab import PhysicalField, on_cell
from r508_material_scalar import Ball, Scalar
from r508_material_taylor import Taylor, poly
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA

CLOCK = '279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a'
GRID = 8192
CUTOFF = 1800
UP = 1.0000000002
# R497 positive-strip incl both wings, R608 analytic physical parameter columns.
# |C|<12.251, |M|<1.475, |X|<8.206, |J|<.61311^-1.5; |k|=|w²K|<14.64.
TAIL = 2*130*math.exp(-.0219184*(CUTOFF+1))/(-math.expm1(-.0219184))*UP
# cos(pi*CUTOFF/GRID) > 1/1.299.  For any real trig polynomial of degree
# CUTOFF the Bernstein extremal inequality bounds the nearest-grid drop
# at a true maximum by cos(CUTOFF*pi/GRID).
GRID_FACTOR = 1.299

def physical_polynomials(b, coeff):
    j = np.arange(709, dtype=int)
    g = np.arange(b.n, dtype=int)
    index = (j[:,None]*g[None,:]) % b.n
    # Signed native Fourier fields use c0 + 2*sum c_k cos(kx) or
    # 2*sum c_k sin(kx). Include the exact odd zero mode through sin(0)=0.
    ret = []
    for k in range(4):
        m = (b.root.imag if k==1 else b.root.real)[index]
        if np.any(coeff[k,:,709:]!=0):raise ValueError('bank exceeds its 709 stored orders')
        c = coeff[k,:,:709].copy()
        c[:,1:] *= 2
        val = c@m
        # Each real dot has <=709 terms; error < 715u/(1-715u) times its
        # l1 data, plus the 3e-16 absolute Q160 root conversion radius.
        radius = np.sum(abs(c),axis=1)*1e-13 + 1e-100
        ret.append([Ball(t, r) for t,r in zip(val, radius)])
    return ret

def leaf(field, clock, poly4, L, R, lo, hi):
    exact = on_cell(field,clock,lo,hi)
    width=Ball(R)-L
    offset=Taylor.affine(((Ball(lo)-L)+(Ball(hi)-R))/width,(Ball(hi)-lo)/width)
    bound=[]
    for k in range(4):
        # Cubic composition with an affine map incurs only arithmetic error.
        delta=exact[k]-poly(poly4[k],offset)
        bound.append(float(np.max(delta.rng().mag())*UP+1e-90))
    grid=np.array(bound)
    return (GRID_FACTOR*(grid+TAIL)+TAIL)*UP+1e-90

def measure(base, interval, ndiv, floor):
    clock_file=base/'all-clock.ndjson'
    if hashlib.sha256(clock_file.read_bytes()).hexdigest()!=CLOCK:raise ValueError('unexpected original physical clock')
    clock=[json.loads(line) for line in clock_file.read_text().splitlines()]
    stops=[r['r'] for r in clock]
    bank=CollarBank(base/'banks',*interval)
    if sorted(bank.files.values()) != sorted(BANK_SHA):
        raise ValueError('the 24 original compacted coefficient tapes are required')
    b=Basis(GRID)
    phys=PhysicalField(Scalar(base/'meta.json',base/'jets.bin'),b)
    out=[]
    for idx,(hd,_,_) in enumerate(bank.rows):
        if max(hd[2:5]) < floor:continue
        l,r=hd[:2]
        ic=bisect.bisect_right(stops,l);cl=clock[ic]
        if not (cl['l']<=l<r<=cl['r']):raise ValueError('bank/clock mismatch')
        p=physical_polynomials(b,bank.coeff(idx))
        nodes=np.linspace(l,r,ndiv+1)
        fees=np.max([leaf(phys,cl,p,l,r,float(a),float(s)) for a,s in zip(nodes,nodes[1:])],axis=0)
        row=dict(l=l,r=r,header=hd[2:6],physical=fees.tolist())
        print('NATIVE_PHYSICAL_CELL',json.dumps(row),flush=True)
        out.append(row)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--interval',nargs=2,type=float,required=True);p.add_argument('--subdivide',type=int,default=8)
    p.add_argument('--header-floor',type=float,default=4.e-9)
    o=p.parse_args()
    if not 1<=o.subdivide<=256:raise ValueError('meridian subdivision outside validated range')
    rows=measure(o.base,o.interval,o.subdivide,o.header_floor)
    if not rows:raise ValueError('no physical comparison performed')
    o.output.write_text(json.dumps(dict(rows=rows,angularTail=TAIL,grid=GRID,cutoff=CUTOFF,subdivisions=o.subdivide))+'\n')
