"""Exact tensor-polynomial arithmetic in local power coordinate and the Laurent angular variable."""
from fractions import Fraction as F
from math import gcd, lcm, comb
import numpy as np

class Poly:
    """The angle indices are symmetric even frequencies 2j, -M <= j <= M."""
    def __init__(self,a,den=1):
        self.a=np.asarray(a,dtype=object);self.den=int(den)
        factor=gcd(self.den,*self.a.ravel())
        if factor>1:
            self.a=self.a//factor;self.den//=factor
    @classmethod
    def rational(cls,values):
        a=np.asarray(values,dtype=object);den=lcm(*(v.denominator for v in a.ravel()))
        b=np.array([v.numerator*(den//v.denominator) for v in a.ravel()],dtype=object).reshape(a.shape)
        return cls(b,den)
    @classmethod
    def scalar(cls,s):
        v=F(s);return cls([[v.numerator]],v.denominator)
    def __add__(self,other):
        if not isinstance(other,Poly):other=Poly.scalar(other)
        x,y=self.a,other.a;h=max(x.shape[0],y.shape[0]);w=max(x.shape[1],y.shape[1])
        out=np.zeros((h,w),dtype=object);den=lcm(self.den,other.den)
        for v,d in [(x,self.den),(y,other.den)]:
            j=(w-v.shape[1])//2;out[:v.shape[0],j:j+v.shape[1]]+=v*(den//d)
        return Poly(out,den)
    __radd__=__add__
    def __neg__(self):return Poly(-self.a,self.den)
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return (-self)+other
    def __mul__(self,other):
        if not isinstance(other,Poly):
            v=F(other);return Poly(self.a*v.numerator,self.den*v.denominator)
        x,y=self.a,other.a
        out=np.zeros((len(x)+len(y)-1,x.shape[1]+y.shape[1]-1),dtype=object)
        for i,aa in enumerate(x):
            for j,bb in enumerate(y):
                if len(bb)==1:out[i+j]+=aa*bb[0]
                elif len(aa)==1:out[i+j]+=bb*aa[0]
                else:out[i+j]+=np.convolve(aa,bb)
        return Poly(out,self.den*other.den)
    __rmul__=__mul__
    def radial_derivative(self,step):
        out=self.a[1:]*np.arange(1,len(self.a),dtype=object)[:,None]
        return Poly(out,self.den)*(1/step)
    def angular(self):
        # Fourier differentiation = i times this real multiplier.
        end=self.a.shape[1]-1
        return Poly(self.a*np.arange(-end,end+1,2,dtype=object),self.den)
    def upper(self):
        # In the radial Bernstein representation each angle is a convex combination of complete Fourier polynomials.
        n=len(self.a)-1
        common=lcm(*(comb(n,k) for k in range(n+1)))
        weighted=self.a*np.array([common//comb(n,k) for k in range(n+1)],dtype=object)[:,None]
        return max(F(sum(abs(sum(comb(i,k)*weighted[k] for k in range(i+1)))),self.den*common) for i in range(n+1))

def angular_height(jets,span,d):
    """C² endpoint jets of the individual cosine amplitudes. Knot data are exact input rationals."""
    y,yp,ypp=(np.vectorize(F)(a[span]) for a in jets)
    z,zp,zpp=(np.vectorize(F)(a[span+1]) for a in jets)
    a=y;b=d*yp;c=d*d*ypp/2
    A=z-a-b-c;B=d*zp-b-2*c;C=d*d*zpp-2*c
    coef=np.stack([a,b,c,10*A-4*B+C/2,-15*A+7*B-C,6*A-3*B+C/2])
    return Poly.rational(np.column_stack([coef[:,::-1]/2,np.zeros((6,1),dtype=int),coef/2]))

def mean_slope(values,span,d):
    y,yp=(F(a[span]) for a in values);z,zp=(F(a[span+1]) for a in values)
    b=d*yp;A=z-y-b;B=d*zp-b
    return Poly.rational(np.array([y,b,3*A-B,B-2*A],dtype=object)[:,None])

def macro_exact(jets,means,r,k,R,first):
    integrals=F(0);maximum=F(0);top=(F(0),None)
    R=F(R)
    for i in range(first,len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l
        rad=Poly.rational([[l],[d]]);rr=rad*rad;r3=rr*rad
        zz=rr*(1/R**2)
        a=(1-zz*F(2,3)+zz*zz*F(1,5))*k
        w=a*rad;wp=(1-zz*2+zz*zz)*k;E=1+w*w
        h=angular_height(jets,i,d);hr=h.radial_derivative(d)
        P=mean_slope(means,i,d)+hr+w
        T=h.angular();tt=-T.angular(); B=hr.angular()*rad-T
        L=E*P.radial_derivative(d)-w*wp*P;C=E*tt+rad*P
        # T and B are imaginary divided by i, accounting for the signs of both squares.
        ww=w*wp;num=rr*L*C+E*E*B*B-r3*E*ww-rad*E*ww*T*T+r3*ww*P*P
        bound=num.upper()/l**4
        mass=(u*u-l*l)/2-(u**3-l**3)/(3*R)
        term=bound*mass
        if term>top[0]:top=(term,i)
        integrals+=term;maximum=max(maximum,bound)
    return integrals,maximum,top
