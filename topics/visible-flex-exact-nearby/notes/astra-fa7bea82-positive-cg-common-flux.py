"""Exact root-flux and analytic ordinary-input enclosures for the R284 CG return."""
from fractions import Fraction as F
from math import isqrt

S=10**82
def ceil(x,y):return -((-x)//y)

class I:
    """Signed endpoints are integers in units 1/S; all arithmetic encloses."""
    def __init__(self,x,h=None):
        if h is not None:self.lo,self.hi=x,h
        elif isinstance(x,I):self.lo,self.hi=x.lo,x.hi
        else:
            f=F(x)*S;self.lo,self.hi=f.numerator//f.denominator,ceil(f.numerator,f.denominator)
    def __add__(self,other):
        o=I(other);return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+(-I(o))
    def __rsub__(self,o):return I(o)+(-self)
    def __mul__(self,other):
        o=I(other);a=[x*y for x in (self.lo,self.hi) for y in (o.lo,o.hi)]
        return I(min(a)//S,ceil(max(a),S))
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0
        return I(S*S//self.hi,ceil(S*S,self.lo))
    def __truediv__(self,o):return self*I(o).inv()
    def __rtruediv__(self,o):return I(o)*self.inv()
    def __pow__(self,n):
        if n<0:return (self**(-n)).inv()
        r=I(1);x=self
        while n:
            if n%2:r=r*x
            n//=2
            if n:x=x*x
        return r

def iroot(x,n):
    if n==2:return isqrt(x)
    l=0;h=1<<((x.bit_length()+n-1)//n)
    while h-l>1:
        m=(l+h)//2
        if m**n<=x:l=m
        else:h=m
    return h if h**n==x else l

def powq(x,n,d):
    x=I(x)
    assert x.lo>=0
    return I(iroot(x.lo*S**(d-1),d),iroot(x.hi*S**(d-1),d)+1)**n

def exp(x):
    x=I(x)
    if x.hi<0:return exp(-x).inv()
    assert x.lo>=0 and x.hi<300*S
    z=x/2048;t=v=I(1)
    for k in range(1,65):
        t=t*z/k;v=v+t
    v=I(v.lo,(v+2*t*z/65).hi)
    for _ in range(11):v=v*v
    return v

def sh(x):return (exp(x)-exp(-x))/2

def input_factor(ti,to,n,full):
    assert 0<ti<to*F(9,10) and to<=F(1,64)
    z=exp(I(ti)-F('.983')/32)
    W=I('.839')*exp(I(ti)*n)+272*39*z**(n+1)*(1+n*(1-z))/(1-z)**2
    Z=powq((1+I('.08')**2*I('1.11')**2)*sh(I('1.1')*to-ti)/(I('.9')*sh(I('.9')*to-ti)),1,2)
    b=I('10.611')*Z*I('1.28')*(1+W/4)
    return b/(1-exp(I(192)*to)/4096) if full else b

def show(name,x,threshold):
    assert x.hi<I(threshold).lo
    print(name,format(float(F(x.hi,S)),'.15g'),'strictly below',threshold)

A=I('1.938748');c2=2/powq(388,5,3)
weak=powq(A**2/2+c2/4+c2**2/(4*(2*A**2-c2)),1,2)
show('whole fixed-height weak root / T',weak,'1.370911')
height=I(F(1,10**40)) # The true direct independent returned-height fee is <2^-31223100 T.
show('WPL / T',I('7.83')*weak+height,'10.735')
show('each physical mean / T',I('8.120197')*weak+height,'11.133')
show('joint / T',I('15.85')*weak+height,'21.729')
raw=(I('15.85')*weak+height)*I('2.22')/powq(388,1,6)
show('joint / natural M^(7/6)',raw,'17.862')
G=I('1.1e10')/powq(6144,7,6)

def decay(m):return exp(-I('.45')*(powq(m,1,2)-powq(6144,1,2)))
def H(m,to):return powq(m,13,6)*exp(I(to)*m/4)

def raw_finite(J,L,ti,gate):
    to=F(1,64);ti=F(ti)
    fee=raw*H(4*L,to)*input_factor(ti,to,660,False)*exp(-I(ti)*J)
    show('ordinary >= %s natural 97:%s'%(J,L),fee,gate)

for J,L,ti,gate in [(2250,100,'.01378','.218'),(2304,140,'.01378','.401'),(2560,192,'.01385','.053'),
                     (3072,384,'.01385','.00395'),(4096,768,'.01392','.00000472'),(4608,1023,'.01392','.00000038')]:
    raw_finite(J,L,ti,gate)
def full(J,L,K,ib,kappa,gate):
    # An independent valid analytic contour is paid on each of the two disjoint natural windows.
    to1=F(1,64);ti1=to1*F(9,10)*F(994,1000)
    to2=F(ib,4096);ti2=to2*F(9,10)*F(kappa,1000)
    assert L>1536 and to2*6144/2>F(13,3)
    a0=raw*H(4*L,to1)
    al=H(6144,to1);ar=H(4*L,to1)*decay(4*L)
    a1=G*I(max(al.lo,ar.lo),max(al.hi,ar.hi))
    a=I(min(a0.lo,a1.lo),min(a0.hi,a1.hi))*input_factor(ti1,to1,660,True)*exp(-I(ti1)*J)
    h1=H(4*L,to2)*decay(4*L);h2=H(4*K,to2)*decay(4*K)
    b=G*I(max(h1.lo,h2.lo),max(h1.hi,h2.hi))*input_factor(ti2,to2,660,True)*exp(-I(ti2)*J)
    m=4*K
    t=I('1.019')*G*powq(1+I(1)/m**2,2,3)*powq(m,5,2)*decay(m)
    show('complete original ordinary >= %s'%J,a+b+t,gate)
for J,L,K,ib,kap,g in [(8200,6272,7424,21,985,'.88'),(8250,6272,7424,21,985,'.705'),
                         (8500,6656,8448,20,985,'.23'),(8625,6784,8320,20,985,'.13'),
                         (8650,6784,8320,20,985,'.116'),(8700,6784,8320,20,985,'.093'),
                         (8749,6912,8192,20,985,'.075')]:
    full(J,L,K,ib,kap,g)
