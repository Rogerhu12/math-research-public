"""Enclose the actual degree-eighteen positions and degree-thirty-six metric on every real time and material label."""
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
    V=[]
    for i in range(9):
        angle=a[key:key+m];key+=m
        h,b=a[key:key+2];key+=2
        V.append(form(angle,h,b,a[key:key+p*3*M].reshape(p,3,M)))
        key+=p*3*M
    assert key==len(a) and cfg["ids"]==[18,*range(9)]
    return V+[center],shared,K,m
def split(a):
    L=[];R=[]
    while a:
        L.append(a[0]);R.append(a[-1]);a=[(x+y)/2 for x,y in zip(a,a[1:])]
    return L,R[::-1]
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
 if(depth>=8)return f;
 T b,c;
 for(int j=0;j<ncol;j++)divide(&t.f[(0)*ncol+(j)],&b.f[j],&c.f[j],4,ncol);
 for(int j=0;j<3;j++)divide(&t.g[(0)*3+(j)],&b.g[j],&c.g[j],7,3);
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

// The input rows are the time interpolation coefficients at the
// original 19 positions and the 37 residual samples, respectively.
// Remflag: last row of each DCT block is a scalar remainder weight.
void temporal(const I* mat,const I* data,int n,int l,int m,I* result) {
 for (int i=0;i<l;i++) {
    I z(0.);
    for(int j=0;j<m;j++) {
       I a=mat[i*m+j];
       for(int k=0;k<n;k++) {
          int h=i*n+k;
          result[h]=result[h]+a*data[j*n+k];
       }
    }
 }
}
// active holds the mask of the remaining time intervals.
extern "C" int timed(int* sizes,int last,I* data,I* aux,int stop,long long* count,I* mats,int* active,int nt){
 int n=0,m=0;
 for(int j=0;j<22;j++)n+=sizes[j];
 for(int j=88;j<91;j++)m+=sizes[j];
 assert(n>0&&m>0&&n<=22*11&&m<=33);
 const int step=4*19+7*37;
 int failed=0;
 for(int t=0;t<nt;t++){
   if(!active[t])continue;
   I values[maxrow*11];
   const I* p=mats+t*step;
   temporal(p,data,n,4,19,values);
   for(int j=0;j<m;j++)values[4*n+j]=data[n*19+j];
   temporal(p+4*19,data+19*n+m,m,7,37,values+4*n+m);
   long long local[3]={0,0,0};
   int error=enclose(sizes,last,values,aux,stop,local);
   if(error){active[t]=error;failed++;continue;}
   active[t]=0;
   count[0]+=local[0];count[1]=max(count[1],local[1]);count[2]=max(count[2],local[2]);
 }
 return failed;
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
from math import factorial
def DCT(n):
    def w(i):return one/2 if i in (0,n) else one
    return Matrix([[2*w(i)*w(j)*(pi*(i*j)/n).cos()/n for j in range(n+1)] for i in range(n+1)])
def temporal(n,m,slices):
    # For cos(k theta) over each half-width h use interpolation at the
    # m roots of T_m.  The remainder is <= 2^(1-m)*(k*h)^m/m!.
    T=DCT(n)
    x=[((pi*(2*i+1)/(2*m)).cos()+1)/2 for i in range(m)]
    L=Matrix([[comb(m-1,j)*t**j*(1-t)**(m-1-j) for j in range(m)] for t in x]).inv()
    h=pi/(4*slices)
    rem=Matrix([[unit*(k*h)**m/(2**(m-1)*factorial(m)) for k in range(n+1)] for i in range(m)])
    rows=[]
    for p in range(slices):
        values=Matrix([[((p+t)*2*h*k).cos() for k in range(n+1)] for t in x])
        rows.append(((L*values+rem)*T).tolist())
    return rows
def init_time(raw):
    global projection,subsample,engine
    p=cfg["time_count"]
    U=temporal(18,4,p)
    G=temporal(36,7,p)
    projection=native_data(z for i in range(p) for row in U[i]+G[i] for z in row)
    subsample=Matrix([[(pi*i*j/36).cos() for j in range(19)] for i in range(1,36,2)])*DCT(18)
    for rows in U:
        for row in rows:
            assert sum(z*u[cfg["waist"]] for z,u in zip(row,raw))>cfg["R1"]
    kernel()
    ptr=ctypes.c_void_p
    engine=ctypes.CDLL("./guard.so").timed
    engine.argtypes=[ptr,ctypes.c_int,ptr,ptr,ctypes.c_int,ptr,ptr,ptr,ctypes.c_int]
    engine.restype=ctypes.c_int
def watch(F,W,H,k,stats):
    d=cfg["mesh"]
    last=k+2==len(d)
    a=one-d[k];b=one-d[k+1]
    empty=[Poly([zero])]
    q=[1]*(22-len(F[0]))
    nums=list(map(len,F[0]))+q
    grams=list(map(len,W))
    sizes=np.array(nums*4+grams*8,dtype=np.int32)
    rows=[r for f in F for r in f+[empty]*len(q)]+W+[r for t in H for r in t]
    check=list(map(len,rows))
    assert check==nums*19+grams*38
    aux=native_data([a,b,cfg["eps"],cfg["R1"]])
    nt=cfg["time_count"]
    def evaluate(left,right,depth,mask):
        interval=left.union(right)
        data=native_data(p(interval) for arr in rows for p in arr)
        local=np.zeros(3,dtype=np.int64)
        m=engine(sizes.ctypes.data,int(last),data.ctypes.data,aux.ctypes.data,min(13,6+depth),local.ctypes.data,projection.ctypes.data,mask.ctypes.data,nt)
        stats["ok"]+=int(local[0]);stats["time_depth"]=max(stats["time_depth"],int(local[1]))
        stats["depth"]=max(stats["depth"],int(local[2]));stats["angular"]=max(stats["angular"],depth)
        if not m:return []
        if depth>=cfg["max_angle"]:
            j=int(np.flatnonzero(mask)[0]);err=int(mask[j])
            stats["fail_"+str(err)]+=1
            return [float(left),float(right),j,err]
        mid=(left+right)/2
        return evaluate(left,mid,depth+1,mask.copy()) or evaluate(mid,right,depth+1,mask.copy())
    return evaluate(-one,one,0,np.ones(nt,dtype=np.int32))
def radius(F,k,stats):
    lim=cfg["radius"]**2
    p=dots(F[:3],F[:3])
    def test(row,level):
        if all(q<lim for q in row):return True
        if level==11:return False
        a,b=split(row)
        return test(a,level+1) and test(b,level+1)
    def cover(l,r,depth):
        if test([v(l.union(r)) for v in p],0):return True
        if depth==9:return False
        m=(l+r)/2
        return cover(l,m,depth+1) and cover(m,r,depth+1)
    assert cover(-one,one,0)
    stats["radius"]+=1

def process(section,angles_left,angles_right):
    stats=Counter();fails=[];d=cfg["mesh"]
    f=A(str(cfg["fraction"]))
    weights=[f*(one/2 if j in (0,18) else one)/18+(1-f if j==9 else zero) for j in range(19)]
    for j in range(section,cfg['quadrant'],4):
        original=[(C*model[1][j]).tolist() for C,model in zip(coeff,models)]
        flat=Matrix([[u for row in t for u in row] for t in original])
        side=(subsample*flat).tolist()
        width=cfg["order"]+1
        side=[[u[k:k+width] for k in range(0,len(u),width)] for u in side]
        for k in range(len(d)-1):
            F=[];G=[]
            for i in range(37):
                X,g=make_field(side[i//2] if i%2 else original[i//2],k,cfg,k+2==len(d))
                if i%2==0:F.append(X)
                G.append(g)
            W=[[sum(w*g[l][r] for w,g in zip(weights,G[::2])) for r in range(len(G[0][l]))] for l in range(3)]
            H=[[zipsub(p,q) for p,q in zip(g,W)] for g in G]
            radius(F[0],k,stats)
            why=watch(F,W,H,k,stats)
            if why:
                fails.append([j,k]+why)
                if len(fails)<=2:log("UNCERTAIN",section=section,example=fails[-1])
            if len(fails)>cfg["stop_after"]:break
        if k==len(d)-2:stats["angles"]+=1
        if j%16==section:log("TRACK",j=j,statistics=stats,seconds=time.monotonic()-begin)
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
    global cfg,coeff,models,waist_k,jobs_out,begin,M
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

    m=9
    nr=cfg["modes"]+1
    rr=0
    count=len(cfg["knots"])-2
    for i in range(m-1,-1,-1):
        r=V[i]
        x,y,z=[r[n+3+j*count*(nr+rr):n+3+j*count*(nr+rr)+nr*count] for j in range(3)]
        head=[q*(-1)**(j+1) for j,q in enumerate(r[:n])]+[r[n],K.log()-r[n+1],zero]
        for W in (y,x,z):
            head.extend([v*(-1)**(j%nr) for j,v in enumerate(W)]+[zero]*(rr*count))
        V.append(head)
    begin=time.monotonic()
    coeff=[bernstein(cfg,v[n:],K) for v in V]
    nt=cfg["quadrant"];D=cfg["order"]
    cfg["h"]=pi/(4*nt)
    models=[angles(zero,v[:n],cfg["top"],2*nt,D,C) for v in V]
    dx=models[0][0][0]
    dy=angles(pi/2,V[0][:n],cfg["top"],2*nt,D,C)[0][1]
    log("WAIST",scale=str(scale),x=str(dx*scale),y=str(dy*scale),gap=str((dx-dy)*scale),spans=len(cfg['mesh'])-1)
    init_time(V)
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
        stats["time_depth"]=max(stats["time_depth"],badges.pop("time_depth",0))
        dep=badges.pop("depth",0);res=badges.pop("angular",0);stats["angular"]=max(stats["angular"],res);stats.update(badges)
        stats["depth"]=max(stats["depth"],dep)
        fails+=why
    for p in children:
        p.join();assert p.exitcode==0
    assert len(seen)==4
    result=dict(stats=dict(stats),bad=sorted(fails),quadrant=nt,limit=cfg["limit"])
    dest=out/"disks.json";dest.write_text(json.dumps(result))
    result.pop("bad")
    log("ENTIRE_COSINE",**result,examples=sorted(fails)[:8],ranges=sorted(set(k for j,k,*u in fails))[:50],sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-begin)
if __name__=="__main__":main()
