# Spatial and temporal proof pass in a fresh Python process.
"""Certify all real affine and cubic time parameters at once on the closed control spheres."""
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
def make_field(M,k,cfg,last,compute=True):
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
    g=[dots(U,U),dots(U,V),dots(V,V)] if compute else None
    all_fields=X+U+V+P+Q+D
    if last:
        all_fields+=[down(t,dv) for t in [X[0],X[1],U[2],V[2]]]
    return all_fields,g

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
def local_coefficients(cfg,scale,extra=False):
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
        if extra and j!=extra:continue
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"]
        assert cfg["quadrant"]%m==0
        if extra:
            L=[]
            def read(file,sha):
                path=Path(file)
                assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
                d=np.load(path,allow_pickle=False)
                if 'pair' in d:assert list(d['pair'])==row
                return d['x']
            for l in range(cfg["first"],cfg["last"]):
                row=cfg['pairs'][l]
                a=cfg["original"].index(row)
                if extra==1:
                    x=read("port-%d.npz"%a,cfg["arcfiles"][a])
                    L.extend(np.split(x,2))
                else:
                    z=read("quarters-%d.npz"%l,cfg["subfiles"][l])
                    data=read("ports-repaired.npz" if l==0 else "short-%d.npz"%l,cfg["shortfiles"][l])
                    assert len(z)==5 and not z[0].any() and not z[4].any()
                    assert len(data)==4
                    if not l and "replace" in cfg:
                        data[3,1:]=read("fourth-0.npz",cfg["replace"])
                    L.extend(z[1:4])
                    for vector in data:
                        L.extend(vector[1:])
            v=np.concatenate(L)
        else:
            v=u['level'+str(j)]
            if j>=2:assert not v[:operators(knots,m,True)[0].shape[1]].any()
        R=weights(knots)
        p=0;objects=[]
        for disk in ([0]*len(L) if extra else cfg['ids']):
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
        if extra:return m,objects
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
csrc=r'''
#include <cmath>
#include <algorithm>
#include <cassert>
#include <limits>
using std::min;
using std::max;
static_assert(std::numeric_limits<double>::is_iec559);
struct I{
 double l,h;
 I():l(0),h(0){} I(double x):l(x),h(x){} I(double a,double b):l(a),h(b){}
};
inline I expand(double a,double b){
 // The constants are exactly representable. With -ffp-contract=off and
 // gradual underflow the real rounding error is below this padding.
 double t=max(std::abs(a),std::abs(b));
 assert(std::isfinite(t)&&t<1e150);
 double pad=t*0x1p-49+0x1p-1000;
 return {a-pad,b+pad};
}
inline I unite(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
inline I operator+(I a,I b){return expand(a.l+b.l,a.h+b.h);}
inline I operator-(I a,I b){return expand(a.l-b.h,a.h-b.l);}
inline I operator*(I a,I b){
 double x=a.l*b.l,y=a.h*b.h,z=a.h*b.l,w=a.l*b.h;
 return expand(min(min(x,y),min(z,w)),max(max(x,y),max(z,w)));
}
inline I reciprocal(I x){assert(x.l>0);return expand(1./x.h,1./x.l);}
inline I rt(I x){return expand(std::sqrt(x.l),std::sqrt(x.h));}
inline bool pos(I a,I b,I c){return a.l>0&&c.l>0&&(a*c-b*b).l>0;}
struct V{I x,y,z;};
inline V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline I dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
constexpr int ncol=22, maxrow=4*ncol+24;
struct T{
 I f[4*ncol],g[7*3];
};
struct D{
 I w[3];
 I R,eps,edge;
 int last;
};
int check(const D& d,const T& t){
 I a[3]={t.g[(0)*3+(0)],t.g[(0)*3+(1)],t.g[(0)*3+(2)]};
 for(int j=0;j<7;j++){
   for(int k=0;k<3;k++)a[k]=unite(a[k],t.g[(j)*3+(k)]);
   for(double s:{-1.,1.})if(!pos(d.eps*d.w[0]+s*t.g[(j)*3+(0)],d.eps*d.w[1]+s*t.g[(j)*3+(1)],d.eps*d.w[2]+s*t.g[(j)*3+(2)]))return 1;
 }
 for(int k=0;k<3;k++)a[k]=a[k]+d.w[k];
 I det=a[0]*a[2]-a[1]*a[1];
 if(det.l<=0)return 2;
 I area=rt(det);
 I B[ncol];
 for(int j=0;j<ncol;j++)B[j]=unite(unite(t.f[(0)*ncol+(j)],t.f[(1)*ncol+(j)]),unite(t.f[(2)*ncol+(j)],t.f[(3)*ncol+(j)]));
 V U{B[3],B[4],B[5]},W{B[6],B[7],B[8]};
 V N=cross(W,U);
 I x=B[0],y=B[1],l=N.x,m=N.y,z=U.z;
 if(d.last){
  x=B[18];y=B[19];z=B[20];
  l=W.y*z-B[21]*U.y;m=B[21]*U.x-W.x*z;
 }
 if(z.l<=0)return 3;
 if((area*(x*l+y*m)-d.R*(l*l+m*m)).l<=0)return 4;
 I p=dot(N,{B[9],B[10],B[11]})*d.R;
 I q=dot(N,{B[12],B[13],B[14]})*d.R;
 if(!d.last)q=q*reciprocal(d.edge);
 I r=dot(N,{B[15],B[16],B[17]})*d.R;
 for(double s:{-1.,1.})if(!pos(area*a[0]+s*p,area*a[1]+s*q,area*a[2]+s*r))return 5;
 return 0;
}
// p,q,r have degree nine in time after clearing the area denominator.
// Keep the common time in the three factors of each triple product.
int controlFocal(const D& d,const T& t){
 const int b3[]={1,3,3,1}, b9[]={1,9,36,84,126,126,84,36,9,1};
 V P[7];
 for(int i=0;i<=3;i++){
    auto w=t.f+i*ncol;
    for(int j=0;j<=3;j++){
       auto u=t.f+j*ncol;
       V r=cross({w[6],w[7],w[8]},{u[3],u[4],u[5]});
       I x=b3[i]*b3[j];
       P[i+j]={P[i+j].x+x*r.x,P[i+j].y+x*r.y,P[i+j].z+x*r.z};
    }
 }
 I det=d.w[0]*d.w[2]-d.w[1]*d.w[1];
 if(det.l<=0||d.eps.h>=1)return 5;
 I area=rt(det)*(I(1.)-d.eps)*(I(1.)-d.eps);
 I U[3]={area*d.w[0],area*d.w[1],area*d.w[2]};
 I rr[3]={d.R,d.last?d.R:d.R*reciprocal(d.edge),d.R};
 for(int k:{0,9,4,5,2,7,1,8,3,6}){
    I s[3];
    for(int l=max(0,k-6);l<=min(3,k);l++){
       auto b=t.f+l*ncol+9;
       for(int z=0;z<3;z++,b+=3)s[z]=s[z]+I(b3[l])*dot(P[k-l],{b[0],b[1],b[2]});
    }
    I B=b9[k];
    for(double sign:{-1.,1.})
       if(!pos(B*U[0]+sign*(rr[0]*s[0]),B*U[1]+sign*(rr[1]*s[1]),B*U[2]+sign*(rr[2]*s[2])))return 5;
 }
 return 0;
}
int endpoint(const D& d,const T& t,int j){
 T u;
 for(int i=0;i<4;i++)for(int k=0;k<ncol;k++)u.f[i*ncol+k]=t.f[3*j*ncol+k];
 for(int i=0;i<7;i++)for(int k=0;k<3;k++)u.g[i*3+k]=t.g[18*j+k];
 return check(d,u);
}
void divide(const I* p,I* l,I* r,int n,int s){
 I y[11];
 for(int i=0;i<n;i++)y[i]=p[s*i];
 for(int j=0;j<n;j++){
  l[s*j]=y[0];r[s*(n-1-j)]=y[n-j-1];
  for(int k=0;k<n-j-1;k++)y[k]=(y[k]+y[k+1])*.5;
 }
}
int inTime(const D& d,const T& t,int depth,long long* count){
 int f=check(d,t);
 if(!f){++count[0];count[1]=max(count[1],(long long)depth);return 0;}
 if(depth>=10)return f;
 // Failure at a single fixed time is a request for spatial subdivision.
 if(depth==0&&(endpoint(d,t,0)||endpoint(d,t,1)))return f;
 if(depth<=1&&f==5&&!controlFocal(d,t)){
    ++count[0];count[1]=max(count[1],(long long)depth);return 0;
 }
 T b,c;
 for(int j=0;j<ncol;j++)divide(&t.f[(0)*ncol+(j)],&b.f[j],&c.f[j],4,ncol);
 for(int j=0;j<3;j++)divide(&t.g[(0)*3+(j)],&b.g[j],&c.g[j],7,3);
 if(depth<=2&&endpoint(d,b,1))return f;
 int m=inTime(d,b,depth+1,count);
 return m?m:inTime(d,c,depth+1,count);
}
int radial(const int* sizes,int last,const I* data,I lo,I hi,I eps,I R,int depth,int stop,long long* count){
 T t; D d;
 d.last=last;d.edge=unite(lo,hi);d.R=R;d.eps=eps;
 const I* p=data;
 for(int j=0;j<maxrow;j++){
   int n=sizes[j];I u=p[0];
   for(int k=1;k<n;k++)u=unite(u,p[k]);
   p+=n;
   if(j<4*ncol)t.f[(j/ncol)*ncol+(j%ncol)]=u;
   else if(j<4*ncol+3)d.w[j-4*ncol]=u;
   else t.g[((j-4*ncol-3)/3)*3+((j-4*ncol-3)%3)]=u;
 }
 long long local[2]={0,0};
 int f=inTime(d,t,0,local);
 if(!f){count[0]+=local[0];count[1]=max(count[1],local[1]);count[2]=max(count[2],(long long)depth);return 0;}
 if(depth>=stop)return f;
 I left[maxrow*11],right[maxrow*11];
 int k=0;
 for(int j=0;j<maxrow;j++){
   divide(data+k,left+k,right+k,sizes[j],1);
   k+=sizes[j];
 }
 I mid=(lo+hi)*.5;
 int w=radial(sizes,last,left,lo,mid,eps,R,depth+1,stop,count);
 return w?w:radial(sizes,last,right,mid,hi,eps,R,depth+1,stop,count);
}
extern "C" int enclose(int* sizes,int last,I* data,I* aux,int stop,long long* count){
 for(int i=0;i<maxrow;i++)assert(sizes[i]>=1&&sizes[i]<=11);
 return radial(sizes,last,data,aux[0],aux[1],aux[2],aux[3],0,stop,count);
}

'''
import subprocess,ctypes
def kernel():
    Path("guard.cpp").write_text(csrc)
    subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-fno-fast-math","-ffp-contract=off","guard.cpp","-o","guard.so"],check=True)
    f=ctypes.CDLL("./guard.so").enclose
    ptr=ctypes.c_void_p
    f.argtypes=[ptr,ctypes.c_int,ptr,ptr,ctypes.c_int,ptr]
    f.restype=ctypes.c_int
    return f
def native_data(values):
    # Check both binary endpoints directly against the actual ball.
    buf=[]
    for a in values:
        m=float(a.mid())
        r=abs(float(a.rad()))*1.000000001+abs(m)*2.e-15+1.e-295
        l=m-r;v=m+r
        assert A(l)<a and A(v)>a
        buf.extend((l,v))
    return np.asarray(buf,dtype=np.float64)
def capsule(F,W,H,a,b,last,stats):
    empty=[Poly([zero])]
    rows=[r for f in F for r in f+[empty]*(22-len(f))]+W+H
    n=np.asarray([len(q) for q in rows],dtype=np.int32)
    assert len(n)==112 and 1<=min(n) and max(n)<=11
    aux=native_data([a,b,cfg["eps"],cfg["R1"]])
    def test(left,right,depth):
        interval=left.union(right)
        values=native_data(p(interval) for row in rows for p in row)
        c=np.zeros(3,dtype=np.int64)
        why=enclose(n.ctypes.data,int(last),values.ctypes.data,aux.ctypes.data,min(16,6+depth),c.ctypes.data)
        if why==0:
            stats["ok"]+=int(c[0]);stats["time_depth"]=max(stats["time_depth"],int(c[1]))
            stats["depth"]=max(stats["depth"],int(c[2]));stats["resolution"]=max(stats["resolution"],depth)
            return []
        if depth>=13:
            fail=["","spectrum","area","height","inner","focal"][why]
            stats[fail]+=1
            return [float(left),float(right),fail]
        mid=(left+right)/2
        return test(left,mid,depth+1) or test(mid,right,depth+1)
    return test(zero-one,one,0)
def controls(X,Y,U,V):
    def curve(f,g,a,b,sgn):
        return [[(2*p+q+4*(w+sgn*z))*(one/3) for p,q,w,z in zip(r,s,u,v)] for r,s,u,v in zip(f,g,a,b)]
    return [X,curve(X,Y,U,V,-1),curve(Y,X,U,V,1),Y]
def bridgegram(F,W,g0,g1):
    # Interpolate the degree-six polynomial exactly on seven distinct
    # time arguments. Subtract the reference in the spatial basis.
    def difference(P):return [zipsub(x,w) for x,w in zip(P,W)]
    samples=[difference(g0)]
    for weights in evaluation:
        UV=[[sum(F[j][k][m]*weights[j] for j in range(4)) for m in range(len(F[0][k]))] for k in range(3,9)]
        U=UV[:3];V=UV[3:]
        samples.append(difference([dots(U,U),dots(U,V),dots(V,V)]))
    samples.append(difference(g1))
    out=samples[0][:]
    for row in inverse[1:6]:
        for k in range(3):out.append([sum(samples[j][k][m]*row[j] for j in range(7)) for m in range(len(W[k]))])
    return out+samples[6]
def prepare():
    global enclose,inverse,evaluation
    enclose=kernel()
    def B(x,n):return [comb(n,j)*x**j*(one-x)**(n-j) for j in range(n+1)]
    inverse=Matrix([B(A(j)/6,6) if 0<j<6 else [A(int(j==k)) for k in range(7)] for j in range(7)]).inv().tolist()
    evaluation=[B(A(j)/6,3) for j in range(1,6)]
def split(row):
    left=[];right=[]
    while row:
        left.append(row[0]);right.append(row[-1])
        row=[(u+v)/2 for u,v in zip(row,row[1:])]
    return left,right[::-1]
def radius(F,k,stats):
    lim=cfg["radius"]**2
    p=dots(F[:3],F[:3])
    def test(row,level):
        if all(q<lim for q in row):return True
        if level==14:return False
        a,b=split(row)
        return test(a,level+1) and test(b,level+1)
    def cover(l,r,depth):
        if test([v(l.union(r)) for v in p],0):return True
        if depth==12:return False
        m=(l+r)/2
        return cover(l,m,depth+1) and cover(m,r,depth+1)
    assert cover(-one,one,0)
    stats["radius"]+=1

def panels(j,p,which,n):
    m,C=which
    nt=cfg['quadrant'];q=j*m//nt
    t=[A(k)/m for k in range(-3,m+4)]
    v=Poly([A(2*j+1)/(2*nt),one/(2*nt)])
    W=basis3(v,t,q)
    H=Matrix([[W[q+r][k] for k in range(4)] for r in range(4)])
    return [(C[i][q]*H).tolist() for i in range(n*p,n*p+n)]
def combine(X,Y,A0,B0,D,t):
    U=4*t*(1-t);V=U*(2*t-1)
    return [[(1-t)*x+t*y+U*a+V*b+d for x,y,a,b,d in zip(r,s,g,h,w)]
            for r,s,g,h,w in zip(X,Y,A0,B0,D)]
def process(section,angles_left,angles_right):
    stats=Counter();fails=[]
    d=cfg["mesh"]
    ids=cfg["ids"][1:]+[18]
    active=list(range(cfg["first"],cfg["last"]))
    needed=set([18]+sum([cfg['pairs'][i] for i in active],[]))
    for j in range(section,cfg["quadrant"],4):
        def fields(M,compute=True):
            return [make_field(M,k,cfg,k+2==len(d),compute) for k in range(len(d)-1)]
        posed={i:fields(full_panel(p,j)) for p,i in enumerate(ids) if i in needed}
        if 0 in posed:
            for k,(X,w) in enumerate(posed[0]):radius(X,k,stats)
        for key,p in enumerate(active):
            i,r=cfg["pairs"][p]
            U,V=[fields(M,False) for M in panels(j,key,ports,2)]
            aux=[fields(M,False) for M in panels(j,key,shorts,11)]
            for k in range(len(d)-1):
                X,g=posed[i][k];Y,h=posed[r][k];W=posed[18][k][1]
                A0=U[k][0];B0=V[k][0]
                start,mat=X,g
                for w in range(4):
                    if w==3:finish,tensor=Y,h
                    else:
                        finish=combine(X,Y,A0,B0,aux[w][k][0],A(w+1)/4)
                        P=finish[3:6];Q=finish[6:9]
                        tensor=[dots(P,P),dots(P,Q),dots(Q,Q)]
                    F=controls(start,finish,aux[3+2*w][k][0],aux[4+2*w][k][0])
                    H=bridgegram(F,W,mat,tensor)
                    why=capsule(F,W,H,one-d[k],one-d[k+1],k+2==len(d),stats)
                    if why:
                        fails.append([j,p,k,w]+why)
                        if len(fails)<=2:log("FIRST_FAILURE",example=fails[-1])
                    start,mat=finish,tensor
        stats["angles"]+=1
        if j%16==section:log("SWEEP",j=j,counter=stats,seconds=time.monotonic()-begin)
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
    global cfg,coeff,models,waist_k,jobs_out,begin,layers,ports,shorts
    prepare()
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
    layers=local_coefficients(cfg,scale)
    ports=local_coefficients(cfg,scale,1)
    shorts=local_coefficients(cfg,scale,2)
    dx+=axis_increment(0,0);dy+=axis_increment(0,1)
    log("PATCH_WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)

    old=np.load(cfg['sources'][1]['input'],allow_pickle=False)
    def read_file(path,sha):
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha
        return np.load(path,allow_pickle=False)
    joined=read_file("joined.npz",cfg["joinfile"])
    identity=[bool(np.array_equal(old['level%d'%i],joined['level%d'%i])) for i in range(3)]
    log("LINK_JOIN",same=identity)
    arc=read_file("port-2.npz",cfg["arcfiles"][2])
    quarter=read_file("quarters-0.npz",cfg["subfiles"][0])
    link=read_file("link-0.npz",cfg["affine"])
    def rawaxis(st,vec):
        knots=sorted(set(cfg["knots"]+st["add"]))
        m=st["angular"];n=len(knots)-1
        R=operators(knots,m,False)[0]
        M=(R@vec).reshape(n+3,m+3)
        def value(points):
            x=[A(str(x)) for x in points]
            return basis3(zero,[-x[3],-x[2],-x[1]]+x+[2*one,3*one,4*one],0)
        u=value(knots);v=basis3(zero,[A(t)/m for t in range(-3,m+4)],0)
        return sum(u[i]*v[j]*exact(M[i,j]) for i in range(4) for j in range(4))
    def axbase(label):
        i=cfg["ids"][1:].index(label)
        return scale*(models[i][0][0]+axis_increment(i,0))
    P,Q=np.split(arc["x"],2)
    S,T=cfg['corrections'][1:]
    q=one/4
    h0=axbase(0)
    h1=(1-q)*h0+q*axbase(2)+4*q*(1-q)*(rawaxis(S,P)+(2*q-1)*rawaxis(S,Q))+rawaxis(T,quarter["x"][1])
    tau=exact(link["t"][1])
    x0=h0+rawaxis(cfg["extra"],link["x"][0])
    x1=(1-tau)*h0+tau*h1+rawaxis(cfg["extra"],link["x"][1])
    log("AXIS_MOVE",initial=str(x0),vertex=str(x1),change=str(x1-x0),local=str(tau))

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
        stats["time_depth"]=max(stats["time_depth"],badges.pop("time_depth",0))
        dep=badges.pop("depth",0);res=badges.pop("resolution",0);stats["resolution"]=max(stats["resolution"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(first=cfg["first"],last=cfg["last"],stats=dict(stats),bad=sorted(fails),quadrant=nt,limit=cfg["limit"])
    dest=out/"disks.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ENTIRE_CUBIC",**result,examples=sorted(fails)[:8],ranges=sorted(set((p,k,w) for j,p,k,w,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
