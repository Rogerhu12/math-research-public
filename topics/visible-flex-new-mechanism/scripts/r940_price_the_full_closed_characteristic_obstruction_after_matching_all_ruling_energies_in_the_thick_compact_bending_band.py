"""Directed quadratic return on actual closed characteristics between matched compact fields."""
from fractions import Fraction
import json
from flint import arb,ctx
from r940_certify_the_entire_positive_radius_tube_about_the_new_inflected_axis_by_exact_double_critical_chord_exclusion import J,q,dot,cross
ctx.prec=128

def data(t):
    t=J(t,1); ct=t.cos();st=t.sin();c=(2*t).cos();s=(2*t).sin();x=1+c
    b=J(q(4,5));d=J(q(3,20));h=J(q(9,50))
    rad=4+x+d*x*x;p=1+2*d*x
    aa=24*d-5-17*d*x
    z1=2*b*((1+h)*c+h*(2*c*c-1)); z2=-4*b*(1+h+4*h*c)
    br=2*st*(rad*z2+4*z1*p)
    bt=2*ct*(z1*aa+2*(1-c)*p*z2)
    bz=2*ct*(8*(1-c)*p*p-rad*aa)
    Z=[br*ct-bt*st,br*st+bt*ct,bz]
    norm=dot(Z,Z).sqrt();N=[a*norm.inv() for a in Z]
    X=[rad*ct,rad*st,b*s*(1+h*x)]
    V=[J(a.b,a.c) for a in X];spe=dot(V,V).sqrt();iv=spe.inv()
    T=[a*iv for a in V];e=cross(N,T)
    tau=-dot([J(a.b,a.c) for a in N],e)*iv
    if not tau.a<0:return None
    v=(-tau).inv();k=ct*norm*iv*iv*iv;K=k*v
    dsigma=spe.a/v.a
    return v.a,K.a,K.b/(2*v.a.sqrt()),dsigma,v.b/dsigma,K.b/dsigma

def piece(j,n):
    a=q(j,n)*arb.pi()/2;b=q(j+1,n)*arb.pi()/2
    return (a+b)/2+arb(0,(b-a)/2)

def num(a):
    return [float(a.lower()),float(a.upper())]


def moments():
    # Even C7 profile (1-16 z^2)^8 on |z|<1/4, zero elsewhere.
    import math
    f={2*i:Fraction((-16)**i*math.comb(8,i)) for i in range(9)}
    def derivative(z):return {i-1:i*a for i,a in z.items() if i}
    p=derivative(f);pp=derivative(p)
    def energy(poly,m):
        r=Fraction()
        for i,a in poly.items():
            for j,b in poly.items():
                k=i+j+m
                if k%2==0:r+=2*a*b/Fraction((k+1)*4**(k+1))
        return r
    I=energy(pp,0)
    return energy(pp,2)/I,energy(p,0)/I

def full(n):
    dx=arb.pi()/(2*n);omega=arb(0);C=arb(0);unresolved=0
    m,jj=moments();m=q(m.numerator,m.denominator);jj=q(jj.numerator,jj.denominator)
    offsets=(50,300,2400);work=[arb(0) for _ in offsets]
    for j in reversed(range(n)):
        z=data(piece(j,n))
        if z is None:unresolved+=1;continue
        v,k,om_t,ds,vp,kp=z;root=v.sqrt();inc=-dx*om_t
        om=omega+arb(1,1)*inc/2;op=om_t/ds
        C+=(4*k*root*om-3*k*k-1-(vp/(2*v))**2)*ds*dx
        for half in (1,-1):
            # (k,omega) are half-turn odd and reflection-even; v,ds are
            # half-turn even. Derivatives reverse together at t->-t.
            K=half*k;O=half*om;KP=half*kp;OP=half*op
            zeta=O-K/root;zp=OP-KP/root+K*vp/(2*v*root)
            for l,c in enumerate(offsets):
                b=q(c+7);x=q(2*c+13,2);y=x+O
                H=(b+zeta)**2+m+1/v+2*jj
                S=root*H/4;Sp=vp*H/(8*root)+root*(2*(b+zeta)*zp-vp/(v*v))/4
                I=(K*y*y-(K*K+1)*y/root)*S-(vp*y/(2*v*root)-KP/(2*v))*Sp
                work[l]+=2*I*ds*dx
        omega+=inc
    return dict(N=n,unresolved=unresolved,leading=num(4*C),
                returns=[num(w) for w in work],centres=offsets,
                certified=bool(not unresolved and 4*C<0),
                concrete=[bool(w<0) for w in work])

def main():
    a=[]
    for n in (2048,8192,32768):
        r=full(n);a.append(r);print('CHECK '+json.dumps(r),flush=True)
        if r['certified'] and r['concrete'][0]:break
    with open('all-characteristic-quadratic-return-with-four-matched-moments.json','w') as f:json.dump(a,f)
if __name__=='__main__':main()
