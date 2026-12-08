"""Directed full-period curvature/flux on the certified inflected closed spine."""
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
    return tau.a,v.a,K.a,K.b/(2*v.a.sqrt()),dsigma

def piece(j,n):
    a=q(j,n)*arb.pi()/2;b=q(j+1,n)*arb.pi()/2
    return (a+b)/2+arb(0,(b-a)/2)

def num(a):
    return [float(a.lower()),float(a.upper())]

def price(n):
    dx=arb.pi()/(2*n);omega=arb(0);out=arb(0);unresolved=0
    maxt=-1000;mint=1000;omax=0.;kmax=0.
    for j in reversed(range(n)):
        z=data(piece(j,n))
        if z is None:
            unresolved+=1
            continue
        tau,v,k,domega,dsigma=z
        mint=min(mint,float(tau.lower()));maxt=max(maxt,float(tau.upper()))
        increment=-dx*domega
        inside=omega+arb(1,1)*increment/2
        f=(8*k*v*v.sqrt()*inside+2*v*(k*k+1))*dsigma
        out+=dx*f
        omega+=increment
        omax=max(omax,float(abs(inside).upper()));kmax=max(kmax,float(abs(k).upper()))
    return dict(N=n,unresolved=unresolved,torsion=[mint,maxt],omega0=num(omega),
                omega_abs_upper=omax,kappa_abs_upper=kmax,
                negative_second_flux_coefficient=num(4*out),certified=not unresolved and bool(out>0))

def main():
    rows=[]
    for n in (2048,8192,32768,131072):
        h=price(n);rows.append(h)
        print('SLAB '+json.dumps(h),flush=True)
        if h['certified']:break
    with open('directed-inflected-spine-ruled-band-flux.json','w') as f:json.dump(rows,f)
    print('RESULT '+json.dumps(rows),flush=True)
if __name__=='__main__':main()
