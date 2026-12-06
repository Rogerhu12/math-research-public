"""Enclose the signed Herglotz integral on the full Cauchy collar.

Uses the published characteristic bounds, Lobatto-free monotone inverse boxes
and exact integer interval lookups. Replays the boundary flux from stored jets.
"""
import argparse
import bisect
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx

ctx.prec = 140
SCALE = 10**11
THETA_CELLS = 4096
MATERIAL_CELLS = 1024
D = Q(1, 25)
W = Q(3, 10)


def low(a):
    return int((a * SCALE).lower().floor().unique_fmpz()) - 1


def high(a):
    return int((a * SCALE).upper().ceil().unique_fmpz()) + 1


def as_arb(q):
    return arb(q.numerator) / q.denominator


def cos_integral(theta):
    s, c = theta.sin(), theta.cos()
    value = theta
    power = c
    for n in range(2, 65, 2):
        value = (s*power + (n-1)*value)/n
        power *= c*c
    return value


def quadrature():
    half_pi = arb.pi()/2
    imax = cos_integral(half_pi)
    rows = []
    for i in range(THETA_CELLS+1):
        angle = half_pi*i/THETA_CELLS
        c, s = angle.cos(), angle.sin()
        i0, i1 = cos_integral(angle), imax - cos_integral(half_pi-angle)
        rows.append((angle, 22*i0, 22*i1, 22*c**64, 22*s**64))
    return rows, half_pi+22*imax


def records(rows,tlo,thi):
    # The material station is affine in phase at each fixed angle.
    alo, ahi, pmin, pmax = [], [], [], []
    phases = [as_arb(t) for t in {tlo,thi}]
    for j,(angle,ic,is_,c,s) in enumerate(rows):
        values = [angle+(1-t)*ic+t*is_ for t in phases]
        alo.append(min(low(x) for x in values))
        ahi.append(max(high(x) for x in values))
        if j==THETA_CELLS:
            break
        cn,sn = rows[j+1][3:]
        # cos^64 decreases, sin^64 increases on a single quadrant.
        pmin.append(min(low((1+(1-t)*cn+t*s)/25) for t in phases))
        pmax.append(max(high((1+(1-t)*c+t*sn)/25) for t in phases))
    assert all(a<=b for a,b in zip(alo,alo[1:]))
    assert all(a<=b for a,b in zip(ahi,ahi[1:]))
    return alo,ahi,pmin,pmax


def angles_at_foot(record,ls,us):
    alo,ahi,pmin,pmax = record
    start = max(0,bisect.bisect_left(ahi,ls)-1)
    end = min(THETA_CELLS,bisect.bisect_right(alo,us))
    assert start < end
    # The two characteristics have opposite signs but both feet stay
    # within .93 W of s. Reflections fold that window into one quadrant.
    # Along each characteristic tan(A) or tan(B) rises by < .00026.
    return (Q(min(pmin[start:end]),SCALE),
            Q(max(pmax[start:end]),SCALE)+Q(26,100000))


def directed():
    rows,quarter = quadrature()
    original = records(rows,Q(0),Q(0))
    phases = [Q(90+i,100) for i in range(6)]
    total = []
    for t0,t1 in zip(phases,phases[1:]):
        current = records(rows,t0,t1)
        signed = Q(0)
        for i in range(MATERIAL_CELLS):
            ls = max(0,low(quarter*i/MATERIAL_CELLS-as_arb(W)*arb(93)/100))
            us = min(high(quarter),high(quarter*(i+1)/MATERIAL_CELLS+as_arb(W)*arb(93)/100))
            p0,p1 = angles_at_foot(original,ls,us)
            q0,q1 = angles_at_foot(current,ls,us)
            left,right = p0-q1,p1-q0
            product = min(left*left,right*right,left*right)
            if product >= 0:
                lower = D*D*product/(p1*q1)*Q(18,10)
            else:
                lower = D*D*product/(p0*q0)*10*Q(1001,1000)
            # Bound each term downwards before summing to prevent growth
            # of Fraction denominators across the full quadrature.
            signed += Q((lower * SCALE).__floor__(),SCALE)
        bound = as_arb(signed)*quarter*4*as_arb(W)/MATERIAL_CELLS
        assert bound > arb(0)
        total.append({"t0":str(t0),"t1":str(t1),"full_half_collar_lower":str(bound)})
    return total


def edge(npz):
    with np.load(npz) as data:
        j, normal = data["jets"][-1], -data["N"][-1]
        period = float(data["angular_period"])
    X,V,U,Xvv,Xvs,Xss = j.transpose(1,0,2)
    P = np.linalg.norm(U,axis=1)
    E = U/P[:,None]
    dot = lambda a,b: np.einsum("ij,ij->i",a,b)
    return dict(k=dot(Xss,normal)/P**2, m=dot(Xvs,normal)/P,
                tV=dot(X,V), tE=dot(X,E), w=P*period/len(P))


def replay(folder):
    initial = edge(next(folder.rglob("negative-whole-circle-0.npz")))
    result = []
    for i in range(5):
        current = edge(next(folder.rglob(f"negative-whole-circle-{i}.npz")))
        flux = ((initial["k"]-current["k"])*(initial["tV"]-current["tV"])
                -(initial["m"]-current["m"])*(initial["tE"]-current["tE"]))
        result.append(float(np.sum(initial["w"]*flux)))
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    a=parser.parse_args()
    print("CERTIFIED_COLLAR",json.dumps(directed()),flush=True)
    print("FIVE_STORED_BOUNDARY_FLUXES",json.dumps(replay(a.archive)),flush=True)
