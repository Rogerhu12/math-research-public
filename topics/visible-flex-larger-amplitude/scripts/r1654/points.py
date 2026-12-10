"""Exact initial R1600 caps and frozen binary waist controls. Use a numerical location only to select a rigorous pointwise curvature test."""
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

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):
    return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))
def norm2(v):return sum(map(square,v))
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
import subprocess,io,zipfile,hashlib
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import null_space
digests=["e14df44da442e27e66c64ef9f8f8045ae0441c91256ee98796726473a2a3506c","4be86aeda9a6858aeeec341676479ecd70c60a71ab769e772650f32561b1ad10","ff6c9022fbccbe1598e7b33fd4b945f5b687c5f4536ec02b02b04ec2b76f6a16","3189b1027a5be694aa19a6f4162e8efe051b5f21aea76579252e52eff139e9c5","c8da93343cd07dcfa93ec678aaa2bd364263d083303afe5a1783a5861e1180bc","70475f8f992d0284f5b836646325afe33e03c76102e238038e13667ebc8ba3a4","172bf8dc793dbc5e29b7bbb999ec6ce653b510e5d45eb3db427a548627a84e83","da4c6604bc5fb74b22c0d852048f8975b52743fbf3ccb1e548eacefefb48b381"]
run='48631019983'
def gh(route):
    return subprocess.check_output(['gh','api','repos/Rogerhu12/math-research-public/actions/'+route])
arts=json.loads(gh('runs/'+run+'/artifacts?per_page=100'))['artifacts']
def data(w):
    a,=[r for r in arts if r['name']=='larger-physical-riser-%d-'%w+run]
    with zipfile.ZipFile(io.BytesIO(gh('artifacts/%d/zip'%a['id']))) as f:buf=f.read('joint.npz')
    assert hashlib.sha256(buf).hexdigest()==digests[w]
    n,J=[(43,12),(43,12),(29,9),(29,9),(21,6),(21,6),(21,6),(29,9)][w]
    packed=np.load(io.BytesIO(buf))["p2"]
    knots=np.r_[[0.]*5,np.linspace(0.,2.,n+1),[2.]*5]
    p=BSpline(knots,np.eye(n+5),5)
    pos=0;coef=[]
    for vertical in (0,1):
        d=[0,2] if vertical else [1]
        init=null_space(np.stack([p(0.,i)[:3] for i in d]))
        h=init.shape[1]
        for j in range(0 if vertical else -J,J+1):
            u=np.zeros(n+5)
            u[:3]=init@packed[pos:pos+h]
            pos+=h
            if vertical:
                u[0]=0;u[2]=3*u[1]
            else:u[0]=u[1]
            u[3:-3]=packed[pos:pos+n-1]
            pos+=n-1
            if vertical and j==0:
                shift=packed[pos];u[-3:]=shift;pos+=1
            coef.append((vertical,j,u))
    return n,coef,shift

def knot(n):
    return [F(0)]*5+[F(2*i,n) for i in range(n+1)]+[F(2)]*5
def de(n,x):
    k=knot(n)
    z=[(F(int(k[i]<=x<k[i+1])),F(0),F(0)) for i in range(len(k)-1)]
    for p in range(1,6):
        t=[]
        for i in range(len(z)-1):
            a=1/(k[i+p]-k[i]) if k[i+p]!=k[i] else 0
            b=1/(k[i+p+1]-k[i+1]) if k[i+p+1]!=k[i+1] else 0
            t.append(((x-k[i])*a*z[i][0]+(k[i+p+1]-x)*b*z[i+1][0],
                      p*(a*z[i][0]-b*z[i+1][0]),p*(a*z[i][1]-b*z[i+1][1])))
        z=t
    return z

def basevec(data,c,s):
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=data
    def h(r,a,z,b):return [r+e*a*c,-e*a*s/2,z+e*b*c]
    def k(r,a,b):return [-3*e*a*s/2,r,-2*e*b*s]
    return [h(r,a,z,b),h(rp,ap,zp,bp),k(r,a,b),h(rpp,app,zpp,bpp),k(rp,ap,bp),[-r-3*e*a*c,-3*e*a*s/2,-4*e*b*c]]
def shiftjet(n,coef,x,q):
    mats=de(n,x)
    jet=[[A(0)]*3 for i in range(6)]
    for vert,j,vals in coef:
        r=[sum(A(float(v))*ar(m[t]) for m,v in zip(mats,vals) if m[t]!=0) for t in range(3)]
        c=(2*j*q).cos();s=(2*j*q).sin()
        d=2*j
        if vert:
            v=[[0,0,c],[0,0,-d*s],[0,0,-d*d*c]]
        else:
            g=d+1
            v=[[c,s,0],[-g*s,g*c,0],[-g*g*c,-g*g*s,0]]
        for i,(a,b) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            for k in range(3):jet[i][k]+=r[a]*v[b][k]
    return jet
def proof(z):
    X,U,V,W,T,Q=z;N=cross(V,U)
    den=norm2(N);assert den>0
    l,m,n=[dot(N,y)/den.sqrt() for y in (W,T,Q)]
    H=(norm2(V)*l-2*dot(U,V)*m+norm2(U)*n)/(2*den)
    K=(l*n-square(m))/den
    g=lo(square(H)-K)
    return lo(abs(H)+max(g,A(0)).sqrt())

def locate(n,coef,base):
    xs=np.arange(1024)/512
    q=np.arange(513)*np.pi/1024.
    c=np.cos(2*q)[None];s=np.sin(2*q)[None];Z=np.zeros_like(c)
    pars=[np.array([float(b) for b in row]) for row in base]
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=np.array(pars).T[:,:,None]
    def vec(*x):return np.stack(np.broadcast_arrays(*x),-1)
    def h(r,a,z,b):return vec(r+.332*a*c,-.166*a*s,z+.332*b*c)
    def k(r,a,b):return vec(-.498*a*s,r,-.664*b*s)
    out=np.stack([h(r,a,z,b),h(rp,ap,zp,bp),k(r,a,b),h(rpp,app,zpp,bpp),k(rp,ap,bp),vec(-r-.996*a*c,-.498*a*s,-1.328*b*c)])
    for vert,j,Y in coef:
        p=BSpline(np.array(knot(n),float),Y,5)
        f=2*j;g=f+1
        m=np.cos(f*q);w=np.sin(f*q)
        if vert:v=[vec(Z,Z,m),vec(Z,Z,-f*w),vec(Z,Z,-f*f*m)]
        else:v=[vec(m,w,Z),vec(-g*w,g*m,Z),vec(-g*g*m,-g*g*w,Z)]
        for i,(r,t) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            out[i]+=p(xs,r)[:,None,None]*v[t]
    X,U,V,W,T,Q=out
    M=np.cross(V,U)
    def D(a,b):return (a*b).sum(axis=-1)
    R=D(M,M);N=M/np.sqrt(R)[:,:,None]
    l,m,b=D(W,N),D(T,N),D(Q,N)
    H=(D(V,V)*l-2*D(U,V)*m+D(U,U)*b)/(2*R)
    K=(l*b-m*m)/R
    return [int(i) for i in np.unravel_index(np.argmax(abs(H)+np.sqrt(np.maximum(0,H*H-K))),H.shape)]


planes=[]
st=(A(1),A(0),A(0))
n=4096;dx=A(1)/n
for i in range(2*n):
    if i%8==0:
        planes.append(cap_fields((*st,(i*dx).tanh(),i*dx))[0])
    st,_unused=march(*st,i*dx,dx)
out=[]
for w in [0,1,6]:
    n,coeff,shift=data(w)
    x,q=locate(n,coeff,planes)
    az=A.pi()*q/1024
    V0=basevec(planes[x],(2*az).cos(),(2*az).sin())
    W0=shiftjet(n,coeff,F(x,512),az)
    jet=[[s+t for s,t in zip(v,w1)] for v,w1 in zip(V0,W0)]
    D=proof(jet)
    radius=lo(norm2(jet[0]).sqrt())
    alpha=lo(ar(["1.73175","1.71441","1.65583"][ [0,1,6].index(w)]))
    best=max(radius,alpha)
    rec=dict(w=w,i=x,j=q,curv=str(D),half=str(radius),same=str(lo(D*radius)),
         joint=str(lo(D*best)),reach_fraction=str(hi(1/(2*D*best))))
    print("SIDELIMIT",json.dumps(rec),flush=True)
    out.append(rec)
raw=json.dumps(out).encode()
Path("bare.json").write_bytes(raw)
print("DIGEST","bare.json",len(raw),hashlib.sha256(raw).hexdigest())
