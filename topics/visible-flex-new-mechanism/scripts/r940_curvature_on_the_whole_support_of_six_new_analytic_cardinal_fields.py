"""Interval checks of both principal curvatures over the corrected physical quartic motion.
Power coefficients in a rolling angular sector, exact de Casteljau subdivision
with outward-rounded intervals in the three variables.
"""
import static_gram as g
from static_gram import (A,exact,one,zero,pi,unit,ctx,Poly,Matrix,comb,
  bycontrol,bernstein,angles,basis3,operators,full_panel)
from pathlib import Path
from collections import Counter
import hashlib,json,sys,math,time
import numpy as np
import multiprocessing as mp
ctx.prec=184
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=str),flush=True)
def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites




def design(cfg,source,n,m):
 sites=source[-1]
 return dict(knots=sorted(set(cfg['knots'])|set(sites[::n])|{1}),angular=m)




def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']



def reload_midpoints():
 w,v=pin()
 q=Path('principal.npy')
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='05bf3c4f742320d7b9108e1d5da51333f7177b740ec40f97802db4062b9a0b68'
 z=np.load(q,allow_pickle=False)
 return w,v,z

def quarters():
 p=Path("quarters.npy")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='00ccda230d9f7a4e04bb983ac7b1bccb5296a6fc575bdb308e56880ec3c79fbf'
 return np.load(p,allow_pickle=False)

def restore():
 global coarse_trace
 def read(path,sha):
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 a=read('quartic-traces.npz','5d3cbb7fb7b7b0fe1fce11bc70c07f9d9413713f6538901113506911f76920bf')
 b=read('all-intervals.npz','509bd65b161499f8e6cadcf9f44971785a620d3576faea49268d983dfae2ed6a')
 c=read('endpoints.npz','9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650')
 coarse_trace=dict(zip(a['ids'],a['coeff']))
 trace=dict(zip(b['ids'],b['coeff']))
 return trace,{k:c[k] for k in c.files}



def controls(y):
 def num(a):return np.array([A(b) for b in a],dtype=object)
 # Quartic Bernstein coefficients recovered from the actual five nodes.
 U=[A(i)/4 for i in range(5)]
 T=Matrix([[comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)] for u in U])
 B=(T.inv()*Matrix([list(q) for q in y])).tolist()
 return np.asarray(B,dtype=object)

# An interval is stored as midpoint + [-radius,radius], stacked vertically.
# All arithmetic after Arb uses binary64 and an absolute plus relative guard.
NA=480
def box(a):
 m=float(a.mid())
 r=(float(a.rad())+abs(m)*1.e-15+1.e-260)*1.00000001
 assert A(m)-A(r)<a and A(m)+A(r)>a
 return m,r

def boxes(a):
 z=np.asarray(a,dtype=object)
 return np.asarray([box(t) for t in z.ravel()],dtype=float).T.reshape(2,*z.shape)
def pad(x):return (np.abs(x)+1.e-240)*2.e-12
def pack(m,r):
 r=r+pad(m)+pad(r)
 return np.stack((m,r))
def sumiv(A,B):
 return pack(A[0]+B[0],A[1]+B[1]+pad(A[0])+pad(B[0]))
def neg(A):return np.stack((-A[0],A[1]))
def mul(A,B):
 a,b=A;c,d=B
 return pack(a*c,(np.abs(a)+b)*d+b*np.abs(c))
def matmul(A,B):
 a,b=A;c,d=B
 assert a.shape[-1]<=2000
 return pack(a@c,(np.abs(a)+b)@d+b@np.abs(c)+pad(np.abs(a)@np.abs(c)))

import os,ctypes,subprocess
from fractions import Fraction as F
from scipy import sparse as sp
cpp=r'''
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

#include <vector>
inline double mid(I x){return 0.5*(x.l+x.h);}

struct Jet {
 I a[15];
 I& operator[](int j){return a[j];}
 const I& operator[](int j)const{return a[j];}
};
inline I dot(const I* a,const I* b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
inline double absolute(I a){return max(std::abs(a.l),std::abs(a.h));}
inline I length(const I* a,int n){
 I t;
 for(int i=0;i<n;i++){I m(absolute(a[i]));t=t+m*m;}
 return rt(I(t.h));
}
inline bool signs(const I* g,const I* x,I b){
 return pos(g[0]-b*x[0],g[1]-b*x[1],g[2]-b*x[2])
     && pos(g[0]+b*x[0],g[1]+b*x[1],g[2]+b*x[2]);
}
inline void cross3(const I* u,const I* v,I* w){
 for(int i=0;i<3;i++)w[i]=u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3];
}
bool direct(const I* h,I b){
 I n[3];cross3(h,h+3,n);
 I d=dot(n,n);if(d.l<=0)return false;
 I a=rt(d),g[3]={a*dot(h,h),a*dot(h,h+3),a*dot(h+3,h+3)};
 I x[3];for(int r=0;r<3;r++)x[r]=dot(n,h+6+3*r);
 return signs(g,x,b);
}
bool bound(const Jet* d,int m,const I* v,I b){
 // Reference derivative frame, an arbitrary binary64 matrix.
 I L[6],T[6],n[3];
 for(int i=0;i<6;i++){L[i]=I(mid(v[i]));T[i]=v[i]-L[i];}
 const I* A=L;const I* B=L+3;
 I a=dot(A,A),s=dot(A,B),h=dot(B,B);
 I low=I(min(a.l,h.l))-I(absolute(s));
 if(low.l<=0)return false;
 I delta=length(T,6)*reciprocal(rt(low));
 if(delta.h>=1.)return false;
 cross3(A,B,n);I den=dot(n,n);
 if(den.l<=0.)return false;
 I inverse=reciprocal(rt(den));
 for(I& t:n)t=t*inverse;
 I W[3][2],error[3];
 for(int i=0;i<3;i++){
   const I* H=v+6+3*i;
   I t=dot(A,H),u=dot(B,H);
   W[i][0]=I(mid((h*t-s*u)*reciprocal(den)));
   W[i][1]=I(mid((a*u-s*t)*reciprocal(den)));
   I alpha(mid(dot(n,H))),r[3];
   for(int j=0;j<3;j++)r[j]=H[j]-W[i][0]*v[j]-W[i][1]*v[j+3]-alpha*n[j];
   I q=rt(I(2.))*delta*length(r,3)+delta*delta*I(absolute(alpha));
   error[i]=I(-q.h,q.h);
 }
 for(int p=0;p<m;p++){
   const I* U=d[p].a;const I* V=U+3;
   I g[3]={2.*dot(A,U)-a,dot(A,V)+dot(B,U)-s,2.*dot(B,V)-h};
   I xu=dot(n,U),xv=dot(n,V),x[3];
   for(int i=0;i<3;i++)x[i]=dot(n,U+6+3*i)-W[i][0]*xu-W[i][1]*xv+error[i];
   if(!signs(g,x,b))return false;
 }
 return true;
}
bool tree(const Jet* d,int nt,I b,int level,int na,int nr,int nu,long long* cnt){
 int m=nt*32;
 Jet v=d[0];
 for(int p=1;p<m;p++)for(int j=0;j<15;j++)v[j]=unite(v[j],d[p][j]);
 if(direct(v.a,b)||bound(d,m,v.a,b)){
   ++cnt[0];cnt[1]=max(cnt[1],(long long)na);
   cnt[2]=max(cnt[2],(long long)nr);cnt[3]=max(cnt[3],(long long)nu);
   return true;
 }
 if(level>=45)return false;
 // Choose one axis by widths. This choice is outside the proof.
 double span[3]={0.,0.,0.};
 int dim[]={4,8,nt},stride[]={1,4,32};
 for(int k=0;k<3;k++){
  int s=stride[k],n=dim[k];
  for(int i=0;i<m;i++)if((i/s)%n==0){
   for(int j=0;j<15;j++)for(int r=1;r<n;r++){
    double t=std::abs(mid(d[i+s*r][j])-mid(d[i][j]));
    span[k]=max(span[k],j<6?t:.12*t);
   }
  }
 }
 int k=0;for(int i=1;i<3;i++)if(span[i]>span[k])k=i;
 if(span[k]<1e-12)return false;
 int s=stride[k],n=dim[k];
 std::vector<Jet> box(2*m);Jet* l=box.data();Jet* r=l+m;
 for(int i=0;i<m;i++)if((i/s)%n==0){
  for(int j=0;j<15;j++){
   I h[8];for(int t=0;t<n;t++)h[t]=d[i+s*t][j];
   for(int t=0;t<n;t++){
    l[i+s*t][j]=h[0];r[i+s*(n-1-t)][j]=h[n-1-t];
    for(int u=0;u<n-1-t;u++)h[u]=(h[u]+h[u+1])*.5;
   }
  }
 }
 return tree(l,nt,b,level+1,na+(k==0),nr+(k==1),nu+(k==2),cnt)
     && tree(r,nt,b,level+1,na+(k==0),nr+(k==1),nu+(k==2),cnt);
}

inline I load(const double* c){assert(std::isfinite(c[0])&&std::isfinite(c[1])&&c[1]>=0);return expand(c[0]-c[1],c[0]+c[1]);}
struct Frame{
 I a,b,w,ang,L,C,r,r0,dr,invd;
 bool last;
};
struct Patch{
 // Every jet keeps four powers of its own. The two extra position
 // powers enter the angular derivatives before the residual is taken.
 I y[6];
 I tail;
 I sym(I v){double t=absolute(v);return I(-t,t);}
 void fill(I* q,I a,I b,I c,I d,I t,const Frame& f,I k){
   auto val=[&](I x){return ((d*x+c)*x+b)*x+a;};
   auto slope=[&](I x){return (3.*d*x+2.*c)*x+b;};
   I u=val(f.a),v=val(f.b);
   q[0]=(u+t)*k;q[1]=(u+f.w*slope(f.a)+t)*k;
   q[2]=(v-f.w*slope(f.b)+t)*k;q[3]=(v+t)*k;
 }
 void jets(I q[3][4], const Frame& f){
   fill(q[0],y[0],y[1],y[2],y[3],tail+sym(y[4])+sym(y[5]),f,I(1.));
   fill(q[1],y[1],2.*y[2],3.*y[3],4.*y[4],6.*tail+5.*sym(y[5]),f,f.ang);
   fill(q[2],2.*y[2],6.*y[3],12.*y[4],20.*y[5],30.*tail,f,f.ang*f.ang);
 }
};
static I weights[8][8];
extern "C" void prepare(){
 for(int i=0;i<8;i++){
   I a(1.);
   for(int j=0;j<=i;j++){weights[i][j]=a;a=a*(i-j)*reciprocal(I(7-j+(j==7)));}
 }
}
inline void recover(const Frame& f,const double* pos,Jet* d){
 // Layout axis, radial power, angular power, (mid,radius).
 for(int k=0;k<3;k++){
   I P[10][3][4];
   for(int j=0;j<8;j++){
     Patch patch;
     for(I& v:patch.y){v=load(pos);pos+=2;}
     I t=load(pos);double r=absolute(t);pos+=2;
     patch.tail=I(-r,r);
     patch.jets(P[j],f);
   }
   I D=f.invd,L=f.L,C=f.C,c=C*reciprocal(f.r0);
   for(int h=0;h<4;h++){
     I vals[8][5];
     for(int i=0;i<8;i++){
       I U=(i+1)*P[i+1][0][h]*D;
       I H=(i+1)*(i+2)*P[i+2][0][h]*D*D;
       I V,M,B;
       if(f.last){
         V=-1.*P[i+1][1][h]*D;
         M=-1.*(i+1)*P[i+2][1][h]*D*D;
         B=(P[i+2][2][h]+(i+2)*P[i+2][0][h])*D*D;
       }else{
         V=P[i][1][h];
         M=(i+1)*P[i+1][1][h]*D+V*reciprocal(f.r0);
         B=P[i][2][h]-f.r*U+i*P[i][0][h];
       }
       vals[i][0]=L*U;vals[i][1]=c*V;vals[i][2]=L*L*H;vals[i][3]=L*c*M;vals[i][4]=c*c*B;
     }
     for(int z=0;z<5;z++){
       for(int i=0;i<8;i++){
         I t=vals[0][z];
         for(int l=1;l<=i;l++)t=t+weights[i][l]*vals[l][z];
         d[4*i+h][k+3*z]=t;
       }
     }
   }
 }
}
extern "C" int scan(const double* buf,int nr,int na,const double* rr,const double* theta,const double* global,
                    int* out,long long* stats,const int* active){
 I L=reciprocal(load(global)),C=reciprocal(load(global+2)),R=load(global+4),ang=load(global+6);
 int bad=0;
 for(int i=0;i<nr;i++)for(int j=0;j<na;j++){
   if(!active[i*na+j]){buf+=3*8*7*2*5;continue;}
   const double* cell=rr+6*i;
   Frame f;
   f.r=load(cell);f.dr=load(cell+2);f.last=cell[4]>.5;
   f.r0=f.last?I(1.):f.r-.5*f.dr;
   f.invd=reciprocal(f.dr)*(f.last?-1.:1.);
   f.L=L;f.C=C;
   f.a=load(theta+4*j);f.b=load(theta+4*j+2);f.w=(f.b-f.a)*reciprocal(I(3.));f.ang=ang;
   Jet d[160];
   for(int t=0;t<5;t++){recover(f,buf,d+32*t);buf+=3*8*7*2;}
   if(!tree(d,5,R,0,0,0,0,stats)){out[bad++]=i*na+j;}
 }
 return bad;
}
'''
def clock(tag,**kw):
 import resource
 report(tag,**kw,mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,seconds=time.monotonic()-start)
def native():
 global check
 Path('tube.cpp').write_text(cpp)
 subprocess.check_call(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-shared','-fPIC','tube.cpp','-o','tube.so'])
 module=ctypes.CDLL('./tube.so')
 module.prepare()
 check=module.scan
 check.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int]+[ctypes.c_void_p]*6
 check.restype=ctypes.c_int
def frac(x):
 return A(x.numerator)/x.denominator
def power(T,k):
 return T[k] if k<len(T) else zero
def polynomial_rows(P):
 return [[power(p,i) for p in P] for i in range(4)]
def sparse(p,ind,n):
 m,r=boxes(p)
 a=len(p)
 d=np.repeat(np.arange(a),4)
 k=np.asarray(ind).reshape(-1)
 def csr(x):return sp.csr_matrix((x.reshape(-1),(d,k)),shape=(a,n))
 return csr(m),csr(r),csr(np.abs(m))
def smul(S,B):
 a,b,c=S
 x,y=B
 assert x.shape[0]==a.shape[1] and np.max(np.diff(a.indptr))<=4
 return pack(a@x,c@y+b@(np.abs(x)+y)+pad(c@np.abs(x)))
def rp(knots):
 x=[frac(v) for v in knots]
 t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
 q=0;R=[];I=[]
 for i,(v,w) in enumerate(zip(fine,fine[1:])):
  while knots[q+1]<=v:q+=1
  assert knots[q]<=v<w<=knots[q+1]
  z=basis3(rv[i],t,q)
  R+=polynomial_rows([z[k] for k in range(q,q+4)])
  I+=[np.arange(q,q+4)]*4
 return sparse(R,I,len(x)+2)
def ap(m,cell):
 t=[A(k)/m for k in range(-3,m+4)]
 U=[];J=[]
 for j in cell:
  lo,hi=cuts[j:j+2];q=int(lo*m)
  assert hi*m<=q+1
  l=int(lo*NA)
  z=basis3(Poly([A(2*l+1)/(2*NA),one/(2*NA)]),t,q)
  U+=polynomial_rows([z[k] for k in range(q,q+4)])
  J+=[np.arange(q,q+4)]*4
 return sparse(U,J,m+3)
def project(x,R,W):
 # x has shape 2,nt,3,n+3,m+3
 k=x.shape[1]
 p=smul(W,x.transpose(0,4,1,2,3).reshape(2,x.shape[4],-1))
 p=p.reshape(2,-1,k,3,x.shape[3])
 q=smul(R,p.transpose(0,4,2,3,1).reshape(2,x.shape[3],-1))
 return q.reshape(2,nr,4,k,3,-1,4).transpose(0,3,4,1,2,5,6)
def apply(Y,Z):
 # Addition only on nontrivial degrees, including the separately enclosed tail.
 T=Y[:,:,:,:,:Z.shape[4],:,:Z.shape[6]]
 T[:]=sumiv(T,Z)
def spline(knots,m,x,cell):
 key=tuple(knots)
 if key not in radial:radial[key]=rp(key)
 key2=m,tuple(cell)
 if key2 not in angular:angular[key2]=ap(m,cell)
 return project(x,radial[key],angular[key2])
def setup_raw(src):
 global raw_models,radial,angular,mod,rx,rv,cfg,scale,L,C,amps,K,n
 raw,hist,a,sites=src
 cfg["odd_terms"]=0
 amps,g.waist_k,K,n=bycontrol(cfg,raw)
 cfg["L"]=L=A(str(cfg["length"]));cfg["k0"]=one
 cfg["C"]=C=A(str(cfg["perimeter_scale"]))
 cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
 cfg['fine']=cfg['knots']
 cfg['mesh']=[A(str(k)) for k in cfg['knots']]
 scale=exact(raw['x'][0]).exp()
 rv=[];rx=[]
 chunks=[];first=[];last=[]
 for i,(v,w) in enumerate(zip(fine,fine[1:])):
  u=Poly([frac(v),frac(w-v)]) if i<nr-1 else Poly([one,-frac(w-v)])
  rv.append(u)
  q=max(k for k,z in enumerate(cfg['knots']) if F(str(z))<=v)
  assert F(str(cfg['knots'][q+1]))>=w
  a,b=cfg['mesh'][q:q+2]
  y=(u-Poly([a]))*(one/(b-a))
  p=[comb(5,k)*(y**k)*((Poly([one])-y)**(5-k)) for k in range(6)]
  chunks.append(q)
  first.append([[power(z,j) for z in p] for j in range(6)])
  last.append([frac(1-v),frac(w-v),one if i==nr-1 else zero])
 rx=np.ascontiguousarray(boxes(last).transpose(1,2,0))
 # Re-expand the original radial Bernstein basis only once on each true fine cell.
 W=boxes(first)
 mod=[]
 for x in amps:
  M=bernstein(cfg,x[n:],K).tolist()
  E=boxes(M).reshape(2,-1,3,6,len(M[0]))
  Y=matmul(W[:,:,None],E[:,chunks])
  mod.append(mul(Y,boxes(scale).reshape(2,1,1,1,1)))
 radial={};angular={}
 raw_models=[]
 for k,x in enumerate(amps):
  z=angles(zero,x[:n],cfg['top'],2*NA,12,C)[1][:NA]
  row=[]
  for p in z:
   deg=[]
   for b in p.tolist():
    tail=sum(abs(t)*(l*(l-1)) for l,t in enumerate(b) if l>=6)/30
    deg.append(b[:6]+[unit*tail])
   row.append(deg)
  raw_models.append(boxes(row))
 clock('RAW',radial=nr,angular=len(cuts)-1)
def blank(k,a):
 return np.zeros((2,k,3,nr,8,a,7))
def basis(cell):
 Y=blank(9,len(cell))
 angular_ix=[int(cuts[j]*NA) for j in cell]
 for i in range(9):
  X=mod[i]
  R=raw_models[i][:,angular_ix].transpose(0,2,1,3)
  U=matmul(X.reshape(2,-1,X.shape[-1]),R.reshape(2,X.shape[-1],-1))
  Y[:,i,:,:,:6]=U.reshape(2,nr,3,6,len(cell),7).transpose(0,2,1,3,4,5)
 for knots,m,S in basic:
  apply(Y,spline(knots,m,S,cell))
 vertical(Y,original_polar,cell)
 return Y
def delta_poly():
 G=[]
 for i,u in enumerate(rv):
  if fine[i+1]<=F('.58'):s=Poly([zero])
  elif fine[i]>=F('.91'):s=Poly([one])
  else:
   assert F('.58')<=fine[i] and fine[i+1]<=F('.91')
   t=(u-Poly([A('.58')]))*(one/A('.33'))
   s=t**3*(Poly([A(10)])-15*t+6*t**2)
  r=s*(Poly([one])-u)**2*(L*L/2)
  G.append([[power(p,j) for j in range(8)] for p in [s,r]])
 return boxes(G)
def vertical(Y,x,cell):
 u=mul(x[:,:,0,None,None],polar[:,None,:,0])
 v=mul(x[:,:,1,None,None],polar[:,None,:,1])
 w=mul(x[:,:,2,None,None],polar[:,None,:,1])
 t=[]
 for j in cell:
  l=int(cuts[j]*NA)
  a=pi*(2*l+1)/(2*NA);b=pi/(2*NA)
  t.append([a.cos(),-b*a.sin(),-b*b*a.cos()/2,b**3*a.sin()/6,b**4*a.cos()/24,-b**5*a.sin()/120,unit*b**6/720])
 T=boxes(t)
 W=mul(w[:,:,:,:,None,None],T[:,None,None,None])
 W[:,:,:,:,:,0]=sumiv(W[:,:,:,:,:,0],sumiv(u,v)[:,:,:,:,None])
 Y[:,:,2]=sumiv(Y[:,:,2],W)

def physical(grid,v,center):
 points,m=grid['knots'],grid['angular']
 G=operators(points,m,center)
 assert len(v)==G[0].shape[1]
 Y=[]
 for B in G:
  assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
  Y.append((B@v).reshape(len(points)+2,m+3))
 return np.asarray(Y)
def iv(x):return np.stack((x,np.zeros_like(x)))
def knots(grid):return [F(str(y)) for y in grid['knots']]
def correction(grid,v,cell,center=False):
 r=2 if center else 3
 Z=iv(physical(grid,v[:-r],center)[None])
 Y=blank(1,len(cell))
 apply(Y,spline(knots(grid),grid['angular'],Z,cell))
 vertical(Y,iv(np.asarray([list(v[-r:])+[0.]*(3-r)])),cell)
 return Y[:,0]
def compact():
 spec=[["physical-local-foci.npz","b28ec752e68f9e0544162985e8c9a0d1beb9dd1f1b4c3c7e63d70d2ea08d20e6",384,240,1,[2,7]],["incremental-local-foci.npz","38793bb79b36b5401e52e3fc4016fab11c313fcd941a3c1b0e707cd036c1f6a9",384,240,0,[2,7]],["six-local-foci.npz","ea655421e7affd66b4b310bfc4375dff3032a3a7e5607d5527192801b3b14b3a",384,240,0,[0,1,3,4,5,6]],["corner-foci.npz","03b8f48b2c7bb7ede535521aa3ede507ac3021100f08715319bf273958dbba55",768,480,2,[7]],["paired-foci.npz","8428dcb3f650fea4f61cfd211508de9fdac491146a2e1c2a0ee2e8e397ee19a3",768,480,2,[1,7]]]
 out=[[] for i in range(8)]
 for path,sha,n,m,mode,keys in spec:
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  d=np.load(p,allow_pickle=False)
  for j in keys:
   ix=d['ix'+str(j)]
   assert len(set(ix))==len(ix)
   x=d['x'+str(j)]
   h=d['orientation'+str(j)]
   f=np.zeros((3*(n+1)*(m+1),3))
   f[ix,:]=x[:,None]*h
   a=f.reshape(3,n+1,m+1,3).transpose(0,3,1,2)
   # Ensure a fixed absolute error at corner combinations, allowing cancellation.
   e=pad(a)
   if mode==1:
    a[:,:,:2,:2]=0.;a[:,:,:2,-2:]=0.
   if mode==2:
    for axis,col,r in [(0,0,1),(1,-1,-1)]:
     a[:,axis,0,col]=-.5*(a[:,axis,0,col+r]+a[:,axis,1,col])-.25*a[:,axis,1,col+r]
     e[:,axis,0,col]=1.e-15
   assert np.max(np.abs(a))<.001
   w=np.stack((a,e))
   z=np.zeros((2,3,3,n+3,m+3))
   z[:,:,:,1:-1,1:-1]=w
   z[:,:,:,0,:]=z[:,:,:,2,:];z[0,:,2,0,:]*=-1
   z[:,:,:,:,0]=z[:,:,:,:,2];z[0,:,1,:,0]*=-1
   z[:,:,:,:,-1]=z[:,:,:,:,-3];z[0,:,0,:,-1]*=-1
   assert np.max(abs(z[0,:,:,-3:,:]))==0.
   out[j].append(([F(k,n) for k in range(n+1)],m,z))
 return out
def prepare(src):
 global basic,original_polar,polar,extra
 _,history,ancient,_=src
 basic=[]
 for grid,x in history:
  a=operators(grid['knots'],grid['angular'],True)[0].shape[1]
  b=operators(grid['knots'],grid['angular'],False)[0].shape[1]
  assert len(x)==a+8*b
  t=[physical(grid,x[a+i*b:a+i*b+b],False) for i in range(8)]
  t.append(physical(grid,x[:a],True))
  basic.append((knots(grid),grid['angular'],iv(np.asarray(t))))
 original_polar=iv(np.vstack((ancient[2:].reshape(8,3),np.r_[ancient[:2],0.])))
 polar=delta_poly()
 extra=compact()
def mixture(j,cell):
 w,x,y=centers
 g1,g2=grid1,grid2
 a,b=order[j:j+2]
 data=[correction(g2,ends['pose'+str(k)],cell,k==18) for k in [a,b]]
 data.append(sumiv(correction(g1,x[j],cell),correction(g2,y[j],cell)))
 for k in range(3):
  X=correction(g2,trace[j][k],cell)
  if j in coarse_trace:X=sumiv(X,correction(g1,coarse_trace[j][k],cell))
  if k!=1:X=sumiv(X,correction(g1,quarters0[j][k//2],cell))
  data.append(X)
 Z=np.stack(data,axis=1)
 for t,m,Q in extra[j]:
  apply(Z[:,3:],spline(t,m,Q,cell))
 eye=np.asarray([[one if i==k else zero for i in range(23)] for k in range(23)],dtype=object)
 X=eye[8+ids.index(a)];Q=eye[8+ids.index(b)]
 Y=sum((r*exact(t) for r,t in zip(eye[:17],w[j],strict=True)),eye[19])
 rows=[X+eye[17],(3*X+6*Y-Q)/8+eye[20],Y+eye[21],(3*Q+6*Y-X)/8+eye[22],Q+eye[18]]
 return boxes(controls(rows)),Z
# Each kernel below is the cardinal cubic B-spline centered on a real knot.
# Five Bernstein amplitudes use integer multiples of 10^(-12).
def cardinal(p):
 y=p(one/2)
 if y<0:y=-y;p=-p
 if y<1:return Poly([A(2)/3])-p*p+(p**3)*(one/2)
 return (Poly([A(2)])-p)**3*(one/6)
def newmask():
 out=np.zeros((8,nr,1080),dtype=np.uint8)
 for j,r,w,M in bumps:
  assert 2<r<766 and 2<w<478
  for ir,(v,u) in enumerate(zip(fine,fine[1:])):
   if v*768>=r+2 or u*768<=r-2:continue
   for ix,(a,b) in enumerate(zip(cuts,cuts[1:])):
    if a*480>=w+2 or b*480<=w-2:continue
    out[j,ir,ix]=1
 return out
def repair(V,j,cell):
 for q,r,w,M in bumps:
  if j!=q:continue
  H=boxes([[[A(c)/10**12 for c in b] for b in M]])
  assert H.shape==(2,1,5,3)
  for ix,k in enumerate(cell):
   a,b=cuts[k:k+2]
   if a*480>=w+2 or b*480<=w-2:continue
   p=Poly([A(2*int(a*NA)+1)/2-w,one/2])
   assert int(a*NA)==int(b*NA) or b*NA==1+int(a*NA)
   p=p if 2*int(a*NA)+1>=2*w else -p
   x=cardinal(p)
   for ir,(v,u) in enumerate(zip(fine,fine[1:])):
    if v*768>=r+2 or u*768<=r-2:continue
    y=cardinal(768*rv[ir]-r)
    U=boxes([[power(y,h)*power(x,l) for l in range(4)] for h in range(4)])
    T=V[:,:5,:,ir,:4,ix,:4]
    T[:]=sumiv(T,mul(H[:,0,:,:,None,None],U[:,None,None]))

bumps=[[3,12,33,[[0,0,0],[20068,1082,-306],[20068,1082,-306],[20068,1082,-306],[0,0,0]]],[7,6,5,[[0,0,0],[-2362,-42,-13],[-2362,-42,-13],[-2362,-42,-13],[0,0,0]]],[7,134,37,[[0,0,0],[34238,8321,-6006],[34238,8321,-6006],[34238,8321,-6006],[0,0,0]]],[6,92,185,[[0,0,0],[0,0,0],[0,0,0],[1868,4012,-1328],[1868,4012,-1328]]],[7,92,185,[[1868,4012,-1328],[1868,4012,-1328],[0,0,0],[0,0,0],[0,0,0]]],[2,15,457,[[0,0,0],[286,41309,-718],[286,41309,-718],[286,41309,-718],[0,0,0]]],[6,106,295,[[0,0,0],[0,0,0],[0,0,0],[-5939,-17041,13195],[-5939,-17041,13195]]],[7,106,295,[[-5939,-17041,13195],[-5939,-17041,13195],[0,0,0],[0,0,0],[0,0,0]]]]
def peak(h,j,ang,row,a,dr,cut):
 from scipy.optimize import minimize
 from scipy.special import comb as bc
 def mat(q):
  par,az,v=q
  x=a+dr*az
  z=np.arange(5)
  q=bc(4,z)*par**z*(1.-par)**(4-z)
  M=np.einsum('i,ijklm->jklm',q,h)[...,0]
  def V(i,j):
   d=float(fine[row+1]-fine[row])
   u=np.polynomial.polynomial.polyder(M,i,axis=1,scl=1./d)
   u=np.polynomial.polynomial.polyder(u,j,axis=2,scl=4*NA/np.pi)
   return np.einsum('jkl,k,l->j',u,v**np.arange(u.shape[1]),x**np.arange(u.shape[2]))
  T,U=V(1,0),V(0,1)
  W=np.stack((T,U))
  b=np.cross(T,U);b/=np.linalg.norm(b)
  A,B,C=[b@V(u,z) for u,z in ((2,0),(1,1),(0,2))]
  from scipy.linalg import eigh
  l,y=eigh([[A,B],[B,C]],W@W.T)
  r=np.argmax(abs(l));L=l[r];y=y[:,r]
  return dict(t=par,angle=az,x=x,r=v,foc=abs(L)*.298699,sign=np.sign(L),normal=b.tolist(),vec=y.tolist(),V=V(0,0).tolist(),knot=float(fine[row+int(v>.5)]),theta=float(cut[0]+(cut[1]-cut[0])*az))
 def score(z):return -mat(z)['foc']
 seed=np.array([[t,x,v] for t in np.arange(9)/8 for x in [0.,.5,1.] for v in [0.,1.]])
 p=min(seed,key=score)
 r=minimize(score,p,bounds=[(0.,1.)]*3,method='L-BFGS-B',options=dict(gtol=1.e-11,ftol=1.e-14))
 return mat(r.x)
def worker(cell):
 angular.clear()
 rev=[len(cuts)-2-j for j in cell]
 left=basis(cell)
 right=basis(rev)[:,:8].copy()
 right=right[:,:,[1,0,2]]
 right[0,:,:,:,:,:,1::2]*=-1.
 both=np.concatenate([right,left],axis=1)
 del right,left
 T=[]
 for k in cell:
  a,b=cuts[k:k+2];q=int(a*NA)
  assert b*NA<=q+1
  T.append([frac(2*a*NA-2*q-1),frac(2*b*NA-2*q-1)])
 A0=np.ascontiguousarray(boxes(T).transpose(1,2,0))
 G=np.ascontiguousarray(boxes([L,C,A('.298699'),4*NA/pi]).T)
 bad=[];ans=[]
 for j in [7,2,6,1,0,3,4,5]:
  sub=np.ascontiguousarray(requested[j][:,cell],dtype=np.int32)
  if not np.any(sub):
   ans.append([0,0,0,0]);continue
  B,Z=mixture(j,cell)
  V=blank(5,len(cell))
  for st in range(0,nr,32):
   q=slice(st,st+32)
   h=np.concatenate([both[:,:,:,q],Z[:,:,:,q]],axis=1)
   v=V[:,:,:,q]
   v[:]=matmul(B,h.reshape(2,23,-1)).reshape(v.shape)
  del Z
  repair(V,j,cell)
  V=np.ascontiguousarray(V.transpose(3,5,1,2,4,6,0))
  out=np.zeros(nr*len(cell),dtype=np.int32)
  cnt=np.zeros(4,dtype=np.int64)
  count=check(V.ctypes.data,nr,len(cell),rx.ctypes.data,A0.ctypes.data,G.ctypes.data,out.ctypes.data,cnt.ctypes.data,sub.ctypes.data)
  for k0 in out[:count]:
   row,q=divmod(int(k0),len(cell))
   ang=cell[q];z=peak(V[row,q],j,ang,row,A0[q,0,0],A0[q,1,0]-A0[q,0,0],cuts[ang:ang+2])
   z.update(j=j,ang=int(ang),row=int(row),a=float(cuts[ang]),b=float(cuts[ang+1]),left=float(fine[row]),right=float(fine[row+1]))
   report('PEAK',**z)
   bad.append((j,ang,row))
  ans.append(cnt.tolist())
  del V
  if probe:clock("TRACE",j=j,cell=cell,stats=cnt.tolist(),miss=count,examples=bad[:4])
 return (cell,ans,bad)
def main():
 global cfg,fine,nr,cuts,order,ids,trace,ends,grid1,grid2,quarters0,centers,probe
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src=load_source(cfg)
 order=[18,16,14,11,9,6,4,2,0]
 ids=cfg['ids'][1:]+[18]
 grid1=design(cfg,src,4,52)
 grid2=design(cfg,src,3,80)
 fine=sorted({F(str(v)) for v in src[-1]}|{F(k,768) for k in range(769)}|{F('.58'),F('.91')})
 nr=len(fine)-1
 counts=[480,240,52,80]+[w['angular'] for w,_ in src[1]]
 cuts=sorted({F(j,m) for m in counts for j in range(m+1)})
 assert nr==967 and len(cuts)==1081
 native()
 setup_raw(src)
 trace,ends=restore();quarters0=quarters();centers=reload_midpoints()
 prepare(src)
 clock("START",rows=nr,columns=len(cuts)-1)
 probe=False
 global requested
 f=Path("initial-ledger.json")
 assert hashlib.sha256(f.read_bytes()).hexdigest()=="4c5af755bcfdb4fc8406fdac3f898e6ecc29f73515f044985eb708cf7dbbc03a"
 requested=np.zeros((8,nr,1080),dtype=np.uint8)
 initial=json.loads(f.read_text())
 for group,stats,bad in initial:
  for js,ang,row in bad:
   assert ang in group
   requested[js,row,ang]=1
 assert requested.sum()==16
 mask=newmask()
 assert np.all(mask>=requested)
 requested=mask
 jobs=[list(range(j,j+6)) for j in range(0,1080,6) if np.any(requested[:,:,j:j+6])]
 report("COUNTS",groups=len(jobs),pieces=requested.sum(axis=(1,2)).tolist())
 records=[]
 with mp.get_context('fork').Pool(4) as pool:
  for item in pool.imap_unordered(worker,jobs):
   records.append(item)
   if len(records)%8==0 or item[2]:clock("SCAN",groups=len(records),cell=item[0],miss=len(item[2]),examples=item[2][:12])
 assert sorted(v for t in records for v in t[0])==[k for x in jobs for k in x]
 assert all(len(t[1])==8 for t in records)
 for i,j in enumerate([7,2,6,1,0,3,4,5]):
  Z=np.array([t[1][i] for t in records])
  report('STATS',j=j,leaves=int(sum(Z[:,0])),depths=Z[:,1:].max(axis=0).tolist())
 data=json.dumps(sorted(records)).encode()
 Path('tube-ledger.json').write_bytes(data)
 clock("REPORT",panels=int(requested.sum()),miss=sum(len(t[2]) for t in records),sha=hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
