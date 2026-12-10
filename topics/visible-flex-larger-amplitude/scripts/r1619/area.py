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

# The y moment rule integrates polynomials through degree 47 exactly.
# Cases cover a fixed quarter-ring and all meridians, with alpha variable.
nodes=[((A.pi()*(2*j+1)/96).sin())**2 for j in range(24)]
fuzz=hull(ar('-1e-16'),ar('1e-16'))
def mm(t):
    assert t<1 and t>ar('-.1'),('range',t)
    y1=y2=b1=b2=m=A(0)
    for y in nodes:
        z=(1+t*y).sqrt();r=y/z;p=r*y/(1+t*y)
        m+=z;y1+=r;y2+=y*r;b1+=p;b2+=y*p
    return tuple(finite(a/24+fuzz) for a in (m,y1,y2,b1,b2))
class Jet:
    __slots__=('v','d')
    def __init__(self,v,d=0):self.v=v;self.d=d
    def __add__(self,b):
        return Jet(self.v+b.v,self.d+b.d) if isinstance(b,Jet) else Jet(self.v+b,self.d)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if isinstance(b,Jet):return Jet(self.v*b.v,self.d*b.v+self.v*b.d)
        return Jet(self.v*b,self.d*b)
    __rmul__=__mul__
    def __truediv__(self,b):
        if isinstance(b,Jet):
            f=self.v/b.v
            return Jet(f,(self.d-b.d*f)/b.v)
        return Jet(self.v/b,self.d/b)
    def __pow__(self,n):
        assert n==2
        return Jet(square(self.v),2*self.v*self.d)
def moments(t):
    m,y,z,v,w=mm(t.v)
    M=Jet(m,t.d*y/2);Y=Jet(y,-t.d*v/2);Z=Jet(z,-t.d*w/2)
    return M,Y/M/2,((Y+t*Z)/M,Y/M,(Y-Z)/M)
def sqrtj(x):
    u=x.v.sqrt()
    return Jet(u,x.d/(2*u))
def data(cell):
    g,gp,ic,t,x=cell
    return square(1/g),gp/g,h_at(x,t)*square(g),t

def core(base):
    sv,uv,kv,t=base
    pv=B*phi_val(0,t);px=B*phi_val(1,t)
    s=Jet(sv,-2*uv*sv);p=Jet(pv,px)
    u=Jet(uv,square(pv)-px/2-square(uv));k=Jet(kv,2*(uv-pv)*kv)
    d=k*(u+p/2)/L
    d1=-k*u*(u+2*p)/L
    W=s*k**2*ar('2.25')+4*d**2
    wp=-s*k**2*p*9+8*d*(d1+u*d)
    M,mu,ms=moments(W*s*e**2)
    X=merid(u,p,k,s,d,d1,Jet(A(1)),Jet(A(0)),e,ms)
    return s,p,u,k,d,d1,W,wp,M,mu,X[0]+X[1]*(2*L)+X[2]*L**2
def merid(u,p,k,s,d,d1,l,T,m,ms):
    V,U,Y=ms
    rr=l*(-u+s*T)
    aa=l*m*k*(-u-2*p+s*T)
    bb=l*m*(d1+s*T*d)
    x=rr*k*m*ar('1.5')+aa/2
    y=d*(2*m)
    z=(aa*k*s*ar('1.5')+2*d*bb)*m
    return (s*aa**2*(1-V*ar('.75'))+bb**2*(1-V)-s*(U*x**2+Y*z**2),
           -s*U*x*y,1-U*s*y**2,rr,aa,bb)
def panels(n):
    return [(hull((A.pi()*j/n).cos(),(A.pi()*(j+1)/n).cos()),
          hull((A.pi()*j/n).sin()**2,(A.pi()*(j+1)/n).sin()**2)) for j in range(n)]
# c=cos(2q), y=sin^2(2q). An even number of cells cuts at every extremum.
partition={n:panels(n) for n in [2,8,32,128]}
def loss(ip,amp,l,T,ms,M,aa,bb,v,F0,base2,base,jac,n):
    s,p,u,k,d,d1,W,wp,M0,mu,H0=ip
    V,U,Y=ms
    t=s*W*square(amp)
    step=s*T
    deviation=v/L-l
    cross=k*amp*(deviation*(2*u+p)+2*l*step)
    first=2*amp*l*(k*(-deviation*u*(u+2*p)+l*step*(step-2*u-2*p))+v*step*d)
    yy=s*(aa**2)*ar('.75')+bb**2
    z=(aa*k*s*ar('1.5')+2*d*bb)*amp
    center=F0+s*(U*cross**2+Y*z**2)
    tot=Jet(A(0));sens=A(0)
    for c,y in partition[n]:
        h=1+t*y
        a=cross+z*c
        err=center+first*c+yy*(V-y)-s*y*a**2/h
        norm=base2+s*err
        if not norm.v>0:return
        vq=sqrtj(norm)
        w=sqrtj(h)/M
        tot+=s*w*(err/(vq+base))**2
        if jac is not None:
            vv=v.v+bb.v*c-s.v*y*(2*amp*d.v)*a.v/h.v
            sens+=s.v*w.v*err.v*vv/(vq.v*(vq.v+base.v)*jac)
    return tot/n,sens/n
def base_loss(ip,n):
    s,p,u,k,d,d1,W,wp,M,mu,H0=ip
    b2=u**2+s*H0
    if not b2.v>0:return
    b=sqrtj(b2)
    orig=moments(W*s*e**2)[2]
    z=Jet(A(0))
    loss0=loss(ip,e,Jet(A(1)),z,orig,M,(-u-2*p)*k*e,d1*e,Jet(L),z,b2,b,None,n)
    if loss0 is None:return
    return b2,b,loss0[0]
def calc(inp,m,target,n):
    s,p,u,k,d,d1,W,wp,M,mu,H0=inp
    a2=square(m)
    M1,g,ms=moments(W*s*a2)
    l=M/M1
    T=wp*(mu*e**2-g*a2)
    if s.v>ar('.005'):
        D=(l**2-1)/s
    else:
        slope=hull((mu*M).v,(g*M1).v)
        dv=W.v*(e**2-a2)*slope*(M.v+M1.v)/square(M1.v)
        D=Jet(dv,2*square(l.v)*T.v+2*u.v*dv)
    v0,v1,v2,rr,aa,bb=merid(u,p,k,s,d,d1,l,T,m,ms)
    H=H0-D*u**2+l**2*(2*u*T-s*T**2)-v0
    delta=v1**2+v2*H
    b2,b,loss0=target
    if not (v2.v>0 and delta.v>0):return
    for bound in ('.00028','.002','.012'):
        F0=Jet(hull(-ar(bound),ar(bound)))
        det=delta+v2*F0
        if not det.v>0:break
        jac=sqrtj(det)
        z=(-v1+jac)/v2
        if not z.v>0:break
        res=loss(inp,m,l,T,ms,M1,aa,bb,z,F0,b2,b,jac.v,n)
        if res is None:break
        value,der=res
        if not absolute(der)<1:break
        change=value-loss0
        if not absolute(change.v)<ar(bound):continue
        out=(-v1+sqrtj(delta+v2*Jet(change.v,change.d/(1-der))))/v2
        z=out
        return (l.v,l.v*m*k.v,l.v*m*d.v,
            rr.v,aa.v,bb.v,z.v,
            rr.d-u.v*rr.v,aa.d-3*u.v*aa.v,bb.d-2*u.v*bb.v,z.d-2*u.v*z.v)

def geometry(S,Z,C,Y,armin):
    s=S;l,a,b,rr,aa,bb,z,r2,a2,b2,z2=C
    cv=Y.cos();si=Y.sin()
    # horizontal derivatives divided by r, vertical derivatives by r^2
    U=(rr+s*aa*cv,-s*aa*si/2,z+bb*cv)
    V=(-ar('1.5')*a*s*si,l,-2*b*si)
    UU=(r2+s*a2*cv,-s*a2*si/2,z2+b2*cv)
    UV=(-ar('1.5')*aa*s*si,rr,-2*bb*si)
    VV=(-l-3*a*s*cv,-ar('1.5')*a*s*si,-4*b*cv)
    i,j,m=tuple(V[k-2]*U[k-1]-V[k-1]*U[k-2] for k in range(3))
    H=s*(square(i)+square(j));K=square(m)
    if not H+K>0:return False
    area=(H+K).sqrt()
    value=s*((l+s*a*cv)*i-s*a*si*j/2)+beta*(Z+s*b*cv)*m
    if not value*area>R*(H+beta*K):return False
    g0=square(U[0])+square(U[1])+s*square(U[2])
    g1=U[0]*V[0]+U[1]*V[1]+s*U[2]*V[2]
    g2=square(V[0])+square(V[1])+s*square(V[2])
    d0,d1,d2=[(i*x+j*y+m*v)/area for x,y,v in (UU,UV,VV)]
    for sign in (-1,1):
        f=armin*g0+sign*d0
        if not (f>0 and f*(armin*g2+sign*d2)>square(armin*g1+sign*d1)):return False
    return True

def corecell(current,x,hx):
    nxt,cell=march(*current,x,hx)
    g,gp,ic,t,y=cell
    # f' >= 0, use the endpoint values of h, not an interval primitive.
    k=hull(h_at(x,x.tanh()),h_at(x+hx,(x+hx).tanh()))*square(g)
    s=square(1/g)
    return nxt,core((s,gp/g,k,t))
anglecap=ar('3.035')
def angle(s,Z,C,x,y,j):
    global checks
    checks+=1
    if geometry(s,Z,C,hull(x,y),anglecap):return True
    if j==0:return False
    m=(x+y)/2
    return angle(s,Z,C,x,m,j-1) and angle(s,Z,C,m,y,j-1)
def cover(inp,Z,hx,a,b,j,tail=False):
    global parts
    C=None
    n=2
    target=base_loss(inp,n)
    if target is not None:C=calc(inp,hull(a,b),target,n)
    S=inp[0].v
    if C is not None:
        # The tail height integral uses r(x+v) <= r(x) exp(-.5 v).
        change=(A(1) if tail else hx)*S*C[6]
        zone=Z+hull(A(0),hi(change))
        if angle(S,zone,C,A(0),A.pi(),5 if j<2 else 10):
            parts+=1
            return change
    for n in (8,32,128):
        target=base_loss(inp,n)
        if target is None:continue
        C=calc(inp,hull(a,b),target,n)
        if C is None:continue
        change=(A(1) if tail else hx)*S*C[6]
        zone=Z+hull(A(0),hi(change))
        if angle(S,zone,C,A(0),A.pi(),9):
            parts+=1
            return change
    if j>=maxamp:return
    v=(a+b)/2
    lo0=cover(inp,Z,hx,a,v,j+1,tail)
    if lo0 is None:return
    hi0=cover(inp,Z,hx,v,b,j+1,tail)
    if hi0 is None:return
    return hull(lo0,hi0)
def piece(inp,nxt,current,x,hx,Z,j):
    global maxamp,level
    level=max(level,j);maxamp=min(7,2+j)
    change=cover(inp,Z,hx,left,right,0)
    if change is not None:return nxt,Z+change
    if j==7:raise ArithmeticError(('unresolved',word,str(x),str(Z)))
    h=hx/2
    for y in (x,x+h):
        nxt,child=corecell(current,y,h)
        current,Z=piece(child,nxt,current,y,h,Z,j+1)
    return current,Z

word=int(os.environ['AREA_FAMILY'])
N=512;step=A(1)/N;T=12
left=e*word/16;right=e*(word+1)/16
current=(A(1),A(0),A(0));Z=A(0)
checks=parts=level=0
for i in range(T*N):
    x=i*step
    nxt,inp=corecell(current,x,step)
    current,Z=piece(inp,nxt,current,x,step,Z,0)
    if i%128==127:print("SECTION",i+1,checks,parts,level,str(Z),flush=True)
g,gp,I=current
t=A(T).tanh();edge=hull(t,A(1))
u0=gp/g
u=hull(ar('.56'),ar('.58'))
Vb=val(tabV,edge)
assert u0>lo(u) and u0<hi(u) and Vb>square(lo(u)) and Vb<square(hi(u))
der=val(table(deriv(phi)),edge)
assert der>0 and der<10 and val(P[0],edge)>0
J=hi(hull(g,gp/B));jm=lo(hull(g,gp/B))-J*(10*B+5)*(-2*A(T)).exp()
assert jm>0
k=hull(h_at(A(T),t)*square(jm),h_at(A(T),t)*square(J)*(20*B*(-2*A(T)).exp()).exp())
s=hull(A(0),hi(square(1/g)))
inp=core((s,u,k,edge))
maxamp=10
assert cover(inp,Z,step,left,right,0,True) is not None,("tail",str(u),str(k),str(Z))
import hashlib
row=dict(word=word,checks=checks,parts=parts,level=level,height=str(Z))
print('AREAPROOF',json.dumps(row))
data=json.dumps(row).encode()
Path('area.json').write_bytes(data)
print('DIGEST','area.json',len(data),hashlib.sha256(data).hexdigest())
