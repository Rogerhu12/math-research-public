"""Certified seam-frame samples on the uniform material-angle grid."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from mpmath import iv

iv.dps=40
alpha=Q(1,64)


def as_iv(q):
    q=Q(q)
    return iv.mpf(q.numerator)/q.denominator


def mul(a,b):
    out={}
    for i,v in a.items():
        for j,w in b.items():out[i+j]=out.get(i+j,Q(0))+v*w
    return out


def add(a,b,scale=1):
    c=dict(a)
    for j,v in b.items():c[j]=c.get(j,Q(0))+v*scale
    return c


def primitive():
    X={-1:Q(-1,4),0:Q(1,2),1:Q(-1,4)}
    d2=add({0:9*alpha**2},X,-9*alpha**2);s=d2;power={0:Q(1)}
    for j in range(1,8):
        power=mul(power,X)
        s=add(s,power,Q((-1)**j,2)*(2*alpha)**(2*j)/factorial(2*j))
    bound=Q(1,400)
    h_error=(2*alpha)**16/(2*factorial(16))
    if not 10*alpha**2+h_error<bound:raise ValueError('Taylor disk')
    t={0:Q(1)};w=t;factor=Q(1)
    for j in range(1,8):
        t=mul(t,s);factor*=Q(3-2*j,2*j);w=add(w,t,factor)
    eps=Q(1,10**19)
    if not h_error+bound**8/(1-bound)<eps:raise ValueError('Uniform real primitive error')
    k=w[0];ke=as_iv(k)+iv.mpf([-1,1])*as_iv(eps)
    sine={j:2*c/(6*j) for j,c in w.items() if j>0}
    keep={j:c for j,c in sine.items() if abs(c)>eps/100}
    rem=sum(abs(sine[j]) for j in sine if j not in keep)
    return ke,{j:as_iv(c) for j,c in keep.items()},iv.mpf([-1,1])*as_iv(2*Q(44,7)*eps+rem)


def pair(x):
    lo=np.nextafter(float(x.a),-np.inf);hi=np.nextafter(float(x.b),np.inf)
    y=(lo+hi)/2
    return y,np.nextafter(max(y-lo,hi-y),np.inf)


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def angular(n):
    ke,sine,rem=primitive()
    lam=iv.sqrt(ke*ke-1);r0=as_iv(Q(51,50))
    u=np.arange(n)*(2*np.pi/n);kf=pair(ke)[0];coef={j:pair(c)[0] for j,c in sine.items()}
    xi=u.copy()
    for _ in range(5):xi=u-sum(c*np.sin(6*j*xi) for j,c in coef.items())/kf
    bas=np.empty((5,n,3));roots=np.empty(n,complex);err=np.zeros(5);rerr=0.;inverse=0.
    for i,x0 in enumerate(xi):
        exact=2*iv.pi*i/n
        rc,ec=pair(iv.cos(exact));rs,es=pair(iv.sin(exact));roots[i]=rc+1j*rs;rerr=max(rerr,ec+es)
        x=iv.mpf(float(x0))
        # The unknown real r(xi)=w-P is at most eps. The mean term
        # cancels in u(xi)-xi, with error <=2*(2*pi)*eps on a full circle.
        residual=x+(sum(c*iv.sin(6*j*x) for j,c in sine.items())+rem)/ke-exact
        delta=np.nextafter(float(abs(residual).b)/.998,np.inf)
        inverse=max(inverse,delta)
        x=x+iv.mpf([-delta,delta])
        sx,cx=iv.sin(x),iv.cos(x)
        v=iv.sin(3*x)/64;d=3*iv.cos(3*x)/64
        h,c=iv.sin(v),iv.cos(v);w=iv.sqrt(c*c+d*d)
        T=[-c*sx,c*cx,h];N=[(-c*cx+d*h*sx)/w,(-c*sx-d*h*cx)/w,d*c/w]
        B=cross(T,N);e=[(-a+lam*b)/ke for a,b in zip(N,B)];normal=cross(e,T)
        U=(c*c+2*d*d)*h-9*c*v
        Up=c*d*(c*c-2*h*h+2*d*d-9)-27*h*d*v
        logw=(-c*h*d-9*d*v)/(w*w)
        om=ke*U/w**3
        beta=-om/lam
        bp=-(ke/w)**2*(Up-3*U*logw)/(w*w*lam)
        aa=lam/r0*beta**2;aap=2*lam/r0*beta*bp
        A=[aa*t for t in normal]
        eu=[t-om*z for t,z in zip(T,normal)]
        Au=[aap*z+aa*(om*er-lam*t) for z,er,t in zip(normal,e,T)]
        for m,row in enumerate((T,e,A,eu,Au)):
            for k,entry in enumerate(row):
                val,rad=pair(entry);bas[m,i,k]=val;err[m]=max(err[m],rad)
    if inverse>1e-12 or max(err)>2e-11 or rerr>1e-15:raise ValueError(('seam enclosure',inverse,err,rerr))
    return bas,roots,err,rerr,inverse

if __name__=='__main__':
    _,_,err,rerr,i=angular(32)
    print('real interval angular fixture',err,rerr,i)
