"""Enclose all eight complete axial lengths of the saved mixed world disk by certified chord and acceleration estimates."""
from fractions import Fraction as Rat
from math import comb
from pathlib import Path
import json
import sys

import numpy as np
from flint import arb, arb_poly, ctx

from joined_material import member


def binary(v):
    return Rat.from_float(float(v))


def ball(v):
    return arb(v.numerator) / v.denominator


def spline_piece(knots, sample):
    """Global monomials for every true Cox--de Boor piece on the selected span."""
    q = [[Rat(int(l <= sample < h))] for l, h in zip(knots, knots[1:])]
    for order in range(1, 4):
        nxt = []
        for i in range(len(q) - 1):
            c = [Rat(0)] * (order + 1)
            gap = knots[i + order] - knots[i]
            if gap:
                for j, z in enumerate(q[i]):
                    c[j] -= knots[i] * z / gap
                    c[j + 1] += z / gap
            gap = knots[i + order + 1] - knots[i + 1]
            if gap:
                for j, z in enumerate(q[i + 1]):
                    c[j] += knots[i + order + 1] * z / gap
                    c[j + 1] -= z / gap
            nxt.append(c)
        q = nxt
    return q


def gaussian_real(z, exponent):
    return [binary(z.real), -binary(z.imag), -binary(z.real), binary(z.imag)][exponent % 4]


def exact_axis(C, coefficients, scale, axis):
    nk = C.shape[1]
    base = [[Rat(0)] * (nk + 8) for _ in range(3)]
    for p in range(5):
        for n in range(nk):
            mult = 1 if n in (0, nk - 1) else 2
            for d in range(3):
                v = mult * gaussian_real(C[p, n, d], axis * n)
                for j in range(p + 1):
                    base[d][n + 2*j] += (-1)**j * comb(p, j) * v
    data = []
    for n in range(len(coefficients)):
        row = []
        for i in range(len(coefficients[n])):
            a = Rat(2 if n else 1) * binary(scale[n, i])
            if (n == 0 and i < 2) or (n in (1, 2) and i == 0):
                a = Rat(0)
            row.append([a * gaussian_real(z, axis * n) for z in coefficients[n, i]])
        data.append(row)
    return [arb_poly([ball(x) for x in b]) for b in base], data


def knot_vector(parts):
    # The actual program uses np.linspace. Preserve its endpoint floats as dyadics.
    return [Rat(0)] * 3 + [binary(x) for x in np.linspace(0, 1, parts + 1)] + [Rat(1)] * 3


def piece_list(base, data, control, amount, radial_knots, control_knots):
    breaks = sorted(set(radial_knots) | {v*v for v in control_knots})
    out = []
    for left, right in zip(breaks, breaks[1:]):
        midpoint = (left + right) / 2
        b = spline_piece(radial_knots, midpoint)
        # Determine the straight-rho spline span using exact squared endpoints.
        kk = sorted(set(control_knots))
        j = next(i for i in range(len(kk)-1) if kk[i]**2 < midpoint < kk[i+1]**2)
        a = spline_piece(control_knots, (kk[j]+kk[j+1])/2)[3:-3]
        assert len(control) == len(a)
        p = [[Rat(0)] * (len(data)+6) for _ in range(3)]
        for n, row in enumerate(data):
            for i, xyz in enumerate(row):
                for deg, val in enumerate(b[i]):
                    for d in range(3):
                        p[d][n+2*deg] += val * xyz[d]
        for row, basis in zip(control, a):
            for d in range(3):
                for deg, val in enumerate(basis):
                    p[d][deg] += amount * val * binary(row[d])
        xy = [base[d]+arb_poly([ball(c) for c in p[d]]) for d in range(3)]
        out.append((left,right,xy))
    return out


def enclosure(pieces, subdivisions):
    # Exact chord total is a lower bound. The squared-velocity Poincare estimate
    # gives its additive upper error without assuming a pointwise lower speed.
    energy = arb(0)
    for a, b, p in pieces:
        acc = [f.derivative().derivative() for f in p]
        primitive = sum((v*v for v in acc), arb_poly([])).integral()
        energy += primitive(ball(b).sqrt()) - primitive(ball(a).sqrt())
    if not energy > 0:
        raise ValueError(('unresolved squared acceleration integral',str(energy)))
    chords = arb(0)
    h = arb(1)/subdivisions
    minimum = None
    iw = 0
    previous = [p(arb(0)) for p in pieces[0][2]]
    for i in range(1, subdivisions+1):
        t = Rat(i,subdivisions)
        while t*t > pieces[iw][1]:
            iw += 1
        x = [p(ball(t)) for p in pieces[iw][2]]
        length = sum(((a-b)**2 for a,b in zip(x,previous)),arb(0)).sqrt()
        chords += length
        speed = length.lower()/h
        if minimum is None or speed < minimum:
            minimum = speed.lower()
        previous = x
    if not minimum > 0:
        raise ValueError('unresolved chord lower speed')
    remainder = h*h*energy/(2*arb.pi()**2*minimum)
    return chords.lower(),(chords+remainder).upper(),energy.upper(),minimum


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4])
    out.mkdir(exist_ok=True)
    ctx.prec=224
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:
        C,co,scale,ctrl=[z[k] for k in ('parent_fourier','added_bspline','scale','axis_control_coefficients')]
        parts=int(z['parts'])
    goal_lo=ball(Rat('5.60846617'));goal_hi=ball(Rat('5.60852683'))
    intervals=[]
    for axis in range(4):
        base,data=exact_axis(C,co,scale,axis)
        results=[]
        for amount in (Rat(9,10),Rat(11,10)):
            pieces=piece_list(base,data,ctrl[axis],amount,knot_vector(parts),knot_vector(14))
            for n in (512,2048,8192,32768):
                lo,hi,E,m=enclosure(pieces,n)
                side=-1 if hi<goal_lo else 1 if lo>goal_hi else 0
                if side:
                    break
            results.append(dict(amplitude=str(amount),subintervals=n,lower=str(lo),upper=str(hi),
                                squared_acceleration_upper=str(E),minimum_chord_speed=str(m),side=side))
        if results[0]['side']*results[1]['side']!=-1:
            raise ArithmeticError((axis,results))
        intervals.append(results)
        print('TWO_DIRECTED_MERIDIAN_LENGTH_BRACKETS',axis,json.dumps(results),flush=True)
    (out/'four-directed-independent-physical-length-brackets.json').write_text(json.dumps(intervals))
    print('ALL_FOUR_TRUE_MIXED_DISK_ARCLENGTH_EQUATIONS_HAVE_ROOTS',json.dumps(dict(axes=4,sign_changes=4)),flush=True)


if __name__=='__main__':
    main()
