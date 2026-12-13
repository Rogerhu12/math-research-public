"""Ball enclosures on the independent positions and first variations of the area and mirror integrals.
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
ctx.prec=256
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

def slope(x,w,T,d,h,C,center=None):
    # a is normal angle, a' positive turning rate.
    alpha=x+sum(r*T[j*2][1][0]/(2*j) for j,r in enumerate(w,1))
    turn=[(one if i==0 else zero)+sum(r*T[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d+1)]
    if center is not None:
        a=[(one if i==0 else zero)+sum(r*center[j*2][0][i] for j,r in enumerate(w,1)) for i in range(d)]
        for i in range(d):
            top=min(i+5,d)
            turn[i]=a[i]+unit*(sum(abs(a[l])*comb(l,i) for l in range(i+1,top))+abs(turn[top])*comb(top,i))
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
        g=slope(x,w,T,d,h,C);r=slope(x+unit*h,w,S,d,h,C,T)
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
    knots=[A(str(y)) for y in cfg["knots"]];m=len(knots)-2
    # Exact Cox-de Boor evaluations strictly inside the element.
    t=[zero]*5+knots+[one]*5
    x=[A(2*i+1)/12 for i in range(6)]
    mat=Matrix([[comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in x]).inv()
    def segment(i):
        body=[]
        for u in x:
            v=cfg['mesh'][i]+(cfg['mesh'][i+1]-cfg['mesh'][i])*u
            k0span=max(j for j,z in enumerate(cfg["knots"]) if z<=cfg['fine'][i])
            assert cfg["knots"][k0span+1]>=cfg['fine'][i+1]
            B={k0span+5:one}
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
    for i in range(len(cfg['mesh'])-1):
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
    return state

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
        if at!=9:
            angle=a[key:key+m];pos=key+m
        else:
            angle=np.r_[raw["rows"][at,0],a[key:key+m-1]];pos=key+m-1
        H,b=a[pos:pos+2];pos+=2
        return form(angle,H,b,a[pos:pos+p*3*M].reshape(p,3,M)),pos+p*3*M
    assert cfg["ids"][:3]==[18,0,9]
    forms=[]
    for k in cfg["ids"][1:]:
        f,key=read(k)
        forms.append(f)
    assert key==len(a)
    return forms+[center],shared,K,m


from scipy import sparse as sp
def eliminate(x,n,odd,tail=False):
    if tail and x>=n-1:return None
    if x==0 and odd:return None
    if x==n and not tail and not odd:return None
    if x<0:return (1,(-1)**odd)
    if x>n:return (n-1,(-1)**(1-odd))
    return (x,1)
def operators(knots,waves,center):
    h=len(knots)-1;m=waves
    index={};traces=[]
    for axis in range(3):
        r=[];c=[];w=[]
        for i in range(-1,h+2):
            v=eliminate(i,h,axis==2,True)
            if v is None:continue
            for j in range(-1,m+2):
                if axis==2:
                    f=(abs(j) if j<=m else m-1,1)
                else:f=eliminate(j,m,axis==1)
                if f is None:continue
                k=f[0];a=axis
                if center:
                    if axis==1:a=0;k=m-k
                    if axis==2:k=min(k,m-k)
                col=index.setdefault((v[0],a,k),len(index))
                c.append(col);r.append((i+1)*(m+3)+j+1);w.append(v[1]*f[1])
        traces.append((w,r,c))
    return [sp.csr_matrix((np.asarray(w,dtype=float),(r,c)),shape=((h+3)*(m+3),len(index))) for w,r,c in traces]

def basis3(v,t,i):
    # Local cubic weights for either a radial point or a whole angle
    # panel with affine polynomial coordinate v.
    B={i+3:one}
    for k in range(1,4):
        G={}
        for j,u in B.items():
            d=one/(t[j+k]-t[j])
            G[j]=G.get(j,zero)+u*(v-t[j])*d
            G[j-1]=G.get(j-1,zero)+u*(-v+t[j+k])*d
        B=G
    return B
def local_coefficients(cfg,scale):
    item=cfg["sources"][1];file=Path(item['input'])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha']
    u=np.load(file,allow_pickle=False)
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)
    layers=[]
    for j,st in enumerate(cfg["corrections"]):
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        v=u['level'+str(j)]
        if j==2:assert np.all(v[:operators(knots,m,True)[0].shape[1]]==0.)
        R=weights(knots)
        p=0;objects=[]
        for disk in cfg['ids']:
            C=operators(knots,m,disk==18)
            size=C[0].shape[1]
            coords=[]
            for B in C:
                # Each row selects at most one signed binary64 entry.
                assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
                M=(B@v[p:p+size]).reshape(len(knots)+2,m+3)
                coords.append((R*Matrix([[exact(a)/scale for a in row] for row in M])).tolist())
            p+=size
            flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
            objects.append([Matrix([row[q:q+4] for row in flat]) for q in range(m)])
        assert len(v)==p
        layers.append((m,objects[1:]+objects[:1]))
    return layers
def full_panel(p,j):
    B=(coeff[p]*models[p][1][j]).tolist()
    nt=cfg['quadrant']
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    for m,C in layers:
        q=j*m//nt
        t=[A(k)/m for k in range(-3,m+4)]
        W=basis3(v,t,q)
        H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
        D=C[p][q]*H
        for b,e in zip(B,D.tolist()):
            for i,z in enumerate(e):b[i]+=z
    return B
def axis_increment(p,s):
    x=zero
    nt=cfg['quadrant']
    for m,C in layers:
        k=s*(m-1)
        v=A(s)
        t=[A(q)/m for q in range(-3,m+4)]
        W=basis3(v,t,k)
        x+=sum(W[k+q]*C[p][k][6*s,q] for q in range(4))
    return x

from functools import lru_cache
@lru_cache(None)
def bern(n):
    # Bernstein coefficients on [0,1] to powers of x in [-1,1].
    L=Poly([one/2,-one/2]);R=Poly([one/2,one/2])
    def po(P,a):return P**a if a else Poly([one])
    col=[po(R,k)*po(L,n-k)*comb(n,k) for k in range(n+1)]
    return Matrix([[p[j] for p in col] for j in range(n+1)])
@lru_cache(None)
def shrink(n,side,transpose):
    v=[[A(comb(i,j)*side**(i-j))/(2**i) if i>=j else zero for i in range(n)] for j in range(n)]
    return Matrix([list(t) for t in zip(*v)] if transpose else v)
@lru_cache(None)
def nodes(n):
    # Bisection certificates with disjoint isolating intervals.
    t=Poly([zero,one]);p=Poly([one]);q=t
    for i in range(1,n):
        p,q=q,((2*i+1)*t*q-i*p)*(one/(i+1))
    out=[]
    for r in np.polynomial.legendre.leggauss(n)[0]:
        a=exact(r)-A("1e-12");b=exact(r)+A("1e-12")
        assert a>-1 and b<1 and q(a)*q(b)<0
        assert not out or a>out[-1][0]
        for _ in range(83):
            m=(a+b)/2
            if q(a)*q(m)<0:b=m
            elif q(m)*q(b)<0:a=m
            else:raise ValueError("uncertain polynomial sign")
        z=a.union(b)
        weight=one/((1-z*z)*q.derivative()(z)**2)
        out.append((z,weight))
    assert sum(w for x,w in out)>A(".9999999999") and sum(w for x,w in out)<A("1.0000000001")
    return out
@lru_cache(None)
def rule(n,d,transpose):
    rows=[[x**j if j else one for j in range(d)] for x,w in nodes(n)]
    return Matrix([list(v) for v in zip(*rows)] if transpose else rows)
def norm(a):
    return sum(x*x for x in a).sqrt()
def upper_norm(v):
    return sum(abs(x).upper()**2 for x in v).sqrt().upper()
def addrow(a,b):
    return [r+s for r,s in zip(a,b)]
def weighted(a,c):
    return [q*c for q in a]
def measures(q,x,line):
    # Ordinary mass followed by the three derivatives for y_i and
    # the three for y_i^3/3, in the unscaled world coordinates.
    d=norm(q)
    t=[a*a/d for a in q]
    if not line:t=[d-u for u in t]
    return [d]+t+[v*u*u for v,u in zip(t,x)]
def geometric_jet(vec):
    u,v,p,b,d,x=[vec[j:j+3] for j in range(0,18,3)]
    q=cross(v,u)
    det=dot(q,q)
    a,t,c=dot(u,u),dot(u,v),dot(v,v)
    P,B,D=dot(q,p),dot(q,b),dot(q,d)
    M=-(c*P-2*t*B+a*D)/(2*det)
    K=(P*D-B*B)/(det*det)
    T=[K*f*r for f,r in zip(q,x)]
    return [M]+T+[y*r*r/3 for y,r in zip(T,x)]
def geometric_error(fields,rad,E,nu,nv,w0,lack,R,factor):
    def coeff(j):
        return upper_norm([abs(fields[k][0,0])+rad[k] for k in range(j,j+3)])
    p,b,d=map(coeff,[6,9,12])
    eu,ev,ep,eb,ed,ex=[upper_norm(E[k:k+3]) for k in range(0,18,3)]
    W=w0*7/5
    # (absolute analytic bound, real difference bound)
    def prod(x,y):return (x[0]*y[0],x[1]*y[0]+x[0]*y[1])
    def add(*z):return tuple(sum(r) for r in zip(*z))
    def sq(x):return prod(x,x)
    u=(nu,eu);v=(nv,ev);q=(W,lack)
    a=sq(u);t=prod(u,v);c=sq(v)
    P=prod(q,(p,ep));B=prod(q,(b,eb));D=prod(q,(d,ed))
    # reciprocal of q.q uses 1/25 and 9/25 times w0^2 respectively
    # for the analytic and real lower bounds.
    den0=9*w0*w0/25
    inv=(25/(w0*w0),2*W*lack/(den0*den0))
    mix=prod(t,B)
    H=prod(add(prod(c,P),mix,mix,prod(a,D)),inv)
    gauss=prod(add(prod(P,D),sq(B)),sq(inv))
    vals=[(H[0]/2,H[1]/2)]
    lin=[];cubic=[]
    for r,e in zip(R,E[-3:]):
        x=(r,e);m=prod(prod(gauss,q),x)
        lin.append(m)
        mm=prod(m,sq(x))
        cubic.append((mm[0]/3,mm[1]/3))
    return [a*factor+b for a,b in vals+lin+cubic]
def moments(fields,top,low,final,line,depth=0):
    global stats
    n=cfg['method']
    u0=[M[0,0] for M in fields[:3]]
    v0=[M[0,0] for M in fields[3:6]] if not line else [zero]*3
    w0=norm(u0 if line else cross(u0,v0))
    dr=zero;da=zero;rad=[];E=[]
    for M in fields:
        c=zero;rr=zero
        for i,L in enumerate(M.tolist()):
            for j,x in enumerate(L):
                rr+=2*x.rad()
                if i+j:
                    d=(2**(i+j))*abs(x)
                    c+=d
                    if i:dr+=d
                    else:da+=d
        rad.append(c.upper());E.append(rr.upper())
    du=upper_norm(rad[:3]);nu=norm(u0)+du
    if line:
        change=du
        lack=upper_norm(E[:3])
    else:
        dv=upper_norm(rad[3:6]);nv=norm(v0)+dv
        change=du*nv+norm(u0)*dv
        lack=upper_norm(E[:3])*nv+nu*upper_norm(E[3:6])
    if not (change*5<w0*2):
        if depth>17:raise RuntimeError("analytic radius")
        def shift(side):
            if dr>da:return [shrink(M.nrows(),side,False)*M for M in fields]
            return [M*shrink(M.ncols(),side,True) for M in fields]
        mid=(top+low)/2
        a=moments(shift(-1),top,mid if dr>da else low,final,line,depth+1)
        b=moments(shift(1),mid if dr>da else top,low,final,line,depth+1)
        return weighted(addrow(a,b),one/2)
    stats["curves" if line else "leaves"]+=1
    stats["depth"]=max(stats["depth"],depth)
    R=[(abs(M[0,0])+d).upper() for M,d in zip(fields[-3:],rad[-3:])]
    def axis(dim):
        return nodes(n) if dim>1 else [(zero,one)]
    xs=axis(max(M.nrows() for M in fields));ys=axis(max(M.ncols() for M in fields))
    def sample(M):
        return (rule(n,M.nrows(),False)*M*rule(n,M.ncols(),True)).tolist()
    samples=list(map(sample,fields))
    result=[zero]*(7 if line else 14)
    for i,(x,w) in enumerate(xs):
        length=((1-x)*top+(1+x)*low)/2 if final else one
        for j,(_,w2) in enumerate(ys):
            vec=[z[i][j] for z in samples]
            q=vec[:3] if line else cross(vec[:3],vec[3:6])
            vals=measures(q,vec[-3:],line)
            if not line:vals+=geometric_jet(vec)
            result=addrow(result,weighted(vals,w*w2*length))
    rho=A(7)/2
    mult=2*top if final else one
    factor=8/(rho**(2*n)*(1-1/rho))
    base=2*w0*factor+lack
    axis_err=12*w0*factor+3*lack
    extra=[a*a*axis_err+3*a*e*w0 for a,e in zip(R,E[-3:])]
    if not line:extra+=geometric_error(fields,rad,E,nu,nv,w0,lack,R,factor)
    return [q+unit*mult*e for q,e in zip(result,[base]+[axis_err]*3+extra)]
def cell(B,j,which):
    a=one-cfg['mesh'][j];b=one-cfg['mesh'][j+1]
    last=j+2==len(cfg['mesh'])
    h=cfg['h'];dv=a-b
    U=[];V=[];T=[];C=[];D=[];X=[]
    for k in range(3):
        row=[Poly(v) for v in B[18*j+6*k:18*j+6*(k+1)]]
        def power(w,r):
            return bern(len(w)-1)*Matrix([[z[i] for i in range(cfg['order']+1-r)] for z in w])
        u=grad(row,dv)
        v=[z.derivative()*(one/h) for z in row]
        mixed=grad(v,dv)
        angular=[z.derivative()*(one/h) for z in v]
        if last:
            mixed=down(down(zipadd(mulh(mixed,a,b),v),dv),dv)
            angular=down(down(zipsub(angular,mulh(u,a,b)),dv),dv)
            v=down(v,dv)
        U.append(power(u,0));V.append(power(v,1))
        T.append(power(grad(u,dv),0));C.append(power(mixed,1 if not last else 0))
        D.append(power(angular,2 if not last else 0))
        X.append(power(row,0))
    full=weighted(moments(U+V+T+C+D+X,a,b,last,False),dv*2*h)
    runs=[(0,full[:7]),(4,full[7:])]
    for component,sign in [(1,-1),(2,1)]:
        if which!=(0 if sign==-1 else cfg['quadrant']-1):continue
        def radial(M):
            return M*Matrix([[A(sign**j)] for j in range(M.ncols())])
        runs.append((component,weighted(moments(list(map(radial,U+X)),a,b,False,True),dv)))
    if j==0:
        def angular(M):
            return Matrix([[A((-1)**i) for i in range(M.nrows())]])*M
        runs.append((3,weighted(moments(list(map(angular,V+X)),a,b,False,True),2*h)))
    return runs
def process(section):
    global stats
    stats=Counter()
    try:
        total=[[[zero]*7 for _ in range(5)] for _ in cfg["ids"]]
        for j in range(section,cfg["quadrant"],4):
            for p in range(len(total)):
                B=full_panel(p,j)
                # Bernstein in the radial parameter, power enclosure over the full angular cell.
                bound=hull([abs(Poly(row)(unit)) for row in B]).upper()
                assert bound<A('1.8'),(p,j,str(bound))
                stats['thousandths']=max(stats['thousandths'],int(float(bound)*1000)+1)
                for z in range(len(cfg["mesh"])-1):
                    if cfg.get('lines_only',False) and z and j not in (0,cfg['quadrant']-1):continue
                    for part,value in cell(B,z,j):
                        if not value[0].is_finite() or value[0].rad()>A('.000000005'):
                            stats["inspect"]+=1
                            if stats["inspect"]<=6:
                                log("WIDE",label=p,panel=j,span=z,part=part,base=str(value[0]),full=[str(z.rad()) for z in value])
                        total[p][part]=addrow(total[p][part],value)
            stats["panels"]+=1
            if j%24==section:log("A_PROGRESS",panel=j,stats=stats,seconds=time.monotonic()-begin)
        jobs_out.put((section,[[[str(x) for x in r] for r in table] for table in total],dict(stats)))
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((section,None,None))
        raise
def main():
    global cfg,coeff,models,waist_k,jobs_out,begin,layers
    import multiprocessing as mp
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=sorted(set(cfg["knots"]+sum([s["add"] for s in cfg["corrections"]],[])))
    cfg["mesh"]=[A(str(z)) for z in cfg["fine"]]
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
    dx=models[0][0][0]
    dy=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    allfields=local_coefficients(cfg,scale)

    layers=allfields
    nodes(cfg["method"])
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=process,args=(k,))
        z.start();children.append(z)
    total=[[[zero]*7 for _ in range(5)] for _ in V]
    records=[]
    for _ in children:
        j,vals,stat=jobs_out.get(timeout=18500)
        if vals is None:
            for p in children:p.terminate()
            raise RuntimeError(j)
        records.append(dict(section=j,values=vals,stats=stat))
        for a,body in zip(total,vals):
            for k,row in enumerate(body):a[k]=addrow(a[k],[A(w) for w in row])
    for p in children:
        p.join();assert p.exitcode==0
    assert sorted(q["section"] for q in records)==list(range(4))
    assert sum(q["stats"]["panels"] for q in records)==nt
    labels=cfg['ids'][1:]+[18];table=[]
    dst=out/"sections.json";dst.write_text(json.dumps(sorted(records,key=lambda x:x['section']),sort_keys=True))
    log("ARCHIVE_SECTIONS",sha=hashlib.sha256(dst.read_bytes()).hexdigest())
    for j,t in enumerate(total):
        start=int(cfg.get('lines_only',False))
        jac=[];delta=[];size=[]
        if any(not (t[l][0]>0 and total[-1][l][0]>0) for l in range(start,5)):
            vals=[str(r[0]) for r in t]
            log("NON_POSITIVE",label=labels[j],values=vals)
            table.append(dict(label=labels[j],failed=vals))
            continue
        for l in range(start,5):
            z=t[l];r=z[0];m=total[-1][l][0]
            assert r>0 and m>0
            size.append(str(r*(8*scale**2 if l==0 else 8*scale if l==4 else 4*scale)))
            delta.append((m-r)/r)
            jac.append([x/r for x in z[1:]])
        J=Matrix(jac);rhs=Matrix([[z] for z in delta])
        T=J.transpose()
        log("REAL_MOMENTS",label=labels[j],size=size,ppm=[str(d*1000000) for d in delta],last=[str(z) for z in jac[-1]])
        try:P=T*(J*T).inv()
        except (ValueError,ZeroDivisionError):
            table.append(dict(label=labels[j],size=size,no_inverse=True))
            continue
        update=P*rhs
        value=hull([sum(abs(x) for x in r) for r in P.tolist()]).upper()
        cost=hull([abs(t[0]) for t in update.tolist()]).upper()
        result=dict(label=labels[j],size=size,ppm=[str(d*1000000) for d in delta],
            first=[str(u[0]*1000000) for u in update.tolist()],inverse=str(value),delta=str(cost*1000000))
        log('ALL_FIVE',**result)
        table.append(result)
    path=out/'quadrature.json'
    path.write_text(json.dumps(dict(sections=sorted(records,key=lambda x:x['section']),rows=table),sort_keys=True))
    log("AREA_END",sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
