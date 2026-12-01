"""Angular and temporal comparison functions for the material-longitude Frenet wing.

For v >= 3/50 the two Frenet angular coefficients suffice.  Supply finite
trigonometric-comparison degrees and bound the sup error for the actual
piecewise R449 frame before any Gram-matrix sampling.
"""
from fractions import Fraction as Q
from math import factorial
from mpmath import iv
from importlib import import_module
import argparse
import json
import numpy as np

A = import_module('3f95_r262_waist_rolled_angular_bounds')
G = import_module('3f95_strong_waist_finite_wing_gram')
iv.dps = 50
CP = np.array([.4981802225607076,.1903605598954601,.0018563577712415549,
    -.00015824807448128469,.000012574236272634878,-.0000009173419491794931,
    .000000059377760527786084,-.0000000031248004808636786])
GATE = [0,0,0,0,0,126,-420,540,-315,70]
SHOOT_ERROR = Q(135703,10**13)


def angular_remainder(gate_degree, native_degree):
    # Only multiples of three occur in the even gate. Its 5th through
    # 9th derivatives jump only at the two ends of six transition arcs.
    if gate_degree % 3 or native_degree < 1:
        raise ValueError('gate cutoff must be a multiple of three')
    tail = Q()
    width = Q(11,100)
    for order in range(5,10):
        at0 = GATE[order]*factorial(order)
        at1 = sum(Q(c*factorial(i),factorial(i-order)) for i,c in enumerate(GATE) if i >= order)
        variation = 6*(abs(at0)+abs(at1))/width**order
        # Double the positive Fourier tail and sum k=3j by a decreasing integral.
        tail += variation/(3*Q(31415926,10**7)*order*gate_degree**order)
    # For |Im xi|<=.2 both |sin(3xi)| and |cos(3xi)|<=cosh(.6)<1.19.
    # The principal w=sqrt(cos(ell)^2 + d^2) satisfies |w-1|<.0036.
    # For k=mean w the real interval gives .999<k<1.002. Thus
    # |w/k-1|<.006, |u(xi)-xi| < 2*pi*.006+.2*.006 < .04.
    # For |Im u|<=.1 invert with xi=u-(u(xi)-xi) on a closed radius-.05
    # disk, Lipschitz constant .006. In the strip the real-native coefficient
    # t0=-k*((cos(ell)^2+2*d^2)*sin(ell)-9*cos(ell)*ell)/w^3
    # has modulus <.25. Its Fourier truncation therefore loses at most:
    exp = iv.exp(-iv.mpf(1)/10)
    native_tail = iv.mpf('0.5') * exp**(native_degree+1)/(1-exp)
    e_gate=A.as_iv(tail)
    # |bhat|<.70 by sum of Chebyshev coefficient moduli.
    if sum(Q(float(abs(x))) for x in CP) >= Q(7,10):
        raise ArithmeticError('shoot polynomial envelope')
    # |t0|<=.25 and lambda0<=.032, both valid over the real circle.
    dl = iv.mpf('.032')*e_gate
    dt = ((iv.mpf('.25')+iv.mpf('.032')*iv.mpf('.70'))*e_gate
          +(1+e_gate)*native_tail+iv.mpf('.032')*A.as_iv(SHOOT_ERROR))
    return float(tail),float(native_tail.b),float(dl.b)*(1+1e-14),float(dt.b)*(1+1e-14)


def angular_nodes(n, count=None):
    # Each midpoint carries a separately verified uniform component error.
    ham,sine,rem=A.primitive()
    lam=iv.sqrt(ham**2-1)
    if not (float(ham.a)>.999 and float(ham.b)<1.002 and float(lam.b)<.032):
        raise ArithmeticError('invalid mean speed')
    estimates={j:A.pair(c)[0] for j,c in sine.items()}
    k=A.pair(ham)[0]
    count=n if count is None else int(count)
    index=np.arange(count)
    # Numerical Newton proposals do not enter the enclosure without its residual check.
    theta=index*(2*np.pi/n)
    xs=theta.copy()
    for _ in range(6):
        xs=theta-sum(c*np.sin((6*j)*xs) for j,c in estimates.items())/k
    result=np.empty((3,count))
    rad=np.zeros(3)
    for i,guess in enumerate(xs):
        exact=2*iv.pi*i/n
        dx=iv.mpf(float(guess))
        residual=dx+(sum(c*iv.sin((6*j)*dx) for j,c in sine.items())+rem)/ham-exact
        err=abs(residual).b/iv.mpf('.998')
        if float(err.b)>2e-12:
            raise ArithmeticError('inverse angular enclosure')
        xi=dx+iv.mpf([-1,1])*err
        l=iv.sin(3*xi)/64
        d=3*iv.cos(3*xi)/64
        cs=iv.cos(l)
        w=iv.sqrt(cs**2+d**2)
        t0=-ham*((cs**2+2*d**2)*iv.sin(l)-9*cs*l)/w**3
        # theta in a period 2*pi/3; the gate is even about 0 and pi/3.
        j=(3*i)%n
        short=2*iv.pi*min(j,n-j)/(3*n)
        t=(short-iv.mpf('.04'))/iv.mpf('.11')
        if float(t.b)<=0:
            g=iv.mpf(0)
        elif float(t.a)>=1:
            g=iv.mpf(1)
        else:
            t=iv.mpf([max(0,t.a),min(1,t.b)])
            g=t**5*(126+t*(-420+t*(540+t*(-315+70*t))))
        for axis,a in enumerate(((1-g)*t0,lam*g*iv.sin(3*exact),lam*g)):
            result[axis,i],r=A.pair(a)
            rad[axis]=max(rad[axis],r)
    if max(rad)>2e-12:
        raise ArithmeticError(('node cancellation bound',rad))
    return result,A.pair(lam)[0],rad


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--angles',type=int,default=48)
    p.add_argument('--gate',type=int,default=1536);p.add_argument('--native',type=int,default=288)
    a=p.parse_args()
    node,lam,err=angular_nodes(a.angles)
    print(json.dumps(dict(stage='finite-comparison-R449-angular-frame',
        degrees=[a.gate,a.native],grid=a.angles,component_coefficient_errors=angular_remainder(a.gate,a.native),
        lambda0=lam,interval_node_errors=err.tolist(),component_abs=np.max(abs(node),axis=1).tolist())))

