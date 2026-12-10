"""Directed complete cubic sign on the limiting short-cap metric.
The pole integral is elementary and includes its pole. The only mesh is in
the analytic cosh piece. Every Riemann box carries its entire image.
"""
import json,math,os
from pathlib import Path
from flint import arb,ctx
ctx.prec=112
A=arb
def rat(n,d=1):return A(n)/d
def square(q):return q*q
def finite(x):
    if not x.is_finite():raise ValueError("nonfinite Arb enclosure")
    return x
def interval(a,b):return finite(a.union(b))
def val(x):return str(finite(x))

def inner(t,k,m,w):
    r=t.cosh();rp=k*t.sinh()
    a=(m*t).cos();ap=-k*m*(m*t).sin()
    f=(-r*ap-3*rp*a)/4;fp=-rp*ap
    q=9*a*a/16+f*f;qp=9*a*ap/8+2*f*fp
    p4=-3*ap*ap/16-fp*fp/4;p0=-5*ap*ap/16-fp*fp/4
    e=qp-2*rp*q/r-3*a*ap-4*f*fp
    g1=e/(k*r);g2=(-16*p4/r+e*rp/(r*r))/(k*k)
    c=(w*t).cos();s=(w*t).sin()
    return (c*g1-s*g2/w,s*g1+c*g2/w),(r,rp,a,ap,f,fp,q,qp,p0,p4,e,c,s)

def mult(r,rp,a,ap,f,fp,q,qp,p0,p4,e,c,s,k,w,alpha,ic,isn):
    b=c*(alpha+ic)+s*isn
    flow=k*w*(-s*(alpha+ic)+c*isn)
    bp=flow+e/r
    bq=(q/r-b)/4;bqp=((qp-rp*q/r)/r-bp)/4
    b0=-q/r;b0p=(-qp-rp*b0)/r
    bz=(-r*flow-15*rp*b)/16
    bzp=p4-rp*bp;bz0p=p0-rp*b0p
    p3=-ap*b0p-ap*bp/2+ap*bqp/4-fp*bz0p-fp*bzp/2
    q3=-3*a*(4*b+bq)/4-4*f*bz
    q3p=-3*(ap*(4*b+bq)+a*(4*bp+bqp))/4-4*(fp*bz+f*bzp)
    b3=(ap*(4*b+bq)/2+ap*(b0-(b+4*bq)/2)/2+2*fp*bz
        +3*a*(b0p-bp/2)/2+2*f*(bz0p-bzp/2))
    e3=q3p-2*rp*q3/r-2*b3
    return ((ap/r-a*rp/(r*r))*e3+4*a*p3/r)/k

def run(k,n,u):
    m=A(3).sqrt();w=A(15).sqrt()
    g=u.tanh();Jroot=(g+m*(m*u).tan())/2
    x=-g/Jroot
    H=1/(k*Jroot*(1-x*x));R=u.cosh()/(1-x*x).sqrt()
    center=(rat(105,1000)+u)/k-H*x
    we=(1-x)/(1+x);alpha1=(m*u).cos()/(u.cosh()*we)
    ae=alpha1
    T=(-ae**2*we*(15*H**2*we**2+135*H**2*we+3*R**2*we**3
        +13*R**2*we**2-75*R**2*we+75*R**2)/(20*H**2*(we+1)))
    coef=4/(H*(1-x*x))-k*g
    delta=u/n
    zero=A(0);one=A(1);unit=interval(zero,one)
    freq=(w*u);cs=freq.cos();sn=freq.sin()
    ic=zero;isn=zero
    for i in range(n):
        box=delta*(i+unit)
        (p,q),_=inner(box,k,m,w)
        ic+=delta*p;isn+=delta*q
    alpha=(u.cosh()*T/(H*(1-x*x))-k*w*(-sn*ic+cs*isn)-coef*(cs*ic+sn*isn))/(-k*w*sn+coef*cs)
    be=cs*(alpha+ic)+sn*isn
    D=be/(u.cosh()*we**2)-ae**2*R**2*(we**2-15)/(80*H**2*we)
    # The exact outer integrand was reduced in run 48529762930.
    # It is ae^2 R^2 sum_l C_l w^(l+1)/(320 H^5(1+w)^2).
    h2=H**2;r2=R**2
    C=[1080*ae**2*r2**2,
       6075*ae**2*h2*r2-1890*ae**2*r2**2-3600*D*h2*r2,
       8910*ae**2*h2**2-2430*ae**2*h2*r2+324*ae**2*r2**2-12000*D*h2**2+480*D*h2*r2,
       10170*ae**2*h2**2-5100*ae**2*h2*r2+1128*ae**2*r2**2-16800*D*h2**2+4160*D*h2*r2,
       2790*ae**2*h2**2+1158*ae**2*h2*r2-612*ae**2*r2**2-6240*D*h2**2+160*D*h2*r2,
       1125*ae**2*h2*r2-150*ae**2*r2**2-1200*D*h2*r2,
       120*ae**2*r2**2]
    K=(1+we).log();outer=zero
    for ell,cj in enumerate(C):
        j=ell+1
        M=j*K-we**j/(1+we)
        outer+=cj*M
        K=we**j/j-K
    outer*=ae**2*r2/(320*H**5)
    ic=zero;isn=zero;ct=zero
    for i in range(n):
        box=delta*(i+unit)
        (p,q),basis=inner(box,k,m,w)
        ct+=delta*mult(*basis,k,w,alpha,ic+unit*delta*p,isn+unit*delta*q)
        ic+=delta*p;isn+=delta*q
    ans=finite(outer+ct)
    return dict(n=n,outer=val(outer),inner=val(ct),cubic=val(ans),
        sign=1 if ans>0 else -1 if ans<0 else 0,
        axialInterval=[val(H),val(R),val(center)],fourthDenominator=val(-k*w*sn+coef*cs),
        radiusD=val(2*R*(1+center**2/(R**2-H**2)).sqrt()),
        k8logInterior=val(-k*A(63).sqrt()*(A(63).sqrt()*u).tan()),
        k8logExterior=val(-k*(8+x)*Jroot))

def main():
    word=int(os.environ["SCIENCE_INPUT"]);k=rat(word,100);u=rat(42,100)
    rows=[]
    for n in (4096,16384,65536,262144):
        row=run(k,n,u);rows.append(row)
        print("CERTIFIED_CUBIC_BOX",word,json.dumps(row),flush=True)
        Path("interval.json").write_text(json.dumps(rows)+"\n")
        if row["sign"]:break
if __name__=="__main__":main()
