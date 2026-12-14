"""Directed geometric certification on one frozen dihedral sphere.
The two audit modes cover compact latitudes and the entire polar ray.
No numerical outputs are read as initial values or as derivative bounds.
"""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_r1604_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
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
    return _material_formulas_v2.h_at(A, B, ar, bern, x, t)

def march(g,gp,I,x,dx):
    return _material_formulas_v2.march(A, absolute, factorial, finite, hull, jd, square, tabV, val, g, gp, I, x, dx)

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):
    return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))
def norm2(v):return sum(map(square,v))
def check_geom(X,U,V,UU,UV,VV,sign):
    return _material_formulas_v2.check_geom(C, R, beta, cross, dot, norm2, square, X, U, V, UU, UV, VV, sign)

def cap_fields(cell):
    return _material_formulas_v2.cap_fields(B, L, h_at, phi_val, square, cell)
def check_diameter(r,a,b,z):
    return all(4*(square(r+j*e*a)+square(z+j*e*b))<square(diam) for j in (-1,1))
def label_ok(lbl,co,si):
    return _material_formulas_v2.label_ok(ar, e, hi, lo, square, lbl, co, si)
def evaluate_x(data,co,si):
    return _material_formulas_v2.evaluate_x(ar, check_geom, e, data, co, si)

def polar_data(r,k,z,t,u):
    return _material_formulas_v2.polar_data(B, L, phi_val, square, r, k, z, t, u)

def interval_data(data,co,si):
    r,k,z,u,w,a,a2,j,j2,up=data;h=square(r)*k;ev=e*r*k
    U=(1+e*h*a*co,-e*h*a*si/2,r*(-L/u+e*k*j*co))
    V=(-ar("1.5")*e*h*si,A(1),-2*ev*w*si/L)
    UU=(ev*a2*co,-ev*a2*si/2,-L/u-L*up/u**3+e*k*j2*co)
    UV=(-ar("1.5")*ev*(a-1)*si,A(0),-2*e*k*(j-w/L)*si)
    VV=(ev*(a-3)*co,-ev*(a+3)*si/2,-L/u+e*k*(j-4*w/L)*co)
    N=cross(U,V);det=norm2(N);aa=norm2(U);bb=dot(U,V);cc=norm2(V)
    if not det>0:return None
    su,sv,sw=[dot(N,v) for v in (UU,UV,VV)]
    if not (N[2]>0 and su<0 and su*sw>square(sv)):return None
    K=(su*sw-square(sv))/square(det)
    def gj(X):
        x,y=dot(X,U),dot(X,V)
        return (cc*x-bb*y)/det,(aa*y-bb*x)/det
    G0,G1,G2=[gj(v) for v in (UU,UV,VV)]
    def adjust(H,d):return tuple(a-b[0]*d[0]-b[1]*d[1] for a,b in zip(H,(G0,G1,G2)))
    def trace(H):return (cc*H[0]-2*bb*H[1]+aa*H[2])/det
    def norm(d):return (cc*square(d[0])-2*bb*d[0]*d[1]+aa*square(d[1]))/det
    db=(r*k*j*co,-2*r*k*w*si/L)
    Hb=adjust((k*j2*co,-2*k*(j-w/L)*si,k*(j-4*w/L)*co),db)
    S=Hb[0]*Hb[2]-square(Hb[1])+K*det*norm(db)
    dh=(L*r/u,A(0));Hh=adjust((L/u+L*up/u**3,A(0),L/u),dh)
    Qh=Hh[0]*Hh[2]-square(Hh[1])+K*det*norm(dh)
    if not Qh>0:return None
    ratio=S/Qh
    return ratio,(aa,bb,cc,det,dh,db,G2,r,k,w)

def main():
    tag=int(os.environ["SCIENCE_INPUT"]);step=ar(1)/512;T=16
    g,d,I=A(1),A(0),A(0);boxes=0;rrange=None;stage="start"
    def area(data,ql,qr,depth=0):
        nonlocal boxes,rrange
        q=hull(ql,qr);a=interval_data(data,q.cos(),q.sin())
        if a is not None:
            v=a[0]
            if hi(v)-lo(v)<ar(".09")*(1+absolute(v)):
                boxes+=1;rrange=v if rrange is None else hull(rrange,v);return
        if depth>=12:raise ValueError("unresolved sign or ratio near angle "+str(q.mid()))
        m=(ql+qr)/2;area(data,ql,m,depth+1);area(data,m,qr,depth+1)
    def dom(state,x,dx,depth):
        nxt,c=march(*state,x,dx);gc,dc,zc,tc,xc=c
        if not dc/gc>0:raise ValueError("radius graph")
        try:
            area(polar_data(1/gc,h_at(xc,tc)*square(gc),L*zc,tc,dc/gc),A(0),A.pi())
            return nxt
        except ValueError:
            if depth>=3:raise
            mid=dom(state,x,dx/2,depth+1)
            return dom(mid,x+dx/2,dx/2,depth+1)
    try:
        for i in range(8192):
            x=i*step
            if i==tag*64:
                t=x.tanh();k=h_at(x,t)*square(g);edge=polar_data(1/g,k,L*I,t,d/g)
                rb=1/g
            if i>=tag*64:
                stage="compact x="+str(x.mid())
                nxt=dom((g,d,I),x,step,0)
            else:nxt,cell=march(g,d,I,x,step)
            g,d,I=nxt
        stage="exterior"
        t=A(T).tanh();ray=hull(t,A(1));ut=hull(ar(".9999")*B,ar("1.0001")*B)
        vv=val(tabV,ray);dp=val(table(deriv(phi)),ray)
        if not (d/g>lo(ut) and d/g<hi(ut) and vv>square(lo(ut)) and vv<square(hi(ut))
                and dp>0 and dp<10 and phi_val(0,ray)>0):raise ValueError("tail")
        mx=hi(hull(g,d/B));low=lo(hull(g,(g+d/B)/2))-mx*(10*B+5)*(-2*A(T)).exp()
        h0=h_at(A(T),t);ks=hull(lo(h0*square(low)),hi(h0*square(mx)*(20*B*(-2*A(T)).exp()).exp()))
        for ik in range(8):
            width=hi(ks)-lo(ks)
            kb=hull(lo(ks)+width*ik/8,lo(ks)+width*(ik+1)/8)
            pol=polar_data(hull(A(0),hi(1/g)),kb,L*I,ray,ut)
            area(pol,A(0),A.pi())
        cminus=lo(rrange)-ar(".001");cplus=hi(rrange)+ar(".001")
        if not 1+cminus*e**2>0:raise ValueError("lower scale")
        stage="full boundary slopes and projected turning"
        Hwidth=A(0);SL=A(0)
        for i in range(256):
            phi0=hull(A.pi()*i/256,A.pi()*(i+1)/256);co,si=phi0.cos(),phi0.sin()
            ratio,parts=interval_data(edge,co,si)
            aa,bb,cc,det,dh,db,G2,r,k,w=parts
            for j in range(64):
                alpha=hull(e*j/64,e*(j+1)/64)
                diff=hull(A(0),hi(square(e)-square(alpha))) if j==63 else square(e)-square(alpha)
                K0=(1+cminus*diff).sqrt();K1=(1+cplus*diff).sqrt()
                for coef in (K0,K1):
                    du=(coef*dh[0]-alpha*db[0],-alpha*db[1])
                    grad=(cc*square(du[0])-2*bb*du[0]*du[1]+aa*square(du[1]))/det
                    if not grad<1:raise ValueError("boundary slope "+str(alpha.mid())+" "+str(phi0.mid()))
                    SL=hi(hull(SL,hi(grad)))
                curvg=(1/r-G2[0])*det.sqrt()/(cc*cc.sqrt())
                zs=alpha*db[1]/cc.sqrt()
                h=square(r)*k;ccq=4*e**2*(ar("2.25")*square(h)+4*square(r*k*w/L))*si*co
                zss=alpha*(-4*k*w*co/(L*cc)-ccq*db[1]/(2*r*square(cc)))
                if not curvg*(1-square(zs))>absolute(zss):raise ValueError("curved trace")
                interval_width=hi((K1-K0)*dh[0]*(cc/det).sqrt())
                Hwidth=hi(hull(Hwidth,interval_width))
        result=dict(tag=tag,proved=True,radius=str(rb),cminus=str(cminus),cplus=str(cplus),
                    normal_width=str(Hwidth),gradient_sq=str(SL),boxes=boxes)
    except (ValueError,TypeError) as exc:
        result=dict(tag=tag,proved=False,stage=stage,reason=str(exc),boxes=boxes,
                    ratio=str(rrange) if rrange is not None else None)
    print("POLAR_QUADRATIC_D4",json.dumps(result),flush=True)
    Path("quadratic.json").write_text(json.dumps(result)+"\n")
if __name__=="__main__":main()
