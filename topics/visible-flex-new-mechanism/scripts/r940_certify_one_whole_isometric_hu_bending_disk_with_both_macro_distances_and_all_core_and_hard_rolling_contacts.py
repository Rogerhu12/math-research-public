"""Directed rational checks for an anisotropically parametrized common Hu bending disk."""
from fractions import Fraction as F
from math import factorial,isqrt

A=F(79,100); B=F(41,40); K=F(21,10); LAM=F(3,2); MU=F(1,4)
Z0=F(63,200); Z1=F(9,10); RE=F(53,50); R=F(270259,1000000)
D=F(270259,100000); HARD=D/2

def decimal_bounds(x,n=12):
    scale=10**n
    low=x.numerator*scale//x.denominator;high=-((-x.numerator*scale)//x.denominator)
    return str(low)+'/'+str(scale),str(high)+'/'+str(scale)


def signed_trig(x,parity,last):
    terms=[(-1)**j*x**(2*j+parity)/factorial(2*j+parity) for j in range(last+2)]
    # Terms decrease from the first omitted term for our x < 2.49.
    a=sum(terms[:-1]);b=sum(terms);return min(a,b),max(a,b)


def sqrt_down(x,D=10**12):return F(isqrt((x.numerator*D**2)//x.denominator),D)


def sqrt_up(x,D=10**12):
    a=sqrt_down(x,D)
    return a if a*a==x else a+F(1,D)


def proof():
    arg=K*LAM*A;snlo,snhi=signed_trig(arg,1,10);lower=snlo/K;upper=snhi/K
    direct=LAM*A-upper
    end=sqrt_down((LAM*A)**2+Z1**2)
    hull=sqrt_up(Z0**2+(MU*B)**2+4*(1+Z0*K)/K**2)
    hrad=sqrt_up(1/K**2+(MU*A)**2)
    assert arg<F(3) and K*R<1 and lower>R and hull<F(134,100)
    assert RE-hrad>2*R and Z1-Z0>2*R and 2*Z0>2*R
    assert direct>F(3,10)*D and end>HARD
    return dict(initial_diameter_upper=str(D),initial_supplemental_radius_upper=str(hull),
        lifting_hard_chord_lower=str(RE-hrad),unrolling_hard_chord_lower=str(Z1-Z0),
        opposite_chord_lower=str(2*Z0),core_local_ratio=str(K*R),
        initial_half_chord=[str(lower),str(upper)],both_sign_material_lower=str(direct),
        unmarked_diameter_half_difference=str(end-HARD),true_straight_end_half_chord=str(LAM*A))



def simultaneous_clock():
    """Bounds on hard-side clearance and core height for the simultaneous motion."""
    tick = 10**12
    def ceiling(a, b):
        return (a+b-1)//b
    def lower(a, b):
        return a*b//tick
    def upper(a, b):
        return ceiling(a*b,tick)
    def sqrt_upper(a):
        x = isqrt(a*tick)
        return x + (x*x < a*tick)
    def sinc(x, upper_end):
        x2lo, x2hi = lower(x,x), upper(x,x)
        term_lo = term_hi = sum_lo = sum_hi = tick
        for j in range(1,8):
            den = 2*j*(2*j+1)
            term_lo = lower(term_lo,x2lo)//den
            term_hi = ceiling(upper(term_hi,x2hi),den)
            if j%2:
                sum_lo -= term_hi
                sum_hi -= term_lo
            else:
                sum_lo += term_lo
                sum_hi += term_hi
            if j == 6 and upper_end:
                return sum_hi
        return sum_lo

    ma, mx, my, dz = [int(x*tick) for x in (K,LAM*A,MU*A,Z1-Z0)]
    base, hard = int(Z0*tick), int(RE*tick)
    pending = [(0,tick,0,tick,0)]
    least, highest, leaves, depth = 10*tick, 0, 0, 0
    while pending:
        a,b,c,d,n = pending.pop()
        kl,kh,pl,ph = lower(a,ma),upper(b,ma),lower(c,mx),upper(d,mx)
        ql,qh = lower(kl,pl),upper(kh,ph)
        xhi = upper(ph,sinc(ql,True))
        y2hi = upper(upper(my,my),tick-lower(c,c))
        radial_gap = max(0,hard-sqrt_upper(upper(xhi,xhi)+y2hi))
        sh = sinc(ceiling(qh,2),False)
        zlo = lower(dz,lower(tick-b,tick-b)) + lower(lower(lower(kl,pl),pl)//2,lower(sh,sh))
        sl = sinc(ql//2,True)
        zhi = base + upper(dz,upper(tick-a,tick-a)) + ceiling(upper(upper(kh,ph),upper(ph,upper(sl,sl))),2)
        distance = isqrt((lower(radial_gap,radial_gap)+lower(zlo,zlo))*tick)
        if distance > 548000000000 and zhi < 1200000000000:
            least,highest,depth = min(least,distance),max(highest,zhi),max(depth,n)
            leaves += 1
            continue
        if n > 27:
            raise ArithmeticError("unresolved simultaneous core cell")
        if b-a > d-c:
            m = (a+b)//2
            pending.extend(((a,m,c,d,n+1),(m,b,c,d,n+1)))
        else:
            m = (c+d)//2
            pending.extend(((a,b,c,m,n+1),(a,b,m,d,n+1)))
    assert least > int(2*R*tick)
    return dict(clearance_lower_ticks=least, height_upper_ticks=highest,
                tick_denominator=tick, boxes=leaves, deepest=depth)



def two_extended_initial_geodesics():
    """Only two endpoint jets and the hypothesized reach of the whole first surface enter."""
    r=F(27,100);length=F(2,25);p=LAM*A;arg=K*p
    snlo,snhi=signed_trig(arg,1,10);clo,chi=signed_trig(arg,0,10)
    a=snlo/K+length*clo;b=snhi/K+length*chi
    chord=2*max(abs(a),abs(b))+length**2/r
    cap=F(27,25)
    assert cap<F(3,2) and chord<2*r*signed_trig(cap,1,8)[0]
    path=2*length+2*r*cap
    ratio=(4*p**2-path**2)/(4*p**2+path**2)
    assert ratio>F(82093,100000)
    return dict(extended_chord_upper=decimal_bounds(chord)[1],
                initial_distance_upper=str(path),required_error_strictly_above=str(ratio),
                forced_terminal_radius_lower=str(sqrt_down(p*p+(Z1-r)**2)+r))


if __name__=='__main__':
    for key,value in {**proof(),**simultaneous_clock(),**two_extended_initial_geodesics()}.items():print(key,value)
