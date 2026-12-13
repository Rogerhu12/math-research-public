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
        if not extra and j==3:continue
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
                elif extra==2:
                    z=read("quarters-%d.npz"%l,cfg["subfiles"][l])
                    assert len(z)==5 and not z[0].any() and not z[4].any()
                    L.extend(z[1:4])
                else:
                    cfg["gridtime"]=[]
                    for w in range(4):
                        f=Path("link-%d.npz"%w)
                        co=read(f,cfg["linkfiles"][w])
                        with np.load(f,allow_pickle=False) as dat:
                            assert int(dat["w"])==w
                            t=dat["t"]
                            assert t[0]==0 and t[-1]==1 and np.min(np.diff(t))>0.
                            assert len(t)==len(co)
                            cfg["gridtime"].append([exact(x) for x in t])
                        if w:
                            assert np.array_equal(L[-1],co[0])
                            L.extend(co[1:])
                        else:
                            size=operators(knots,m,True)[0].shape[1]
                            assert np.array_equal(u["level3"][size:size+len(co[0])],co[0])
                            L.extend(co)
                    assert not L[-1].any()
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
void divide(const I* p,I* l,I* r,int n,int s){
 I y[11];
 for(int i=0;i<n;i++)y[i]=p[s*i];
 for(int j=0;j<n;j++){
  l[s*j]=y[0];r[s*(n-1-j)]=y[n-j-1];
  for(int k=0;k<n-j-1;k++)y[k]=(y[k]+y[k+1])*.5;
 }
}

struct Sym{double a,b,c;};
struct B{I a,b,c;};
inline double mid(I x){return .5*(x.l+x.h);}
#include <vector>
constexpr int steps=43,size=33*(1+steps*3);
inline B mean(B x,B y){return {(x.a+y.a)*.5,(x.b+y.b)*.5,(x.c+y.c)*.5};}
struct Block{
  I eps;
  B W,T,S;
  double a,b,c,u,q,z;
  Sym Y{0.,0.,0.};
  double radius=0.;
  Sym target{0.,0.,0.};
  int who=-1;
  int arc;
  long long* count;
  Sym local(const B& v)const{
    double d=mid(v.a)/a,e=(mid(v.b)/u-d*q)/z,f=(mid(v.c)-q*(d*q+2*e*z))/(z*z);
    return {(d+f)*.5,(d-f)*.5,e};
  }
  void move(Sym V,double margin){
    double t=Y.a-V.a,s=Y.b-V.b,w=Y.c-V.c;
    double d=std::hypot(s,w);
    double hi=t+d,lo=t-d;
    double l=margin;
    auto clip=[&](double a){return max(-l,min(l,a));};
    double A=clip(hi),D=clip(lo);
    double f=d<1.e-30?0.:(A-D)*.5/d;
    Y={V.a+.5*(A+D),V.b+f*s,V.c+f*w};
  }
  bool both(B v)const{
     B D{v.a-T.a,v.b-T.b,v.c-T.c};
     return pos(S.a-D.a,S.b-D.b,S.c-D.c)&&pos(S.a+D.a,S.b+D.b,S.c+D.c);
  }
  inline void record(B v){
    auto x=local(v);
    double p=std::abs(x.a-Y.a)+std::hypot(x.b-Y.b,x.c-Y.c);
    if(p>radius){radius=p;target=x;who=arc;}
  }
  bool continuous(const B* p,int level){
     bool L=both(p[0]),R=both(p[2]);
     if(!L||!R){if(!L)record(p[0]);if(!R)record(p[2]);return false;}
     int j=1;
     while(j<2&&both(p[j]))j++;
     if(j==2){count[2]=max(count[2],(long long)level);return true;}
     if(level>=9){record(p[j]);return false;}
     B f[3],g[3],temp[3];
     for(int k=0;k<3;k++)temp[k]=p[k];
     for(int k=0;k<3;k++){
       f[k]=temp[0];g[2-k]=temp[2-k];
       for(int i=0;i<2-k;i++)temp[i]=mean(temp[i],temp[i+1]);
     }
     return continuous(f,level+1)&&continuous(g,level+1);
  }
  bool verify(const I* v,int j,I old){
    auto read=[&](int i)->B{const I* p=v+i*33+j;return {p[0],p[11],p[22]};};
    W=read(0);a=mid(W.a);b=mid(W.b);c=mid(W.c);
    if(a<=0.||c<=0.||a*c<=b*b||!pos(W.a,W.b,W.c))return false;
    u=std::sqrt(a);q=b/u;z=std::sqrt(c-q*q);
    B H[steps][3];
    for(int k=0;k<steps;k++)for(int j=0;j<3;j++)H[k][j]=read(1+3*k+j);
    Y={0.,0.,0.};
    for(int trial=0;trial<1;trial++){
       double d=Y.a+Y.b,f=Y.a-Y.b;
       T={d*a,(q*d+z*Y.c)*u,q*(q*d+2*z*Y.c)+z*z*f};
       S={eps*(W.a+T.a),eps*(W.b+T.b),eps*(W.c+T.c)};
       I k=eps-old,l=eps+1.,r=eps-1.;
       bool small=pos(k*W.a+l*T.a,k*W.b+l*T.b,k*W.c+l*T.c)
                  &&pos(k*W.a+r*T.a,k*W.b+r*T.b,k*W.c+r*T.c);
       radius=-1.;who=-1;
       bool ok=true;
       for(arc=0;arc<steps;arc++)if(!continuous(H[arc],0))ok=false;
       if(ok&&small){count[3]=max(count[3],(long long)trial);return true;}
       if(!ok&&who>=0)move(target,eps.l*(trial<3?.925:(trial<13?.982:.9985)));
       move({0.,0.,0.},(eps.l-old.h)*(trial<7?.946:(trial<19?.987:.9987)));
       if(trial>=5&&radius<eps.l*.925&&small&&who>=0)break;
    }
    return false;
  }
};
int radial(const I* p,I eps,I old,int depth,int stop,long long* ct){
  Block b;b.eps=eps;b.count=ct;
  int bad=-1;
  for(int j:{0,10,5,2,7,1,9,4,6,8,3})if(!b.verify(p,j,old)){bad=j;break;}
  if(bad<0){++ct[0];ct[1]=max(ct[1],(long long)depth);return 0;}
  if(depth>=stop||bad==0||bad==10){ct[4]=b.who;ct[5]=bad;return 1;}
  std::vector<I> m(size*2);
  for(int i=0;i<size;i+=11)divide(p+i,m.data()+i,m.data()+size+i,11,1);
  return radial(m.data(),eps,old,depth+1,stop,ct)||radial(m.data()+size,eps,old,depth+1,stop,ct);
}
extern "C" int enclose(const double* ptr,const double* eps,int stop,long long* ct){
    std::vector<I> v(size);
    for(int i=0;i<size;i++){
       assert(std::isfinite(ptr[2*i])&&std::isfinite(ptr[2*i+1])&&ptr[2*i]<=ptr[2*i+1]);
       v[i]=I(ptr[2*i],ptr[2*i+1]);
    }
    return radial(v.data(),I(eps[0],eps[1]),I(eps[2],eps[3]),0,stop,ct);
}
'''
import ctypes,subprocess
def kernel():
    Path("guard.cpp").write_text(csrc)
    subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-fno-fast-math","-ffp-contract=off","guard.cpp","-o","guard.so"],check=True)
    f=ctypes.CDLL("./guard.so").enclose
    ptr=ctypes.c_void_p
    f.argtypes=[ptr,ptr,ctypes.c_int,ptr]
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

def uniform(v):
    assert 1<=len(v)<=11
    while len(v)<11:v=elevate(v)
    return v
def prepare():
    global enclose
    enclose=kernel()
def metric(F):
    U,V=F[3:6],F[6:9]
    return [dots(U,U),dots(U,V),dots(V,V)]
def lincomb(X,Y,D,t):
    return [[(1-t)*x+t*y+d for x,y,d in zip(r,s,w)] for r,s,w in zip(X,Y,D)]
def gram(P,Q,W,G,H):
    # Middle Bernstein coefficient of affine-time Gram.
    delta=[zipsub(b,a) for a,b in zip(P,Q)]
    q=metric(delta)
    a=[zipsub(b,c) for b,c in zip(G,W)]
    b=[zipsub(d,c) for d,c in zip(H,W)]
    mid=[[(u+v-w)*(one/2) for u,v,w in zip(x,y,z)] for x,y,z in zip(a,b,q)]
    return a+mid+b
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
def push_vertex(j,k,node,end,choice):
    # Unitless spatial controls, before the common scale.
    i=[32,41].index(node)
    mid=[4,12][i]
    assert mid-2<=j<mid+2
    w=cfg["bumps"][choice]
    r=w["knots"]
    assert r[0]<=k<r[-1]
    l=max(a for a in range(4) if r[a]<=k)
    times=[A(-3),A(-2),A(-1)]+[cfg["mesh"][h] for h in r]+[one,2*one,3*one]
    d=cfg["mesh"][k];b=cfg["mesh"][k+1]
    U=[A(2*a+1)/12 for a in range(6)]
    L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
    Y=L*Matrix([[basis3(d+(b-d)*v,times,l)[3]] for v in U])
    s=Poly([A(j-mid)+one/2,one/2])
    if j<mid:s=-s
    weight=(Poly([A(2)])-s)**3
    if j in (mid-1,mid):weight=weight-4*(Poly([one])-s)**3
    weight=weight*(A(str(w["amp"][i]))/6)
    field={}
    for a,n in enumerate(cfg["directions"][i]):
        for p in range(6):
            q=weight*(Y[p,0]*A(str(n)))
            field[k*18+6*a+p]=[q[m] for m in range(4)]
    m=make_field(field_rows(field,k),k,cfg,False,False)[0]
    return [zipadd(r,x) for r,x in zip(end,m)]
def field_rows(field,k):
    data=[None]*(k*18)
    return data+[field[k*18+a] for a in range(18)]
def jets(B,k,compute=False):
    U=cfg['mesh'];dv=U[k+1]-U[k]
    X=[[Poly(r) for r in B[18*k+6*i:18*k+6*(i+1)]] for i in range(3)]
    for row in X:
        for f in row:
            assert abs(f(unit))<A("1e14") and abs(f.derivative()(unit))<A("1e14") and abs(f.derivative().derivative()(unit))<A("1e14")
    F=[[zero]]*3+[[t*(one/cfg['L']) for t in grad(x,dv)] for x in X]
    for f in X:
        d=[p.derivative()*(one/(cfg["h"]*cfg["C"])) for p in f]
        if k==len(U)-2:d=down(d,dv)
        F.append(d)
    return F,metric(F) if compute else None
def metric(F):
    U,V=F[3:6],F[6:9]
    return [dots(U,U),dots(U,V),dots(V,V)]
def radial_rules(n):
    # Degree-ten Bernstein subdivision matrices from collocation.
    def B(x):return [comb(10,i)*x**i*(one-x)**(10-i) for i in range(11)]
    vals=[A(2*i+1)/22 for i in range(11)]
    inverse=Matrix([B(x) for x in vals]).inv()
    transform=[inverse*Matrix([B((x+i)/n) for x in vals]) for i in range(n)]
    T=Matrix([r for M in transform for r in M.tolist()])
    H=Matrix([[one/11]*11])
    K=Matrix([[(one-(A(i)+A(k+1)/12)/n)/11 for k in range(11)] for i in range(n)])
    rules=[[],[]]
    for i,M in enumerate(transform):
        rules[0].append((H*M).tolist()[0])
        rules[1].append((Matrix([K.tolist()[i]])*M).tolist()[0])
    return T,rules
def extrema(Y):
    a=Y[0]
    for x in Y[1:]:a=a.union(x)
    return a
def integrate(data,k,j,mid_only=False):
    d=cfg['mesh'];span=d[k+1]-d[k]
    last=k==len(d)-2
    assert span>A('1e-10') and cfg['h']>A('1e-5')
    n=cfg['subdiv']
    w=cfg["full_area"]*span*(span if last else one)/n
    H=[uniform(r) for r in data[:3]]
    T=transform*Matrix([[H[k0][j0](unit) for k0 in range(3)] for j0 in range(11)])
    Z=T.tolist()
    center=zero;deviation=zero
    mats=[]
    for ix in range(n):
        a,b,c=[extrema(z) for z in zip(*Z[ix*11:ix*11+11])]
        det=a*c-b*b
        assert a>A('1e-12') and det>A('1e-18') and a+c<A('1e8'),(j,k,ix,a,b,c)
        aa=a.mid();bb=b.mid();cc=c.mid()
        root=(aa*cc-bb*bb).sqrt()
        mats.append([cc/(2*root),-bb/root,aa/(2*root)])
        e=abs(a*cc-c*aa).upper()**2+4*abs(cc*b-bb*c).upper()*abs(aa*b-bb*a).upper()
        weight=w*(one-(A(ix)+one/2)/n if last else one)
        center+=weight*det.sqrt()
        deviation+=weight*e.sqrt()/(2*root)
    if mid_only:return center,deviation,[]
    alpha=(Matrix([list(row) for row in zip(*mats)])*Matrix(weights[int(last)])).tolist()
    out=[]
    for idx in range(3,len(data),3):
        # The frequency remainder in a Taylor coefficient may depend
        # on angle. Integrating over both half intervals separately
        # preserves the sign of every monomial.
        z=zero
        for comp,row in enumerate(data[idx:idx+3]):
            P=Poly([zero])
            for f,coeff0 in zip(uniform(row),alpha[comp]):
                P+=f*coeff0
            Q=P.integral()
            z+=Q(one)-Q(-one)
        out.append(z*(w/2))
    return center,deviation,out
def pack(total,center,deviation,section):
    return [str(a) for a in [center,deviation]+total]
def gather(out,jobs_out,children,n,nt):
    seen=set()
    rows=[zero]*(n+2)
    cells=0
    for _ in children:
        i,stats,value=jobs_out.get(timeout=20400)
        if stats is None:
            for p in children:p.terminate()
            raise ValueError("angular domain")
        assert i not in seen and len(value)==n+2
        seen.add(i);cells+=stats['cells']
        rows=[x+A(z) for x,z in zip(rows,value)]
    for p in children:p.join();assert p.exitcode==0
    assert len(seen)==4 and cells==(len(cfg['mesh'])-1)*nt
    center,deviation,*controls=rows
    assert center>0
    if not n:
        assert center>A("1") and center<A("35")
        f=out/"middle.json"
        f.write_text(json.dumps(dict(center=str(center),deviation=str(deviation),cells=cells)))
        log("MIDDLE_AREA",center=str(center),deviation=str(deviation),cells=cells,sha=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
        return
    eps=A(cfg['certified'])/1000000
    loss=eps*deviation+center*eps**2/(2*(one-eps))
    width=cfg['degree']+1
    def high(v):return max(float(x.upper()) for x in v)
    def low(v):return min(float(x.lower()) for x in v)
    top=max(range(n),key=lambda i:float(controls[i].upper()))
    bot=min(range(n),key=lambda i:float(controls[i].lower()))
    first=controls[0]
    data0=dict(center=str(center),deviation=str(deviation),all=[str(x) for x in controls],loss=str(loss),cells=cells)
    target=out/"integrated.json";target.write_text(json.dumps(data0,sort_keys=True))
    def bounds0(v):
        x=max(v,key=lambda p:float(p.upper()));y=min(v,key=lambda p:float(p.lower()))
        return [str(y.lower()-loss),str(x.upper()+loss)]
    budget=[A(k)/1000000 for k in cfg['budgets']]
    proof_cent=[all(t+loss<p*center for t in controls) for p in budget]
    proof_first=[all((t+loss)-(first-loss)<p*(center+first-loss) for t in controls) for p in budget]
    log("INTEGRATED",center=str(center),deviation=str(deviation),loss=str(loss),first=str(first),maximum=str(controls[top]),minimum=str(controls[bot]),last=str(controls[-1]),high=top,low=bot,volume=cells,n=n,ppm_cent=proof_cent,ppm_first=proof_first,sha=hashlib.sha256(target.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)

def process(section,angles_left,angles_right):
    stats=Counter();fails=[]
    left=cfg["quadrant"]*cfg["region"][0]//(2*cfg["region"][1]) if False else cfg["quadrant"]*cfg["region"][0]//cfg["region"][1]
    right=cfg["quadrant"]*(cfg["region"][0]+1)//(2*cfg["region"][1]) if False else cfg["quadrant"]*(cfg["region"][0]+1)//cfg["region"][1]
    total=[zero]*129;center=zero;dev=zero
    log('DOMAIN',section=section,left=left,right=right)
    d=cfg["mesh"]
    ids=cfg["ids"][1:]+[18]
    active=list(range(cfg["first"],cfg["last"]))
    needed=set([18]+sum([cfg['pairs'][i] for i in active],[]))
    for j in range(left+section,right,4):
        def fields(M,compute=True):
            return [jets(M,k,compute) for k in range(len(d)-1)]
        posed={i:fields(full_panel(p,j)) for p,i in enumerate(ids) if i in needed}
        U,V=[fields(M,False) for M in panels(j,0,ports,2)]
        aux=[fields(M,False) for M in panels(j,0,shorts,3)]
        verts=[fields(M,False) for M in panels(j,0,lines,len(lines[1]))]
        for k in range(len(d)-1):
            X,g=posed[0][k];Y,h=posed[2][k];W=posed[18][k][1]
            A0=U[k][0];B0=V[k][0]
            first=X
            counter=0
            start=lincomb(X,Y,verts[0][k][0],zero)
            mat=metric(start)
            data=W[:]
            for w in range(4):
                finish=Y if w==3 else combine(X,Y,A0,B0,aux[w][k][0],A(w+1)/4)
                for t in cfg['gridtime'][w][1:]:
                    counter+=1
                    end=lincomb(first,finish,verts[counter][k][0],t)
                    if 13<=k<17 and (counter==32 and 2<=j<6 or counter==41 and 10<=j<14):
                        end=push_vertex(j,k,counter,end,0)
                    tensor=metric(end)
                    data+=gram(start,end,W,mat,tensor)
                    start,mat=end,tensor
                first=finish
            assert len(verts)==counter+1==44
            base,err,v=integrate(data,k,j)
            assert len(v)==len(total)
            total=[a+b for a,b in zip(total,v)]
            center+=base;dev+=err
            stats["cells"]+=1
        if (j-left)%20==section:log("PROGRESS",j=j,center=str(center),dev=str(dev),cells=stats["cells"],seconds=time.monotonic()-begin)
    jobs_out.put((section,stats,pack(total,center,dev,section)))
def watched(*args):
    try:process(*args)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((args[0],None,None))
        raise
def main():
    global transform,weights
    global bounds,cfg,coeff,models,waist_k,jobs_out,begin,layers,ports,shorts,lines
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
    lines=local_coefficients(cfg,scale,3)
    layers.append(lines)
    dx+=axis_increment(0,0);dy+=axis_increment(0,1)
    layers.pop()
    log("PATCH_WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)
    assert dx-dy>cfg["radius"]*3/5
    bounds=[native_data([A(v)/1000000,zero]) for v in cfg["ppm"]]
    assert nt==240 and cfg["first"]==0 and cfg["last"]==1
    cfg["full_area"]=8*2*cfg["h"]*L*C*scale**2
    assert one/2<scale<2 and one/2<L<4 and one/2<C<4
    transform,weights=radial_rules(cfg["subdiv"])
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=watched,args=(k,k*nt//4,(k+1)*nt//4))
        z.start();children.append(z)
    p0,n0=cfg["region"];count=nt//1
    gather(out,jobs_out,children,129,(p0+1)*count//n0-p0*count//n0)
if __name__=="__main__":main()
