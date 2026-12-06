"""Compact directional second-jet fields with independently chosen positive and negative curvature scales."""
from fractions import Fraction
from math import comb
import numpy as np


def window_integral(m):
    return sum((Fraction((-1)**k*comb(m,k),2*k+1) for k in range(m+1)),Fraction(0))


def tail(x,m):
    # Integral_x^1 eta and integral_x^1 (t-x)eta. Expansion at 1 retains short outer tails.
    w=np.maximum(0.,1.-x)
    first=np.zeros_like(w);second=np.zeros_like(w)
    for j in range(m+1):
        k=m+j+1;c=(-1)**j*comb(m,j)*2**(m-j)
        first+=c*w**k/k
        second+=c*w**(k+1)/(k*(k+1))
    return first,second


class Strip:
    def __init__(self,center,direction,axis,inner,outer,radius,m=5):
        self.C=np.asarray(center,float);self.e=np.asarray(direction,float)
        self.v=np.asarray(axis,float)/np.linalg.norm(axis)
        self.a=float(inner);self.b=float(outer);self.radius=float(radius);self.m=int(m)
        if not 0<self.a<self.b or not self.radius>0 or self.m<2 or self.m>12:
            raise ValueError("A strip requires two positive ordered widths and a transverse radius")
        self.r=float(np.hypot(self.b,self.radius))
        self.source=self.C
        self.projection=np.eye(3)-np.outer(self.v,self.v)
        self.height_extent=self.b*abs(self.v[2])+self.radius*np.sqrt(max(0.,1-self.v[2]**2))

    def axial(self,s):
        a,b,m=self.a,self.b,self.m
        x=abs(s)/a;y=abs(s)/b
        Fa,Ha=tail(x,m);Fb,Hb=tail(y,m)
        ratio=a/b;den=1-ratio
        B=(a*a*Ha-ratio*b*b*Hb)/den
        # The odd derivative is exactly zero at the origin by the zero-mass identity.
        first=np.sign(s)*a*(Fb-Fa)/den
        second=(np.maximum(0.,1-x*x)**m-ratio*np.maximum(0.,1-y*y)**m)/den
        return B,first,second

    def read(self,X,order=2):
        delta=X-self.C;s=delta@self.v
        y=delta-s[:,None]*self.v
        n=len(X);r2=np.sum(y*y,axis=1)
        idx=np.flatnonzero((abs(s)<self.b)&(r2<self.radius**2))
        value=np.zeros(n)
        if order:grad=np.zeros((n,3))
        if order>=2:H=np.zeros((n,3,3))
        if len(idx):
            a,p,k=self.axial(s[idx]);z=y[idx];R4=self.radius**4
            q=1-r2[idx]**2/R4
            psi=q**5
            value[idx]=a*psi
            if order:
                dq=(-4*r2[idx]/R4)[:,None]*z
                dp=(5*q**4)[:,None]*dq
                grad[idx]=(p*psi)[:,None]*self.v+a[:,None]*dp
            if order>=2:
                Hq=(-8*np.einsum('ni,nj->nij',z,z)-4*r2[idx,None,None]*self.projection)/R4
                Hp=(20*q**3)[:,None,None]*np.einsum('ni,nj->nij',dq,dq)+(5*q**4)[:,None,None]*Hq
                H[idx]=(k*psi)[:,None,None]*np.outer(self.v,self.v)
                H[idx]+=p[:,None,None]*(self.v[None,:,None]*dp[:,None,:]+dp[:,:,None]*self.v[None,None,:])
                H[idx]+=a[:,None,None]*Hp
        if order==0:return value,
        if order==1:return value,grad
        return value,grad,H

    def bounds(self):
        # All entries are exact bounds for a mathematical unit axis, before multiplying by |e|.
        a,b,R,m=Fraction(self.a),Fraction(self.b),Fraction(self.radius),self.m
        d=a*window_integral(m);mag=a*b/(2*(m+1));C1=Fraction(13,5)/R
        cross=d*C1
        return dict(displacement=mag,gradient_squared=d*d+(mag*C1)**2,
                    lower_block=(a/(b-a),cross,13*mag/R**2),
                    upper_block=(Fraction(1),cross,9*mag/R**2))


def check_transverse_bounds():
    # Rigorous Bernstein upper bounds on squared radial and angular eigenvalues for t^4=u.
    from math import comb as C
    def mul(a,b):
        r=[Fraction(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):r[i+j]+=x*y
        return r
    def power(a,n):
        r=[1]
        for _ in range(n):r=mul(r,a)
        return r
    def checked(poly,lo,hi,depth=0):
        a=[Fraction(0)]*len(poly);n=len(poly)-1
        for i,c in enumerate(poly):
            for j in range(i+1):a[j]+=c*C(i,j)*lo**(i-j)*(hi-lo)**j
        bs=[sum(a[j]*Fraction(C(i,j),C(n,j)) for j in range(i+1)) for i in range(n+1)]
        if min(bs)>=0:return 1
        if depth>20:raise ArithmeticError("Unverified transverse interval")
        return checked(poly,lo,(lo+hi)/2,depth+1)+checked(poly,(lo+hi)/2,hi,depth+1)
    def pos(c,p):
        return [c-p[0]]+[-v for v in p[1:]]
    u=[0,1];one=[1,-1]
    radial=mul(mul([0,400],power(one,6)),power([-3,19],2))
    tang=mul([0,400],power(one,8))
    grad=mul(mul([20**4],power(u,3)),power(one,16))
    return [checked(pos(81,radial),Fraction(0),Fraction(3,19)),
            checked(pos(169,radial),Fraction(3,19),Fraction(1)),
            checked(pos(81,tang),Fraction(0),Fraction(1)),
            checked(pos(Fraction(13,5)**4,grad),Fraction(0),Fraction(1))]


def check_jet():
    F=Strip(np.array([.07,-.11,.24]),np.array([.2,.3,.93]),np.array([.6,.44,-.51]),.008,.071,.101)
    eta=np.cross(F.v,[0,0,1.]);eta/=np.linalg.norm(eta)
    X=F.C+np.array([F.v*s+eta*q for s,q in [(0.,0.),(.004,.005),(.0071,.044),(.026,.052),(-.02,.082),(.069,.068),(.08,0.),(.016,.119)]])
    v,g,H=F.read(X);h=2e-7
    dv=[];dd=[]
    for d in np.eye(3):
        vp,gp=F.read(X+h*d,1);vm,gm=F.read(X-h*d,1)
        dv.append((vp-vm)/(2*h));dd.append((gp-gm)/(2*h))
    errs=[np.max(abs(v[0]+F.a*F.b/(2*(F.m+1)))),np.max(abs(g[0])),np.max(abs(H[0]-np.outer(F.v,F.v))),
          np.max(abs(g-np.stack(dv,axis=1))),np.max(abs(H-np.stack(dd,axis=2)))]
    if max(errs)>1e-6:raise ArithmeticError(("Strip two-jet failed finite differences",errs))
    return [float(v) for v in errs]


if __name__=='__main__':
    print('Directional strip',check_transverse_bounds(),check_jet())
