"""Ball enclosures on every angle and radius of two actual material disks.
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

def angles(offset,w,n,number,d,C,thin=False):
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
        records.append((curves,[] if thin else terms))
    # Half turn gives the initial point without a quadrature constant.
    tail=lambda u:(u[-1]-u[-1])/2 if thin and d%2==0 else zero
    Z=[-sum(sum(X[j][1::2])+tail(X[j]) for X,_ in records) for j in range(2)]
    if thin:assert d==19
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

def focal(cfg,u,v,G0,G1,GG,last,edge):
    # Any x between endpoints has T(x) = V(x) cross U(x) quadratic.
    # The mixed second derivative has one removable radial factor.
    R=cfg["R1"]
    X,U,V,P,Q,D=[u[i:i+3] for i in range(0,18,3)]
    Y,I,J,Aa,B,C=[v[i:i+3] for i in range(0,18,3)]
    if last:
        Xh=triangle(u[18:20],v[18:20])
        uz,vz=triangle(u[20:],v[20:])
        s=triangle(U,I);t=triangle(V,J)
        Nh=[t[1]*uz-vz*s[1],vz*s[0]-t[0]*uz]
    else:
        Xh=triangle(X[:2],Y[:2])
        uz=U[2].union(I[2])
        Nh=cross(triangle(V,J),triangle(U,I))[:2]
        Q=[x/edge for x in Q];B=[x/edge for x in B]
    if not uz>0:return "height"
    g=[a.union(b).union((a+b-z)/2) for a,b,z in zip(G0,G1,GG)]
    a,b,c=g
    det=a*c-b*b
    if not det>0:return "area"
    area=det.sqrt()
    if not area*dot(Nh,Xh)>R*dot(Nh,Nh):return "cylinder"
    p=cross(V,U);r=cross(J,I)
    m=zipadd(cross(V,I),cross(J,U))
    def interval(f,y):
        d=dot(p,f).union(dot(r,y))
        d=d.union((dot(p,y)+dot(m,f))/3)
        d=d.union((dot(r,f)+dot(m,y))/3)
        return R*d
    l=interval(P,Aa);k=interval(Q,B);n=interval(D,C)
    for s in (1,-1):
        if not pos(area*a+s*l,area*b+s*k,area*c+s*n):return "focal"
    return "pass"

def admissible(cfg,tensors,ng):
    # The constant comparison and all correlated differences
    # have already been formed in the common polynomial basis.
    W=tensors[:3];x=tensors[3:6];y=tensors[6:9];d=tensors[9:12]
    pad=[cfg["eps"]*z for z in W]
    for term in (x,y):
        for side in [1,-1]:
            if not pos(*[p+side*q for p,q in zip(pad,term)]):return "node"
    for h in range(ng):
        u=A(h)/ng;v=A(h+1)/ng
        mixed=[p+(one-(u+v)/2)*l+(u+v)*r/2-((u+v)/2-u*v)*a
            for p,l,r,a in zip(pad,x,y,d)]
        if not pos(*mixed):return "mixed"
    return "pass"

def time_test(cfg,u,v,G0,G1,GG,last,edge,left):
    state=focal(cfg,u,v,G0,G1,GG,last,edge)
    if state=="pass" or left==0:return state
    half=[(x+y)/2 for x,y in zip(u,v)]
    small=[z/4 for z in GG]
    center=[(x+y)/2-z for x,y,z in zip(G0,G1,small)]
    state=time_test(cfg,u,half,G0,center,small,last,edge,left-1)
    if state!="pass":return state
    return time_test(cfg,half,v,center,G1,small,last,edge,left-1)

def prove(cfg,S,T,H,a,b,last,initial,depth,stop,counter):
    raw=bounds(H)
    state=admissible(cfg,raw,cfg["ng"])
    if state=="pass":
        u,v=bounds(S),bounds(T)
        if initial and not raw[12]<cfg["radius"]**2:
            state="radius"
        else:
            W=raw[:3]
            state=time_test(cfg,u,v,zipadd(W,raw[3:6]),zipadd(W,raw[6:9]),raw[9:12],last,a.union(b),min(4,max(0,depth-1)))
    if state=="pass":
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return []
    if depth>=stop:return [float(a),float(b),state]
    mid=(a+b)/2
    L=[list(zip(*(split(row) for row in rows))) for rows in [S,T,H]]
    for i,(e,f) in enumerate([(a,mid),(mid,b)]):
        fail=prove(cfg,L[0][i],L[1][i],L[2][i],e,f,last,initial,depth+1,stop,counter)
        if fail:return fail
    return []

def cover(cfg,X,Y,H,a,b,last,initial,stats,L=zero-one,R=one,level=0):
    interval=L.union(R)
    def point(T):return [[p(interval) for p in row] for row in T]
    count=Counter()
    stop=min(cfg["depth"],5+level)
    fail=prove(cfg,point(X),point(Y),point(H),a,b,last,initial,0,stop,count)
    if not fail:
        stats["ok"]+=count["ok"]
        stats["depth"]=max(stats["depth"],count["depth"])
        stats["resolution"]=max(stats["resolution"],level)
        return []
    if level>=cfg["max_angle"]:
        stats[fail[-1]]+=1
        return [float(L),float(R)]+fail
    mid=(L+R)/2
    return cover(cfg,X,Y,H,a,b,last,initial,stats,L,mid,level+1) or cover(cfg,X,Y,H,a,b,last,initial,stats,mid,R,level+1)

def derivative_dist(X,Y):
    du=[zipsub(a,b) for a,b in zip(X[3:6],Y[3:6])]
    dv=[zipsub(a,b) for a,b in zip(X[6:9],Y[6:9])]
    return [dots(du,du),dots(du,dv),dots(dv,dv)]

def process(section,angles_left,angles_right):
    # Return interval matrix products for the radial and temporal covers.
    stats=Counter();fails=[]
    d=cfg["mesh"];az=cfg["ng"];m=cfg["top"]
    for j in indices[section::4]:
        A0=(coeff[-1]*models[-1][1][j]).tolist()
        center=[make_field(A0,k,cfg,k+2==len(d)) for k in range(len(d)-1)]
        old=None
        for p in range(M+1):
            if p==M:
                new=center
            else:
                mat=(coeff[p]*models[p][1][j]).tolist()
                new=[make_field(mat,k,cfg,k+2==len(d)) for k in range(len(d)-1)]
            if old is not None:
                for k,((X,g),(Y,h),(_,W)) in enumerate(zip(old,new,center)):
                    a=one-d[k];b=one-d[k+1];last=k+2==len(d)
                    GG=derivative_dist(X,Y)
                    H=W+[zipsub(u,w) for u,w in zip(g,W)]+[zipsub(u,w) for u,w in zip(h,W)]+GG
                    if p==1:H.append(dots(X[:3],X[:3]))
                    why=cover(cfg,X,Y,H,a,b,last,p==1,stats)
                    if why:fails.append([j,p-1,k]+why)
            old=new
        stats["angles"]+=1
        if j==angles_left or j%32==31:log("RANGE",lo=angles_left,j=j,counter=stats,seconds=time.monotonic()-begin)
        if sum(v for key,v in stats.items() if key not in ["ok","depth","angles","resolution"])>cfg["stop_after"]:break
    jobs_out.put((section,stats,fails))
def line(params,out,case):
    global coeff,models,M,jobs_out,begin,indices
    import multiprocessing as mp
    global cfg
    cfg=params
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    K=exact(raw["K"].item())
    rows=[[exact(x) for x in row] for row in raw["rows"]]
    n=len(cfg["arclength_modes"]);m=len(rows)//2
    assert 2*m+1==len(rows) and K>0
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["mesh"]=[A(str(z)) for z in cfg["knots"]]
    cfg["k0"]=A(str(cfg["start_K"]))
    cfg["R1"]=A(str(cfg["R"]))
    cfg["eps"]=A(str(cfg["limit"]))
    cfg["radius"]=A(str(cfg["outer"]))
    cfg["top"]=max(2*cfg["modes"]+1,2*cfg["odd_terms"],2*n)
    assert cfg["R1"]*5>cfg["radius"] and cfg["k0"]<0
    # Set the logarithm of the umbilic eigenvalue exactly at the center.
    # Enforce the symmetry of its coefficients as exact identities.
    mid=rows[m]
    mid[n+1]=K.log()/2
    assert all(v==0 for v in mid[:n:2])
    nr=cfg["modes"]+1
    rr=cfg["odd_terms"]
    count=len(cfg["knots"])-2
    for row in rows[:m+1]:
        assert row[n+2]==0 and row[n]>cfg["R1"]
        for i in range(3):
            block=row[n+3+i*count*(nr+rr):n+3+(i+1)*count*(nr+rr)]
            assert all(v==0 for v in block[nr*count:])
    x,y,z=[mid[n+3+i*count*(nr+rr):n+3+i*count*(nr+rr)+nr*count] for i in range(3)]
    assert all(a==b*(-1)**(i%nr) and (i%nr%2==0 or c==0) for i,(a,b,c) in enumerate(zip(x,y,z)))
    d=cfg["divide"];M=d*m
    assert rows[0][0]!=rows[1][0]
    def at(i):
        j,r=divmod(i,d)
        if r==0:return rows[j]
        return [a+(b-a)*r/d for a,b in zip(rows[j],rows[j+1])]
    begin=time.monotonic()
    V=[at(j) for j in range(M+1)]
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    redo=set();mask=range(nt)
    models=[certify(zero,v[:n],cfg["top"],2*nt,D,C,redo,mask) for v in V]
    stamp(case,mask,redo,out)
    indices=sorted(redo)
    p=models[0][0][0]
    # For the reflected terminal material point take F_0 at pi/2.
    Q=angles(pi/2,V[0][:n],2*n,2*nt,19,C,thin=True)[0][1]
    assert p-Q>cfg["radius"]*3/5
    log("WITNESS",p=str(p),q=str(Q),gap=str(p-Q),seconds=time.monotonic()-begin)
    assert nt%4==0
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=process,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    stats=Counter();fails=[];seen=set()
    for _ in children:
        k,badges,why=jobs_out.get(timeout=15400)
        assert k not in seen
        seen.add(k)
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4 and stats["angles"]==len(indices)
    result=dict(stats=dict(stats),bad=sorted(fails),segments=M,quadrant=nt,gap=str(models[0][0][0]-Q),limit=cfg["limit"])
    dest=out/"line.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ENTIRE_LINE",case=case,**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k) for j,p,k,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)

def certify(offset,w,n,number,d,C,changed,mask):
    # Preserve the old enclosure just as an interval for containment.
    # Its returned starting point is never used in a witness.
    _,old=angles(offset,w,n,number,d,C)
    mark,new=angles(offset,w,2*len(w),number,19,C,thin=True)
    for j in mask:
        for axis in range(2):
            val=new[j][axis,0]
            if not old[j][axis,0].contains(val):
                changed.add(j)
                old[j][axis,0]=val
    return mark,old

def stamp(case,mask,redo,out):
    def ranges(z):
        a=[]
        for j in sorted(z):
            if a and a[-1][1]==j:a[-1][1]+=1
            else:a.append([j,j+1])
        return a
    data=dict(case=case,panels=len(mask),inherited=len(mask)-len(redo),redo=len(redo),spans=ranges(redo))
    (out/"selection.json").write_text(json.dumps(data))
    log("SELECTION",**data)

def pair_coeff(cfg,vec,K):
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

def tube(cfg,L,a,b,last,first):
    X,U,V,P,Q,D=[L[i:i+3] for i in range(0,18,3)]
    R=cfg["R1"]
    if first and not dot(X,X)<cfg["radius"]**2:return "radius"
    aa=dot(U,U);bb=dot(U,V);cc=dot(V,V)
    T=cross(V,U);Z=dot(T,T)
    if not Z>0:return "area"
    A0=Z.sqrt()
    if last:
        Xh=L[18:20];uz,vz=L[20:]
        Nh=[V[1]*uz-vz*U[1],vz*U[0]-V[0]*uz]
    else:
        Xh=X[:2];Nh=T[:2];uz=U[2]
        Q=[q/b.union(a) for q in Q]
    if not uz>0:return "height"
    if not A0*dot(Nh,Xh)>R*dot(Nh,Nh):return "cylinder"
    h,k,l=[dot(T,z)*R for z in [P,Q,D]]
    for s in [-1,1]:
        if not pos(A0*aa+s*h,A0*bb+s*k,A0*cc+s*l):return "focal"
    return "pass"
def metric(g,eps):
    a,b,c,x,y,z=g
    for s in [-1,1]:
        if not pos(eps*a+s*x,eps*b+s*y,eps*c+s*z):return False
    return True

def endpoints(cfg,geo,g,a,b,last,depth,counter,first):
    reasons=[]
    for j,G in enumerate(geo):
        state=tube(cfg,bounds(G),a,b,last,j==0)
        if state!="pass":reasons.append(state)
    if not metric(bounds(g),cfg["price"]):reasons.append("metric")
    if not reasons:
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return
    if depth>=cfg["depth"]:
        counter.update(reasons)
        if not first:first.extend([float(a),float(b),reasons])
        return
    mid=(a+b)/2
    arrays=[list(zip(*(split(q) for q in row))) for row in geo+[g]]
    for i,(v,w) in enumerate([(a,mid),(mid,b)]):
        endpoints(cfg,[z[i] for z in arrays[:-1]],arrays[-1][i],v,w,last,depth+1,counter,first)

def bridge(cfg,geo,a,b,last,depth,counter,why,s=0.,t=1.):
    box=[x.union(y) for x,y in zip(*map(bounds,geo))]
    state=tube(cfg,box,a,b,last,False)
    if state=="pass":
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return
    if depth>=cfg["depth"]:
        counter[state]+=1
        if not why:why.extend([float(a),float(b),s,t,state])
        return
    if depth>=2 and depth%2==0:
        c=(s+t)/2
        u,v=geo
        mid=[[(x+y)/2 for x,y in zip(xr,yr)] for xr,yr in zip(u,v)]
        bridge(cfg,[u,mid],a,b,last,depth+1,counter,why,s,c)
        bridge(cfg,[mid,v],a,b,last,depth+1,counter,why,c,t)
    else:
        mid=(a+b)/2
        arrays=[list(zip(*(split(q) for q in row))) for row in geo]
        for i,(v,w) in enumerate([(a,mid),(mid,b)]):
            bridge(cfg,[z[i] for z in arrays],v,w,last,depth+1,counter,why,s,t)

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

def pair(cfg,out,case):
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
        coeff.append(pair_coeff(cfg,v,K))
        drift0=[A(str(cfg["first_motion"]))]+x[n:2*n-1]
        w.append([A(str(a))+b+t*c for a,b,c in zip(cfg["arclength_modes"],x[:n],drift0)])
    assert w[1][0]>w[0][0]>0 and cfg["k0"]<0
    begin=time.monotonic()
    for trial in cfg["passes"]:
        ntheta=trial["panels"]
        cfg["h"]=pi/(2*ntheta);cfg["depth"]=trial["depth"]
        end=case in [6,8,10]
        mask=range(ntheta)
        if case==15:mask=sorted(set(mask)-set(cfg["recheck"]))
        if case==16:mask=cfg["recheck"]
        if case==17:mask=[j for j in mask if not (256<=j<512 or 3584<=j<3840)]
        if case==18:mask=[j for j in mask if 512<=j<1024 or 7168<=j<7680]
        assert len(set(mask))==len(mask)
        redo=set()
        models=[certify(t*pi/2 if end else zero,w[t],cfg["top"],ntheta,trial["order"],C,redo,mask) for t in range(2)]
        if case==12:redo=set(mask) # re-integrate the entire area estimate
        stamp(case,mask,redo,out)
        gap=models[0][0][0]-models[1][0][1] if end else zero
        if end:assert gap>cfg["radius"]*3/5
        if case!=12:
            counter=Counter();examples=[]
            for j in sorted(redo):
                mats=[(coeff[i]*models[i][1][j]).tolist() for i in range(2)]
                for k in range(len(cfg["mesh"])-1):
                    last=k+2==len(cfg["mesh"])
                    (X,g),(Y,h)=[make_field(M,k,cfg,last) for M in mats]
                    a,b=1-cfg["mesh"][k],1-cfg["mesh"][k+1]
                    why=[]
                    if end:
                        sums=[zipadd(u,v) for u,v in zip(g,h)]
                        diffs=[zipsub(u,v) for u,v in zip(g,h)]
                        endpoints(cfg,[project(X),project(Y)],project(sums+diffs),a,b,last,0,counter,why)
                    elif case==16:
                        m=cfg["branches"]
                        for l in range(m):
                            I=(A(2*l)/m-1).union(A(2*(l+1))/m-1)
                            def restrict(U):return [[p(I) for p in row] for row in U]
                            bridge(cfg,[restrict(X),restrict(Y)],a,b,last,0,counter,why)
                    else:
                        bridge(cfg,[project(X),project(Y)],a,b,last,0,counter,why)
                    if why:examples.append([j,k]+why)
                counter["processed"]+=1
            assert counter["processed"]==len(redo)
            result=dict(case=case,counts=dict(counter),bad=len(examples),examples=examples[:8],panels=ntheta,gap=str(gap))
            dest=out/"corrected.json";dest.write_text(json.dumps(result))
            log("RETEST",**result,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
            return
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
        log("FULL_AREA",case=case,**result,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
        del models
        if ok:break

if __name__=="__main__":
    import subprocess
    src=Path(sys.argv[1])
    cfgs=json.loads(src.read_text())["cases"]
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    if len(sys.argv)==3:
        # Four independent workers for end pairs. The time paths fork
        # their own four workers, one path at a time.
        errors=[]
        for group in [[14],[13],[11],[6,7,8,10],[15,16,17,18],[12]]:
            pool={i:subprocess.Popen([sys.executable,__file__,str(src),str(out),str(i)]) for i in group if str(i) in cfgs}
            for i,p in pool.items():
                if p.wait()!=0:errors.append(i)
        assert not errors,errors
    else:
        case=int(sys.argv[3]);out=out/str(case);out.mkdir(exist_ok=True)
        (line if case in [11,13,14] else pair)(cfgs[str(case)],out,case)
