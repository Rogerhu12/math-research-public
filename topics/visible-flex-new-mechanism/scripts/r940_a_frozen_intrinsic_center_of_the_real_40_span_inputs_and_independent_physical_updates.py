"""Sampled fixed-metric solve for 143 physical poses on the new input.
Freeze one intrinsic log-determinant center of the 286 node forms.
Use the same input at every spatial resolution. Include all compact
terms and the exact polar Hermite rule in the numerical evaluation.
"""
import ctypes,subprocess
from r940_accumulate_relinearized_material_contacts_at_the_true_updated_middle import contact
from scipy.interpolate import BPoly
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,lift,cross,corrected,mirror,benchmark,energy,audit)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,material
from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import code,pack
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import project

cpp=code+r'''
struct State{
 double value,grad[3],h[3][3],margin;
};
State evaluate(F z,const F* p,int n,double eps,bool full){
 State s{};s.margin=1.e30;
 for(double sign:{1.,-1.}){
  double t=sign+eps*1.e-6;
  for(int j=0;j<n;j++){
   double a=eps+t*z.a-sign*p[j].a;
   double x=t*z.x-sign*p[j].x,y=t*z.y-sign*p[j].y;
   double d=a*a-x*x-y*y;
   if(a<=0.||d<=0.){s.value=1.e100;return s;}
   s.value-=std::log(d);
   if(!full)continue;
   s.margin=std::min(s.margin,a-std::sqrt(x*x+y*y));
   double v[]={-2.*t*a/d,2.*t*x/d,2.*t*y/d};
   for(int u=0;u<3;u++){
    s.grad[u]+=v[u];
    s.h[u][u]+=(u==0?-2.:2.)*t*t/d;
    for(int w=0;w<3;w++)s.h[u][w]+=v[u]*v[w];
   }
  }
 }
 return s;
}
F newton(State& s){
 const double a=s.h[0][0],b=s.h[0][1],c=s.h[0][2],d=s.h[1][1],e=s.h[1][2],f=s.h[2][2];
 double p=d*f-e*e,q=c*e-b*f,r=b*e-c*d,t=a*f-c*c,u=b*c-a*e,v=a*d-b*b;
 double det=a*p+b*q+c*r;
 assert(det>0.&&a>0.&&v>0.);
 double x=-s.grad[0]/det,y=-s.grad[1]/det,z=-s.grad[2]/det;
 return {x*p+y*q+z*r,x*q+y*t+z*u,x*r+y*u+z*v};
}
extern "C" int centers(const F* data,int rows,int n,double eps,double* result){
 for(int i=0;i<rows;i++){
  const F* p=data+i*n;
  double q=eps-.015;
  P z={0.,0.};
  if(!feasible(p,n,q,z))return i;
  double u=-1.e15,v=1.e15,g=1.+q*1.e-6,h=1.-q*1.e-6;
  for(int k=0;k<n;k++){
   u=std::max(u,(p[k].a-q)/g+std::hypot(z.x-p[k].x/g,z.y-p[k].y/g));
   v=std::min(v,(p[k].a+q)/h-std::hypot(z.x-p[k].x/h,z.y-p[k].y/h));
  }
  F x={.5*(u+v),z.x,z.y};
  int it=0;double norm=0.,margin=0.;
  for(;it<40;it++){
   State s=evaluate(x,p,n,eps,true);
   assert(s.value<1.e90);
   F d=newton(s);
   norm=std::abs(d.a)+std::hypot(d.x,d.y);margin=s.margin;
   if(norm<1.e-8)break;
   double desc=.01*(d.a*s.grad[0]+d.x*s.grad[1]+d.y*s.grad[2]);
   double t=1.;
   for(;t>1.e-9;t*=.5){
    F y={x.a+t*d.a,x.x+t*d.x,x.y+t*d.y};
    if(evaluate(y,p,n,eps,false).value<=s.value+t*desc+1.e-10){x=y;break;}
   }
   if(t<=1.e-9)break;
  }
  double* o=result+i*6;
  o[0]=x.a+x.x;o[1]=x.y;o[2]=x.a-x.x;
  o[3]=margin;o[4]=norm;o[5]=it;
 }
 return -1;
}
'''
def compile_kernel():
 Path('centers.cpp').write_text(cpp)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','centers.cpp','-o','centers.so'],check=True)
 f=ctypes.CDLL('./centers.so').centers
 f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_void_p]
 f.restype=ctypes.c_int
 return f

def profiles(N,knots):
 knots=np.asarray(knots)
 r=1.-knots
 u=np.clip((knots-.58)/.33,0.,1.)
 s=u**3*(10.-15.*u+6.*u**2)
 p=30.*u**2*(1.-u)**2/.33
 q=60.*u*(1.-u)*(1.-2.*u)/.33**2
 first=np.stack([s,p,q],axis=1)
 second=np.stack([r*r*s,r*r*p-2.*r*s,r*r*q-4.*r*p+2.*s],axis=1)*(.5*N.L**2)
 f=BPoly.from_derivatives(knots,first)
 g=BPoly.from_derivatives(knots,second)
 result=[]
 for a,b in N.pairs:
  a=int(a);b=int(b)
  d=lambda h:h(N.v,nu=a)[:,None]/N.L**a
  z=np.zeros_like(N.phi) if b else np.ones_like(N.phi)
  trig=2**b*np.cos(2.*N.phi+.5*np.pi*b)
  result.append(np.stack([d(f)*z,d(g)*z,d(g)*trig],axis=-1)/(N.radial[:,:,None]*N.C)**b)
 return np.asarray(result)
def basis(D,grid,fit):
 G=Cart(D,grid,fit)
 G.pol=profiles(D.N,D.f.sites)
 if fit:
  for j,row in enumerate(G.maps):
   row[2]=sp.hstack((row[2][:,:-3],sp.csr_matrix(G.pol[j].reshape(-1,3))),format='csr')
 return G

def freeze(D,grid,plan,x,eps):
 G=basis(D,grid,False)
 m,n=G.shape;h=n//2+1
 t=np.empty((m,h,286,3))
 for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
  t[:,:,i],t[:,:,i+143]=pack(F,G.mult)
 assert i==142
 c=np.zeros((m,h,6))
 index=get_center(t.ctypes.data,m*h,286,eps,c.ctypes.data)
 report('CENTER',failed=index,m=m,n=n,margin=c[:,:,3].min(),step=c[:,:,4].max(),it=c[:,:,5].max(),
        elapsed=time.monotonic()-start,memory=memory())
 assert index==-1
 C=np.concatenate([c[:,:,:3],c[:,-2::-1,:3]*np.array([1.,-1.,1.])],axis=1)
 C[:,h-1,1]=0.
 a,b,d=np.moveaxis(C*1.e-6,2,0)
 a=a+1.;d=d+1.
 l=np.sqrt(a*(a*d-b*b))
 r,s,z=G.mult
 return r/np.sqrt(a),(a*s-b*r)/l,a*z/l

def survey(F,Z,V,i,n,goal,cuts):
 out=[0.,0.,0.,0.,0.]
 items=[]
 if cuts:
  item=contact(V,F,goal-.5e-6,5800,n)
  if item is not None:
   level,B,_=item
   items.append((level-goal,B))
 e=normop(err(*whiten(F,V.mult)))
 for t,B in focal(V,F,V.N.cfg['R'],n,.99735,620,.009,out):
  if cuts:items.append((t+.009*.00055,B))
 for t,B in limits(V,Z[0],F[0],n,i,out):
  if cuts:items.append((3.*t,3.*B))
 p=float(e.max())
 loss=max(0.,out[0]-.9989,out[1]-.0009)
 if i==0:loss=max(loss,out[2]-1.49328,.89636-out[3])
 return p+loss,(p*1.e6,*out[:4]),items

def proposal(reg,rows,offset,C,mu,nt):
 B=sp.vstack(rows,format='csr')
 if C is not None:B=(B@C).tocsr()
 H=B.T@B+mu*reg
 solve=factor(H)
 f=np.concatenate(offset);y=f.copy()
 for it in range(nt):
  v=solve(B.T@(y-f))
  w=f+B@v
  y+=1.57*(np.minimum(2.*w-y,0.)-w)
 return C@v if C is not None else v

def solve_one(i,F,Z,U,V,G,C,mu,goal,n):
 # V uses the new material metric everywhere. Coarse regularity is
 # measured at the reference motion without prescribing its Gram.
 H,B,_,W,h,w=G.normal(0 if not i else 1,U)
 reg=H+.00015*G.reg+.04*sum(A.T@A for A in G.maps[0])
 if i==142:reg=C.T@(reg@C)
 else:C=None
 x=np.zeros(G.n)
 rows=[];offset=[];best=1.e5;score=[];winner=None;last=0
 for phase in range(7):
  P=V.apply(x)
  cost,m,items=survey(F+P,Z+P,V,i,n,goal,phase<6)
  score.append(m)
  if cost<best:
   best=cost;winner=x.copy();last=phase
  if cost<goal or not items:break
  for t,B in items:
   offset.append(t-B@x);rows.append(B)
  x=proposal(reg,rows,offset,C,mu,105)
 report('POSE',i=i,incoming=score[0],saved=score[last],phase=last,peak=[v[0] for v in score],
        active=sum(len(y) for y in offset),memory=memory(),elapsed=time.monotonic()-start)
 return winner,score[last]

def main():
 global get_center
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 sector=int(sys.argv[6])
 assert sector in (0,1)
 get_center=compile_kernel()
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 finer=sorted(set(fine+list(range(0,17))+list(range(69,81))))
 grid=dict(knots=[setup.sites[i] for i in finer],angular=80)
 n=4;D=Domain(setup,setup.sites,480,n)
 V=basis(D,grid,False)
 V.mult=freeze(D,old,plan,x,80.)
 A=Domain(setup,setup.sites,120,1)
 G=basis(A,grid,True);C=symmetric(grid)
 records=[];out=[]
 for i,((k,t,F,Z),(l,s,U,_)) in enumerate(zip(
        corrected(D,basis(D,old,False),plan,x,2),corrected(A,basis(A,old,False),plan,x,2))):
  assert k==l and t==s
  if i%2!=sector:continue
  y,v=solve_one(i,F,Z,U,V,G,C,.09,66.e-6,n)
  records.append((i,v));out.append(y)
 assert [i for i,m in records]==list(range(sector,143,2))
 path=Path('fixed-node-%d.npz'%sector)
 np.savez(path,x=np.asarray(out))
 report('TOTAL',sector=sector,count=len(records),peak=max(v[0] for i,v in records),
        focus=max(v[1] for i,v in records),amplitude=max(v[2] for i,v in records),
        sha256=hashlib.sha256(path.read_bytes()).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
