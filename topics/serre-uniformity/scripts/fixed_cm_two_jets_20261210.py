"""Exact two-jets in unramified Z/d^2, for the four comparison disks.
No number-field or computer algebra dependency. All asserts are part of the run.
"""
import sys
import random
from math import gcd
from functools import lru_cache
from itertools import count

d, p = map(int, sys.argv[1:])
assert d in (19,43,67,163) and p > 3 and p != d
assert all(p % i for i in range(2,int(p**0.5)+1))
assert pow(-d,(p-1)//2,p) == p-1
a0 = {19:-96,43:-960,67:-5280,163:-640320}[d]
# c4^3=j*Delta; Delta=-d^3; short coefficient at d divided by d
a0 = a0*pow(48,-1,d*d) % (d*d)
f = next(i for i in count(1) if pow(-d,i,p)==1)
e = 2*f
q = d**e
rng = random.Random(20261210 + 1000*d+p)
m = d*d

def trim(x):
    while x and not x[-1]: x.pop()
    return x

def qr(x,y):
    x = x[:]
    z = [0]*max(0,len(x)-len(y)+1)
    r = pow(y[-1],-1,d)
    while len(x)>=len(y):
        k = len(x)-len(y)
        z[k] = b = x[-1]*r%d
        for j,c in enumerate(y): x[k+j]=(x[k+j]-b*c)%d
        trim(x)
    return trim(z),x

def submul(x,y,z):
    x = x+[0]*max(0,len(y)+len(z)-1-len(x))
    for i,b in enumerate(y):
        if b:
            for j,c in enumerate(z): x[i+j]=(x[i+j]-b*c)%d
    return trim(x)

def irreducible(poly):
    def mul(x,y):
        return qr(submul([],x,[(-v)%d for v in y]),poly)[1]
    x=[0,1]
    for j in range(1,e+1):
        b=x[:]
        x=[1]
        r=d
        while r:
            if r&1: x=mul(x,b)
            b=mul(b,b)
            r >>= 1
        if j<e and e%j==0:
            a,b=poly,submul(x,[0,1],[1])
            while b: a,b=b,qr(a,b)[1]
            if len(a)!=1: return False
    return x==[0,1]

def defining():
    for trial in range(400):
        g=[rng.randrange(1,d),rng.randrange(d)]+[0]*(e-2)+[1]
        if trial>80: g=[rng.randrange(d) for _ in range(e)]+[1]
        if irreducible(g): return g
    raise ArithmeticError("field polynomial")
poly=defining()
nz=[(i,b) for i,b in enumerate(poly[:-1]) if b]

class R:
    __slots__=('v',)
    def __init__(self,x):
        if isinstance(x,int): x=[x]
        self.v=tuple(i%m for i in x)+(0,)*(e-len(x))
    def __hash__(self): return hash(self.v)
    def __eq__(self,y):
        if isinstance(y,int): y=R(y)
        if not isinstance(y,R): return NotImplemented
        return self.v==y.v
    def __add__(self,y):
        if isinstance(y,int): y=R(y)
        if not isinstance(y,R): return NotImplemented
        return R([a+b for a,b in zip(self.v,y.v)])
    __radd__=__add__
    def __neg__(self): return R([-x for x in self.v])
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y
    def __mul__(self,y):
        if isinstance(y,int): return R([a*y for a in self.v])
        if not isinstance(y,R): return NotImplemented
        z=[0]*(2*e-1)
        for i,a in enumerate(self.v):
            if a:
                for j,b in enumerate(y.v): z[i+j]+=a*b
        for i in range(e-2,-1,-1):
            t=z[e+i]%m
            if t:
                for j,b in nz: z[i+j]-=t*b
        return R(z[:e])
    __rmul__=__mul__
    def __pow__(self,k):
        if k<0: return self.inv()**(-k)
        z,b=R(1),self
        while k:
            if k&1: z=z*b
            k>>=1
            if k: b=b*b
        return z
    def red(self): return R([a%d for a in self.v])
    def divd(self):
        assert self.red()==0
        return R([a//d for a in self.v])
    def inv(self):
        a,b=poly,trim(list(self.red().v))
        h,j=[],[1]
        while b:
            k,r=qr(a,b)
            a,b=b,r
            h,j=j,submul(h,k,j)
        assert len(a)==1
        z=R(h)*pow(a[0],-1,d)
        return z*(2-self*z)
    def __truediv__(self,y): return self*unit(y)
    def __rtruediv__(self,y): return y*self.inv()

def unit(y):
    return pow(y,-1,m) if isinstance(y,int) else y.inv()

def randomR():
    return R([rng.randrange(d) for _ in range(e)])

qodd=q-1
h2=0
while not qodd%2:
    qodd//=2
    h2+=1
while True:
    twist=randomR()**qodd
    if (twist**(1<<(h2-1))+1).red()==0:
        break

def sqrt_unit(x):
    if x.red()==0: return None
    r=(x**((qodd+1)//2)).red()
    y=(x**qodd).red()
    c=twist.red()
    k=h2
    while y!=1:
        j,z=0,y
        while j<k and z!=1:
            j+=1
            z=(z*z).red()
        if j==k: return None
        b=(c**(1<<(k-j-1))).red()
        r=(r*b).red()
        c=(b*b).red()
        y=(y*c).red()
        k=j
    r=(r+x/r)/2
    assert r*r==x
    return r

iota=sqrt_unit(R(-1))
assert iota*iota==-1
a=R(a0)

class Jet:
    __slots__=('z','h','k')
    def __init__(self,z,h=0,k=0):
        self.z=z if isinstance(z,R) else R(z)
        self.h=h if isinstance(h,R) else R(h)
        self.k=k if isinstance(k,R) else R(k)
    def __eq__(self,b):
        b=J(b)
        return (self.z,self.h,self.k)==(b.z,b.h,b.k)
    def __add__(self,b):
        b=J(b)
        return Jet(self.z+b.z,self.h+b.h,self.k+b.k)
    __radd__=__add__
    def __neg__(self): return Jet(-self.z,-self.h,-self.k)
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        b=J(b)
        return Jet(self.z*b.z,self.h*b.z+self.z*b.h,self.k*b.z+self.h*b.h+self.z*b.k)
    __rmul__=__mul__
    def __pow__(self,k):
        assert k>=0
        return Jet(1) if not k else self*(self**(k-1))
    def inv(self):
        z=self.z.inv()
        e1=-self.h*z*z
        return Jet(z,e1,-(self.k*z+self.h*e1)*z)
    def __truediv__(self,b): return self*unit(b)
    def __rtruediv__(self,b): return b*self.inv()
def J(x): return x if isinstance(x,Jet) else Jet(x)
t=Jet(0,1)
def res(x): return J(x).z.red()
def minus(P): return (P[0],-P[1]) if P else None
def clean(P): return tuple(res(x) for x in P) if P else None

def add(P,Q,A=a):
    if P is None: return Q
    if Q is None: return P
    x,y=P
    u,v=Q
    if res(x)==res(u):
        if res(y+v)==0: return None # exact only over residue field
        if isinstance(x,Jet): assert P==Q
        l=(3*x*x+A)/(2*y)
    else:
        l=(y-v)/(x-u)
    z=l*l-x-u
    return z,l*(x-z)-y

def mul(n,P,A=a):
    H=None
    for c in bin(n)[2:]:
        H=add(H,H,A)
        if c=='1': H=add(H,P,A)
    return H

def basis(r):
    assert pow(-d,f,r)==1
    k=abs((-d)**f-1)//r
    while True:
        x=randomR()
        y=sqrt_unit(x**3+a*x)
        if y is None: continue
        P=clean(mul(k,(x,y)))
        if P is None: continue
        assert mul(r,P) is None
        # For odd r, adjoining sP automatically gives a basis when inert.
        return P

def s(P):
    x,y=P
    return clean((-x**d,iota*(y**d)))

def line(P,r):
    return min(clean(mul(j,P))[0].v for j in range(1,(r+1)//2))
def dup(P):
    x,y=P
    return ((3*x*x+a)/(2*y))**2-2*x

def root_line(P,r):
    # x([m]P)-x([m+1]P), m=(r-1)/2, simple zero.
    x0,y0=P
    def point(x):
        y=Jet(y0)
        for _ in range(2): y=(y+(x**3+a*x+t)/y)/2
        assert y*y==x**3+a*x+t
        return x,y
    def E(x):
        W=point(x)
        k=(r-1)//2
        return mul(k,W)[0]-mul(k+1,W)[0]
    x=Jet(x0)
    err=E(x)
    der=(E(x+d).z-err.z).divd()
    for _ in range(3):
        x=x-err/der
        err=E(x)
    assert err==0
    return point(x)

root=sqrt_unit(-a)
assert root is not None
def twolift(z):
    x=Jet(z)
    for _ in range(2):
        x=x-(x**3+a*x+t)/(3*x*x+a)
    assert x**3+a*x+t==0
    return x
binary=list(map(twolift,[R(0),root,-root]))
P3=basis(3)
assert line(P3,3)!=line(s(P3),3)
pair=[root_line(x,3)[0] for x in (P3,s(P3))]
N=(d+1)**2-(d-sum(1 if (x**3+27)%d==0 else 2 if pow(x**3+27,(d-1)//2,d)==1 else 0 for x in range(d)))**2
assert N%d

def log0(x,y):
    # Exact order of the reduction; x,y on the good Mordell model.
    r=N
    for l in range(2,N+1):
        if l>r: break
        while not r%l and mul(r//l,(x,y),R(0)) is None: r//=l
    assert r>=2 and not N%r
    if r==2:
        z=2*y/(3*x*x)
    else:
        X,Y=mul(r-1,(x,y),R(0))
        assert res(X-x)==res(Y+y)==0
        z=(X-x)/(Y-y)
    return (z.divd()/r).red()

def data(P):
    K=root_line(P,p)
    L=[mul(j,K)[0] for j in range(1,(p+1)//2)]
    A=Jet(a)-10*sum(3*x*x+a for x in L)
    B=t-14*sum(5*x**3+3*a*x+2*t for x in L)
    def velu(z):
        # sum x(z+Q)+x(z-Q)-2x(Q), one for each sign-pair
        return z+sum(2*((z**3+a*z+t)+(x**3+a*x+t))/(z-x)**2-2*z-4*x for x in L)
    e0,e1,e2=map(velu,binary)
    D=(e0-e1)*(e1-e2)*(e2-e0)
    r0,r1=map(velu,pair)
    H=(r0+r1)**2+4*A/3
    S=A**3+27*B**2/4
    assert D**2==-4*S and H**3==64*S/27
    X=-4*A/H
    Y=27*iota*B/D
    assert Y**2==X**3+27
    # use the regular chart even above Y=0
    if Y.z.red()!=0:
        u=X.h/(2*Y.z)
        w=(2*X.k-2*Y.h*u)/(4*Y.z)
    else:
        u=Y.h/(3*X.z**2)
        w=(2*Y.k-6*X.z*X.h*u)/(6*X.z**2)
    assert u.red()!=0
    return u.red(),log0(X.z,Y.z),w.red()

def orbit():
    P=basis(p)
    S=s(P)
    assert line(P,p)!=line(S,p)
    assert s(S)==clean(mul((-d)%p,P))
    for h in range(p):
        u,v=1,0
        labels=[]
        while True:
            labels.append((u,v))
            u,v=(h*u-d*v)%p,(u+h*v)%p
            if not v: break
            assert len(labels)<=p+1
        if len(labels)==p+1:
            points=[clean(add(mul(x,P),mul(y,S))) for x,y in labels]
            assert len(set(line(R0,p) for R0 in points))==p+1
            return h,points
    raise ArithmeticError("generator")
h,points=orbit()
index={line(A,p):j for j,A in enumerate(points)}
a_ref=index[line((-points[0][0],iota*points[0][1]),p)]
print("field degree",e,"d",d,"p",p,"generator h+s",h,"reflection",a_ref,flush=True)
U,V,W=map(list,zip(*(data(P) for P in points)))
n=p+1
for j in range(n):
    k=(a_ref-j)%n
    assert (U[j]-U[k]).red()==(V[j]+V[k]).red()==(W[j]+W[k]).red()==0
    assert all((x**(d*d)-x).red()==0 for x in [U[j],V[j],W[j]])
def cyc(X):
    return [sum(U[i]*X[(j-i)%n] for i in range(n)).red() for j in range(n)]
R0,R1=cyc(V),cyc(W)
survive=[k for k in range(d) if all((x-k*y).red()==0 for x,y in zip(R0,R1))]
print("Q_nonzero",any(y!=0 for y in R1),"scalar_count",len(survive),"unit_count",len([k for k in survive if k]))
print("end",d,p,flush=True)
