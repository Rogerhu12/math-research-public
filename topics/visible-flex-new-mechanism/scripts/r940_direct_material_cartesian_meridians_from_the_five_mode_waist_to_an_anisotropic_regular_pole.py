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
def local_coefficients(cfg,scale,targets):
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
        for disk in cfg["ids"]:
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
            needed=range(m)
            objects.append({q:Matrix([row[q:q+4] for row in flat]) for q in needed})
        assert len(v)==p
        layers.append((m,objects[1:]+objects[:1]))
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
constexpr int ncol=22,maxrow=26;
struct D {I edge,R,limit; int last,initial;};
int check(const D& d,const I *B){
 I a[3]={B[22],B[23],B[24]};
 if(a[0].l<=0)return 2;
 I det=a[0]*a[2]-a[1]*a[1];
 if(det.l<=0)return 2;
 I area=rt(det);
 V U{B[3],B[4],B[5]},W{B[6],B[7],B[8]};
 V N=cross(W,U);
 I x=B[0],y=B[1],l=N.x,m=N.y,z=U.z;
 if(d.last){
  x=B[18];y=B[19];z=B[20];
  l=W.y*z-B[21]*U.y;m=B[21]*U.x-W.x*z;
 }
 if(d.initial&&(d.limit-B[25]).l<=0)return 6;
 if(z.l<=0)return 3;
 if((area*(x*l+y*m)-d.R*(l*l+m*m)).l<=0)return 4;
 I p=dot(N,{B[9],B[10],B[11]})*d.R;
 I q=dot(N,{B[12],B[13],B[14]})*d.R;
 if(!d.last)q=q*reciprocal(d.edge);
 I r=dot(N,{B[15],B[16],B[17]})*d.R;
 for(double s:{-1.,1.})if(!pos(area*a[0]+s*p,area*a[1]+s*q,area*a[2]+s*r))return 5;
 return 0;
}
void divide(const I* p,I* l,I* r,int n,int s){
 I y[11];
 for(int i=0;i<n;i++)y[i]=p[s*i];
 for(int j=0;j<n;j++){
  l[s*j]=y[0];r[s*(n-1-j)]=y[n-j-1];
  for(int k=0;k<n-j-1;k++)y[k]=(y[k]+y[k+1])*.5;
 }
}
int radial(const int* sizes,int last,const I* data,I lo,I hi,I eps,I R,int depth,int stop,long long* count){
 I v[maxrow];int offset=0;
 for(int j=0;j<maxrow;j++){
   I z=data[offset++];
   for(int i=1;i<sizes[j];i++)z=unite(z,data[offset++]);
   v[j]=z;
 }
 int f=check({unite(lo,hi),R,eps,last%2,last/2},v);
 if(!f){++count[0];count[1]=max(count[1],(long long)depth);return 0;}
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

def certify(B,k,left,right,stats,id):
    a=1-cfg["mesh"][k];b=1-cfg["mesh"][k+1]
    last=k==len(cfg["mesh"])-2
    F,G=make_field(B,k,cfg,last)
    rows=F+[[Poly([zero])]]*(22-len(F))+G+([dots(F[:3],F[:3])] if id==0 else [[Poly([zero])]])
    sizes=np.asarray([len(v) for v in rows],dtype=np.int32)
    assert len(sizes)==26 and min(sizes)>0 and max(sizes)<=11
    # b < a. Left Bernstein block corresponds to larger 1-v.
    assert b<a
    aux=native_data([a,b,cfg["radius"]**2,cfg["R1"]])
    flat=[v for t in rows for v in t]
    def test(l,r,lev):
        interval=l.union(r)
        data=native_data(q(interval) for q in flat)
        ct=np.zeros(2,dtype=np.int64)
        reason=enclose(sizes.ctypes.data,int(last)+2*int(id==0),data.ctypes.data,aux.ctypes.data,min(16,5+lev),ct.ctypes.data)
        if not reason:
            stats["checked"]+=int(ct[0])
            stats["angle"]=max(stats["angle"],lev)
            stats["radial"]=max(stats["radial"],int(ct[1]))
            return None
        if lev==cfg["maxdepth"]:return [id,reason,float(l),float(r)]
        m=(l+r)/2
        return test(l,m,lev+1) or test(m,r,lev+1)
    return test(left,right,0)

def displace(D,j,left):
    # Reconstruct the exact dyadic solution, multiplied by 10^-9 in the pivot units.
    nt=cfg["quadrant"];N=cfg["resolution"]
    v=Poly([A(N*(2*j+1))/(2*nt),A(N)/(2*nt)])
    l=max(i for i,u in enumerate(az) if u<=left)
    W=basis3(v,[A(az[0]+152*(i-3)) for i in range(len(az)+6)],l)
    s=[A(str(i)) for i in rad]
    t=[s[0]+(s[1]-s[0])*j for j in (-3,-2,-1)]+s+[s[-1]+(s[-1]-s[-2])*j for j in (1,2,3)]
    u=[A(2*i+1)/12 for i in range(6)]
    H=Matrix([[comb(5,i)*z**i*(1-z)**(5-i) for i in range(6)] for z in u]).inv()
    for k in range(k0,k1):
        a=cfg["mesh"][k];b=cfg["mesh"][k+1]
        h=max(i for i,u0 in enumerate(rad) if u0<=cfg["fine"][k])
        assert rad[h+1]>=cfg["fine"][k+1] and az[l+1]>left
        Z=[basis3(a+(b-a)*w,t,h) for w in u]
        R=H*Matrix([[q.get(i,zero) for i in range(h,h+4)] for q in Z])
        for g in range(5):
            for c in range(3):
                x=Matrix([[exact(candidate[i-3,r-3,g,c])/1000000000 if 3<=i<len(rad)-1 and 3<=r<len(az)-1 else zero for r in range(l,l+4)] for i in range(h,h+4)])
                T=R*x*Matrix([[W[r][i] for i in range(4)] for r in range(l,l+4)])
                for i,row in enumerate(T.tolist()):
                    for z,d in enumerate(row):D[g][18*k+6*c+i][z]+=d

def scan(worker):
    N=cfg["resolution"];nt=cfg["quadrant"]
    stats=Counter();failed=[]
    # Five disks on the first half-quadrant.
    assert not nt%2 and all(N%m==0 for m in [nt]+[w[0] for w in layers])
    angles=sorted(set(i*N//m for m in [nt]+[w[0] for w in layers] for i in range(m+1) if 2*i<=m))
    for l in range(worker,len(angles)-1,4):
        a,b=angles[l:l+2]
        j=a*nt//N
        assert a*nt>=j*N and b*nt<=(j+1)*N
        for m,C in layers:
            assert (a*m//N)==((b-1)*m//N)
        t0=2*A(a)*nt/N-(2*j+1)
        t1=2*A(b)*nt/N-(2*j+1)
        D=[full_panel(p,j,a) for p in [2,0,1]]+[reflected(full_panel(p,nt-1-j,N-b)) for p in [0,1]]
        if az[0]<=a<az[-1]:
            assert b<=az[-1]
            displace(D,j,a)
        for i,B in enumerate(D):
            for k in range(len(cfg["mesh"])-1):
                why=certify(B,k,t0,t1,stats,[2,0,1,0,1][i])
                if why:
                    failed.append([a,b,k,i]+why)
                    stats["bad"+str(why[1])]+=1
                    if len(failed)<5:log("MISSED",worker=worker,j=j,location=failed[-1])
                stats["panels"]+=1
        stats["cells"]+=1
        if l%80==worker:log("TRACE",w=worker,stats=stats,unresolved=len(failed),seconds=time.monotonic()-begin)
        if len(failed)>cfg["maxbad"]:break
    jobs_out.put((worker,dict(stats),failed,len(angles)-1))
def watched(worker):
    try:scan(worker)
    except BaseException:
        import traceback
        traceback.print_exc()
        jobs_out.put((worker,None,[],0))
        raise
def analyze(parameters,targets,out):
    global jobs_out,enclose,bounds
    global cfg,coeff,models,waist_k,begin,layers,k0,k1,rad,az,candidate
    rad=parameters["rad"];az=parameters["az"]
    assert all(b-a==152 for a,b in zip(az,az[1:]))
    assert hashlib.sha256(Path("annulus/island.npy").read_bytes()).hexdigest()==parameters["island"]
    candidate=np.load("annulus/island.npy",allow_pickle=False)
    cfg=parameters
    p=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    raw=np.load(p,allow_pickle=False)
    V,waist_k,K,n=bycontrol(cfg,raw)
    L=cfg["L"]=A(str(cfg["length"]));C=cfg["C"]=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=sorted(set(cfg["knots"]+rad+sum([s["add"] for s in cfg["corrections"]],[])))
    cfg["mesh"]=[A(str(z)) for z in cfg["fine"]]
    k0=cfg["fine"].index(rad[0]);k1=cfg["fine"].index(rad[-1])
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
    allfields=local_coefficients(cfg,scale,targets)
    records=[]
    layers=allfields
    enclose=kernel()
    bounds=[native_data([A(str(z))]) for z in cfg["limits"]]
    import multiprocessing as mp
    log("TABLE",x=str(scale*(dx+axis_increment(0,0))),y=str(scale*(dy+axis_increment(0,1))),Nr=len(cfg["mesh"])-1,initial=str(scale*(dx+axis_increment(0,0)-dy-axis_increment(0,1))),
        seconds=time.monotonic()-begin)
    jobs_out=mp.get_context("fork").Queue()
    children=[]
    for k in range(4):
        z=mp.get_context("fork").Process(target=watched,args=(k,))
        z.start();children.append(z)
    stats=Counter();missing=[];seen=set()
    for _ in children:
        w,c,d,num=jobs_out.get(timeout=18300)
        if c is None:
            for h in children:h.terminate()
            raise ValueError("subdomain")
        assert w not in seen
        seen.add(w)
        for key in ["radial","angle"]:stats[key]=max(stats[key],c.pop(key,0))
        stats.update(c);missing.extend(d)
    for h in children:
        h.join();assert h.exitcode==0
    assert len(seen)==4
    path=out/"tube.json"
    path.write_text(json.dumps(dict(missing=sorted(missing),totals=dict(stats)),sort_keys=True))
    log("REPORT",cells=num,stats=stats,miss=len(missing),examples=sorted(missing)[:8],
        sha=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    analyze(cfg,{},out)
