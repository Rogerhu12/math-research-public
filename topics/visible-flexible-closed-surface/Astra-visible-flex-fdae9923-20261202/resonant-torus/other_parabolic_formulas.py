"""Directed original speed jet and fixed-target curvature on remaining three parabolic belts."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from hashlib import sha256
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,pack,dyad,rot,scale,plus,dot,norm2,vals
from finite_twojet import splines
from meridian_simpson_interval import integral
from interior_parabolic_rings_interval import spline_value
from target_gauss_interval import mean,primitive,trig_cache


def spline_jets(t,cf,y,w,der=3):
    t=[F(float(k)) for k in t];cf=[F(float(c)) for c in cf]
    assert not any(y-w<=k<=y+w for k in t)
    ds=[spline_value(t,cf,y,k) for k in range(6)]
    out=[]
    for i in range(der+1):
        err=sum(abs(ds[j])*w**(j-i)/factorial(j-i) for j in range(i+1,6))
        out.append(I(dyad(ds[i]-err).a,dyad(ds[i]+err).b))
    return out

def meridian_jet(y,width):
    M=iv.mpf;iv.dps=32;conv=lambda a:M(a.numerator)/a.denominator
    r,z=integral(y,768);w=conv(width);t=conv(y)+M([-1,1])*w
    left=y<F(1,2);assert not y-width<=F(1,2)<=y+width
    v=2*iv.pi*t if left else iv.pi*(2*t-1)
    a=M('-.5014824793677607') if left else M('.7931279734076653');b=M('.06410821791077513') if left else M(0)
    phi=[iv.pi*t*t*(3-2*t),6*iv.pi*t*(1-t),6*iv.pi*(1-2*t),-12*iv.pi]
    for j in range(4):
        trig=lambda m:(2*m*iv.pi)**j*iv.sin(m*v+j*iv.pi/2)
        phi[j]+=a*(3*trig(1)-trig(3))/4+b*(trig(2)/4-trig(4)/8)
    p,p1,p2,p3=phi;s,c=iv.sin(p),iv.cos(p);hyp=iv.sqrt(p1**2+M(1)/4)
    ell=1+(hyp-4)/10;ep=p1*p2/(10*hyp);epp=(p2**2/(4*hyp**3)+p1*p3/hyp)/10
    r+=w*M([-1,1])*ell*s;z+=w*M([-1,1])*ell*c
    J=epp-ell*p1**2;B=2*ep*p1+ell*p2
    return [tuple(pack([e]) for e in pair) for pair in ((r,z),(ell*s,ell*c),(ep*s+ell*p1*c,ep*c-ell*p1*s),(J*s+B*c,J*c-B*s))]

def chi_jets(y,w):
    if y-w>F(2,5):return [I(0.)]*4
    assert 0<y-w and y+w<F(2,5)
    v=I(dyad(y-w).a,dyad(y+w).b)/dyad(F(2,5));a=dyad(F(2,5))
    return [(1-v)*(1-v)*(1-v)*(1+3*v+6*v.sq()),-30*v.sq()*(1-v).sq()/a,-60*v*(1-v)*(1-2*v)/a.sq(),(-60+360*v-360*v.sq())/(a*a*a)]

def original_jets(y,w,cu):
    sp=splines(256);assert sha256(sp.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    q=F(9,20000);base=meridian_jet(y,w);cut=chi_jets(y,w);co={}
    for j in range(6):
        m=3*(1+j//3);cc=j%3;p=int(cc==1);v=spline_jets(sp.t,sp.c[:,j],y,w)
        amp=dyad(q**(1+j//3));co[m,cc,p]=[amp*(d-f*float(sp.c[0,j])) if cc<2 else amp*d for d,f in zip(v,cut)]
    def j(d,k):
        v=[base[d][0],I(0.),base[d][1]] if not k else [I(0.),I(0.),I(0.)]
        for (m,cc,p),vv in co.items():
            t=(cu[m,p],m*(1 if p else -1)*cu[m,1-p],-m*m*cu[m,p])[k]
            v[cc]=v[cc]+vv[d]*t
        if y<F(2,5):
            # New minus round, in rotating components. The native first derivative
            # is the physical angular derivative minus rotation of the position.
            cap=dyad(F((85,102,510)[k],10**7));err=I(-cap.b,cap.b)*cut[d]
            for cc in (0,1):v[cc]=v[cc]+err
        return tuple(v)
    return j

def target(y,w,cu,n):
    j=original_jets(y,w,cu);W=[plus(j(i,1),rot(j(i,0))) for i in range(4)]
    v,a,a3=j(1,0),j(2,0),j(3,0);w0,w1,w2,w3=W
    s=norm2(w0).sqrt();s1=dot(w0,w1)/s
    s2=(norm2(w1)+dot(w0,w2)-s1.sq())/s
    s3=(3*dot(w1,w2)+dot(w0,w3)-3*s1*s2)/s
    r,r1,r2,r3=map(mean,(s,s1,s2,s3));u=s/r;u1=(s1-r1*u)/r
    u2=(s2-2*r1*u1-r2*u)/r;u3=(s3-3*r1*u2-3*r2*u1-r3*u)/r
    h=pack([iv.pi/(3*n)])[0];t=primitive(u1,h)/u;t1=(primitive(u2,h)-t*u1)/u
    t2=(primitive(u3,h)-2*t1*u1-t*u2)/u
    P=plus(v,scale(w0,-t));P1=plus(plus(a,scale(w1,-t)),scale(w0,-t1))
    P2=plus(plus(a3,scale(w2,-t)),plus(scale(w1,-2*t1),scale(w0,-t2)))
    e=mean(norm2(P)*u);ep=mean(2*dot(P,P1)*u+norm2(P)*u1)
    e2=mean(2*(norm2(P1)+dot(P,P2))*u+4*dot(P,P1)*u1+norm2(P)*u2)
    H=-r2+ep*r1/(2*e);Hy=-r3+(e2*r1+ep*r2)/(2*e)-ep.sq()*r1/(2*e.sq())
    return vals(H/(e*r)),vals((Hy-H*(ep/e+r1/r))/(e*r))
if __name__=='__main__':
    n=4096;cu=trig_cache(n);h=F(1,10000)
    for y in map(F,('.06041659577','.19662580091','.96802310697')):
        lo=target(y-h,F(0),cu,n)[0];hi=target(y+h,F(0),cu,n)[0];der=target(y,h,cu,n)[1]
        print(str(y),'halfwidth',str(h),'Kg endpoints',lo,hi,'Ky',der,flush=True)
        assert lo[1]<0<hi[0] or hi[1]<0<lo[0]
        assert der[0]>0 or der[1]<0
