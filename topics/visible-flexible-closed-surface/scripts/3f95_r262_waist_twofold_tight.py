"""Tight a posteriori floating-point budget and a separate true material endpoint witness."""
from fractions import Fraction as Q
import importlib.util
import json
import argparse
from pathlib import Path
import hashlib
from mpmath import iv
import numpy as np

HERE=Path(__file__).resolve().parent
src=HERE/'3f95_r262_waist_twofold_whole_gram.py'
spec=importlib.util.spec_from_file_location('twofold_bound',src)
outer=importlib.util.module_from_spec(spec);spec.loader.exec_module(outer)


def tight(row,frame_errors):
    # Caps are checked for the specific position and the common true cuff.
    if any(Q(float(x))>=Q(y) for x,y in zip(frame_errors,['1.2e-15','1.2e-15','1.1e-15','1.2e-15','3.7e-15'])):
        raise ValueError('True sampled frame uncertainty')
    if any(Q(float(row[k][i]))>=Q(v) for k,i,v in (
        ('coefficient_envelopes',0,'.002'),('coefficient_envelopes',1,'.05'),
        ('hermite_errors',0,'7e-18'),('hermite_errors',1,'2e-16'),
        ('correction_component_bounds',0,'.0091'),('correction_component_bounds',1,'.0011'))):
        raise ValueError('Incomplete tight numerical allowance')
    if not (row['integration_sites']==[144,21,8192] and Q(float(row['frame_velocity']))<Q('1.13')):
        raise ValueError('Different domain')
    q=Q
    # Distributed length<=12 complex products and binary tree sums: the root
    # error plus all rounded operations are bounded by 1e-14 times the l1 norm.
    v=q('2e-16')+q('1e-14')*q('.05');u=q('7e-18')+q('1e-14')*q('.002')
    # Each pair bounds the magnitude of the computed representative and
    # the error against its exact value. All subsequent bookkeeping is rational.
    eps=q(1,2**53)
    def val(x,err=0):return q(x),q(err)
    def add(x,y):
        a,e=x;b,f=y
        mag=a+b
        return (1+eps)*mag,e+f+eps*mag+q(1,10**300)
    def mul(x,y):
        a,e=x;b,f=y
        mag=a*b
        return (1+eps)*mag,b*e+a*f+e*f+eps*mag+q(1,10**300)
    def times(k,x):return mul(val(k),x)
    def dot(x,y):
        prod=mul(x,y)
        return add(add(prod,prod),prod)
    l=val('.1000000000000001','5e-17');r=val('1.0200000000000001','2e-17')
    T,e,A,eu,Au=[val(k,z) for k,z in zip(('1.01','1.01','1','1.2','5'),
                    ('1.2e-15','1.2e-15','1.1e-15','1.2e-15','3.7e-15'))]
    vc=val('.0091',v);uc=val('.0011',u)
    V=add(e,mul(l,A));U=add(add(mul(r,T),mul(l,eu)),mul(mul(times('.5',l),l),Au))
    # The consumer also measured each actual representative independently.
    V=(q('1.13'),V[1]);U=(q('1.13'),U[1])
    l2=mul(l,l);l3=mul(l2,l)
    e2=dot(A,A);f2=add(times('.5',dot(e,Au)),dot(A,eu));f3=times('.5',dot(A,Au))
    g3=dot(eu,Au);g4=times('.25',dot(Au,Au))
    # E-1<.02 and G-r²<.02 follow directly from the clamped quintic.
    rad=q(28,25);length=q(1,10)
    vv=rad**5/3;dd=3*rad**4*length;d2=q(96,5)*rad**3*length**2
    c4=vv-dd/5;c3=d2/20+2*c4-vv
    controls=[q(0),q(0),q(0),c3,c4,vv]
    cmax=max(map(abs,controls));cpmax=max(abs(5*(b-a)/length) for a,b in zip(controls,controls[1:]))
    assert max(cpmax**2,9*cmax**2)/(2*400**2)<q('.019')
    target=val('.02','1e-17')
    p=add(add(add(mul(l2,e2),target),times(2,dot(V,vc))),dot(vc,vc))
    f=add(add(add(mul(l2,add(f2,mul(l,f3))),dot(V,uc)),dot(U,vc)),dot(uc,vc))
    g=add(add(add(mul(l3,add(g3,mul(l,g4))),target),times(2,dot(U,uc))),dot(uc,uc))
    budget=max(p[1],f[1],g[1])
    assert budget<q('1.2e-14')
    # Retain an independent .12 complex strip, K=1536, and 20 Chebyshev
    # radial subintervals, including both endpoints of every one of 144 cells.
    tail=q(1,10**19);pi=q(22,7);K=1536;n=8192
    br=1/(1-(10*pi/40)**2/2);bu=1/(1-(K*pi/n)**2/2)
    peaks=list(map(lambda v:q(float(v)),row['entry_peaks']))
    bounds=[br*(bu*(z+q('1.2e-14')+tail)+tail) for z in peaks]
    upper=max(bounds[0]+bounds[1],bounds[1]+bounds[2])
    return dict(field=row['field'],mode=row['mode'],upper=float(upper),upper_exact=str(upper),
                sample_budget=str(q('1.2e-14')),derived_budget=str(budget))


def endpoint(path,xi):
    proof=outer.build();ang=proof.ang;I=ang.as_iv
    k,cs,rem=ang.primitive()
    lam=iv.sqrt(k*k-1);r0=I(Q(51,50));r=I(Q(28,25));l=r-r0
    assert float(lam.a)>.037 and float(lam.b)<.041 and float(k.b)<1.002
    x=I(xi);u=x+(sum(c*iv.sin(4*j*x) for j,c in cs.items())+rem)/k
    sx,cx=iv.sin(x),iv.cos(x);ell=iv.sin(2*x)/32;d=2*iv.cos(2*x)/32
    h,c=iv.sin(ell),iv.cos(ell);w=iv.sqrt(c*c+d*d)
    T=[-c*sx,c*cx,h];N=[(-c*cx+d*h*sx)/w,(-c*sx-d*h*cx)/w,d*c/w]
    B=ang.cross(T,N);e=[(-v+lam*b)/k for v,b in zip(N,B)]
    normal=ang.cross(e,T)
    U0=(c*c+2*d*d)*h-4*c*ell
    Up=c*d*(c*c-2*h*h+2*d*d-4)-12*h*d*ell
    omega=k*U0/w**3
    beta=-omega/lam
    bp=-(k/w)**2*(Up-3*U0*(-c*h*d-4*d*ell)/(w*w))/(w*w*lam)
    aa=lam/r0*beta**2
    A=[aa*y for y in normal]
    eu=[t-omega*y for t,y in zip(T,normal)]
    Au=[2*lam/r0*beta*bp*y+aa*(omega*ee-lam*t) for y,ee,t in zip(normal,e,T)]
    V=[ee+l*a for ee,a in zip(e,A)]
    U=[r0*t+l*ee+l*l*a/2 for t,ee,a in zip(T,eu,Au)]
    with np.load(path,allow_pickle=False) as f:
        assert f['radii'][-1]==float(Q(28,25)) and abs(f['source'][0]-float(k.a))<2e-14
        co=f['coeff'][-1]
    for j in range(co.shape[1]):
        z,s=iv.cos(j*u),iv.sin(j*u)
        for h in range(3):
            a,b=co[1,j,h],co[0,j,h]
            V[h]+=(1 if j==0 else 2)*(I(float(a.real))*z-I(float(a.imag))*s)
            U[h]+=2*j*(-I(float(b.imag))*z-I(float(b.real))*s)
    E,G=proof.base.metric(r)
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    p=dot(V,V)/E-1;q=dot(V,U)/iv.sqrt(E*G);h=dot(U,U)/G-1
    op=(abs(p+h)+iv.sqrt((p-h)**2+4*q**2))/2
    return dict(field=hashlib.sha256(path.read_bytes()).hexdigest(),xi=str(xi),operator_low=float(np.nextafter(float(op.a),-np.inf)),operator_high=float(np.nextafter(float(op.b),np.inf)))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--field',type=Path)
    p.add_argument('--rows',type=Path)
    p.add_argument('--xi',type=Q,default=Q('4.252'))
    a=p.parse_args()
    if a.field:print(json.dumps(endpoint(a.field,a.xi)),flush=True)
    if a.rows:
        frame=outer.angular().angular(8192)
        for line in a.rows.read_text().splitlines(): print(json.dumps(tight(json.loads(line),frame[2])),flush=True)
