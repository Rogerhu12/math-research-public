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

# One frozen sphere. Bounds in the arclength s of the unpolarized meridian.
# The error correction is made with a cutoff in the original coordinate x.
def upmax(*a):return max(hi(t) for t in a)
def geom(cell):
    data,f=cap_fields(cell)
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=data
    Q,p,T,eta,V2,h,br=f
    AA=(square(rp)+square(zp)).sqrt(); W=r/V2.sqrt()
    z0=hi(W*upmax(absolute(Q)/AA**2,1/square(r)))
    z1=hi(W*T*(upmax(absolute(Q)/AA**2,1/square(r))+absolute(p)/(r*AA)))
    x1=hi(e**2*square(eta))
    x2=hi(e**2*(ar('2.25')*square(h)+4*square(br)))
    x3=hi(e**2*square(eta)/(4*V2))
    ms=hi((1+x1).sqrt());mq=hi((1+x2).sqrt())
    D=1+upmax(x1,x2);H=1+x3;root=hi((D*H).sqrt())
    Z=hi(D.sqrt()*z0+e*z1)
    alpha=hi(D-1+x3)
    Cq=hi(1+r*(Z+ar('3.1')*ms*mq))
    return lo(r),hi(r),hi(AA),ms,mq,root,Z,alpha,Cq,lo(AA),absolute((rp*rpp+zp*zpp)/square(AA))

def push(U,pt):
    i,l,j,o,k=U;r,R,ag,ms,mq,w,Z,alpha,Cq,a,aa=pt
    ds=ag*dx
    i=hi(i+ds*R*w);l=hi(l+ds*R*w*alpha)
    j=hi(j+ds*ms*i)
    o=hi(o+ds*(ms*l+Cq*i));k=hi(k+ds*ms*i*i)
    return i,l,j,o,k

def terms(U,pt):
    i,l,j,o,k=U;r,R,ag,ms,mq,w,Z,alpha,Cq,a,aa=pt
    return [hi(j/r),hi((1+ms)*i/r+o/r**2+j*(1/r+Z)/r),hi(j/r**2),hi(2*k/r**2)]

N=384;dx=A(1)/N;T=12
gp=A(0);g=A(1);I=A(0)
grid=[]
for n in range(T*N):
    (g,gp,I),c=march(g,gp,I,dx*n,dx)
    grid.append(geom(c))

t=A(T).tanh();edge=hull(t,A(1));r=hi(1/g)
assert r<ar(".05") and gp/g>ar(".50") and gp/g<ar(".60")
assert B*val(P[0],edge)>ar(".56") and val(table(deriv(phi)),edge)>0 and val(table(deriv(phi)),edge)<10
assert hi(B*val(P[1],edge))<ar(".001")
assert hi(h_at(A(T),t)*hull(g,gp/B).upper()**2*(20*B*(-2*A(T)).exp()).exp())<2
U=(2*r**2,4*r**2,2*r**3,10*r**3,5*r**5)
record=[A(1)]*4
def take(U,pt):
    for j,v in enumerate(terms(U,pt)):record[j]=upmax(record[j],v)
for pt in reversed(grid):
    U=push(U,pt);take(U,pt)
I,Ld,J,Om,KV=U
pi=A.pi()
D0=hi(pi*I);F0=hi(pi/2*(J+pi/2*I*(1+ar('2.25')*e**2).sqrt()))
print('EQUATOR',*[str(z) for z in (I,J,D0,F0)],flush=True)
rows=[]
for kn in (4,6,8,10,12,16):
    cut=ar(F(kn,8))
    box=record.copy()
    def branch(U,pt):
        t=terms(U,pt)
        for j,z in enumerate(t):box[j]=upmax(box[j],z)
    Bx=F0;cx=A(0);hx=A(0);walk=U
    for n,pt in enumerate(grid[:N*kn//8]):
        r,R,ag,ms,mq,w,Z,alpha,Cq,a,aa=pt
        walk=push(walk,pt);branch(walk,pt)
        Bx=hi(Bx+ms*ag*dx*D0)
        c=ar('.9375')/cut
        cx=upmax(cx,c/a)
        hx=upmax(hx,ar('1.45')/square(cut*a)+c*(aa/a**2+1/(r*a)+Z/a))
    j,b0,b1,b2=box
    w0=hi(j+cx*Bx)
    w1=hi(b0+2*cx*(D0+2*j)+hx*Bx)
    vs=[D0,Bx,w0,w1,b1,b2]
    rounded=[int(float(q))+2 for q in vs]
    assert all(v<u for v,u in zip(vs,rounded))
    row=dict(k=kn,dF=rounded[0],dX=rounded[1],b=rounded[2],H0=rounded[3],H1=rounded[4],H2=rounded[5])
    rows.append(row);print('BOUND',json.dumps(row),flush=True)
import hashlib
data=json.dumps(rows).encode()
Path('bounds.json').write_bytes(data)
print('DIGEST','bounds.json',len(data),hashlib.sha256(data).hexdigest())
