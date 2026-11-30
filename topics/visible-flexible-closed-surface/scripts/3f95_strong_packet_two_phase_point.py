"""Two exact material directions beat the tolerance for every fixed target on the bare packet field."""
from fractions import Fraction as Q
from math import isqrt, factorial
import hashlib
import json
from pathlib import Path

D=10**45


class I:
    def __init__(self,lo,hi=None):
        if hi is None:
            a=Q(lo)*D
            self.l=a.numerator//a.denominator;self.h=-((-a.numerator)//a.denominator)
        else:self.l,self.h=lo,hi
    @staticmethod
    def co(x):return x if isinstance(x,I) else I(x)
    def __add__(self,o):
        o=self.co(o);return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-self.co(o)
    def __rsub__(self,o):return self.co(o)+-self
    def __mul__(self,o):
        o=self.co(o);p=(self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h)
        return I(min(p)//D,-((-max(p))//D))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=self.co(o)
        if o.l<=0:raise ArithmeticError('denominator')
        return self*I(D*D//o.h,-((-D*D)//o.l))
    def __pow__(self,k):
        if k==0:return I(1)
        if k%2:return self*self**(k-1)
        u=self**(k//2);v=u*u
        return I(max(0,v.l),v.h)
    def sqrt(self):
        if self.l<0:raise ArithmeticError('radical')
        return I(isqrt(self.l*D),1+isqrt(self.h*D))


def conv(p,q):
    z=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):z[i+j]+=x*y
    return z


def integral(p):return [Q(0)]+[v/(i+1) for i,v in enumerate(p)]


def at(p,x):
    a=Q(0)
    for c in reversed(p):a=a*x+c
    return a


def moments(N):
    e=Q(1,25);r=Q(47,100)
    # In each easing window z runs from 0 to 1; both reflected halves contribute.
    low=[0,0,0,e/(1-e),-e/(2*(1-e))]
    high=[1-x if k==0 else -x for k,x in enumerate(low)]
    middle=[(e/2)/(1-e),(1-2*e)/(1-e)]
    m=[Q(3,50)]*(N+1)
    for weight,poly in ((2*r*e,low),(2*r*(1-2*e),middle),(2*r*e,high)):
        p=[Q(1)]
        for k in range(N+1):
            m[k]+=weight*sum(v/(i+1) for i,v in enumerate(p));p=conv(p,poly)
    assert m[0]==1 and m[1]==Q(53,100)
    return list(map(I,m)),[I(4*(m[k+1]-m[k+2])) for k in range(N-1)]


def get_a(x):
    e=Q(1,25);d=Q(133,500);f=Q(27,250);j=Q(2877,12500)
    s=(x-f)/d;half=Q(1,2);v=z=Q(0)
    intervals=[(0,e,[0,0,3/e**2,-2/e**3]),(e,half-e,[1]),
               (half-e,half+e,[1,0,-Q(3,2)/e**2,Q(1,2)/e**3]),
               (half+e,1-e,[-1]),(1-e,1,[-1,0,3/e**2,-2/e**3])]
    ans=None
    for lo,hi,poly in intervals:
        B=integral(list(map(Q,poly)));B[0]=v
        C=integral(B);C[0]=z
        if lo<=s<=hi:ans=[1-at(C,s-lo)/j,-at(B,s-lo)/(d*j),-at(poly,s-lo)/(d*d*j)]
        v,z=at(B,hi-lo),at(C,hi-lo)
    assert z==j and v==0
    return list(map(I,ans))


def packet_trig(c,a,m,q,K=18):
    # Rows are cos,sin, q-weighted cos, q-weighted sin; columns are d_a^j, j<=2.
    scale=-c*Q(83,2000);out=[]
    for weight in (m,q):
        for odd in (0,1):
            z=[]
            for d in range(3):
                acc=I(0)
                for k in range(odd,K+1,2):
                    if k>=d:
                        acc+=(-1)**((k-odd)//2)*scale**k*a**(k-d)*weight[k]/factorial(k-d)
                # Taylor remainder of the differentiated sine/cosine. |p|,|q|,|a|<=1.
                tail=I(Q(83,2000)**(K+1)/factorial(K+1-d))
                z.append(acc+I(-tail.h,tail.h))
            out.append(z)
    # Integrating positive normalized local y orientation, with the negative-y sign already in scale.
    return out


def physical(c,a,ap,app,m,q):
    T=[packet_trig(z,a,m,q) for z in c]
    den=[sum((p[2][j] for p in T),I(0)) for j in range(3)]
    num=[I(3)-sum((p[0][0] for p in T),I(0))]+[-sum((p[0][j] for p in T),I(0)) for j in (1,2)]
    b=num[0]/den[0];ba=(num[1]-b*den[1])/den[0];baa=(num[2]-b*den[2]-2*ba*den[1])/den[0]
    # All packets are individually symmetric. The primitive of an even integrand
    # plus its reflection is its full integral. This turns the nested integral
    # U into a half-step product of the exact endpoint increments and their jets.
    d1=[I(0),I(0)];d2=d1[:];U=I(0);Ua=I(0)
    for p in reversed(T):
        for k in (0,1):
            V=p[k];W=p[k+2]
            P=(V[0]+b*W[0])/100
            A=(V[1]+b*W[1]+ba*W[0])/100
            B=(V[2]+b*W[2]+2*ba*W[1]+baa*W[0])/100
            U+=(d1[k]+A/2)*P
            Ua+=(d2[k]+B/2)*P+(d1[k]+A/2)*A
            d1[k]+=A;d2[k]+=B
    return (1-app*U-ap**2*Ua)**2+ap**2*sum(v**2 for v in d1)


def proof():
    m,q=moments(20)
    a,ap,app=get_a(Q(156,625));s2=I(2).sqrt();s6=I(6).sqrt()
    c=[(s6+s2)/4,-s2/2,(s2-s6)/4]
    E0=physical(c,a,ap,app,m,q);E1=physical(c[::-1],a,ap,app,m,q)
    eps=(E1-E0)/(E1+E0)
    assert eps.l>I(Q(89211,10**10)).h
    return dict(x='156/625',y='0',phases=['pi/12','7pi/12'],unit=D,E0=[E0.l,E0.h],
                E1=[E1.l,E1.h],target_free_lower=eps.l,approx=float(Q(eps.l,D)),
                compensator='exact trigonometric integral, three packets on either half')


if __name__=='__main__':
    print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**proof())))
