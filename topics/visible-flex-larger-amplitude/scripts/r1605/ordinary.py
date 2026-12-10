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

def cap_fields(cell):
    g,gp,I,t,x=cell
    u=gp/g;r=1/g;h=h_at(x,t);p=B*phi_val(0,t);pp=B*phi_val(1,t);ppp=B*phi_val(2,t)
    Q=pp/2-square(p);qp=ppp/2-2*p*pp
    up=-Q-square(u);upp=-qp-2*u*up
    w=u+p/2;wp=up+pp/2;wpp=upp+ppp/2
    a=r*h; b=h*w/L
    rp=-u*r;rpp=r*(square(u)-up);ap=-a*(u+2*p)
    app=a*(square(u+2*p)-up-2*pp);bp=h*(wp-2*p*w)/L
    bpp=h*(wpp-4*p*wp+(4*square(p)-2*pp)*w)/L
    z=L*I;zp=L*square(r);zpp=-2*u*zp
    data=(r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp)
    V2=1+square(gp/L);eta=-h*(gp+2*p*g)/L
    return data,(Q,p,3*h*V2,eta,V2,h,b/r)

# Positivity of ordinary radial support, not weighted support.
count=0;worst=0
def support(D,interval,depth):
    global count,worst
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=D
    co=interval.cos();si=interval.sin()
    X=(r+e*a*co,-e*a*si/2,z+e*b*co)
    U=(rp+e*ap*co,-e*ap*si/2,zp+e*bp*co)
    V=(-ar("1.5")*e*a*si,r,-2*e*b*si)
    nn=[V[i-2]*U[i-1]-V[i-1]*U[i-2] for i in range(3)]
    return sum(x*n for x,n in zip(X,nn))>0
def box(D,x,y,depth):
    global count,worst
    count+=1;worst=max(worst,depth)
    if support(D,hull(x,y),depth):return
    if depth>=12:raise ArithmeticError([str(x),str(y)])
    m=(x+y)/2
    box(D,x,m,depth+1);box(D,m,y,depth+1)
g=A(1);gp=A(0);I=A(0);dx=A(1)/512
for i in range(12*512):
    (g,gp,I),cell=march(g,gp,I,dx*i,dx)
    D,f=cap_fields(cell)
    box(D,A(0),A.pi(),0)
assert L*I>ar(".1") and hi(1/g)<ar(".05")
info=dict(cells=12*512,count=count,depth=worst)
print('SUPPORT',json.dumps(info))
import hashlib
data=json.dumps(info).encode()
Path('ordinary.json').write_bytes(data)
print('DIGEST','ordinary.json',len(data),hashlib.sha256(data).hexdigest())
