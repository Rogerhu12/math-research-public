"""Integer and rational costs for the locked two-foot subprincipal gauge."""
from fractions import Fraction as F
from math import isqrt
import json

Q = F
def endpoint():
    p, p2 = F(".70040359"), F("2.249091")
    m, b, c = F(".65643044"), F("2.097284"), F("333.93424")
    x1 = 1/(p*m)
    x2 = p2/(p**3*m*m) + b/(p*m**3)
    w1, w2 = F("1.390622")/3, F("18.050063")/9
    g0 = w1*x1/4 + F(5,72)*b/m**2
    g1 = (w2*x1*x1+w1*x2)/4 + F(5,72)*(c/m**3+2*b*b/m**4)
    assert g0 < F(".590053") and g1 < F("90.634")
    return g0, g1

def atan_bounds(d):
    partial = sum(F((-1)**n,(2*n+1)*d**(2*n+1)) for n in range(48))
    return partial, partial + F(1,97*d**97)

a0,a1=atan_bounds(5)
b0,b1=atan_bounds(239)
pi_lo,pi_hi=16*a0-4*b1,16*a1-4*b0
# alpha=(-1114+3 sqrt3)/1693. Truncate sqrt3 by integer square root.
scale=10**60
z=isqrt(3*scale**2)
alpha_lo=F(-1114*scale+3*z,1693*scale)
alpha_hi=alpha_lo+F(3,1693*scale)
def angular_denominator(j):
    if j<1: raise ValueError("positive Fourier index required")
    a,b = j*alpha_lo,j*alpha_hi
    n=(a+F(1,2))//1
    if (b+F(1,2))//1==n:
        dist=max(F(0),a-n,n-b)
        # Monotonicity of true sin on [0,pi/2]; lower Taylor bound.
        x=pi_lo*dist
        sine=x
        term=x
        for k in range(1,6):
            term *= -x*x/((2*k)*(2*k+1))
            sine += term
        direct=2*sine
    else:
        direct=F(0)
    return max(direct,4*F(".09615")/j)

def return_cost(positive_abs, tail_second_moment, b_abs, base_second_order,
                cutoff, includes_endpoint=False):
    """Inputs bound positive-mode |a_j|, both-sided residual sum j^2|a_j|,
    the absolute subprincipal mean divided by 2*pi, and the original operator
    H^-1 -> H^1 remainder. Frequencies are in the normalized true angle."""
    jq=[F(x) for x in positive_abs]
    J=int(cutoff)
    if J!=cutoff or J<1:raise ValueError("positive integral cutoff required")
    tail,b_abs,B2=map(F,(tail_second_moment,b_abs,base_second_order))
    if any(x<0 for x in [*jq,tail,b_abs,B2]):raise ValueError("nonnegative upper bounds required")
    t=len(jq)+1
    a_non=tail/(t*t);da=tail/t
    g=tail/(F(".3846")*t);dg=tail/F(".3846")
    if not includes_endpoint:
        e0,e1=endpoint()
        g+=e0; dg+=e1
        a_non+=2*e0; da+=2*e1
    for k,y in enumerate(jq,1):
        den=angular_denominator(k)
        a_non+=2*y;da+=2*k*y;g+=2*y/den;dg+=2*k*y/den
    mean=2*pi_hi*b_abs
    A=mean+a_non
    A1=A+da/(2*J);D1=a_non+da/(2*J);G1=g+dg/(2*J)
    total=(1+dg/J**2)**2*(B2+da/2)+G1*D1+G1**2*a_non/(3*J)+2*G1*A1+G1**2*A/J+mean**2/2
    return dict(g=g,dg=dg,nonconstant=a_non,derivative=da,
                second_order=total,model_inverse_factor=total/(F(".6123940")*J)
                if J>=200 else total/(F(".381592")*J))
if __name__=="__main__":
    a,b=endpoint()
    # A decimal printed after upward integral rounding remains an exact upper bound.
    def up(x,n=9):
        u=10**n
        v=-((-x.numerator*u)//x.denominator)
        return f"{v//u}.{v%u:0{n}d}"
    print(json.dumps({"endSup":up(a),"endDerivativeSup":up(b),
        "firstSixChordLower":[str((angular_denominator(i)*10**9)//1/10**9) for i in range(1,7)]},indent=2))

