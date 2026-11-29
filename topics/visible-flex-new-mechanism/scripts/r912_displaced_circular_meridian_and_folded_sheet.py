"""R912 exact meridian operands and a single finite analytic representative of the folded sheet."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from r859_material_two_jets_with_variations import lift,power_poly

A=.72; C=.55; H=.10; R=.105; FRONT=.16; T=.80; TRIM=.02
END=T+TRIM; TOP=1.175; HARD=.305; RIM=.80; TAU=.09
S=(0,0,0,10,-15,6); E=Q(1,64); ACC=Q(128,31)

def fracpoly(a):
    return tuple(Q(x) for x in a)

def add(x,y):
    return tuple((x[i] if i<len(x) else 0)+(y[i] if i<len(y) else 0)
                 for i in range(max(len(x),len(y))))

def mul(x,y):
    z=[Q(0)]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return tuple(z)

def compose(p,q):
    a=(Q(0),)
    for c in reversed(p):a=add(mul(a,q),(c,))
    return a

def primitive(p):
    return (Q(0),)+tuple(c/Q(i+1) for i,c in enumerate(p))

def atq(p,x):
    a=Q(0)
    for c in reversed(p):a=a*x+c
    return a

def poly(p,x):return power_poly(tuple(map(float,p)),x)

def clamp(x):
    x=lift(x);return x.where((x.value>=0)&(x.value<=1),np.clip(x.value,0,1))

def smooth(x):return poly(S,clamp(x))

def drift_tables():
    knots=(0,E,Q(1,2)-E,Q(1,2),Q(1,2)+E,1-E,1)
    src=(S,(1,),compose(S,(1,-1)),tuple(-x for x in S),(-1,),
         tuple(-x for x in compose(S,(1,-1))))
    f=Q(0);v=Q(0);out=[]
    for a,b,p in zip(knots[:-1],knots[1:],src,strict=True):
        h=b-a; acc=tuple(ACC*x for x in p)
        sp=add((v,),tuple(h*x for x in primitive(acc)))
        pos=add((f,),tuple(h*x for x in primitive(sp)))
        out.append((float(a),float(b),pos,sp,acc))
        f=atq(pos,1);v=atq(sp,1)
    if f!=1 or v:raise ArithmeticError('exact common clock did not close')
    return tuple(out)

DRIFT=drift_tables()

def fparts(x):
    x=lift(x);a=lift(0.);b=lift(0.)
    for lo,hi,q,v,_ in DRIFT:
        on=(x.value>=lo)&((x.value<hi) if hi<1 else (x.value<=hi))
        y=(x.where(on,lo)-lo)/(hi-lo)
        a=poly(q,y).where(on,a);b=poly(v,y).where(on,b)
    return a,b

def reflected_arg(t):
    # All trigonometric primitives are taken where |x| is bounded away from zero.
    return t.where(t.value>=0,-t)

def fold_segments():
    # Exact rational polynomials integrating sin up to degree 9 and cos through
    # degree 10 in the signed angular amplitude. No interpolated position is
    # combined with an independent ideal derivative.
    pts=(Q(0),Q(31,100),Q(53,100),Q(11,10),Q(14,10))
    masks=((0,),S,(1,),compose(S,(1,-1)))
    prefixes={j:Q(0) for j in range(1,11)};rows=[]
    for lo,hi,mask in zip(pts[:-1],pts[1:],masks,strict=True):
        terms={};power=(Q(1),)
        for j in range(1,11):
            power=mul(power,mask)
            coeff=add((prefixes[j],),tuple((hi-lo)*v for v in primitive(power)))
            terms[j]=coeff;prefixes[j]=atq(coeff,1)
        rows.append((float(lo),float(hi),terms))
    return rows,prefixes

FOLD,PREFIX=fold_segments()

from functools import lru_cache

@lru_cache(maxsize=16)
def folded_polynomials(b):
    q=Q.from_float(float(b))
    if abs(q)>Q(401,100000):raise ValueError('fold angle outside its physical evaluation table')
    weights={j:(-1)**(j//2)*q**j/factorial(j) for j in range(1,11)}
    rows=[]
    for lo,hi,p in FOLD:
        by=[(Q(0),),(Q(0),)]
        for j in weights:by[j%2]=add(by[j%2],tuple(v*weights[j] for v in p[j]))
        rows.append((lo,hi,tuple(map(float,by[0])),tuple(map(float,by[1]))))
    ends=[float(sum(PREFIX[j]*weights[j] for j in weights if j%2==i)) for i in range(2)]
    return rows,ends

def fold(x,b):
    z=reflected_arg(x);rows,ends=folded_polynomials(float(b))
    cx,bz=map(lift,ends)
    for lo,hi,pc,ph in rows:
        on=(z.value>=lo)&(z.value<hi)
        if not np.any(on):continue
        q=(z.where(on,lo)-lo)/(hi-lo)
        cx=poly(pc,q).where(on,cx);bz=poly(ph,q).where(on,bz)
    return cx.where(x.value>=0,-cx),bz.where(x.value>=0,-bz)

def bend(Y,b):
    x,y,z=Y;dx,dz=fold(x,b);w=smooth((z-.45)/.4)
    return (x+w*dx,y,z+w*dz)

def core(t,p):
    v=2*t/FRONT-1
    rad=A+.004*(1-v**2)**3
    rt=-.048*v*(1-v**2)**2/FRONT
    speed=(1+rt**2).sqrt();sn,cs=p.sincos()
    return [C+(rad+R/speed)*cs,(rad+R/speed)*sn,H+t-R*rt/speed]

def connector(t,p,b):
    t=lift(t);p=lift(p);sn,cs=p.sincos();on=t.value<T
    v=t.where(on,0.)/T
    f,fp=fparts(v)
    rad=A+.10*f;center=C*(1-f);hz=(.10-C*cs)*fp/T
    speed=(1+hz**2).sqrt()
    body=(center+(rad+R/speed)*cs,(rad+R/speed)*sn,H+FRONT+T*v-R*hz/speed)
    # This one clock has z_t=1,z_tt=0 at the join to the translating side,
    # and a regular true horizontal parametrization at the terminal plane.
    cut=(t.where(~on,T)-T)/TRIM
    w=1-cut;g=1+cut
    f0=1-w**3*g;f1=3*w**2*g-w**3
    q=(g.log()/3).exp();h0=1-w*q;h1=q-w/(3*q**2)
    rad=.82-.02*f0**3*h0;rp=-.02*(3*f0**2*f1*h0+f0**3*h1)
    zz=1.06+.01*f0;zp=.01*f1;ll=(rp**2+zp**2).sqrt()
    trim=((rad+R*zp/ll)*cs,(rad+R*zp/ll)*sn,zz-R*rp/ll)
    return bend([y.where(on,w0) for y,w0 in zip(body,trim,strict=True)],b)

def disk(rho,p,b):
    sn,cs=p.sincos();x=rho*cs
    a,h=fold(x,b)
    return (x+a,rho*sn,TOP+h)

def splitpoints():
    return np.asarray([0.,*[T*v[1] for v in DRIFT],END])

def ideal_finite_difference_budget():
    b=Q(1,250);length=Q(109,100);rate=Q(15,8)/Q(22,100)
    # Uniform in the signed b-domain; false hard endpoint equalities never
    # follow merely from binary evaluation of these rational polynomials.
    return dict(sine_velocity=str(b**11/factorial(11)),cosine_velocity=str(b**12/factorial(12)),
                sine_position=str(length*b**11/factorial(11)),
                cosine_position=str(length*b**12/factorial(12)),
                second_spatial_debit=str(rate*b*(b**10/factorial(10)+b**11/factorial(11))),
                center_integrals='rational power primitives on each true support interval',
                scalar_and_jet_binary_roundoff_certified=False)
