"""One smooth polynomial velocity and its Bernstein primitive on the actual strong-sphere material.

Radii, angle constants, and endpoint polynomial coefficients denote their exact stored dyadics.
The smooth time path interpolates the two frozen polynomials after scaling their Taylor arguments.
Finite evaluations of Bernstein ordinates and basis weights are numerical observations.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import numpy as np
import r938_the_rounded_material_strip_and_its_whole_cartesian_reference as mild
import r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians as long
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import INNER,OUTER
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import compose,prod

def dyad(x):return Q.from_float(float(x))

def step(t):return t**3*(10+t*(-15+6*t))

@lru_cache(maxsize=256)
def coefficients(t):
    # At m=0,1 this is exactly the original endpoint coefficient tuple. No rounding defines the time path.
    t=dyad(t);m=step(t);a=dyad(mild.START)*dyad(np.pi);b=dyad(long.ANGLE)
    o=(1-m)*a+m*b
    endpoint0=mild.velocity(mild.START)[0].coef
    endpoint1=mild.velocity(float(long.ANGLE/np.pi))[0].coef
    pieces=[]
    for j,(z,w) in enumerate(zip(endpoint0,endpoint1,strict=True)):
        component=[]
        for x,y in ((z.real,w.real),(z.imag,w.imag)):
            u=dyad(x);v=dyad(y)
            c=u*(o/a)**j+m*(v-u*(b/a)**j)
            component.append(float(c))
        pieces.append(complex(*component))
    return m,o,np.asarray(pieces,dtype=complex)

def cuts(radius,ramp,total):
    edge=(radius*total+ramp)/2
    return (-edge,-edge+ramp,edge-ramp,edge)

def split_controls(vals,x):
    left=[];right=[];v=list(vals)
    while len(v)>1:
        left.append(v[0]);right.append(v[-1])
        v=[(1-x)*a+x*b for a,b in zip(v,v[1:])]
    return left+v,v+right[::-1]

def restricted_step(lo,hi):
    """Exact Bernstein controls of the clipped quintic on the requested interval."""
    if hi<=0:return [Q(0)]*6
    if lo>=1:return [Q(1)]*6
    if not 0<=lo<hi<=1:raise ArithmeticError('a true ramp knot is missing')
    right=split_controls([Q(0)]*3+[Q(1)]*3,lo)[1]
    return split_controls(right,(hi-lo)/(1-lo))[0]

@lru_cache(maxsize=1)
def partition():
    a0=dyad(np.pi);a1=dyad(long.ANGLE)
    turns=[(dyad(mild.TURN),dyad(mild.RAMP),a0),(dyad(long.TURN),dyad(long.RAMP),a1)]
    bounds=sorted({-dyad(mild.L)/2,dyad(mild.L)/2,-dyad(OUTER),-dyad(INNER),Q(0),
                   dyad(INNER),dyad(OUTER),*(x for r,w,o in turns for x in cuts(r,w,o))})
    state=[Q(0),Q(0)];segments=[]
    for a,b in zip(bounds,bounds[1:]):
        angles=[]
        for i,(r,w,o) in enumerate(turns):
            p=cuts(r,w,o)
            v=restricted_step((a-p[0])/w,(b-p[0])/w)
            u=restricted_step((a-p[2])/w,(b-p[2])/w)
            d=[(s-z)/(r*o) for s,z in zip(v,u,strict=True)]
            h=[state[i]]
            for val in d:h.append(h[-1]+(b-a)*val/6)
            state[i]=h[-1];angles.append(h)
        i,o=dyad(INNER),dyad(OUTER)
        z=restricted_step((min(abs(a),abs(b))-i)/(o-i),(max(abs(a),abs(b))-i)/(o-i))
        weight=[1-x for x in (z[::-1] if b<=0 else z)]
        segments.append((a,b,*angles,weight))
    if state!=[1,1]:raise ArithmeticError('turn failed to integrate to its declared angle')
    return tuple(segments)

@lru_cache(maxsize=512)
def product_weights(n,m):
    # For the j-th ordinate of the short polynomial multiply the n+1 ordinates by these positive ratios.
    return np.array([[comb(n,i)*comb(m,j)/comb(n+m,i+j) for i in range(n+1)] for j in range(m+1)])

def multiply(a,b):
    n,m=len(a)-1,len(b)-1
    if m==0:return a*b[0]
    if n==0:return b*a[0]
    c=np.zeros(n+m+1,dtype=np.result_type(a,b));weights=product_weights(n,m)
    for j,val in enumerate(b):c[j:j+n+1]+=a*(val*weights[j])
    return c

def reduced(controls):
    if all(v==controls[0] for v in controls):controls=[controls[0]]
    elif all((len(controls)-1)*(v-controls[0])==j*(controls[-1]-controls[0]) for j,v in enumerate(controls)):
        controls=[controls[0],controls[-1]]
    return np.array([float(v) for v in controls])

@lru_cache(maxsize=512)
def binomials(n):return np.array([float(comb(n,j)) for j in range(n+1)])

def at(controls,x):
    if len(controls)==1:return np.full(len(x),controls[0])
    n=len(controls)-1;j=np.arange(n+1)
    weights=binomials(n)*np.power(x[:,None],j)*np.power(1-x[:,None],n-j)
    return weights@controls

def derivative(c,h):
    return np.diff(c)*(len(c)-1)/h if len(c)>1 else np.zeros(1,dtype=c.dtype)

@lru_cache(maxsize=192)
def panels(t,axial=False):
    m,omega,P=coefficients(float(t))
    if axial and m:raise ValueError('the axial reference uses the mild spine')
    ratio=m*dyad(long.ANGLE)/omega
    pieces=[];start=0j
    for a,b,v,w,weight in partition():
        angle=reduced([(1-ratio)*x+ratio*y for x,y in zip(v,w,strict=True)])
        h=float(b-a)
        speed=np.array(P[-1:],copy=True)
        for k in range(len(P)-2,-1,-1):speed=multiply(speed,angle)+P[k]
        weight_controls=reduced(weight) if axial else np.ones(1)
        speed=multiply(speed,weight_controls)
        antiderivative=np.r_[start,start+np.cumsum(speed)*h/len(speed)]
        dangle=derivative(angle,h)
        pieces.append((float(a),float(b),h,angle,dangle,derivative(dangle,h),antiderivative,weight_controls,derivative(weight_controls,h)))
        start=antiderivative[-1]
    return tuple(pieces),float(omega),P

def spine(x,t,axial=False):
    """Six scalar entries C, C', C'', angle, angle', angle'' from a single position."""
    x=np.asarray(x);parts,omega,P=panels(float(t),axial)
    left=parts[0][0];right=parts[-1][1]
    v0=0j if axial else P[0];v1=0j if axial else np.sum(P)
    count=len(x);center=np.empty(count,complex);speed=np.empty(count,complex);acc=np.zeros(count,complex)
    angle=np.zeros(count);rate=np.zeros(count);change=np.zeros(count)
    low=x<left;high=x>=right
    center[low]=(x[low]-left)*v0;speed[low]=v0
    center[high]=parts[-1][6][-1]+(x[high]-right)*v1;speed[high]=v1;angle[high]=omega
    dP=np.arange(1,len(P))*P[1:]
    for a,b,h,q,qd,qdd,integral,B,Bd in parts:
        select=(x>=a)&(x<b)
        if np.any(select):
            u=np.clip((x[select]-a)/h,0.,1.)
            z=at(q,u);zd=at(qd,u);b0=at(B,u)
            v=np.polynomial.polynomial.polyval(z,P);dv=np.polynomial.polynomial.polyval(z,dP)
            center[select]=at(integral,u);speed[select]=b0*v;acc[select]=b0*dv*zd+at(Bd,u)*v
            angle[select]=omega*z;rate[select]=omega*zd;change[select]=omega*at(qdd,u)
    return center,speed,acc,angle,rate,change

def position(material,t):
    u,y,h=np.moveaxis(material,-1,0)
    c,v,d,a,k,j=spine(u[:,0],t)
    phase=compose(u,a,k,j);e=np.exp(-1j*a)
    plane=compose(u,c,v,d)+prod(h,1j*compose(phase,e,-1j*e,-e))
    return np.stack((plane.real,y,plane.imag),axis=-1)

def axial_displacement(material):
    u=material[:,:,0]
    c,v,d,*rest=spine(u[:,0],0.,True)
    return compose(u,c,v,d)

@lru_cache(maxsize=192)
def transverse_dimensions(t):
    from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import INTEGRAL,perimeter,dimensions
    m=step(dyad(t));L=dyad(mild.L);W=dyad(mild.W);P=dyad(perimeter())
    c=dyad(.9);I=dyad(INTEGRAL)
    def width(z):return (P*c*I*z+2*W*(P+2*L))/(2*(P+2*(L-c*I*z)))
    # The long endpoint interval model uses the declared dyadic width. Interpolate its
    # tiny binary anchor correction smoothly, while retaining the equal-area profile.
    target=width(m)+m*(dyad(dimensions(1.)[2])-width(Q(1)))
    return float(c*m),float(target)

def equal_base(reference,axial,lateral,t):
    contraction,width=transverse_dimensions(t)
    y=reference.copy()
    y[:,:,0]-=contraction*axial.real;y[:,:,2]-=contraction*axial.imag
    y[:,:,1]+=(width-mild.W)*lateral
    return y
