"""Ball enclosures on all three independent positions of five marked disks.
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
    X,U,V,P,Q,D=[u[i:i+3] for i in range(0,18,3)]
    R=cfg["R1"]
    p=cross(V,U)
    if last:
        Xh=u[18:20]
        uz,vz=u[20:]
        Nh=[V[1]*uz-vz*U[1],vz*U[0]-V[0]*uz]
    else:
        Xh=X[:2];uz=U[2];Nh=p[:2]
        Q=[x/edge for x in Q]
    if not uz>0:return "height"
    a,b,c=G0
    det=a*c-b*b
    if not det>0:return "area"
    area=det.sqrt()
    if not area*dot(Nh,Xh)>R*dot(Nh,Nh):return "cylinder"
    l,k,n=[R*dot(p,t) for t in (P,Q,D)]
    for sign in [-1,1]:
        if not pos(area*a+sign*l,area*b+sign*k,area*c+sign*n):return "focal"
    return "pass"

def admissible(cfg,tensors,ng):
    W=tensors[:3];x=tensors[3:6]
    pad=[cfg["eps"]*z for z in W]
    for side in [1,-1]:
        if not pos(*[p+side*q for p,q in zip(pad,x)]):return "node"
    return "pass"

def time_test(cfg,u,v,G0,G1,GG,last,edge,left):
    state=focal(cfg,u,v,G0,G1,GG,last,edge)
    return state

def prove(cfg,S,T,H,a,b,last,initial,depth,stop,counter):
    raw=bounds(H)
    state="pass"
    if state=="pass":
        u=bounds(S);v=u
        if initial and not raw[6]<cfg["radius"]**2:
            state="radius"
        else:
            W=raw[:3]
            state=time_test(cfg,u,v,zipadd(W,raw[3:6]),None,None,last,a.union(b),min(4,max(0,depth-1)))
    if state=="pass":
        counter["ok"]+=1
        counter["depth"]=max(counter["depth"],depth)
        return []
    if depth>=stop:return [float(a),float(b),state]
    mid=(a+b)/2
    L=[list(zip(*(split(row) for row in rows))) for rows in [S,H]]
    for i,(e,f) in enumerate([(a,mid),(mid,b)]):
        fail=prove(cfg,L[0][i],[],L[1][i],e,f,last,initial,depth+1,stop,counter)
        if fail:return fail
    return []

def cover(cfg,X,Y,H,a,b,last,initial,stats,L=zero-one,R=one,level=0):
    interval=L.union(R)
    def point(T):return [[p(interval) for p in row] for row in T]
    count=Counter()
    stop=min(cfg["depth"],5+level)
    fail=prove(cfg,point(X),[],point(H),a,b,last,initial,0,stop,count)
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
        assert cfg["resolution"]%m==0
        v=u['level'+str(j)]
        R=weights(knots)
        p=0;objects=[]
        for disk in [18,0,9]:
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
        layers.append((m,[objects[1],objects[2],objects[0]]))
    return layers
def full_panel(p,j,left):
    B=(coeff[p]*models[p][1][j]).tolist()
    nt=cfg['quadrant']
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    for m,C in layers:
        q=left*m//cfg["resolution"]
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
def reflected(M):
    # Reflect the angular parameter and exchange the horizontal axes.
    return [[(-v if i%2 else v) for i,v in enumerate(M[k+6 if k%18<6 else k-6 if k%18<12 else k])] for k in range(len(M))]

import ctypes, subprocess
def solver():
    code=r"""
#include <cmath>
#include <algorithm>
struct V{double a,b,c;};
extern "C" void trial(double *g,int n,double eps,double *ans){
    double h=std::sqrt(g[0]),m=g[1]/h,w=std::sqrt(g[2]-m*m);
    V v[40];
    for(int i=0;i<n;i++){
        double *d=g+3+3*i;
        double a=d[0]/(h*h), b=(d[1]/h-m*a)/w, c=(d[2]-2*m*w*b-m*m*a)/(w*w);
        v[i]={a,b,c};
    }
    V best={0,0,0},u=best;
    double low=1.e100;
    for(int j=0;j<48;j++){
        double price=0;
        for(int i=0;i<n;i++){
            double a=u.a-v[i].a,b=u.b-v[i].b,c=u.c-v[i].c;
            price=std::max(price,std::abs((a+c)/2)+std::hypot((a-c)/2,b));
        }
        if(price<low){best=u;low=price;if(low<eps*.864)break;}
        double t=eps*(j<6?.827:(j<14?.901:(j<27?.941:.987)));
        for(int x=0;x<n;x++){
            int i=(x+j)%n;
            double a=u.a-v[i].a,b=u.b-v[i].b,c=u.c-v[i].c;
            double r=std::hypot((a-c)/2,b),m=(a+c)/2;
            if(std::abs(m)+r<=t)continue;
            double p=std::clamp(m+r,-t,t),q=std::clamp(m-r,-t,t);
            double w=r==0?0:(p-q)/(2*r);
            u.a=v[i].a+(p+q)/2+(a-c)/2*w;
            u.c=v[i].c+(p+q)/2-(a-c)/2*w;
            u.b=v[i].b+b*w;
        }
    }
    ans[0]=h*h*best.a;
    ans[1]=h*(m*best.a+w*best.b);
    ans[2]=m*m*best.a+2*m*w*best.b+w*w*best.c;
}
"""
    Path("center.cpp").write_text(code)
    subprocess.run(["g++","-std=c++17","-O3","-shared","-fPIC","center.cpp","-o","center.so"],check=True)
    f=ctypes.CDLL("./center.so").trial
    f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_double,ctypes.c_void_p]
    f.restype=None
    return f

def feasible(rows,count):
    E=bounds(rows)
    G=E[:3];n=len(E)//3-1
    assert n==5
    def full(V):
        a,b,c=[cfg["eps"]*(u+v) for u,v in zip(G,V)]
        for j in range(n):
            x,y,z=[q-v for q,v in zip(E[3+3*j:6+3*j],V)]
            if not pos(a+x,b+y,c+z) or not pos(a-x,b-y,c-z):return False
        return True
    if full([zero]*3):
        count["average"]+=1
        return True
    inp=np.asarray([float(t.mid()) for t in E],dtype=np.float64)
    best=np.zeros(3)
    trial(inp.ctypes.data,n,float(cfg["limit"]),best.ctypes.data)
    if np.all(np.isfinite(best)) and full([exact(x) for x in best]):
        count["shifted"]+=1
        return True
    return False

def enclose_center(raw,lo,hi,stats,d=0):
    T=[[p(lo.union(hi)) for p in row] for row in raw]
    count=Counter()
    def radial(H,dep):
        if feasible(H,count):
            count["radial"]=max(count["radial"],dep)
            return True
        if dep>=min(cfg["depth"],4+d):return False
        left,right=map(list,zip(*(split(row) for row in H)))
        return radial(left,dep+1) and radial(right,dep+1)
    if radial(T,0):
        stats["average"]+=count["average"]
        stats["shifted"]+=count["shifted"]
        stats["angular_center"]=max(stats["angular_center"],d)
        stats["radial_center"]=max(stats["radial_center"],count["radial"])
        return []
    if d>=cfg["max_angle"]:
        stats["center_fail"]+=1
        return [float(lo),float(hi),"metric"]
    mid=(lo+hi)/2
    return enclose_center(raw,lo,mid,stats,d+1) or enclose_center(raw,mid,hi,stats,d+1)

def process(section,angles_left,angles_right):
    stats=Counter();fails=[]
    d=cfg["mesh"];nt=cfg["quadrant"];N=cfg["resolution"]
    assert N%nt==0
    div=N//nt
    edges=sorted(set(sum([list(range(0,N//2+1,N//m)) for m in [nt]+[row[0] for row in layers]],[])))
    assert edges[0]==0 and edges[-1]==N//2
    for b0 in range(section,len(edges)-1,4):
        left,right=edges[b0:b0+2]
        j=left//div
        L=2*A(left)/div-(2*j+1);H=2*A(right)/div-(2*j+1)
        assert right<=(j+1)*div
        mats=[full_panel(p,j,left) for p in range(3)]
        mats.extend([reflected(full_panel(p,nt-1-j,N-right)) for p in (1,0)])
        for k in range(len(d)-1):
            a=one-d[k];b=one-d[k+1];last=k+2==len(d)
            fields=[make_field(mat,k,cfg,last) for mat in mats]
            mean=[[sum(q)*(one/5) for q in zip(*t)] for t in zip(*(g for _,g in fields))]
            allrows=mean+sum([[zipsub(u,w) for u,w in zip(g,mean)] for _,g in fields],[])
            failed=enclose_center(allrows,L,H,stats)
            if failed:
                fails.append([left,5,k]+failed)
                if len(fails)<=2:log("FIRST_BAD",example=fails[-1])
            for p,(X,g) in enumerate(fields):
                R=[zipsub(u,w) for u,w in zip(g,mean)]
                T=mean+R
                if p in [0,4]:T.append(dots(X[:3],X[:3]))
                why=cover(cfg,X,None,T,a,b,last,p in [0,4],stats,L,H)
                if why:fails.append([left,p,k]+why)
        stats["angles"]+=1
        if b0%48==section:log("RANGE",lo=angles_left,j=j,counter=stats,seconds=time.monotonic()-begin)
        if len(fails)>cfg["stop_after"]:break
    jobs_out.put((section,stats,fails))
def watched(*args):
    try:process(*args)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((args[0],None,None))
        raise
def main():
    global cfg,coeff,models,waist_k,jobs_out,begin,layers,trial
    trial=solver()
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
    records=[]
    layers=allfields
    # Full analytic two-time test at an actual angular knot.
    v0,q=cfg["witness_site"];N=cfg["resolution"]
    m=cfg["quadrant"];j=q*m//N
    theta=2*A(q)*m/N-(2*j+1)
    k=max(i for i,r in enumerate(cfg["fine"]) if float(v0)>=r)
    r=(A(v0)-cfg["mesh"][k])/(cfg["mesh"][k+1]-cfg["mesh"][k])
    assert r>0 and r<1 and q*m%N==0
    def ray(B):
        def value(t):
            d=len(t)-1
            return sum(P(theta)*comb(d,i)*r**i*(1-r)**(d-i) for i,P in enumerate(t))
        return [value(P) for P in make_field(B,k,cfg,False)[1]]
    x=ray(full_panel(1,j,q))
    y=ray(reflected(full_panel(1,m-j-1,N-q-1)))
    a,b,c=zipadd(x,y);p,t,w=zipsub(x,y)
    det=a*c-b*b
    tr=(p*c-2*t*b+w*a)/(2*det)
    gap=(tr*tr-(p*w-t*t)/det).sqrt()
    assert a>0 and det>0
    log("TRUE_PAIR",left=9,right=27,point=cfg["witness_site"],high=str((tr+gap)*1000000),low=str((tr-gap)*1000000))
    dx+=axis_increment(0,0);dy+=axis_increment(0,1)
    log("PATCH_WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)
    assert dx-dy>cfg["radius"]*3/5
    assert nt%4==0
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=watched,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    stats=Counter();fails=[];seen=set()
    for _ in children:
        k,badges,why=jobs_out.get(timeout=18200)
        if badges is None:
            for p in children:p.terminate()
            raise AssertionError(k)
        assert k not in seen
        seen.add(k)
        for price in ("angular_center","radial_center"):stats[price]=max(stats[price],badges.pop(price,0))
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(stats=dict(stats),price=records,bad=sorted(fails),quadrant=nt,limit=cfg["limit"])
    dest=out/"disks.json";dest.write_text(json.dumps(result))
    result.pop("bad");result.pop("price")
    log("ENTIRE_FIVE",**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k) for j,p,k,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
