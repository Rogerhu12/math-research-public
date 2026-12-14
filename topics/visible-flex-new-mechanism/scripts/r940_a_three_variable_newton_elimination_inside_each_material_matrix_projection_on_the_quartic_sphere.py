"""Quartic position corrections on all 71 independent pieces of the 79 ppm family.
Use a separate displacement at every interior Bernstein control and one shared
endpoint at each joint, including the exchange-symmetric physical center.
All figures from this script are sampled diagnostics.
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

def rows(V,sym,groups,data,vel,scores,steps,ids,x,cut,limit,start_id):
 order=np.argsort(-scores[ids[0],ids[1],2])
 if len(order)>limit:
  u=ids[0][order];v=ids[1][order]
  blocks=(u//2)*(scores.shape[1]+1)+(v//3)
  lead=np.sort(np.unique(blocks,return_index=True)[1])[:int(.80*limit)]
  rest=np.ones(len(order),bool);rest[lead]=False
  order=order[np.r_[lead,np.flatnonzero(rest)[:limit-len(lead)]]]
 i=ids[0][order];j=ids[1][order]
 # At each active label take four real poses on each spectral side.
 # Permit the active directions to change in every inner iteration.
 H=data[i,j];r=scores[i,j,2];z=scores[i,j,3:5]
 n=71*steps+1
 ts=[];maxima=[]
 for sig in (1.,-1.):
  alpha=1.+sig*r*1.e-6
  distance=H[:,:,1:]-alpha[:,None,None]*z[:,None,:]
  w=sig*H[:,:,0]+np.sqrt(np.sum(distance*distance,axis=-1))
  maxima.append((w.max(axis=1)-r)/alpha)
  # First two nearest contacts. The others see competitors on
  # different links, even when the maximum lies near a joint.
  primary=np.argpartition(-w,1,axis=1)[:,:2]
  h=np.arange(2*n)
  for pos in primary.T:
   w[((h//n)==(pos[:,None]//n))&(np.abs(h-pos[:,None])<=max(1,steps//2))]=-np.inf
  secondary=np.argpartition(-w,1,axis=1)[:,:2]
  ts.append(np.hstack([primary,secondary]))
 origin=np.column_stack([.5*(maxima[0]-maxima[1]),z])*1.e-6
 cell_offsets.append(start_id+np.arange(len(i))*24)
 cell_centers.append(origin)
 a=np.repeat(i,8);b=np.repeat(j,8)
 c=np.hstack(ts).ravel()
 sign=np.tile(np.repeat([1.,-1.],4),len(i))
 mirrored=c>=n
 low=data[a,b,c]*(sign[:,None]*1.e-6)
 # The scalar geometry convention subtracts goal in every component.
 # Cancel that shift on the two traceless entries.
 low[:,1:]+=target
 low=low.ravel()
 b=np.where(mirrored,len(V.N.phi)-1-b,b)
 k=c%n
 l=k//steps;f=(k%steps)/steps
 r,s,t=V.mult
 T=V.maps
 J=joint_rows(T[1][0],a,b)
 K=joint_rows(T[2][0],a,b)
 J1=J.multiply(r[a,b,None])
 J2=J.multiply(s[a,b,None])+K.multiply(t[a,b,None])
 p1=V.pol[1,a,b]*r[a,b,None]
 p2=V.pol[1,a,b]*s[a,b,None]+V.pol[2,a,b]*t[a,b,None]
 u=vel[a,b,k,0];w=vel[a,b,k,1]
 def variation(J,pol,velocity):
  L=sum((J@g[2]).multiply(d[:,None]) for g,d in zip(T[1],velocity.T))
  return sp.hstack([L,sp.csr_matrix(pol*velocity[:,2,None])],format='csr')
 U=variation(J1,p1,u);W=variation(J2,p2,w)
 Z=variation(J1,p1,w)+variation(J2,p2,u)
 B=sp.vstack([(U+W).multiply(sign[:,None]),(U-W).multiply(sign[:,None]),
              Z.multiply((sign*np.where(mirrored,-1.,1.))[:,None])],format='csr')
 for jump,weight in enumerate(blend(f)):
  for p in np.unique(l[weight!=0.]):
   v=4*p+jump
   which=np.flatnonzero((l==p)&(weight!=0.))
   scalar=np.tile(weight[which],3)
   M=B[(which+np.arange(3)[:,None]*len(c)).ravel()]
   idx=(3*which+np.arange(3)[:,None]).ravel()
   if x is not None:low[idx]-=scalar*(M@x[v])
   if v==284:M=M@sym
   groups[v].append((idx+start_id,scalar,M))
 return low,len(i)

def inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,width,train=True):
 initial=done=sum(len(z) for z in batches)
 worst=0.;crossed=0;peak=0.;where=None;nf=0
 digest=hashlib.sha256()
 prev=71*steps+1
 sym=symmetric(grid)
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
  masks=prepare(setup,D,plan)
  V=basis(D,grid,False)
  m=len(D.N.v);h=az//2+1
  H=np.empty((m,h,prev*2,3));A=V.mult
  vel=np.empty((m,az+1,prev,2,3)) if train else None
  controls=base if x is None else base+x
  old=V.apply(controls[0])
  for name,k,t,Y,X,Z in D.visit(steps):
   if name=='affine' and t==1.:continue
   l=k+43*int(name=='cubic')
   p=l*steps+int(round(t*steps))
   if name=='affine':
    X=update(X,masks,l);Z=update(Z,masks,l+1)
    Y=(1.-t)*X+t*Z
   if not t:panel=[old]+[V.apply(controls[4*l+v]) for v in range(1,5)]
   F=Y+sum(w*Z for w,Z in zip(blend(t),panel))
   if abs(t-1.+1./steps)<1.e-9:old=panel[-1]
   L,R=pack(F,A)
   H[:,:,p]=L;H[:,:,p+prev]=R
   if train:
    u,w=whiten(F,A)
    vel[:,:,p,0]=u.transpose(1,2,0);vel[:,:,p,1]=w.transpose(1,2,0)
  assert np.isfinite(H).all() and np.max(abs(H))<400.
  scores=np.zeros((m,h,5))
  activate(H.ctypes.data,m*h,prev*2,cut if train else max(worst,cut),scores.ctypes.data)
  ii,jj=np.unravel_index(np.argmax(scores[:,:,2]),(m,h))
  if scores[ii,jj,2]>worst:
   worst=float(scores[ii,jj,2])
   where=[float(D.N.v[ii]),float(D.N.phi[jj])]
  peak=max(peak,float(scores[:,:,0].max()))
  digest.update(scores.astype('<f8').tobytes())
  idx=np.where(scores[:,:,2]>cut)
  nf+=len(idx[0])
  if train and len(idx[0]):
   values,extra=rows(V,sym,groups,H,vel,scores,steps,idx,x,cut,limit,done)
   if len(values):
    batches.append(values);done+=len(values);crossed+=extra
  del D,masks,V,H,vel
 report('ENVELOPE',az=az,n=n,steps=steps,worst=worst,where=where,compared_to_old=peak,
        above=nf,matrix_sites=crossed,added=done-initial,total=done,memory=memory(),
        sha256=digest.hexdigest(),elapsed=time.monotonic()-start)
 return worst


def safeguard(setup,grid,plan,groups,batches,x,goal,first):
 D=Domain(setup,setup.sites,400,3)
 V=basis(D,grid,False);C=symmetric(grid)
 ref=base if x is None else base+x
 initial=done=sum(len(r) for r in batches)
 hits=[0.,0.,0.,0.,0.];rows=[0,0]
 def append(i,t,e,P,k):
  nonlocal done
  idx=np.arange(done,done+len(e))
  for shift,h in enumerate(blend(t)):
   if not h:continue
   p=4*i+shift
   groups[p].append((idx,np.full(len(idx),h),P@C if p==284 else P))
   if x is not None:e=e-h*(P@x[p])
  batches.append(e+goal)
  done+=len(e);rows[k]+=len(e)
 masks=prepare(setup,D,plan)
 def update_scaled(T,masks,k,h):
  if k in masks:
   for s,b,a,p,r in masks[k]:T[:,a,s,b]+=h*r*p
  return T
 for i,t,F,Z in corrected(D,V,plan,ref,4):
  def normal(R):
   n=cross(R[2],R[1]);return n/np.sqrt(dot(n,n))
  if i<43:
   for k,h in [(i,1.-t),(i+1,t)]:
    if h:Z=update_scaled(Z,masks,k,h)
  w=normal(F)-normal(F-Z)
  hits[4]=max(hits[4],float(np.max(np.sqrt(dot(w,w)))))
  if t in (0.,.5,1.):
   for e,P in limits(V,Z[0],F[0],3,4*i+int(4*t),hits):
    append(i,t,e,P,1)
   length=np.sqrt(dot(Z[0],Z[0]))
   idx=distinct(length,.000124,3,105)
   if idx is not None:
    a,b=idx
    dz=Z[0][:,a,b]/length[idx]
    append(i,t,length[idx]-.000132,material(V,idx,{0:dz}),1)
  cut=.9968 if first and not t else .9979
  for e,P in focal(V,F,setup.cfg['R'],3,cut,170,.004,hits):
   append(i,t,e+.004*.0005,P,0)
 # The finest shoulder guard is independent of the whole-sphere grid.
 D=Domain(setup,setup.sites[17:24],960,7)
 V=basis(D,grid,False)
 for i,t,F,Z in corrected(D,V,plan,ref,8):
  if i>33:break
  if i<28:continue
  for e,P in focal(V,F,setup.cfg['R'],7,.99725,135,.006,hits):
   append(i,t,e+.006*.00055,P,0)
 assert sum(rows)==done-initial
 report('MARGINS',focus=float(hits[0]),deviation=float(hits[1]),initial_radius=hits[2],gap=hits[3],normal=hits[4],curvature=rows[0],movement=rows[1],
        elapsed=time.monotonic()-start,memory=memory())
 return max(.003*(hits[0]-.998),hits[1]-.000135,hits[2]-1.49329,.89635-hits[3],hits[4]-.05)*1.e6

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
   for(int i=0;i<8;i++){
     double c=(i<4?-1.:1.)-eps;
     Form R=residual[i]+z*c;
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
   for(int k=0;k<20;k++){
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
 for(int i=0;i<n;i++){
   Project site{Y+8*i,R+8*i,eps,{},{}};
   error=std::max(error,site.minimize(z[i]));
 }
 return error;
}
'''
 Path('pricing.cpp').write_text(src)
 subprocess.run(['g++','-std=c++17','-ffp-contract=off','-shared','-fPIC','-O3','pricing.cpp','-o','price.so'],check=True)
 f=ctypes.CDLL('./price.so').project
 f.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_double]
 f.restype=ctypes.c_double
 def run(Z,centers,goal):
  Z=np.ascontiguousarray(Z)
  out=np.empty_like(Z)
  assert Z.shape==(len(centers),8,3) and centers.flags['C_CONTIGUOUS']
  res=f(len(centers),Z.ctypes.data,out.ctypes.data,centers.ctypes.data,goal)
  assert np.isfinite(out).all() and np.isfinite(centers).all()
  return out,res
 return run

def correction(Y):
 # Identify [[a+x,y],[y,a-x]] with (a,x,y). Orthogonal
 # projection onto positive semidefinite symmetric matrices.
 a=Y[:,:,0];x=Y[:,:,1];y=Y[:,:,2]
 r=np.hypot(x,y)
 p=np.maximum(a+r,0.);q=np.maximum(a-r,0.)
 f=.5*(p-q)/np.maximum(r,1.e-30)
 return np.stack([.5*(p+q),f*x,f*y],axis=-1)


def error_bound(R,P,centers,coef,goal):
 # A rank-deficient Hessian need not supply any modulus for the unknown
 # center. Balance the candidate stresses by adding one PSD matrix on
 # each side. The primal-dual gap instead bounds the physical projection.
 grad=np.sum(P*coef,axis=1)
 split=correction(np.stack([grad,-grad],axis=1))
 split[:,0]/=1.+goal
 split[:,1]/=1.-goal
 inactive=P-R-coef*centers[:,None,:]
 rhs=.5*np.sum(split**2,axis=(1,2))
 for j in (0,1):
  T=inactive[:,4*j:4*j+4]
  rhs+=np.min(np.einsum('ijk,ik->ij',T,split[:,j]),axis=1)
 return float(np.sqrt(2.*np.maximum(rhs.max(),0.)))
def perturbation(Y):
 return Y[:,:,0]+np.hypot(Y[:,:,1],Y[:,:,2])

def fit(setup,grid,plan,groups,E,cycles,goal,mu,accepted):
 D=Domain(setup,setup.sites,80,1)
 G=basis(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,(_,_,Y) in enumerate(physical(D,plan,4)):
  rows=groups[i]
  if not rows:continue
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([w for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(0 if not i else 1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00012*G.reg+.05*sum(A.T@A for A in M)
  if i==284:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu if i%4==0 else 1.5*mu
  # Scale both incidences of a split row by sqrt of the true Bernstein weight.
  assert coeff.min()>0.
  coeff=np.sqrt(coeff)
  B=B.multiply(coeff[:,None]).tocsr()
  solve=factor(B.T@B+reg*Z+W.T@W)
  prev=np.zeros(Z.shape[0]) if accepted is None else accepted[i]
  if i==284 and accepted is not None:
   prev=sp.linalg.lsqr(C,prev,atol=1.e-12,btol=1.e-12)[0]
   assert np.max(abs(C@prev-accepted[i]))<1.e-11
  # Center both the splitting variables and the differential penalty
  # on the previously accepted physical positions.
  bias=reg*(Z@prev)
  parts.append((i,idx,coeff,B,W,limit,w,solve,B@prev,limit+W@prev,bias))
  np.add.at(denom,idx,coeff*coeff)
 indices=np.concatenate(cell_offsets)[:,None,None]+np.arange(24).reshape(1,8,3)
 centers=np.vstack(cell_centers)
 sign=np.repeat([1.,-1.],4)
 coef=(-sign-goal)[None,:,None]
 # Eliminate the three free tensor components from each spectral
 # projection. The physical incidences have sum of squared weights one.
 scalar=np.ones(len(E),bool)
 scalar[indices]=False
 assert denom.min()>0. and np.max(abs(denom[indices]-1.))<1.e-12
 report("SYSTEM",labels=len(indices),matrix_rows=8*len(indices),geometry=int(scalar.sum()),
        memory=memory(),elapsed=time.monotonic()-start)
 x=np.zeros((285,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E-goal
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b,bias in parts:
   r=solve(B.T@a+W.T@(b-L)+bias)
   x[i]=C@r if i==284 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   if it==0 or (it+1)%20==0:np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  adjust[indices],error=prox(residual[indices],centers,goal)
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b,bias=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.998*w)-v)
  if it==0 or (it+1)%20==0:
   gap=error_bound(residual[indices],adjust[indices],centers,coef,goal)
   v=perturbation(motion[indices]+coef*centers[:,None,:])
   report('ROUND',it=it+1,balance=error,projection_bound=gap,metric=float((goal+v.max())*1.e6),geometry=float(motion[scalar].max()*1.e6),
          above=int((v>0.).sum()),memory=memory(),elapsed=time.monotonic()-start)
 return x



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

def compare_steps(setup,grid,plan,x,destination,az,n,steps):
 # Evaluate the exact quadratic dependence of all sampled Gram entries on
 # the fraction of a proposed displacement. No linearized envelopes here.
 factors=np.array([0.,.05,.10,.2,.4,.7,1.])
 proposed=destination-x
 prev=71*steps+1
 width=6
 peak=np.full(len(factors),64.)
 locations=np.zeros((len(factors),2))
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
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
 report('SEARCH',az=az,n=n,steps=steps,prices=peak.tolist(),where=locations.tolist(),
        memory=memory(),elapsed=time.monotonic()-start)
 return factors,peak

def main():
 global prox,activate,base,scan,cell_offsets,cell_centers,target
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel as first_per_block
 prox=prox_kernel()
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
 base=np.load('quartic-pressure.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='6d8ad583b9fefbe9eb48a0aeb1eebdca50e45bc7b297ae11a64257aa31e28193'
 groups=[[] for _ in range(285)];batches=[];x=None;best=1.e9;saved=None
 accepted=np.zeros_like(base)
 phases=[(400,4,6,74.,192),(460,4,7,73.9,209),(550,4,8,73.8,235),
         (620,5,9,73.6,242),(700,6,10,73.5,252)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,7)
  guard=safeguard(setup,grid,plan,groups,batches,x,goal*1.e-6,it==0)
  E=np.concatenate(batches)
  raw=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu,accepted)
  factors,values=compare_steps(setup,grid,plan,accepted,raw,560,5,9)
  step=int(np.argmin(values))
  s=float(factors[step])
  # Run separation on a longer step too. It can reveal new contacts
  # even when the actual proposal is rejected on the comparison grid.
  trial=min(1.,max(.28,1.8*s))
  x=accepted+trial*(raw-accepted)
  accepted=accepted+s*(raw-accepted)
  saved=accepted.copy()
  report('ACCEPT',it=it+1,step=s,price=float(values[step]),test=trial,count=len(E),
         table=hashlib.sha256((base+accepted).astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
 if saved is None:saved=np.zeros_like(base)
 out=Path('reduced-quartic.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 pool.shutdown()
 audit(setup,grid,plan,base+saved,960,9,14)
if __name__=='__main__':main()