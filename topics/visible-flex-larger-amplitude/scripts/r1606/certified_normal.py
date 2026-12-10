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
    return aa,bb,cc,det,K,(G0,G1,G2),(*dh,*Hh),tuple(-v for v in (*db,*Hb))

def poly_sum(a,b):
    return add(a,b)


def derivative_entries(P,j):
    ent=[{} for _ in range(5)]
    for n,t in enumerate(P):
        for i,(power,coef) in enumerate(((n-1,n),(n-1,-j),(n-2,n*(n-1)),
                                  (n-2,-j*(n-1)),(n-2,n-j*j))):
            if coef*t:
                if power<0:raise ValueError(("polar singularity",j,n,i))
                ent[i][power]=coef*t
    def coeff(d):
        return [ar(d.get(n,0)) for n in range(max(d,default=0)+1)]
    return [coeff(d) for d in ent]


def basis(alpha_key):
    import hashlib
    from decimal import Decimal
    src=Path(os.environ["RUNNER_TEMP"],"prior-fit","disk_to_normal.json")
    raw=src.read_bytes()
    if hashlib.sha256(raw).hexdigest()!="0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0":
        raise ValueError("incorrect parent output")
    d=json.loads(raw,parse_float=Decimal)["stages"][-1]
    row=next(s for s in d["rows"] if F(s["alpha"])==F(alpha_key))
    s0=F(".332")**2-F(alpha_key)**2
    chebs=[[F(1)],[F(-1),0,F(2)]]
    for _ in range(2,7):chebs.append(add(scale(mul(chebs[-1],chebs[1]),2),scale(chebs[-2],-1)))
    groups={};exact=[]
    for (j,i),v in zip(d["labels"],row["co"]):
        if j>8 or i>6:continue
        v=F(round(F(v)/s0*10**10),10**10)
        exact.append([j,i,str(v)])
        P=[F(0)]*j+scale(mul([1,0,-1],chebs[i]),v)
        groups[j]=add(groups.get(j,[]),P)
    Path("rational_input.json").write_text(json.dumps(exact,separators=(",",":"))+"\n")
    print("RATIONAL_APPROXIMANT",alpha_key,json.dumps(exact,separators=(",",":")),flush=True)
    return [(j,derivative_entries(v,j)) for j,v in sorted(groups.items())]


def horner(a,y):
    v=A(0)
    for c in reversed(a):v=v*y+c
    return v


def radial_values(groups,rb,r):
    y=r/rb;mid=y.mid();dy=y-mid
    rows=[]
    for j,fields in groups:
        vals=[]
        for i,p in enumerate(fields):
            dp=[i*p[i] for i in range(1,len(p))] or [A(0)]
            t=horner(p,mid)+dy*horner(dp,y)
            vals.append(rb*t if i<2 else t)
        rows.append((j,vals))
    return rows


def adjust_trial(fields,q,connection):
    un=[A(0)]*5
    for j,rad in fields:
        ang=q*(j//2);C,S=ang.cos(),ang.sin()
        for i,a in enumerate((C,S,C,S,C)):un[i]+=rad[i]*a
    for i,(a,b) in enumerate(connection):un[2+i]-=a*un[0]+b*un[1]
    return un


def combined(a,b,s):
    return tuple(x+s*y for x,y in zip(a,b))


def proof_cell(data,fields,alpha,s,eps,q,boundary):
    obj=interval_data(data,q.cos(),q.sin())
    if obj is None:return None
    aa,bb,cc,det,K,conn,H,D=obj
    def twice(U,V):
        a,b,l,m,n=U;A0,B0,L0,M0,N0=V
        return l*N0+n*L0-2*m*M0+2*K*(cc*a*A0-bb*(a*B0+b*A0)+aa*b*B0)
    def quad(U):
        a,b,l,m,n=U
        return l*n-square(m)+K*(cc*square(a)-2*bb*a*b+aa*square(b))
    P=adjust_trial(fields,q,conn);Z=combined(H,D,alpha)
    qh=quad(H);base=twice(Z,P)+s*quad(P)-quad(D)+s*square(eps)*qh
    # Exact orthogonality B(H,D)=0, including on whole interval cells.
    stiff=2*qh+s*twice(P,H)
    if not absolute(base)<lo(eps*stiff):return None
    endpoints=[]
    for sign in (-1,1):
        U=combined(Z,combined(P,H,sign*eps),s);a,b,l,m,n=U
        if not (l>0 and l*n>square(m)):return None
        if boundary:endpoints.append(-(cc*a-bb*b)/(cc*det).sqrt())
    if not boundary:return (A(0),A(0))
    return hull(*endpoints),hi(2*s*eps*H[0]*(cc/det).sqrt())


def main():
    key=os.environ["SCIENCE_INPUT"];alpha=ar(key);s=square(e)-square(alpha)
    eps=ar(".022");step=ar(1)/512;T=16
    groups=basis(key)
    g,d,I=A(1),A(0),A(0);boxes=0;stage="initial";width=A(0);nb=None
    def angles(data,fields,left,right,depth=0,boundary=False):
        nonlocal boxes,width,nb
        angle=hull(left,right);answer=proof_cell(data,fields,alpha,s,eps,angle,boundary)
        if answer is not None:
            boxes+=1
            if boundary:
                nb=answer[0] if nb is None else hull(nb,answer[0])
                width=max(width,answer[1])
            return
        if depth>=11:raise ValueError("interval at doubled angle "+str(angle.mid()))
        mid=(left+right)/2
        angles(data,fields,left,mid,depth+1,boundary)
        angles(data,fields,mid,right,depth+1,boundary)
    def region(state,x,dx,depth):
        nxt,c=march(*state,x,dx);gc,dc,zc,tc,xc=c
        data=polar_data(1/gc,h_at(xc,tc)*square(gc),L*zc,tc,dc/gc)
        fields=radial_values(groups,rb,1/gc)
        try:
            angles(data,fields,A(0),A.pi())
            return nxt
        except ValueError:
            if depth==4:raise
            half=region(state,x,dx/2,depth+1)
            return region(half,x+dx/2,dx/2,depth+1)
    try:
        for i in range(8192):
            x=i*step
            if i==2048:
                rb=1/g;t=x.tanh();ed=polar_data(rb,h_at(x,t)*square(g),L*I,t,d/g)
                stage="boundary";angles(ed,radial_values(groups,rb,rb),A(0),A.pi(),boundary=True)
            if i>=2048:
                stage="x "+str(x.mid());g,d,I=region((g,d,I),x,step,0)
            else:(g,d,I),_=march(g,d,I,x,step)
        stage="exterior"
        t=A(T).tanh();ray=hull(t,A(1));ut=hull(ar(".9999")*B,ar("1.0001")*B)
        vv=val(tabV,ray);dp=val(table(deriv(phi)),ray)
        if not (d/g>lo(ut) and d/g<hi(ut) and vv>square(lo(ut)) and vv<square(hi(ut))
                and dp>0 and dp<10 and phi_val(0,ray)>0):raise ValueError("tail ODE")
        mx=hi(hull(g,d/B));low=lo(hull(g,(g+d/B)/2))-mx*(10*B+5)*(-2*A(T)).exp()
        h0=h_at(A(T),t);ks=hull(lo(h0*square(low)),hi(h0*square(mx)*(20*B*(-2*A(T)).exp()).exp()))
        for ik in range(16):
            w=hi(ks)-lo(ks);kb=hull(lo(ks)+w*ik/16,lo(ks)+w*(ik+1)/16)
            r=hull(A(0),hi(1/g));pol=polar_data(r,kb,L*I,ray,ut)
            angles(pol,radial_values(groups,rb,r),A(0),A.pi())
        result=dict(proved=True,alpha=key,epsilon=".022",normal=str(nb),width=str(width),boxes=boxes)
    except (ValueError,TypeError) as exc:
        result=dict(proved=False,alpha=key,stage=stage,reason=str(exc),boxes=boxes)
    print("FROZEN_POLYNOMIAL_DN",json.dumps(result),flush=True)
    Path("certified_normal.json").write_text(json.dumps(result)+"\n")


if __name__=="__main__":main()
