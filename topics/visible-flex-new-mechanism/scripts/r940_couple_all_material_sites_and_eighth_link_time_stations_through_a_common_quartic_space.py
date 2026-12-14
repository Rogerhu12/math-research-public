"""Joint physical DRS step on every sampled material point at all 569
eighth-link times, including the participants from the exchanged half.
Return real quartic controls by interpolating the accepted position moves.
All prices use floating point samples.
"""
from r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score,kernel,pack,joint_rows,witness)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits,cross
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import basis

from r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link import material,distinct

def blend(t):
 a=1.-t
 return a**4,4.*a**3*t,6.*a*a*t*t,4.*a*t**3,t**4

def corrected(D,G,plan,x,steps):
 for i,t,Y in physical(D,plan,steps):
  z=sum(r*u for r,u in zip(blend(t),x[4*i:4*i+5]))
  Z=G.apply(z)
  yield i,t,Y+Z,Z

import ctypes,subprocess
def prox_kernel():
 # Solve the three-dimensional least-squares problem for a free
 # comparison inside a projection, one material point at a time.
 src=r'''
#include <cmath>
#include <algorithm>
struct Form{double a,x,y;};
inline Form operator+(Form a,Form b){return {a.a+b.a,a.x+b.x,a.y+b.y};}
inline Form operator-(Form a,Form b){return {a.a-b.a,a.x-b.x,a.y-b.y};}
inline Form operator*(Form a,double c){return {a.a*c,a.x*c,a.y*c};}
inline double dot(Form a,Form b){return a.a*b.a+a.x*b.x+a.y*b.y;}
struct Hess {
 double aa,ax,ay,xx,xy,yy;
 Form solve(Form f,double mu)const{
   double a=aa+mu,b=ax/a,c=ay/a,d=xx+mu-b*ax;
   double e=(xy-c*ax)/d,g=yy+mu-c*ay-e*e*d;
   double u=f.a,v=f.x-b*u,w=f.y-c*u-e*v;
   w/=g;v=v/d-e*w;u=u/a-b*v-c*w;
   return {u,v,w};
 }
};
struct Project {
 const Form* residual;
 Form* Y;
 double eps;
 Form grad;
 Hess H;
 double evaluate(Form z,bool derivative){
   grad={};H={};double f=0.;
   for(int i=0;i<2276;i++){
     double c=(!(i&1)?-1.:1.)-eps;
     Form R=residual[i]+z*c; R.a-=eps;
     double r=std::sqrt(R.x*R.x+R.y*R.y),s=c*c;
     Form P;
     if(R.a<=-r)P={};
     else if(R.a>=r){
       P=R;
       H.aa+=s;H.xx+=s;H.yy+=s;
     }else{
       double t=.5*(R.a+r),x=R.x/r,y=R.y/r;
       P={t,t*x,t*y};
       if(derivative){
         H.aa+=.5*s;H.ax+=.5*s*x;H.ay+=.5*s*y;
         double k=t*s/r,m=.5*s-k;
         H.xx+=k+m*x*x;H.xy+=m*x*y;H.yy+=k+m*y*y;
       }
     }
     f+=dot(P,P);
     if(derivative){
       Y[i]=P;
       grad=grad+P*c;
     }
   }
   return .5*f;
 }
 double minimize(Form& z){
   for(int k=0;k<12;k++){
     double f=evaluate(z,true);
     double e=std::sqrt(dot(grad,grad));
     if(e<=3.e-13)return e;
     Form d=H.solve(grad,std::min(.1,std::max(1.e-9,10.*e)));
     double s=dot(grad,d);
     for(double t=1.;t>1.e-10;t*=.5){
       Form y=z-d*t;
       if(evaluate(y,false)<=f-1.e-4*t*s){
         z=y;break;
       }
     }
   }
   evaluate(z,true);
   return std::sqrt(dot(grad,grad));
 }
};
extern "C" double project(int n,const Form* Y,Form* R,Form* z,double eps){
 double error=0.;
 
 #pragma omp parallel for schedule(dynamic,16) reduction(max:error)
 for(int i=0;i<n;i++){
   Project site{Y+2276*i,R+2276*i,eps,{},{}};
   error=std::max(error,site.minimize(z[i]));
 }
 return error;
}
'''
 Path('pricing.cpp').write_text(src)
 subprocess.run(['g++','-fopenmp','-std=c++17','-ffp-contract=off','-shared','-fPIC','-O3','pricing.cpp','-o','price.so'],check=True)
 f=ctypes.CDLL('./price.so').project
 f.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_double]
 f.restype=ctypes.c_double
 def run(Z,centers,goal):
  Z=np.ascontiguousarray(Z)
  out=np.empty_like(Z)
  assert Z.shape==(len(centers),2276,3) and centers.flags['C_CONTIGUOUS']
  res=f(len(centers),Z.ctypes.data,out.ctypes.data,centers.ctypes.data,goal)
  assert np.isfinite(out).all() and np.isfinite(centers).all()
  return out,res
 return run

def prolong(old,new):
 # Tensor product change of coefficient basis. Reduce the extended
 # coefficients by the exact reflection, parity and pole rules again.
 from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import operators,matrix_basis
 def grow(coarse,fine):
  a=np.asarray(fine)
  samples=(a[:-1,None]+np.diff(a)[:,None]*np.array([.02,.25,.50,.75,.98])).ravel()
  V=matrix_basis(fine,samples,0)
  T=np.linalg.lstsq(V,matrix_basis(coarse,samples,0),rcond=1.e-13)[0]
  T[np.abs(T)<3.e-12]=0.
  assert np.max(abs(V@T-matrix_basis(coarse,samples,0)))<1.e-11
  return sp.csr_matrix(T)
 def angles(v):return np.linspace(0.,np.pi/2,v['angular']+1)
 O=operators(old['knots'],old['angular'],False)
 P=operators(new['knots'],new['angular'],False)
 J=sp.kron(grow(old['knots'],new['knots']),grow(angles(old),angles(new)),format='csr')
 W=sp.vstack([J@L for L in O],format='csr')
 U=sp.vstack(P,format='csr')
 T=sp.diags(1./np.asarray(U.power(2).sum(axis=0)).ravel())@(U.T@W)
 assert np.max(abs(U@T-W))<2.e-10
 return sp.block_diag((T,sp.eye(3)),format='csr')

def cardinal(x):
 # On each link convert the five sampled physical increments to
 # degree-four Bernstein coefficients, with shared endpoint controls.
 w=np.array([blend(t*.25) for t in range(5)])
 A=np.linalg.inv(w)
 y=np.empty_like(x)
 for i in range(71):
  z=x[4*i:4*i+5]
  y[4*i:4*i+4]=A[:4]@z
  assert np.max(abs(w@np.vstack([y[4*i:4*i+4],z[-1]])-z))<1.e-13
 y[-1]=x[-1]
 return y

def clock():
 # 569-by-285 interpolation with shared endpoints. The physical
 # normal equations are block diagonal in all 569 poses. The
 # additional temporal incidence is projected in one batch.
 A=np.linalg.inv(np.array([blend(t*.25) for t in range(5)]))
 T=np.zeros((569,285))
 for i in range(71):
  for j in range(8):
   T[8*i+j,4*i:4*i+5]=np.array(blend(j/8.))@A
 T[-1,-1]=1.
 assert np.max(abs(T[::2]-np.eye(285)))<1.e-13
 W=np.linalg.solve(T.T@T,T.T)
 assert np.max(abs(W@T-np.eye(285)))<1.e-12
 return sp.csr_matrix(T),W

def fit(setup,grid,smaller,plan,x,cycles,goal,mu,az,n):
 D=Domain(setup,setup.sites,az,n)
 G=basis(D,smaller,True);F=basis(D,grid,False)
 C=symmetric(smaller)
 T=prolong(smaller,grid)
 h,w=G.shape;N=h*w
 assert w%2==0
 parity=np.array([1.,1.,-1.])
 probe=np.sin(np.arange(G.n,dtype=float))
 check=np.max(abs(G.apply(probe)-F.apply(T@probe)))
 report('TRANSFER',dimension=G.n,probe=check,sites=N,contacts=N*569*2,memory=memory())
 assert check<1.e-5
 # The common angular/radial matrices act on every time column at once.
 a,b,c=[v.ravel()[:,None] for v in G.mult]
 J=[L.multiply(a).tocsr() for L in G.maps[1]]
 K=[(R.multiply(b)+S.multiply(c)).tocsr() for R,S in zip(G.maps[1],G.maps[2])]
 for L in J+K:L.eliminate_zeros();L.sort_indices()
 U=np.empty((3,N,569));V=np.empty_like(U)
 H=np.empty((N,569,3))
 ops=[];masks=prepare(setup,D,plan)
 basis_norm=G.reg+.04*sum(M.T@M for M in G.maps[0])
 reg=mu*basis_norm
 sync=.09*basis_norm
 sampling,reduce=clock()
 time_state=np.zeros((569,G.n))
 for t,(i,f,Y,Z) in enumerate(corrected(D,F,plan,x,8)):
  assert t==8*i+round(8*f)
  mass,B,err,W,q,r=G.normal(int(t!=0),Y)
  for arr,data in zip([U,V],whiten(Y,G.mult)):arr[:,:,t]=data.reshape(3,N)
  H[:,t,0]=.5*(err[0]+err[2]).ravel()
  H[:,t,1]=.5*(err[0]-err[2]).ravel()
  H[:,t,2]=err[1].ravel()/np.sqrt(2.)
  P=mass+reg+sync
  # Movement and focal limits enter the same physical normal equation.
  if i<43:
   for k,a0 in [(i,1.-f),(i+1,f)]:
    for s,b0,b1,p,amp in masks.get(k,[]):Z[:,b1,s,b0]+=a0*amp*p
  assert .0023<r<.0025 and np.max(abs(q),initial=0.)<.01
  length=np.sqrt(dot(Z[0],Z[0]))
  hit=length>.000103
  if hit.any():
   grad=.13*sum(L[hit.ravel()].multiply((z[hit]/length[hit])[:,None]) for L,z in zip(G.maps[0],Z[0]))
   P=P+grad.T@grad;W=sp.vstack([W,grad],format='csr')
   q=np.r_[q,.9979*r+.13*(length[hit]-.000130)]
  if t==568:P=C.T@(P@C);W=(W@C).tocsr()
  ops.append((factor(P),W,q,.9979*r,q.copy()))
  if t%60==0 or t==568:report('FACTORS',n=t+1,memory=memory(),elapsed=time.monotonic()-start)
 assert t==568
 def adjoint(z):
  # Return B^T z in the doubled physical objective. Two signed
  # copies in the triple convention equal a full Frobenius weight.
  a,u,v=np.moveaxis(z,-1,0)
  out=np.zeros((G.n,569))
  for j in range(3):
   out+=J[j].T@((a+u)*U[j]+v*V[j])
   out+=K[j].T@((a-u)*V[j]+v*U[j])
  return out
 def direct(coef):
  change=np.zeros_like(H);curved=np.zeros_like(H)
  for j in range(3):
   R=J[j]@coef;S=K[j]@coef
   change[:,:,0]+=U[j]*R+V[j]*S
   change[:,:,1]+=U[j]*R-V[j]*S
   change[:,:,2]+=V[j]*R+U[j]*S
   curved[:,:,0]+=.5*(R*R+S*S)
   curved[:,:,1]+=.5*(R*R-S*S)
   curved[:,:,2]+=R*S
  return change,curved
 def merge(Z):
  y=Z.reshape(h,w,569,2,3)
  return np.concatenate([y[:,:w//2],y[:,::-1][:,:w//2]*parity],axis=2).reshape(-1,2276,3)
 def restore(Y):
  y=Y.reshape(h,w//2,1138,2,3)
  return np.concatenate([y[:,:,:569],y[:,::-1,569:]*parity],axis=1).reshape(N,569,2,3)
 rng=np.random.default_rng(78552)
 R=rng.normal(size=(G.n,569))*1.e-7
 t=direct(R)[0]
 a=np.einsum('pij,pij',t,H);b=np.einsum('ij,ij',R,adjoint(H))
 assert abs(a-b)<1.e-15+1.e-11*abs(a)
 del t,R
 Z=np.stack([H,-H],axis=2)
 assert np.array_equal(restore(merge(Z)),Z)
 free=prox_kernel()
 centers=np.zeros((N//2,3))
 center_coefs=np.zeros((G.n,569))
 extra=np.zeros_like(H)
 gamma=1.54
 for it in range(cycles):
  delta,balance=free(merge(Z),centers,goal)
  d=restore(delta);del delta
  Q=Z[:,:,0]-Z[:,:,1]-2.*(d[:,:,0]-d[:,:,1])-2.*(H+extra)
  rhs=adjoint(Q);del Q
  projected=sampling@(reduce@time_state)
  rhs+=sync@(2.*projected-time_state).T
  penalty=0.
  for j,(solve,W,v,stop,k) in enumerate(ops):
   cap=np.minimum(k,stop)
   b=C.T@rhs[:,j] if j==568 else rhs[:,j]
   coeff=solve(b+W.T@(2.*cap-k-v))
   center_coefs[:,j]=C@coeff if j==568 else coeff
   y=v+W@coeff
   penalty=max(penalty,float(np.max(y-stop,initial=0.)))
   k+=gamma*(y-cap)
  gap=center_coefs.T-projected
  time_state+=gamma*gap
  L,extra=direct(center_coefs)
  now=H+L+extra
  Z[:,:,0]+=gamma*(now-Z[:,:,0]+d[:,:,0])
  Z[:,:,1]+=gamma*(-now-Z[:,:,1]+d[:,:,1])
  if it==0 or (it+1)%10==0 or it+1==cycles:
   q=merge(np.stack([now,-now],axis=2))
   shift=centers[:,None,:]*np.tile([-1.-goal,1.-goal],1138)[None,:,None]
   q+=shift
   y=q[:,:,0]+np.hypot(q[:,:,1],q[:,:,2])
   report('FULL',it=it+1,peak=float(y.max()*1.e6),rms=float(np.sqrt(np.mean(np.maximum(0.,y-goal)**2))*1.e6),
          time_error=float(np.max(abs(gap))),beyond=int((y>goal).sum()),balance=balance,guard=float(penalty*1.e6),
          coeff=float(np.max(abs(center_coefs))),quadratic=float(np.max(abs(extra))*1.e6),
          memory=memory(),elapsed=time.monotonic()-start)
   assert np.max(abs(extra))<.001
   del q,shift,y
  del now,d,L,rhs
 return (T@cardinal(reduce@center_coefs.T).T).T

def audit(setup,grid,plan,x,az,n,steps):
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel
 f=kernel()
 best=0.;where=None;focus=0.;dist=0.;nerr=0.;radius=0.;gap=1.e6;rawpeak=0.
 digest=hashlib.sha256()
 for lo in range(0,len(setup.sites)-1,10):
  D=Domain(setup,setup.sites[lo:lo+11],az,n)
  G=basis(D,grid,False);h=az//2+1;m=len(D.N.v)
  prev=71*steps+1
  forms=np.empty((m,h,2*prev,3))
  for i,t,F,Z in corrected(D,G,plan,x,steps):
   p=i*steps+int(round(t*steps))
   forms[:,:,p],forms[:,:,p+prev]=pack(F,G.mult)
   focus=max(focus,D.N.residual(G.X,F,False,False,True)['focus'][0])
   dist=max(dist,float(np.sqrt(dot(Z[0],Z[0])).max()))
   def unit(V):
    q=cross(V[1],V[2]);return q/np.sqrt(dot(q,q))
   w=unit(F)-unit(F-Z)
   nerr=max(nerr,float(np.sqrt(dot(w,w)).max()))
   if not p:
    radius=max(radius,float(np.sqrt(dot(F[0],F[0])).max()))
    if not lo:gap=float(F[0,0,0,0]-F[0,1,0,-1])
  assert np.isfinite(forms).all()
  scores=np.zeros((m,h,5))
  f(forms.ctypes.data,m*h,prev*2,max(best,.01),scores.ctypes.data)
  i,j=np.unravel_index(np.argmax(scores[:,:,2]),(m,h))
  if scores[i,j,2]>best:
   best=float(scores[i,j,2])
   where=[float(D.N.v[i]),float(D.N.phi[j])]
  rawpeak=max(rawpeak,float(scores[:,:,0].max()))
  digest.update(scores.astype('<f8').tobytes())
 report('VALIDATED',free=best,old=rawpeak,where=where,focus=focus,amplitude=dist,normal=nerr,
        radius=radius,gap=gap,elapsed=time.monotonic()-start,sha256=digest.hexdigest())

def compare_steps(setup,grid,plan,x,destination,az,n,steps,lo0=0,hi0=102):
 # Evaluate the exact quadratic dependence of all sampled Gram entries on
 # the fraction of a proposed displacement. No linearized envelopes here.
 factors=np.array([0.,.03125,.0625,.125,.25,.5,1.])
 proposed=destination-x
 prev=71*steps+1
 width=6 if n<9 else 2
 peak=np.full(len(factors),64.)
 locations=np.zeros((len(factors),2))
 for lo in range(lo0,hi0,width):
  D=Domain(setup,setup.sites[lo:min(lo+width,hi0)+1],az,n)
  G=basis(D,grid,False)
  m=len(D.N.v);h=az//2+1
  current=np.empty((m,h,2*prev,3));linear=np.empty_like(current);curve=np.empty_like(current)
  coeff=base+x
  for i,t,Y in physical(D,plan,steps):
   address=i*steps+int(round(t*steps))
   b=blend(t)
   F=Y+G.apply(sum(r*u for r,u in zip(b,coeff[4*i:4*i+5])))
   V=G.apply(sum(r*u for r,u in zip(b,proposed[4*i:4*i+5])))
   for arr,T in ((current,F),(linear,F+V),(curve,F+.5*V)):
    arr[:,:,address],arr[:,:,address+prev]=pack(T,G.mult)
  linear-=current
  curve-=current
  curve*=-4.
  curve+=2.*linear
  linear-=curve
  for j,t in enumerate(factors):
   A=current if t==0. else (linear+t*curve)*t+current
   y=np.zeros((m,h,5))
   scan(A.ctypes.data,m*h,prev*2,float(peak[j]),y.ctypes.data)
   a,b=np.unravel_index(y[:,:,2].argmax(),(m,h))
   if y[a,b,2]>peak[j]:
    peak[j]=y[a,b,2]
    locations[j]=D.N.v[a],D.N.phi[b]
   del A
  del current,linear,curve,G,D
 report('SEARCH',spans=[lo0,hi0],az=az,n=n,steps=steps,prices=peak.tolist(),where=locations.tolist(),
        memory=memory(),elapsed=time.monotonic()-start)
 return factors,peak

def main():
 global activate,base,scan,cell_offsets,cell_centers,target
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel as first_per_block
 scan_first=first_per_block()
 from concurrent.futures import ThreadPoolExecutor
 f=kernel()
 pool=ThreadPoolExecutor(max_workers=4)
 def parallel(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,750):
   fut.append(pool.submit(f,data+24*n*i,min(750,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 def line(data,rows,n,cut,out):
  fut=[]
  for i in range(0,rows,1200):
   fut.append(pool.submit(scan_first,data+24*n*i,min(1200,rows-i),n,cut,out+40*i))
  for r in fut:r.result()
 scan=line
 activate=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 target=goal*1.e-6
 cell_offsets=[];cell_centers=[]
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 smaller=dict(knots=[setup.sites[j] for j in ids],angular=20)
 raw=fit(setup,grid,smaller,plan,base,cycles,target,mu,79,2)
 C=symmetric(grid)
 exact=C@((C.T@raw[-1])/np.asarray(C.power(2).sum(axis=0)).ravel())
 report('END_PROJECTION',size=float(np.max(abs(raw[-1]-exact))))
 raw[-1]=exact
 zeros=np.zeros_like(raw)
 factors,norms=compare_steps(setup,grid,plan,zeros,raw,640,5,8)
 _,belt=compare_steps(setup,grid,plan,zeros,raw,1080,10,16,64,82)
 values=np.maximum(norms,belt)
 step=int(np.argmin(values))
 s=float(factors[step])
 report('ACCEPT',fraction=s,peak=float(values[step]),audit_fraction=s if s else .125)
 out=Path('whole-eighths.npz')
 chosen=base+s*raw
 np.savez(out,x=chosen,proposal=raw)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(chosen.astype('<f8').tobytes()).hexdigest(),
        raw=hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest())
 pool.shutdown()
 audit(setup,grid,plan,chosen if s else base+.125*raw,1080,10,16)
if __name__=='__main__':main()
