"""Insert both ascending-crown knot levels in exact rationals before rounding the real 32/16 controls once."""
from bisect import bisect_right
from fractions import Fraction as Q
import numpy as np


def evaluate(knots, controls, degree, t):
    k = min(len(controls)-1, bisect_right(knots,t)-1)
    current=[list(row) for row in controls[k-degree:k+1]]
    for r in range(1,degree+1):
        for j in range(degree,r-1,-1):
            left=knots[k-degree+j]
            right=knots[k+j-r+1]
            w=(t-left)/(right-left)
            current[j]=[(1-w)*a+w*b for a,b in zip(current[j-1],current[j])]
    return current[degree]


def transfer(fixed, x, length):
    nested=fixed.nested
    n,m=8,8
    channels=3*m+2
    original_knots=nested.knot_vector(n)
    zero=[Q(0)]*channels
    controls=[list(zero) for _ in range(3)]
    controls.extend([[nested.rational(v) for v in row] for row in x.reshape(n-1,channels)])
    controls.extend([list(zero) for _ in range(3)])
    original=[list(row) for row in controls]
    knots=original_knots
    inserted=[]
    for spans in (16,32):
        target=nested.knot_vector(spans)
        extra=sorted(set(target)-set(knots))
        for value in extra:
            knots,controls=nested.insert(knots,controls,value)
        if knots!=target or len(controls)!=spans+5 or any(any(q) for q in controls[:3]+controls[-3:]):
            raise ArithmeticError("Incorrect exact nested knots or nonzero physical endpoint controls")
        inserted.append(len(extra))
    values=np.asarray(controls,dtype=float)
    fine=np.zeros((31,50))
    fine[:,:channels]=values[3:-3]
    error=[[nested.rational(v)-q for v,q in zip(row,exact)] for row,exact in zip(values,controls)]
    frequencies=[3*j+1 for j in range(m+1) for axis in range(3) if axis!=1 or j]
    width=nested.rational(length)
    old_knots,old_controls=original_knots,original
    new_knots,new_controls=knots,controls
    error_knots=knots
    checks=0
    bounds={}
    probes=[Q(0),Q(1,16),Q(7,23),Q(1,2),Q(43,64),Q(53,64),Q(1)]
    for a in range(3):
        for t in probes:
            if evaluate(old_knots,old_controls,5-a,t)!=evaluate(new_knots,new_controls,5-a,t):
                raise ArithmeticError("Exact nonzero real-source Boehm jets changed")
            checks+=channels
        for b in range(3-a):
            q=max(sum(abs(c)*f**b for c,f in zip(row,frequencies)) for row in error)/width**a
            bounds[f"{a},{b}"]=dict(exact=[str(q.numerator),str(q.denominator)],upper=nested.upper_float(q))
        if a<2:
            old_knots,old_controls=nested.lower_derivative(old_knots,old_controls,5-a)
            new_knots,new_controls=nested.lower_derivative(new_knots,new_controls,5-a)
            error_knots,error=nested.lower_derivative(error_knots,error,5-a)
    return fine.ravel(),dict(spaces=[[8,8],[16,12],[32,16]],exact_knot_insertions=inserted,
         intermediate_roundings=0,final_control_roundings=1,exact_de_boor_comparisons=checks,
         all_six_physical_jet_rounding_bounds=bounds)


def fixture(fixed):
    x=np.array([((i*19)%47-23)/128. for i in range(7*26)])
    _,audit=transfer(fixed,x,.4089625397995302)
    if audit["exact_de_boor_comparisons"]!=546:
        raise ArithmeticError("Missing the nonzero exact transfer comparison")
    return audit
