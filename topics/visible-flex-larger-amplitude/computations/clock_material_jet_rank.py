"""Check the intrinsic rank forced by the literal 45 material-jet constraints.

The input is a JetClock checkpoint. The exact isometry group conclusion
requires a globally Riemannian metric satisfying this point jet. The optional
radius treats all 45 raw tensor derivatives as independently uncertain by that
absolute amount. No world coefficients, geometry fit or FFT enter this check.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import clock_intrinsic_rank as arithmetic


def evaluate_pin(derivatives, radius):
    order = [(a,b) for a in range(5) for b in range(5-a)]
    if (derivatives.shape != (3,15) or np.iscomplexobj(derivatives)
            or not np.isfinite(derivatives).all() or radius < 0):
        raise ValueError("expected three real finite material 4-jets and a nonnegative radius")
    I, Jet, unit = arithmetic.I, arithmetic.Jet, arithmetic.B
    one_over_two = I(unit//2,unit//2)
    one_over_four = I(unit//4,unit//4)
    fields = []
    for row in derivatives:
        coefficients = {}
        for (a,b), value in zip(order,row):
            center = Fraction.from_float(float(value))
            fac = math.factorial(a)*math.factorial(b)
            left,right = (center-radius)*unit/fac,(center+radius)*unit/fac
            coefficients[a,b] = I(left.numerator//left.denominator,
                                  arithmetic.ceildiv(right.numerator,right.denominator))
        fields.append(Jet(coefficients))
    E,F,G = fields
    determinant=E*G-F*F
    if min(E.a[0,0].lo,determinant.a[0,0].lo) <= 0:
        raise ArithmeticError("positive metric at the material point is not certified")
    di=determinant.reciprocal()
    def ds(z):
        return z.diff(0)
    def dq(z):
        return z.diff(1)
    # Brioschi's formula, using only the determinant and its reciprocal.
    a,b=ds(G)-dq(F),dq(E)-ds(F)
    delta=(E*(ds(F)*dq(G)-ds(G)*dq(F))-ds(E)*(F*dq(G)-G*dq(F))
           +dq(E)*(F*ds(G)-G*ds(F)))
    K=-(ds(a)+dq(b))*di*one_over_two
    K+=(a*ds(determinant)+b*dq(determinant)-delta)*di*di*one_over_four
    ks,kq=ds(K),dq(K)
    S=(G*ks*ks-(F*ks*kq)*arithmetic.intval(2)+E*kq*kq)*di
    return (ks*dq(S)-kq*ds(S)).a[0,0]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("state",type=Path)
    p.add_argument("--absolute-uncertainty",default="0",type=Fraction)
    p.add_argument("--expect-sha256")
    p.add_argument("--inside",nargs=2,metavar=("LEFT","RIGHT"))
    args=p.parse_args()
    digest=hashlib.sha256(args.state.read_bytes()).hexdigest()
    if args.expect_sha256 and digest!=args.expect_sha256:
        raise ValueError("unrecognized input SHA-256")
    with np.load(args.state,allow_pickle=False) as A:
        if not np.array_equal(A["pin_frequency"],np.arange(15)):
            raise ValueError("not the JetClock material-coordinate fourth-jet schema")
        jac=evaluate_pin(A["pin_coefficient"],args.absolute_uncertainty)
    if jac.lo<=0<=jac.hi:
        raise ArithmeticError("rank interval contains zero")
    if args.inside:
        left,right=map(Fraction,args.inside)
        if not left < Fraction(jac.lo,arithmetic.B) <= Fraction(jac.hi,arithmetic.B) < right:
            raise ArithmeticError("requested strict rank interval failed")
    print(json.dumps(dict(sha256=digest,materialPoint=["pi/6","pi/8"],
                         absoluteRadius=str(args.absolute_uncertainty),
                         denominator=str(arithmetic.B),
                         numerators=[str(jac.lo),str(jac.hi)],
                         approximateJacobian=[jac.lo/arithmetic.B,jac.hi/arithmetic.B])))


if __name__=="__main__":
    main()

