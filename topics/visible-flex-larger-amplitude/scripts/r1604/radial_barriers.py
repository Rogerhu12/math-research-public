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

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def cross(v,w):
    return tuple(v[i-2]*w[i-1]-v[i-1]*w[i-2] for i in range(3))
def norm2(v):return sum(map(square,v))
def check_geom(X,U,V,UU,UV,VV,sign):
    N=cross(U,V)
    N=tuple(sign*v for v in N)
    n2=norm2(N)
    if not n2>0:return False
    area=n2.sqrt()
    if not (X[0]*N[0]+X[1]*N[1]+beta*X[2]*N[2])*area>R*(square(N[0])+square(N[1])+beta*square(N[2])):return False
    g0=norm2(U);g1=dot(U,V);g2=norm2(V)
    k0,k1,k2=[dot(N,W)/area for W in (UU,UV,VV)]
    for sign in (-1,1):
        a=C*g0+sign*k0;b=C*g1+sign*k1;c=C*g2+sign*k2
        if not (a>0 and c>0 and a*c>square(b)):return False
    return True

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
def check_diameter(r,a,b,z):
    return all(4*(square(r+j*e*a)+square(z+j*e*b))<square(diam) for j in (-1,1))
def label_ok(lbl,co,si):
    Q,p,T,eta,V2,h,br=lbl
    if hi(Q)<=0:return True
    si2=square(si);co2=square(co)
    D=1+e**2*(square(eta)*co2+(ar("2.25")*square(h)+4*square(br))*si2)
    H=1+e**2*square(eta)*si2/(4*V2)
    # Strict all-angle sufficient test independent of the sign of Q.
    if e*H*T<D:return True
    if lo(Q)>0:
        return square(e*H*T)*(Q*co2-square(p)*si2)<Q*square(D)
    return False
def evaluate_x(data,co,si):
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=data
    X=(r+e*a*co,-e*a*si/2,z+e*b*co)
    U=(rp+e*ap*co,-e*ap*si/2,zp+e*bp*co)
    V=(-ar("1.5")*e*a*si,r,-2*e*b*si)
    UU=(rpp+e*app*co,-e*app*si/2,zpp+e*bpp*co)
    UV=(-ar("1.5")*e*ap*si,rp,-2*e*bp*si)
    VV=(-r-3*e*a*co,-ar("1.5")*e*a*si,-4*e*b*co)
    return check_geom(X,U,V,UU,UV,VV,-1)

def polar_data(r,k,z,t,u):
    p=B*phi_val(0,t);pp=B*phi_val(1,t);ppp=B*phi_val(2,t)
    Q=pp/2-square(p);qp=ppp/2-2*p*pp
    up=-Q-square(u);w=u+p/2;wp=up+pp/2;wpp=-qp-2*u*up+ppp/2
    A1=1+2*p/u
    A2=2*p*A1/u-2*(pp*u-p*up)/u**3
    j=(2*p*w-wp)/(L*u)
    jp=(2*pp*w+2*p*wp-wpp)/(L*u)-j*up/u
    j2=(2*p/u-1)*j-jp/u
    return r,k,z,u,w,A1,A2,j,j2,up

def pieces(data,co,si,mu,bc,boundary,lam):
    r,k,z,u,w,a,a2,j,j2,up=data;h=square(r)*k;ev=e*r*k
    U=(1+e*h*a*co,-e*h*a*si/2,r*(-L/u+e*k*j*co))
    V=(-ar("1.5")*e*h*si,A(1),-2*ev*w*si/L)
    UU=(ev*a2*co,-ev*a2*si/2,-L/u-L*up/u**3+e*k*j2*co)
    UV=(-ar("1.5")*ev*(a-1)*si,A(0),-2*e*k*(j-w/L)*si)
    VV=(ev*(a-3)*co,-ev*(a+3)*si/2,-L/u+e*k*(j-4*w/L)*co)
    N=cross(U,V);det=norm2(N);aa=norm2(U);bb=dot(U,V);cc=norm2(V)
    if not det>0:return "rank"
    su,sv,sw=[dot(N,v) for v in (UU,UV,VV)]
    if not (N[2]>0 and su<0 and su*sw>square(sv)):return "positive disk graph"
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
    d0=(2*r,A(0));d2=(2*r*co,-2*r*si)
    Hr=adjust((A(2),A(0),A(2)),d0);Hy=adjust((2*co,-2*si,-2*co),d2)
    dh=(L*r/u,A(0));Hh=adjust((L/u+L*up/u**3,A(0),L/u),dh)
    def pair(x,y):
        return cc*x[0]*y[0]-bb*(x[0]*y[1]+x[1]*y[0])+aa*x[1]*y[1]
    def mix(H,M):return H[0]*M[2]+H[2]*M[0]-2*H[1]*M[1]
    if not (Hr[0]>0 and Hr[0]*Hr[2]>square(Hr[1])):return "radial Hess"
    Rr=Hr[0]*Hr[2]-square(Hr[1])+K*det*norm(d0)
    mix0=mix(Hh,Hr)+2*K*pair(dh,d0)
    mix1=mix(Hb,Hr)+2*K*pair(db,d0)
    # The corrected subsolution residual, divided by e^2-alpha^2, is a
    # concave quadratic in alpha since H_r is positive. Its minimum
    # occurs at an endpoint; the endpoint value is its continuous limit.
    if not -S+lam*(mix0-e*absolute(mix1))>0:return "corrected lower barrier"
    if boundary:
        # Convexity puts the gradient maximum on the boundary.
        for i in range(8):
            amp=hull(e*(i-4)/4,e*(i-3)/4)
            x0=lam*(square(e)-square(amp))
            grad=(dh[0]-amp*db[0]+x0*d0[0],dh[1]-amp*db[1])
            if not norm(grad)<1:return "corrected subsolution boundary gradient"
    if not bc*trace(Hr)>e*mu*absolute(trace(Hy)):return "upper barrier Laplacian"
    if not boundary:return None
    for zsign in (-1,1):
        ds=(-bc*d0[0]+zsign*e*mu*d2[0],zsign*e*mu*d2[1])
        if not norm(ds)<1:return "upper boundary gradient"
    # Outward latitude r=R. Material arclength and its second height
    # derivative are imposed and the sign below makes developed traces convex.
    if not r>0:return "boundary radius"
    curvg=(1/r-G2[0])*det.sqrt()/(cc*cc.sqrt())
    zs=e*db[1]/cc.sqrt()
    ccq=4*e**2*(ar("2.25")*square(h)+4*square(r*k*w/L))*si*co
    zss=e*(-4*k*w*co/(L*cc)-ccq*db[1]/(2*r*square(cc)))
    if not curvg*(1-square(zs))>absolute(zss):return "projected boundary turning"
    return None


def main():
    word=os.environ["SCIENCE_INPUT"];gint,ln=word.split("_");tag=int(gint);lam=ar(ln)/1000
    xb=ar(tag)/8;T=16;step=ar(1)/512
    g,d,I=A(1),A(0),A(0);boxes=0
    # bc is a physical superharmonic barrier coefficient, not a changed metric.
    bc=ar(".15")
    def test(data,mu,boundary,left=A(0),right=None,depth=0):
        nonlocal boxes
        if right is None:right=A.pi()
        t=hull(left,right);reason=pieces(data,t.cos(),t.sin(),mu,bc,boundary,lam)
        if reason is None:boxes+=1;return
        if depth>=10:raise ValueError(reason+" near angle "+str(t.mid()))
        mid=(left+right)/2
        test(data,mu,boundary,left,mid,depth+1);test(data,mu,boundary,mid,right,depth+1)
    stage="boundary"
    try:
        for i in range(8192):
            x=i*step;nxt,c=march(g,d,I,x,step)
            if i==tag*64:
                t=x.tanh();k=h_at(x,t)*square(g);pol=polar_data(1/g,k,L*I,t,d/g)
                mu=k*pol[4]/L;rb=1/g
                test(pol,mu,True)
            if i>=tag*64:
                stage="domain x="+str(x.mid())
                gc,dc,zc,tc,xc=c
                if not dc/gc>0:raise ValueError("monotone radius")
                datum=polar_data(1/gc,h_at(xc,tc)*square(gc),L*zc,tc,dc/gc)
                test(datum,mu,False)
            g,d,I=nxt
        stage="entire ray"
        t=A(T).tanh();whole=hull(t,A(1));ut=hull(ar(".9999")*B,ar("1.0001")*B)
        vv=val(tabV,whole);dp=val(table(deriv(phi)),whole)
        if not (d/g>lo(ut) and d/g<hi(ut) and vv>square(lo(ut)) and vv<square(hi(ut))
                and dp>0 and dp<10 and phi_val(0,whole)>0):raise ValueError("Riccati tail")
        mx=hi(hull(g,d/B));low=lo(hull(g,(g+d/B)/2))-mx*(10*B+5)*(-2*A(T)).exp()
        h0=h_at(A(T),t)
        k=hull(lo(h0*square(low)),hi(h0*square(mx)*(20*B*(-2*A(T)).exp()).exp()))
        rr=hull(A(0),hi(1/g));zz=hull(lo(L*I),hi(L*(I+1/(2*lo(ut)*square(g)))))
        test(polar_data(rr,k,zz,whole,ut),mu,False)
        result=dict(input=word,proved=True,radius=str(rb),mu=str(mu),boxes=boxes)
    except ValueError as exc:
        result=dict(input=word,proved=False,stage=stage,reason=str(exc),boxes=boxes)
    print("CORRECTED_POSITIVE_D4_CAP",json.dumps(result),flush=True)
    Path("corrected_cap.json").write_text(json.dumps(result)+"\n")
if __name__=="__main__":main()
