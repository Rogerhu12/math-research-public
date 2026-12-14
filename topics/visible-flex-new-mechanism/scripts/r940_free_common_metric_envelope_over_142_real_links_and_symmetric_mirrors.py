"""Free common-metric optimization on samples. Half-plane separation
computes each two-dimensional center without fixing a reference pose
as target. Print an independent crossing-chord lower test for each
selected worst cell. Numerical values only.
"""
from r940_adaptive_small_support_columns_at_the_actual_cartesian_gram_gradients import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,
 memory,prepare,update,err,whiten,create,linprog)
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import Cart
import ctypes,subprocess

code=r'''
#include <algorithm>
#include <cmath>
#include <cassert>
struct P{double x,y;};
struct F{double a,x,y;};
inline P operator+(P p,P q){return {p.x+q.x,p.y+q.y};}
inline P operator-(P p,P q){return {p.x-q.x,p.y-q.y};}
inline P operator*(P p,double t){return {p.x*t,p.y*t};}
inline double dot(P p,P q){return p.x*q.x+p.y*q.y;}
inline double cross(P p,P q){return p.x*q.y-p.y*q.x;}
P centroid(const P* a,int m){
 P v=a[0],c={0.,0.};double area=0.;
 for(int i=1;i+1<m;i++){
  P u=a[i]-v,w=a[i+1]-v;double d=cross(u,w);
  c=c+(u+w)*d;area+=d;
 }
 return area>1.e-28?v+c*(1./(3.*area)):v;
}
// Positive means the requested relative tolerance is violated.
double query(const F* a,int n,double q,P z,P& grad){
 double ap=1.+q*1.e-6,am=1.-q*1.e-6;
 double u=-1.e15,w=-1.e15;
 P s={0.,0.},t=s;
 for(int k=0;k<n;k++){
  auto r=a[k];
  P v={z.x-r.x/ap,z.y-r.y/ap},b={z.x-r.x/am,z.y-r.y/am};
  double g=std::sqrt(dot(v,v)),h=std::sqrt(dot(b,b));
  double i=(r.a-q)/ap+g,j=(-r.a-q)/am+h;
  if(i>u){u=i;s=g>1.e-15?v*(1./g):P{0.,0.};}
  if(j>w){w=j;t=h>1.e-15?b*(1./h):P{0.,0.};}
 }
 grad=s+t;
 return u+w;
}
bool feasible(const F* a,int n,double q,P& answer){
 P b[100]={{-1024.,-1024.},{1024.,-1024.},{1024.,1024.},{-1024.,1024.}},c[100];
 int m=4;
 for(int it=0;it<75;it++){
   P z=centroid(b,m),d;
   double f=query(a,n,q,z,d);
   if(f<=2.e-10){answer=z;return true;}
   int u=0;
   for(int j=0;j<m;j++){
    P v=b[j],w=b[(j+1)%m];
    double x=dot(v-z,d)+f,y=dot(w-z,d)+f;
    if(x<=0.)c[u++]=v;
    if((x>0.)!=(y>0.))c[u++]=v+(w-v)*(x/(x-y));
   }
   if(u<3)return false;
   m=u;assert(m<95);
   for(int i=0;i<m;i++)b[i]=c[i];
 }
 return false;
}
extern "C" void score(const F* x,int rows,int n,double threshold,double* values){
 for(int j=0;j<rows;j++){
  const F* a=x+j*n;
  double max=-1.e10,min=1.e10;
  for(int i=0;i<n;i++){
   double r=std::sqrt(a[i].x*a[i].x+a[i].y*a[i].y);
   max=std::max(max,a[i].a+r);min=std::min(min,a[i].a-r);
  }
  double high=(max-min)/(2.+1.e-6*(max+min));
  double* v=values+5*j;
  v[0]=std::max(max,-min);v[1]=high;v[2]=v[3]=v[4]=0.;
  if(high<=threshold)continue;
  P z={0.,0.};
  if(feasible(a,n,threshold,z))continue;
  double lo=threshold;
  for(int i=0;i<28&&high-lo>1.e-5;i++){
    double v=.5*(lo+high);
    if(feasible(a,n,v,z))high=v;
    else lo=v;
  }
  v[2]=high;v[3]=z.x;v[4]=z.y;threshold=high;
 }
}
'''
def kernel():
 Path('free-center.cpp').write_text(code)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','free-center.cpp','-o','free-center.so'],check=True)
 f=ctypes.CDLL('./free-center.so').score
 f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_void_p];f.restype=None
 return f

def chords(forms,z,tol):
 # A finite dual linear program on directions exposed at the final
 # center. The optimal basic solution needs at most four terms.
 cols=[];dirs=[];prices=[];which=[]
 for sign in (1.,-1.):
  f=1.+sign*tol*1.e-6
  w=sign*(forms[:,1:]-f*z)
  lengths=np.linalg.norm(w,axis=1)
  extremum=sign*forms[:,0]+lengths
  ids=np.argsort(-extremum)[:20]
  for k in ids:
   if lengths[k]<1.e-9:continue
   u=w[k]/lengths[k]
   dirs.append(u);which.append((sign,int(k)))
 for k,(s,i) in enumerate(which):
  u=dirs[k]
  # Duplicate each exposed direction on both sides so the LP
  # remains feasible in a two-term limiting case.
  for t in (1.,-1.):
   p=forms[:,0]+forms[:,1:]@u
   j=int(np.argmax(t*p))
   cols.append((float(t>0),float(t<0),t*u[0],t*u[1]))
   prices.append((t,j,u,p[j]))
 H=np.asarray(cols).T
 q=tol
 for _ in range(3):
  coeff=np.array([(t-q*1.e-6)*p for t,j,u,p in prices])
  r=linprog(-coeff,A_eq=H,b_eq=[1.,1.,0.,0.],method='highs',
            options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
  assert r.success
  A,B=[sum(a*p for a,(t,j,u,p) in zip(r.x,prices) if t==sign) for sign in (1.,-1.)]
  q=(A-B)/(2.+(A+B)*1.e-6)
 active=[(int(t),j,float(a),float(.5*np.arctan2(u[1],u[0]))) for a,(t,j,u,p) in zip(r.x,prices) if a>1.e-7]
 return float(q),active,float(np.max(abs(H@r.x-np.array([1.,1.,0.,0.]))))
def pack(Y,U):
 a,b,c=err(*whiten(Y,U))
 V=np.stack([.5*(a+c),.5*(a-c),b/np.sqrt(2.)],axis=-1)*1.e6
 mid=(V.shape[1]+1)//2
 return V[:,:mid],V[:,::-1][:,:mid]*np.array([1.,1.,-1.])
def scan(setup,plan,grid,x,az,n,steps,width):
 best=[.01,.01];worst=[None,None]
 f=kernel();digest=hashlib.sha256();prev=71*steps+1
 fixed=[[0.,0.] for _ in range(2)]
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
  maps=prepare(setup,D,plan);Z=Cart(D,grid,False)
  U=D.base[18];A=create(None,U);B=create(None,U+Z.apply(x[71]))
  m=len(D.N.v);k=az//2+1
  forms=np.empty((2,m,k,2*prev,3))
  old=Z.apply(x[0])
  for name,i,t,Y,X,Q in D.visit(steps):
   if name=='affine' and t==1.:continue
   j=i+int(name=='cubic')*43
   p=int(round((j+t)*steps))
   if name=='affine':
    X=update(X,maps,j);Q=update(Q,maps,j+1)
    Y=(1.-t)*X+t*Q
   if not t:nxt=Z.apply(x[j+1])
   V=Y+(1.-t)*old+t*nxt
   for number,(surface,M) in enumerate(((Y,A),(V,B))):
    L,R=pack(surface,M)
    forms[number,:,:,p]=L;forms[number,:,:,p+prev]=R
   if abs(t-1.+1./steps)<1.e-9:old=nxt
  for tag,H in enumerate(forms):
   assert np.isfinite(H).all() and np.max(abs(H))<400.
   assert np.max(abs(H[:,:,prev-1]))<1.e-4
   scores=np.zeros((m,k,5))
   f(H.ctypes.data,m*k,2*prev,best[tag],scores.ctypes.data)
   digest.update(scores.astype('<f8').tobytes())
   for r in (0,1):fixed[tag][r]=max(fixed[tag][r],float(scores[:,:,r].max()))
   i,j=np.unravel_index(np.argmax(scores[:,:,2]),(m,k))
   value=float(scores[i,j,2])
   if value>best[tag]:
    best[tag]=value
    worst[tag]=(H[i,j].copy(),scores[i,j,3:].copy(),float(D.N.v[i]),float(D.N.phi[j]))
  report('BLOCK',first=lo,largest=best,elapsed=time.monotonic()-start,memory=memory())
  del D,Z,maps,H,forms
 for tag,(H,z,v,phi) in enumerate(worst):
  q,atoms,moment=chords(H,z,best[tag])
  terms=[]
  for sign,i,w,t in atoms:
   time0=(i%prev)/steps
   if i>=prev:time0=142.-time0
   terms.append((sign,time0,w,t))
  report('EXTREME',motion=tag,ppm=best[tag],dual=q,terms=terms,residual=moment,
         radius=z.tolist(),v=v,phi=phi,physical=fixed[tag][0],scalar=fixed[tag][1])
 return digest.hexdigest()
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 x=np.load('joint-iterated.npz',allow_pickle=False)['x']
 assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='fceb54d289d63a558c3a6ac30af589452b2ce3ca805dfa27776fbe0c055ddf85'
 for az,n,steps,width in [(360,3,2,16),(960,9,4,8)]:
  h=scan(setup,plan,grid,x,az,n,steps,width)
  report('DONE',az=az,n=n,steps=steps,sha256=h,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
