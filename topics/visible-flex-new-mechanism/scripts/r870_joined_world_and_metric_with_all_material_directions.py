"""One position, radial circumference, and their design variations on the R870 collar."""
from fractions import Fraction as Q
from math import comb, factorial

import r860_enclosed_material_metric_and_hard_traces as real
from r870_enclosed_arclength_and_true_Enneper_port import rational

ZERO=real.I(0)
ONE=real.I(1)
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))


def hull(a,b):
    return min(a[0],b[0]),max(a[1],b[1])


def raw_product(a,b):
    x=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(x),max(x)


def cutoff(t,eps):
    """Theta and its first two true t-derivatives, including the flat endpoints."""
    t,eps=rational(t),rational(eps)
    if eps<=0:
        raise ValueError('nonpositive transition width')
    if t<=eps:
        return ZERO,ZERO,ZERO
    if t>=2*eps:
        return ONE,ZERO,ZERO
    s=(t-eps)/eps
    mirror=s>Q(1,2)
    if mirror:
        s=1-s
    ell=1/(1-s)-1/s
    l1=(1/(1-s)**2+1/s**2)/eps
    l2=(2/(1-s)**3-2/s**3)/eps**2
    # Do not round a tiny exp upward to a fixed 240-bit unit before multiplying
    # it by terms containing inverse powers of the distance from the flat edge.
    gain=max(Q(1),l1,l1*l1+abs(l2))
    bits=max(320,gain.numerator.bit_length()-gain.denominator.bit_length()+320)
    e=(Q(0),Q(1,1<<bits)) if ell<=-bits else real.exppoint(ell)
    lo,hi=(v/(1+v) for v in e)
    f=(lo,hi)
    g=raw_product(f,(1-hi,1-lo))
    fp=(g[0]*l1,g[1]*l1)
    fpp=raw_product(g,(l2+(1-2*hi)*l1*l1,l2+(1-2*lo)*l1*l1))
    if mirror:
        f=(1-hi,1-lo)
        fpp=(-fpp[1],-fpp[0])
    return real.bound(*f),real.bound(*fp),real.bound(*fpp)


def trig_radians(phi,k,order=162):
    """Directed sin/cos for one literal physical material angle, in radians."""
    phi=rational(phi)
    if abs(phi)>8 or type(k) is not int or abs(k)>3 or type(order) is not int or order<6:
        raise ValueError('choose an equivalent certified trigonometric row for this angle')
    x=k*phi
    if x==0:
        return ONE,ZERO
    # Taylor polynomials through degree order; both derivatives have modulus at most one.
    values=[ONE,ZERO]
    term=ONE
    for n in range(1,order+1):
        term=real.mul(term,x/n)
        values[n%2]=real.add(values[n%2],term if (n//2)%2==0 else real.neg(term))
    error=abs(x)**(order+1)/factorial(order+1)
    out=[]
    for lo,hi in values:
        out.append(real.bound(max(Q(-1),lo-error),min(Q(1),hi+error)))
    return tuple(out)


def product(a,b):
    return tuple(sum_intervals(real.mul(comb(n,j),real.mul(a[j],b[n-j])) for j in range(n+1))
                 for n in range(3))


def sum_intervals(values):
    value=ZERO
    for interval in values:
        value=real.add(value,interval)
    return value


def radial_modes(rho,direction=None):
    """Coefficients of two true horizontal modes and the single real height mode."""
    square=product(rho,rho)
    if direction is None:
        main=rho
        third=product(square,rho)
        height=square
    else:
        main=direction
        third=tuple(real.mul(3,v) for v in product(square,direction))
        height=tuple(real.mul(2,v) for v in product(rho,direction))
    return main,tuple(real.mul(Q(-1,3),v) for v in third),height


def angular_jet(value,k,order):
    c,s=value
    for _ in range(order):
        c,s=real.mul(-k,s),real.mul(k,c)
    return c,s


def enneper_rows(port_row,true_trig,direction=None):
    """Return Cartesian intervals from the same material position.

    true_trig[k] is (cos(k*phi),sin(k*phi)) in interval form with k=1,-3,2.
    direction selects one original speed coefficient; None selects the position.
    """
    rho=port_row['rho']
    response=None if direction is None else port_row['d_rho'][direction]
    linear,cubic,height=radial_modes(rho,response)
    result={}
    for i,j in ORDERS:
        cn,sn=angular_jet(true_trig[1],1,j)
        c3,s3=angular_jet(true_trig[-3],-3,j)
        c2,_=angular_jet(true_trig[2],2,j)
        result[i,j]=(real.add(real.mul(linear[i],cn),real.mul(cubic[i],c3)),
                     real.add(real.mul(linear[i],sn),real.mul(cubic[i],s3)),
                     real.mul(height[i],c2))
    # rho + rho^3 for position, or (1+3 rho^2)*drho for its variation.
    circumference=tuple(real.sub(linear[i],real.mul(3,cubic[i])) for i in range(3))
    return result,circumference


def blend_scalar(old,inner,w,n):
    if w==(ONE,ZERO,ZERO):
        return real.I(old[n])
    if w==(ZERO,ZERO,ZERO):
        return real.I(inner[n])
    return real.add(inner[n],sum_intervals(
        real.mul(comb(n,i),real.mul(w[i],real.sub(old[n-i],inner[n-i]))) for i in range(n+1)))


def joined_rows(old_world,old_radius,inner_world,inner_radius,w):
    """Use on the original full fields and independently on every actual direction.

    Zero old or inner variations must be supplied literally. The cutoff is a
    fixed material function, so the same formula differentiates in all controls.
    """
    result={}
    for i,j in ORDERS:
        xyz=[]
        for k in range(3):
            old=[old_world[a,j][k] for a in range(i+1)]
            inner=[inner_world[a,j][k] for a in range(i+1)]
            xyz.append(blend_scalar(old,inner,w,i))
        result[i,j]=tuple(xyz)
    radius=tuple(blend_scalar(old_radius,inner_radius,w,i) for i in range(3))
    return result,radius


def literal_trig(phi):
    return {k:trig_radians(phi,k) for k in (1,-3,2)}
