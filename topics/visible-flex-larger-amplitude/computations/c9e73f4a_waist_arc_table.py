"""Outward midpoint Taylor coefficients for the normalized physical-waist arclength correction.

For each of N closed quadrant cells, return f, f', ..., f^(5) at its
center and f^(6) over the whole cell, for f(u)=alpha_Gamma(u)-u. All
derivatives use the unscaled angle u in radians.
"""
import argparse
import json
import math
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from mpmath import iv
from c9e73f4a_true_arclength import HARD,enclosure,exact_endpoint,interval,quadrature,speed_squared

def ends(x):
    return tuple(map(exact_endpoint,x._mpi_))

def enclosed(a,b):
    if a>b:
        raise ArithmeticError('reversed interval')
    return iv.mpf([interval(a).a,interval(b).b])

def binary64(value):
    a,b=ends(value)
    lo,hi=float(a),float(b)
    if not math.isfinite(lo) or not math.isfinite(hi):
        raise ArithmeticError('nonfinite coefficient')
    if Q.from_float(lo)>a:
        lo=math.nextafter(lo,-math.inf)
    if Q.from_float(hi)<b:
        hi=math.nextafter(hi,math.inf)
    return [lo,hi]

def speed_jets(coeff,u,order):
    # Coefficients of the Taylor polynomial at u, not raw derivatives.
    trig=[(k,a,iv.cos(k*u),iv.sin(k*u)) for k,a in coeff]
    s0=sum(a*c for k,a,c,s in trig)
    lower,upper=ends(s0)
    floor=Q(9,16)**2  # Proved on the identical polynomial by enclosure().
    if upper<floor:
        raise ArithmeticError('inconsistent imported squared-speed floor')
    j=[iv.sqrt(enclosed(max(lower,floor),upper))]
    for d in range(1,order+1):
        S=sum(a*k**d*(c,-s,-c,s)[d%4] for k,a,c,s in trig)/factorial(d)
        j.append((S-sum(j[i]*j[d-i] for i in range(1,d)))/(2*j[0]))
    return j

def generate(path,n):
    if n<64:
        raise ValueError('use at least 64 whole quadrant cells')
    proof=enclosure(path)
    a0,b0=map(Q,proof['radius'])
    g=speed_squared(path)
    coeff=[(k,interval(c)) for k,c in enumerate(g) if c]
    roots=quadrature()
    # A half-cell has width pi/(4N), i.e. 32/N of the old pi/128.
    # The parent proof gives the Gaussian *average* error before that scaling.
    trunc=Q(proof['analytic_quadrature_average_error_upper'])*Q(32,n)**24
    eps=enclosed(-trunc,trunc)
    prefix=[iv.mpf(0)]
    for j in range(2*n):
        avg=iv.mpf(0)
        for x,w in roots:
            u=iv.pi*(2*j+1+x)/(8*n)
            S=sum(a*iv.cos(k*u) for k,a in coeff)
            avg+=w*iv.sqrt(S)/2
        # Contributions to (2/pi)*integral speed, so the full sum is r.
        prefix.append(prefix[-1]+(avg+eps)/(2*n))
    al,be=ends(prefix[-1])
    r=enclosed(max(a0,al),min(b0,be))
    tab=[]
    ang=[]
    for j in range(n+1):
        ang.append(binary64((iv.pi/2)*prefix[2*j]/r))
        if j==n:
            break
        x=Q(2*j+1,2*n);center=iv.pi*interval(x)/2
        cell=iv.mpf([(iv.pi*j/(2*n)).a,(iv.pi*(j+1)/(2*n)).b])
        jj=speed_jets(coeff,center,4)
        shift=(iv.pi/2)*(prefix[2*j+1]-r*interval(x))/r
        v=[shift,jj[0]/r-1]
        v.extend(factorial(k)*jj[k]/r for k in range(1,5))
        v.append(factorial(5)*speed_jets(coeff,cell,5)[5]/r)
        tab.append([binary64(t) for t in v])
    # Exact endpoint normalization of alpha_Gamma.
    ang[0]=[0.,0.]
    ang[-1]=binary64(iv.pi/2)
    return dict(source_sha256=HARD,quadrant_cells=n,coordinate="native radians u",
                radius=binary64(r),radius_rational=[str(x) for x in ends(r)],
                half_panel_gaussian_average_error=str(trunc),prefix_alpha=ang,
                midpoint_f0_to_f5_and_cell_f6=tab)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('collar',type=Path)
    p.add_argument('--cells',type=int,default=256)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    out=generate(a.collar,a.cells)
    a.out.write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
    t=out['midpoint_f0_to_f5_and_cell_f6']
    M=max(max(abs(l),abs(r)) for l,r in (row[6] for row in t))
    h=math.pi/(4*a.cells)
    print(json.dumps(dict(source=HARD,cells=a.cells,actual_rows=len(t),
                          radius=out['radius'],max_abs_cell_f6=M,
                          max_center_width=[max(row[j][1]-row[j][0] for row in t) for j in range(6)],
                          illustrative_binary64_cell_remainder=[M*h**(6-j)/factorial(6-j) for j in range(4)])))

if __name__=='__main__':
    main()
