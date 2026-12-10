"""Directed geometric certification on one frozen dihedral sphere.
The two audit modes cover compact latitudes and the entire polar ray.
No numerical outputs are read as initial values or as derivative bounds.
"""
from fractions import Fraction as F
from math import comb,factorial
import json,os
from pathlib import Path
from flint import arb,ctx

ctx.prec=128
A=arb
def ar(x):
    x=F(x);return A(x.numerator)/x.denominator
Bf=F("0.5704");B=ar(Bf);L=ar(".2415");e=ar(".332");beta=ar(".12")
R=ar(".329"); C=ar("3.025"); diam=ar("3.28")
pfs=[F(i) for i in ("1.4375",".546",".502",".565","1")]
def finite(x):
    if isinstance(x,int):x=A(x)
    if not x.is_finite():raise ValueError("nonfinite enclosure")
    return x
def hi(x):return finite(x).upper()
def lo(x):return finite(x).lower()
def hull(a,b):return finite(a.union(b))
def absolute(x):return hi(abs(x))
def square(x):
    a=lo(abs(x));a=a if a>0 else A(0)
    return hull(a*a,absolute(x)**2)
def add(x,y):
    return [(x[i] if i<len(x) else 0)+(y[i] if i<len(y) else 0) for i in range(max(len(x),len(y)))]
def scale(x,a):return [v*a for v in x]
def mul(x,y):
    o=[F(0)]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):o[i+j]+=a*b
    return o
def deriv(x):return [i*v for i,v in enumerate(x) if i] or [F(0)]
def spatial(x):return mul(deriv(x),[1,0,-1])
bern=[F(0)]*5
for i,p in enumerate(pfs):
    for j in range(5-i):bern[i+j]+=p*comb(4,i)*comb(4-i,j)*(-1)**j
phi=[F(0)]*12
for i,a in enumerate(bern):phi[3+2*i]=a
V=add(scale(mul(phi,phi),Bf**2),scale(spatial(phi),-Bf/2))
def table(x):
    y=[sum(v*comb(j,i)*(-1)**i for j,v in enumerate(x) if j>=i) for i in range(len(x))]
    return list(map(ar,x)),list(map(ar,y))
def val(c,t):
    coeff,x=(c[1],1-t) if t>ar(".5") else (c[0],t)
    v=A(0)
    for a in reversed(coeff):v=v*x+a
    return v
polys=[phi,spatial(phi),spatial(spatial(phi))]
P=[table(v) for v in polys]
PD=[]
for v in polys:
    row=[]
    for j in range(4):
        row.append(table(scale(v,F(1,factorial(j)))))
        v=deriv(v)
    PD.append(row)
def phi_val(j,t):
    mid=t.mid();dx=t-mid;row=PD[j]
    return val(row[0],mid)+dx*(val(row[1],mid)+dx*(val(row[2],mid)+dx*val(row[3],t)))
tabV=table(V)
a,b=[F(1)],[F(0)];jet=[]
for i in range(7):
    jet.append((table(a),table(b)))
    a,b=add(spatial(a),mul(b,V)),add(a,spatial(b))
def jd(i,t,g,gp):
    a,b=jet[i];return val(a,t)*g+val(b,t)*gp

def h_at(x,t):
    # f is even, f(0)=0, f'=t^3 times the Bernstein polynomial.
    v=x.cosh().log()
    f=A(0)
    for i,c in enumerate(bern):
        v-=t**(2*i+2)/(2*i+2)
        f+=ar(c)*v
    return (-2*B*f).exp()

def march(g,gp,I,x,dx):
    zero=A(0);t=x.tanh();box=hull(t,(x+dx).tanh());v=val(tabV,box)
    av=absolute(v)
    M=(absolute(g)+dx*absolute(gp))/(1-dx*dx*av/2)
    tau=hull(zero,dx)
    gc=g+tau*gp+hull(-M*av,M*av)*dx*dx/2
    if not gc>0:raise ValueError("inverse radius")
    dc=gp+tau*v*gc
    zc=I+tau/square(gc)
    gs=sum(dx**j*jd(j,t,g,gp)/factorial(j) for j in range(5))
    ds=sum(dx**j*jd(j+1,t,g,gp)/factorial(j) for j in range(5))
    gs+=dx**5*jd(5,box,gc,dc)/120
    ds+=dx**5*jd(6,box,gc,dc)/120
    In=I+dx/g**2-dx**2*gp/g**3+dx**3*(6*square(dc)/gc**4-2*v/gc**2)/6
    return (finite(gs),finite(ds),finite(In)),(gc,dc,zc,box,hull(x,x+dx))

# The coefficients below are ordinary Taylor coefficients in x (derivative / factorial).
def product(a,b,n):
    return [sum(a[i]*b[k-i] for i in range(k+1) if i<len(a) and k-i<len(b)) for k in range(n+1)]


def rec(a,n):
    c=[1/a[0]]
    for k in range(1,n+1):c.append(-sum(a[i]*c[k-i] for i in range(1,k+1) if i<len(a))/a[0])
    return c


def series(poly,t,n):
    v=[A(0)]*(n+1)
    for c in reversed(poly):
        v=product(v,t,n);v[0]+=ar(c)
    return v


def variation(g,gp,I,x):
    n=6;t=[x.tanh()]
    for j in range(n):
        v=product(t,t,j)[j];t.append(((1 if j==0 else 0)-v)/(j+1))
    pot=series(V,t,n);P=series(phi,t,n)
    P=[B*v for v in P]
    G=[g,gp]
    for j in range(n-1):G.append(product(G,pot,j)[j]/((j+2)*(j+1)))
    r=rec(G,5);h=[h_at(x,t[0])]
    for j in range(5):h.append(-2*product(P,h,j)[j]/(j+1))
    a=product(r,h,4)
    gu=[(j+1)*G[j+1] for j in range(5)]
    u=product(gu,r,4)
    b=[v/L for v in product(h,[x+y/2 for x,y in zip(u,P)],4)]
    z=[L*I]+[L*v/(j+1) for j,v in enumerate(product(r,r,3))]
    return [[v*factorial(j) for j,v in enumerate(row[:5])] for row in (r,a,b,z)]


class Jet:
    def __init__(self,v,x=0,y=0,xx=0,xy=0,yy=0):
        self.v=v;self.d=(x,y,xx,xy,yy)
    def __add__(self,p):
        if not isinstance(p,Jet):p=Jet(p)
        return Jet(self.v+p.v,*[a+b for a,b in zip(self.d,p.d)])
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,*[-a for a in self.d])
    def __sub__(self,p):return self+(-p)
    def __rsub__(self,p):return -self+p
    def __mul__(self,p):
        if not isinstance(p,Jet):p=Jet(p)
        a,b,c,d,f=self.d;A0,B0,C0,D0,F0=p.d
        return Jet(self.v*p.v,a*p.v+self.v*A0,b*p.v+self.v*B0,
                   c*p.v+2*a*A0+self.v*C0,d*p.v+a*B0+b*A0+self.v*D0,
                   f*p.v+2*b*B0+self.v*F0)
    __rmul__=__mul__
    def inverse(self):
        h=1/self.v;a,b,c,d,f=self.d
        return Jet(h,-h*h*a,-h*h*b,2*h**3*a*a-h*h*c,2*h**3*a*b-h*h*d,2*h**3*b*b-h*h*f)
    def __truediv__(self,p):
        return self*(p.inverse() if isinstance(p,Jet) else 1/p)


def curv(jets,q):
    def lift(t,k):return Jet(t[k],t[k+1],0,t[k+2],0,0)
    r,a,b,z=[[lift(v,k) for k in range(3)] for v in jets]
    def es(t):return Jet(e)*t
    cc=(2*q).cos();ss=(2*q).sin()
    C=Jet(cc,0,-2*ss,0,0,-4*cc);S=Jet(ss,0,2*cc,0,0,-4*ss)
    U=(r[1]+es(a[1])*C,-es(a[1])*S/2,z[1]+es(b[1])*C)
    V=(-es(a[0])*S*3/2,r[0],-es(b[0])*S*2)
    XX=(r[2]+es(a[2])*C,-es(a[2])*S/2,z[2]+es(b[2])*C)
    XQ=(-es(a[1])*S*3/2,r[1],-es(b[1])*S*2)
    QQ=(-r[0]-es(a[0])*C*3,-es(a[0])*S*3/2,-es(b[0])*C*4)
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    N=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]
    aa,bb,cc=dot(U,U),dot(U,V),dot(V,V);det=dot(N,N)
    l,m,n=[dot(N,VV) for VV in (XX,XQ,QQ)]
    K=(l*n-m*m)/(det*det)
    if not K.v>0:raise ValueError("positive cap")
    kx,kq,kxx,kxq,kqq=K.d
    hv=[kx/K.v,kq/K.v];h2=[kxx/K.v-hv[0]**2,kxq/K.v-hv[0]*hv[1],kqq/K.v-hv[1]**2]
    for i,derivs in enumerate((XX,XQ,QQ)):
        p0=dot(derivs,U).v;p1=dot(derivs,V).v
        h2[i]-=((cc.v*p0-bb.v*p1)*hv[0]+(aa.v*p1-bb.v*p0)*hv[1])/det.v
    lap=(cc.v*h2[0]-2*bb.v*h2[1]+aa.v*h2[2])/det.v
    return K.v,4*K.v-lap


def main():
    g,d,I=A(1),A(0),A(0);h=ar(1)/1024
    cuts=[F(x) for x in ("3","3.25","3.5","3.75","4","4.25","4.5","5","5.5","6","7","8","10","12")]
    out=[]
    for i in range(12*1024+1):
        x=i*h
        if F(i,1024) in cuts:
            j=variation(g,d,I,x)
            vals=[curv(j,A.pi()*k/64) for k in range(17)]
            rg=hull(min(lo(w[1]) for w in vals),max(hi(w[1]) for w in vals))
            high=max(range(len(vals)),key=lambda ii:float(hi(vals[ii][1])))
            row=dict(x=str(F(i,1024)),kmax=high,curv=str(vals[high][0]),quantity=str(vals[high][1]),
                     bounds=str(rg),signed_exceeds=bool(vals[high][1]>ar("3.025")**2))
            out.append(row);print("INTRINSIC_CONVEX_CAP_CURVATURE_BARRIER",json.dumps(row),flush=True)
        if i<12*1024:(g,d,I),_=march(g,d,I,x,h)
    Path("mean_curvature_barrier.json").write_text(json.dumps(out)+"\n")


if __name__=="__main__":main()
