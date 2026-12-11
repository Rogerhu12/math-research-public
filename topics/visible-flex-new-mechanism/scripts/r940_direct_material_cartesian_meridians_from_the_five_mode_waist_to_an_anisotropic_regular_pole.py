"""Enclose the loss of area on the whole physical bridge after
factoring t(1-t) exactly. Enclose the vertical area derivative
and both signed margins for one fixed bracket of physical stretches."""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=154
pi=A.pi()
zero=A(0);one=A(1)
unit=A(0,1)
def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def exact(v):
    a,b=float(v).as_integer_ratio()
    return A(a)/b

def waves(x,n,d,h):
    # Scaled derivative j / j! of cos(m theta), sin(m theta).
    out=[]
    for m in range(n+1):
        u=(m*x).cos();v=(m*x).sin()
        U=[u];V=[v]
        for i in range(1,d+1):
            a=m*h/i
            U.append(-a*V[-1]);V.append(a*U[-2])
        out.append((U,V))
    return out

def slope(x,w,T,d,h,C):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if not turn[0]>0:raise ValueError("turn enclosure")
    c=[alpha.cos()];s=[alpha.sin()];rho=[C/turn[0]]
    for i in range(1,d+1):
        c.append((-h/i)*sum(turn[k]*s[i-1-k] for k in range(i)))
        s.append((h/i)*sum(turn[k]*c[i-1-k] for k in range(i)))
        rho.append(-sum(turn[k]*rho[i-k] for k in range(1,i+1))/turn[0])
    def product(u,v):return [sum(u[k]*v[i-k] for k in range(i+1)) for i in range(d+1)]
    return [[-C*v for v in s],[C*v for v in c],product(c,rho),product(s,rho)]

def angles(offset,w,n,number,d,C):
    h=pi/(2*number)
    records=[]
    for i in range(number):
        x=offset+(2*i+1)*h
        T=waves(x,n,d,h)
        S=waves(x+unit*h,n,d,h)
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C)
        def osc(m,j):return T[m][j][:d]+S[m][j][d:]
        terms=[g[j][:d]+r[j][d:] for j in (2,3)]+[osc(0,0)]
        terms.extend(osc(m,j) for m in range(1,n+1) for j in range(2))
        # Integrate the tangent polynomial from the center. Its last
        # coefficient is an interval, valid for either integration side.
        curves=[[zero]+[h*(g[j][k] if k<d-1 else r[j][k])/(k+1) for k in range(d)] for j in [0,1]]
        records.append((curves,terms))
    # Half turn gives the initial point without a quadrature constant.
    Z=[-sum(sum(X[j][1::2]) for X,_ in records) for j in range(2)]
    mark=Z.copy()
    for X,terms in records:
        for j in range(2):
            X[j][0]=Z[j]-sum(v*(-1)**k for k,v in enumerate(X[j]) if k)
            Z[j]=sum(X[j])
    return mark,[Matrix(X+terms) for X,terms in records]

def bernstein(cfg,vec,K):
    n=cfg["modes"];r=cfg["odd_terms"]
    f=cfg["top"];L=cfg["L"];k0=cfg["k0"]
    elev=vec[0];ell=vec[1].exp();b=vec[2]
    h=(ell+K/ell)/2;d=(ell-K/ell)/2
    co=(2*b).cos();si=(2*b).sin()
    knots=cfg["mesh"];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=knots[i]+(knots[i+1]-knots[i])*u
            B={i+5:one}
            for k in range(1,6):
                R={}
                for j,val in B.items():
                    den=t[j+k]-t[j]
                    R[j]=R.get(j,zero)+val*(v-t[j])/den
                    R[j-1]=R.get(j-1,zero)+val*(t[j+k]-v)/den
                B=R
            e=lambda y:1-10*y**3+15*y**4-6*y**5
            a=lambda y:y-6*y**3+8*y**4-3*y**5
            g=lambda y:y*y*(1-y)**3/2
            body.append([e(v),-k0*L**2*g(v),L*a(1-v),L*a(v),e(1-v),-L**2*g(1-v)]+[B.get(j+3,zero) for j in range(m)])
        return mat*Matrix(body)
    coeff=[]
    for axis in range(3):
        B=[[zero]*(2*f+5) for i in range(m+6)]
        def trig(j,sin):return 4+2*j-int(not sin)
        if axis<2:
            B[0][axis]=one;B[1][2+axis]=one
            B[2][trig(1,axis==1)]=one
        else:
            B[3][4]=one;B[4][4]=elev
            B[5][4]=h;B[5][trig(2,False)]=d*co;B[5][trig(2,True)]=d*si
        start=3+axis*m*(n+1+r)
        for i in range(m):
            for j in range(n+1):
                freq=2*j+int(axis<2)
                B[i+6][trig(freq,axis==1) if freq else 4]=vec[start+i*(n+1)+j]
            for j in range(r):
                freq=2*j+(1 if axis<2 else 2)
                B[i+6][trig(freq,axis!=1)]=vec[start+m*(n+1)+i*r+j]
        coeff.append(Matrix(B))
    result=[]
    for i in range(len(knots)-1):
        D=segment(i)
        for H in coeff:result.extend((D*H).tolist())
    return Matrix(result)

def grad(v,h):return [(b-a)*((len(v)-1)/h) for a,b in zip(v,v[1:])]
def down(v,dv):
    # v as Bernstein of degree d with value zero at the right end.
    # Divide by 1-y on a final span of length dv.
    n=len(v)-1
    return [u*(n/((n-j)*dv)) for j,u in enumerate(v[:-1])]
def elevate(v):
    n=len(v)
    return [v[0]]+[(v[i]*(n-i)+v[i-1]*i)*(one/n) for i in range(1,n)]+[v[-1]]
def mulh(v,a,b):
    n=len(v)
    return [v[0]*a]+[(v[i]*(a*(n-i))+v[i-1]*(b*i))*(one/n) for i in range(1,n)]+[v[-1]*b]
def times(p,q):
    a=len(p)-1;b=len(q)-1
    return [sum((p[i]*q[j-i])*(comb(a,i)*comb(b,j-i)) for i in range(max(0,j-b),min(j,a)+1))*(one/comb(a+b,j)) for j in range(a+b+1)]
def zipadd(a,b):return [u+v for u,v in zip(a,b)]
def zipsub(a,b):return [u-v for u,v in zip(a,b)]
def dots(X,Y):
    t=[times(x,y) for x,y in zip(X,Y)]
    return zipadd(zipadd(*t[:2]),t[2])
def make_field(M,k,cfg,last):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    dv=a-b;h=cfg["h"];L=cfg["L"];C=cfg["C"]
    F=[[Poly(r) for r in M[18*k+6*j:18*k+6*(j+1)]] for j in range(3)]
    dphi=lambda X:[p.derivative()*(one/h) for p in X]
    out=[]
    for x in F:
        u=grad(x,dv)
        v=dphi(x);p=grad(u,dv)
        q=zipadd(mulh(grad(v,dv),a,b),v)
        z=zipsub(dphi(v),mulh(u,a,b))
        # Remove the angular connection terms before the polar
        # factors. These identities use the exact prescribed polar jet.
        if last:
            v=down(v,dv)
            q=down(down(q,dv),dv)
            z=down(down(z,dv),dv)
        out.append([x,[w*(one/L) for w in u],[w*(one/C) for w in v],[w*(one/L**2) for w in p],
                    [w*(one/(L*C)) for w in q],[w*(one/C**2) for w in z]])
    X,U,V,P,Q,D=[list(z) for z in zip(*out)]
    g=[]
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

def project(T):
    return [[p(unit) for p in row] for row in T]

def split(a):
    L=[];R=[]
    while a:
        L.append(a[0]);R.append(a[-1]);a=[(x+y)/2 for x,y in zip(a,a[1:])]
    return L,R[::-1]
def bounds(T):
    def interval(r):
        v=r[0]
        for q in r[1:]:v=v.union(q)
        return v
    return [interval(r) for r in T]

def cross(x,y):
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))

def enclose(H,times):
    x,y,u,v=[H[j:j+3] for j in range(0,12,3)]
    # x=U0, y=V0, u=delta U, v=delta V.
    T=cross(y,x)
    D=cross(v,u)
    W=zipadd(zipadd(cross(y,u),cross(v,x)),D)
    a=dot(T,T)
    if not a>0:return
    b=a+2*dot(T,W)+dot(W,W)
    if not b>0:return
    m=a.sqrt();n=b.sqrt()
    diff=dot(zipadd(T,zipadd(T,W)),W)/(m+n)
    spread=dot(W,W)-diff*diff
    r=zero.union(one/4)
    d2=dot(D,D)
    # J-|T(t)| = t(1-t) times the quotient f.
    items=[]
    for z in times:
        S=[w+z*y-r*d for w,y,d in zip(T,W,D)]
        sq=dot(S,S)
        if not sq>0:return
        norm=sq.sqrt()
        e=spread+2*(dot(T,D)+z*dot(W,D))-r*d2
        f=e/(m+z*diff+norm)
        B=dot(S[:2],S[:2])/norm
        items.append([f,B,norm,m,n])
    return items

def integrate(fields,a,b,d,st,pole,times):
    if d<=0:
        t=enclose(bounds(fields),times)
        if t is not None:
            # The angular vector is F_theta/C on every nonterminal
            # span. Only the last span divides by 1-v.
            weight=(a-b)*(a+b)/2 if pole else a-b
            for i,row in enumerate(t):
                for j,v in enumerate(row):st[i][j]+=weight*v
            st[-1]+=1
            return
    if d< -10:raise ValueError("uncertified frame")
    ll,rr=zip(*(split(r) for r in fields))
    mid=(a+b)/2
    integrate(ll,a,mid,d-1,st,pole,times)
    integrate(rr,mid,b,d-1,st,pole,times)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    assert raw["end_pair"]
    x=[exact(v) for v in raw["X"]]
    n=len(cfg["arclength_modes"]);K=x[2*n-1]
    T=x[2*n:]
    assert len(T)==2*(3+3*(len(cfg["knots"])-2)*(cfg["modes"]+1+cfg["odd_terms"]))
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=A(str(cfg["start_K"]))
    cfg["R1"]=A(str(cfg["R"]))
    cfg["price"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))
    cfg["top"]=max(2*cfg["modes"]+1,2*cfg["odd_terms"],2*n)
    assert cfg["R1"]*5>cfg["radius"]
    coeff=[];w=[]
    for t in range(2):
        v=T[t*(len(T)//2):(t+1)*(len(T)//2)]
        assert v[0]>cfg["R1"]
        coeff.append(bernstein(cfg,v,K))
        drift0=[A(str(cfg["first_motion"]))]+x[n:2*n-1]
        w.append([A(str(a))+b+t*c for a,b,c in zip(cfg["arclength_modes"],x[:n],drift0)])
    assert w[1][0]>w[0][0]>0 and cfg["k0"]<0
    begin=time.monotonic()
    for trial in cfg["passes"]:
        ntheta=trial["panels"]
        cfg["h"]=pi/(2*ntheta);cfg["depth"]=trial["depth"]
        models=[angles(zero,w[t],cfg["top"],ntheta,trial["order"],C) for t in range(2)]
        count=trial["slabs"]
        spans=[(A(i)/count).union(A(i+1)/count) for i in range(count)]
        st=[[zero]*5 for _ in spans]+[0]
        for j in range(ntheta):
            mats=[(coeff[i]*models[i][1][j]).tolist() for i in range(2)]
            for k in range(len(cfg["mesh"])-1):
                last=k+2==len(cfg["mesh"])
                (X,_),(Y,_)=[make_field(M,k,cfg,last) for M in mats]
                P=X[3:9];Q=Y[3:9]
                # Subtract in the common angular power basis before
                # taking either a radial or an angular hull.
                fields=project(P+[zipsub(y,x) for x,y in zip(P,Q)])
                integrate(fields,1-cfg["mesh"][k],1-cfg["mesh"][k+1],trial["depth"],st,last,spans)
            if (j+1)%128==0:log("AREA_SCAN",angle=j,count=st[-1],seconds=time.monotonic()-begin)
        def hull(seq):
            a=seq[0]
            for q in seq[1:]:a=a.union(q)
            return a
        F,B,V,A0,A1=[hull(list(z))*(4*pi/ntheta)*C*L for z in zip(*st[:-1])]
        assert A0>23 and A0<28
        theta=sum(abs(v-u)/(2*i) for i,(u,v) in enumerate(zip(*w),1))
        cap2=one/(1-theta*theta/4)
        lo=A("0.992");hi=A("1.0176")
        lower=(1-lo*lo)*B/2-(cap2-1)*V+F*zero.union(one/4)
        upper=(hi-1)*B-F*zero.union(one/4)
        reserve=A(".30329")
        ok=lower>A(".00006") and upper>A(".00006") and reserve*lo*lo>cfg["radius"]*A(".2")*cap2.sqrt() and reserve>cfg["radius"]*A(".2")*hi
        def bar(q):return [str(q.lower()),str(q.upper())]
        result=dict(ok=bool(ok),defect=bar(F),vertical=bar(B),raw=bar(V),end0=bar(A0),end1=bar(A1),
            max_angle=bar(theta),scale=bar(cap2.sqrt()),left=bar(lower),right=bar(upper),
            panels=ntheta,depth=trial["depth"],leaves=st[-1],slabs=count)
        dest=out/("area-"+str(ntheta)+".json")
        dest.write_text(json.dumps(result))
        log("FULL_AREA",**result,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
        del models
        if ok:break
if __name__=="__main__":main()
