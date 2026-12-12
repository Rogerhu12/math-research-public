"""Ball enclosures on transversality to the ellipsoid gradient of the five marked disks and every time between.
Use exact binary64 geometry controls. The profile constants and knots are
the decimals in the input. Angle handled by Taylor with last derivative
over the entire interval. Quintic radial splines in Bernstein form.
"""
from flint import arb as A,arb_mat as Matrix,arb_poly as Poly,ctx
from pathlib import Path
from math import comb
from collections import Counter
import sys,json,hashlib,time
import numpy as np
ctx.prec=184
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
    K=[sum(a*T[4*j][0][i] for j,a in enumerate(waist_k)) for i in range(d+1)]
    J=product(rho,K)
    return [[-C*v for v in s],[C*v for v in c],product(c,J),product(s,J)]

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
            first=B.get(2,zero)*knots[1]*knots[2]/20
            last=B.get(m+3,zero)*(1-knots[-2])*(1-knots[-3])/20
            body.append([e(v),-k0*L**2*first,L*a(1-v),L*a(v),e(1-v),-L**2*last]+[B.get(j+3,zero) for j in range(m)])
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
    g=[dots(U,U),dots(U,V),dots(V,V)]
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
def pos(a,b,c):return a>0 and c>0 and a*c>b*b
def hull(row):
    x=row[0]
    for r in row[1:]:x=x.union(r)
    return x

def triangle(a,b):
    return [x.union(y) for x,y in zip(a,b)]

def support(x,y,r,c,left):
    u,v=x[3:6],x[6:9];i,j=y[3:6],y[6:9]
    N=[cross(v,u),[t/2 for t in zipadd(cross(v,i),cross(j,u))],cross(j,i)]
    X=[x[0],x[1],cfg['kappa']*x[2]];Y=[y[0],y[1],cfg['kappa']*y[2]]
    z=[dot(N[0],X),(dot(N[0],Y)+2*dot(N[1],X))/3,
       (dot(N[2],X)+2*dot(N[1],Y))/3,dot(N[2],Y)]
    if all(w>0 for w in z):
        upper=hull([dot(w,w) for w in N])
        norm=dot(X,X).union(dot(Y,Y))
        vv=hull(z)
        if vv**2>upper*(r*r) and vv**2>upper*norm*c*c:return True
    if not left:return False
    mid=[(p+q)/2 for p,q in zip(x,y)]
    return support(x,mid,r,c,left-1) and support(mid,y,r,c,left-1)
def price(cfg,F,a,b,level,stop,count):
    def divide(S):return list(zip(*(split(row) for row in S)))
    X,Y,Z=[bounds(P) for P in F]
    state="pass"
    for k,f in enumerate([X,Y,Z]):
        if not support(f,f,cfg["R1"],cfg["cos"],0):
            state="star"+str(k);break
    if state=="pass":
        for k,(f,g) in enumerate([(X,Y),(Y,Z)]):
            if not support(f,g,cfg["rinner"],cfg["cinner"],min(4,level)):
                state="bridge"+str(k);break
    if state=="pass":
        count["depth"]=max(count["depth"],level)
        count["ok"]+=1;return []
    if level>=stop:return [float(a),float(b),state]
    v=(a+b)/2
    parts=list(zip(*(divide(P) for P in F)))
    return price(cfg,parts[0],a,v,level+1,stop,count) or price(cfg,parts[1],v,b,level+1,stop,count)
def test(cfg,F,a,b,stats,L=zero-one,R=one,level=0):
    t=L.union(R)
    def vals(Q):return [[p(t) for p in row] for row in Q]
    h=Counter()
    q=price(cfg,[vals(Q) for Q in F],a,b,0,min(4+level,cfg["depth"]),h)
    if not q:
        stats["depth"]=max(stats["depth"],h["depth"]);stats["ok"]+=h["ok"]
        stats["resolution"]=max(stats["resolution"],level)
        return []
    if level>=cfg["max_angle"]:
        stats[q[-1]]+=1;return [float(L),float(R)]+q
    v=(L+R)/2
    return test(cfg,F,a,b,stats,L,v,level+1) or test(cfg,F,a,b,stats,v,R,level+1)

def bycontrol(cfg,raw):
    a=raw["x"][1:]
    p=len(cfg["knots"])-2
    M=cfg["modes"]+1
    m=cfg.get("waist",8)
    assert m%2==0
    k=cfg["seam_order"]+1
    shared=[exact(x) for x in a[:k]]
    u=exact(a[k]);K=(2*u).exp()
    key=k+1
    nr=M+(M+1)//2
    w=np.zeros(m)
    w[1::2]=a[key:key+m//2];key+=m//2
    H=a[key];key+=1
    B=a[key:key+nr*p].reshape(p,nr);key+=nr*p
    X=B[:,:M];Y=X*(-1.)**np.arange(M)
    Z=np.zeros((p,M));Z[:,::2]=B[:,M:]
    def form(w,H,b,D):
        return [exact(z) for z in w]+[exact(H),u+exact(b),zero]+[exact(z) for z in D.transpose(1,0,2).ravel()]
    center=form(w,H,0.,np.stack([X,Y,Z],axis=1))
    def read(at):
        if at==0:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    first,key=read(0)
    inner,key=read(9)
    assert key==len(a)
    return [first,inner,center],shared,K,m

def process(section,angles_left,angles_right):
    stats=Counter();fails=[]
    d=cfg["mesh"]
    hit=None
    for j in range(section,cfg['quadrant'],4):
        mats=[(z*t[1][j]).tolist() for z,t in zip(coeff,models)]
        for k in range(len(d)-1):
            F=[make_field(m,k,cfg,k+2==len(d))[0][:9] for m in mats]
            if hit is None:
                u=[sum(p(zero)*comb(len(r)-1,i) for i,p in enumerate(r))/(2**(len(r)-1)) for r in F[0]]
                N=cross(u[6:9],u[3:6])
                t=dot(N,u[:3])
                if t<0 and dot(N,N)>0:
                    hit=[j,k,str(t/dot(N,N).sqrt()*cfg["scale0"])]
                    log("TRUE_NEGATIVE",spot=hit)
            why=test(cfg,F,one-d[k],one-d[k+1],stats)
            if why:fails.append([j,0,k]+why)
        stats["angles"]+=1
        if j%96==section:log("SUPPORT_PROGRESS",panel=j,stats=stats,seconds=time.monotonic()-begin)
        if len(fails)>cfg["stop_after"]:break
    jobs_out.put((section,stats,fails))
def main():
    global cfg,coeff,models,waist_k,jobs_out,begin
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=one
    scale=exact(raw["x"][0]).exp()
    cfg["R1"]=A(str(cfg["R"]))/scale
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))/scale
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["odd_terms"]==0
    assert all(row[n]>cfg["R1"] for row in V)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    cfg['scale0']=scale
    cfg['kappa']=A(str(cfg['kappa']))
    cfg['R1']=A(str(cfg['clear']))/scale
    cfg["cos"]=A(str(cfg["ratio"]))
    cfg["cinner"]=A(str(cfg["bridge_ratio"]))
    cfg["rinner"]=A(str(cfg["bridge_R"]))/scale
    assert nt%4==0
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=process,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    stats=Counter();fails=[];seen=set()
    for _ in children:
        k,badges,why=jobs_out.get(timeout=18200)
        assert k not in seen
        seen.add(k)
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(stats=dict(stats),bad=sorted(fails),quadrant=nt,limit=cfg["limit"])
    dest=out/"disks.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ELLIPTIC_FIVE",**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k) for j,p,k,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
