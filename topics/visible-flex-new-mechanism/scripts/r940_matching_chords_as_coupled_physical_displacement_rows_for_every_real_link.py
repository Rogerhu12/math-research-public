"""Free-metric position search on the physical 142-link trajectory.
Recover sampled common-center violations, then eliminate the unknown
comparison tensor from each cut using two or four matching rays.
No assertion of interval feasibility or of attainment after sampling.
"""
import subprocess,ctypes
from r940_joint_low_mode_normal_and_tangential_positions_against_one_moving_physical_middle import validate
from itertools import combinations
from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import code,pack
from r940_accumulate_relinearized_material_contacts_at_the_true_updated_middle import joint_rows
from r940_freeze_the_recovered_physical_middle_and_refine_all_71_displacements import (
 np,sys,time,start,json,hashlib,Path,report,Files,OriginalDomain as Domain,
 sp,memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,score)

def kernel():
 body=code.replace('v[4]=z.y;threshold=high;', 'v[4]=z.y;')
 assert body!=code
 Path('activate.cpp').write_text(body)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','activate.cpp','-o','activate.so'],check=True)
 f=ctypes.CDLL('./activate.so').score
 f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_void_p]
 f.restype=None
 return f

def normalize(v):
 r=np.linalg.norm(v,axis=-1)
 return np.where((r<1.e-14)[...,None],np.array([1.,0.]),v/np.maximum(r[...,None],1.e-14))
def cross(u,v):return u[...,0]*v[...,1]-u[...,1]*v[...,0]
def scalar(v,w):return np.einsum('...k,...k->...',v,w)
def expose(H,z,r,sign):
 t=1.+sign*r*1.e-6
 v=sign*(H[:,:,1:]-t[:,None,None]*z[:,None])
 p=sign*H[:,:,0]+np.linalg.norm(v,axis=-1)
 ids=np.argpartition(-p,3,axis=1)[:,:4]
 rows=np.arange(len(H))[:,None]
 return ids,normalize(v[rows,ids])
def duo(H,u):
 # Exact maximizing direction of a fixed pair, with two
 # reselections of the high and low poses in that direction.
 row=np.arange(len(H));rho=0.
 for _ in range(3):
  p=H[:,:,0]+np.einsum('ijk,ik->ij',H[:,:,1:],u)
  i=p.argmax(axis=1);j=p.argmin(axis=1)
  a=H[row,i];b=H[row,j]
  s=a-b;t=a+b;t[:,0]+=2.e6
  c=s[:,0];d=t[:,0];w=s[:,1:];v=t[:,1:]
  A=d*d-scalar(v,v);B=c*d-scalar(w,v);C=c*c-scalar(w,w)
  rho=(B+np.sqrt(np.maximum(B*B-A*C,0.)))/A
  u=normalize(w-rho[:,None]*v)
 return rho*1.e6,i,j,u

def witness(H,fitted):
 r=fitted[:,2];z=fitted[:,3:5]
 plus,U=expose(H,z,r,1.)
 minus,V=expose(H,z,r,-1.)
 n=len(H);idx=np.arange(n)
 best=np.zeros(n);weights=np.zeros((n,4));times=np.zeros((n,4),dtype=int)
 rays=np.zeros((n,4,2))
 for u in (U[:,0],U[:,1],V[:,0],V[:,1]):
  rho,i,j,v=duo(H,u)
  win=rho>best
  best[win]=rho[win];weights[win]=[1.,0.,-1.,0.]
  times[win,0]=i[win];times[win,2]=j[win]
  rays[win,0]=v[win];rays[win,2]=v[win]
 # Crossing chords on the doubled-angle circle.
 for i,j in combinations(range(4),2):
  a=U[:,i];u=U[:,j]-a
  for p,q in combinations(range(4),2):
   b=V[:,p];v=V[:,q]-b
   det=cross(u,v);nz=np.abs(det)>1.e-10
   h=cross(b-a,v)/np.where(nz,det,1.)
   l=cross(b-a,u)/np.where(nz,det,1.)
   good=nz&(h>0.)&(h<1.)&(l>0.)&(l<1.)
   if not good.any():continue
   def price(row,w):return H[idx,row,0]+scalar(H[idx,row,1:],w)
   A=(1.-h)*price(plus[:,i],a)+h*price(plus[:,j],U[:,j])
   B=(1.-l)*price(minus[:,p],b)+l*price(minus[:,q],V[:,q])
   value=(A-B)/(2.+1.e-6*(A+B))
   win=good&(value>best)
   if win.any():
    best[win]=value[win]
    rays[win]=np.stack([a,U[:,j],b,V[:,q]],axis=1)[win]
    times[win]=np.stack([plus[:,i],plus[:,j],minus[:,p],minus[:,q]],axis=1)[win]
    weights[win]=np.stack([1.-h,h,-1.+l,-l],axis=1)[win]
 row=np.arange(n)[:,None]
 G=H[row,times];P=1.+1.e-6*(G[:,:,0]+scalar(G[:,:,1:],rays))
 A=np.maximum(weights,0.);B=-np.minimum(weights,0.)
 assert np.max(abs(np.einsum('ij,ijk->ik',weights,rays)))<1.e-7
 L=scalar(P,A);R=scalar(P,B)
 true=(L-R)/(L+R)
 assert np.max(abs(true*1.e6-best))<1.e-6
 gamma=4.*(R[:,None]*A-L[:,None]*B)/(L+R)[:,None]**2
 return true,times,rays,gamma


def rows(V,sym,groups,data,vel,scores,steps,ids,x,cut,limit,start_id):
 order=np.argsort(-scores[ids[0],ids[1],2])[:limit]
 i=ids[0][order];j=ids[1][order]
 low,clock,rays,gamma=witness(data[i,j],scores[i,j])
 keep=low>cut*1.e-6
 if not np.any(keep):return np.empty(0),0
 i=i[keep];j=j[keep];low=low[keep]
 clock=clock[keep];rays=rays[keep];gamma=gamma[keep]
 four=int(np.sum(np.count_nonzero(gamma,axis=1)==4))
 site,atom=np.where(gamma!=0.)
 a=i[site];b=j[site];c=clock[site,atom]
 mirrored=c>=71*steps+1
 b=np.where(mirrored,len(V.N.phi)-1-b,b)
 k=c%(71*steps+1)
 l=k//steps;f=(k%steps)/steps
 v=rays[site,atom]
 theta=.5*np.arctan2(v[:,1],v[:,0])*np.where(mirrored,-1.,1.)
 u=np.cos(theta);w=np.sin(theta)
 r,s,t=V.mult
 q=r[a,b]*u+s[a,b]*w;z=t[a,b]*w
 T=V.maps
 J=joint_rows(T[1][0],a,b).multiply(q[:,None])+joint_rows(T[2][0],a,b).multiply(z[:,None])
 W=[J@g[2] for g in T[1]]
 pol=V.pol[1,a,b]*q[:,None]+V.pol[2,a,b]*z[:,None]
 speed=(vel[a,b,k,0]*u[:,None]+vel[a,b,k,1]*w[:,None])*gamma[site,atom,None]
 B=sum(P.multiply(y[:,None]) for P,y in zip(W,speed.T))
 B=sp.hstack([B,sp.csr_matrix(pol*speed[:,2,None])],format='csr')
 for jump,weight in ((0,1.-f),(1,f)):
  for p in np.unique(l[weight>0.]):
   v=p+jump
   which=np.flatnonzero((l==p)&(weight>0.))
   scalar=weight[which]
   M=B[which]
   idx=site[which]
   if x is not None:np.add.at(low,idx,-scalar*(M@x[v]))
   if v==71:M=M@sym
   groups[v].append((idx+start_id,scalar,M))
 return low,four

def inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,width,train=True):
 initial=done=sum(len(z) for z in batches)
 worst=0.;crossed=0;peak=0.;where=None;nf=0
 digest=hashlib.sha256()
 prev=71*steps+1
 sym=symmetric(grid)
 for lo in range(0,len(setup.sites)-1,width):
  D=Domain(setup,setup.sites[lo:lo+width+1],az,n)
  masks=prepare(setup,D,plan)
  V=Cart(D,grid,False)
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
   if not t:new=V.apply(controls[l+1])
   F=Y+(1.-t)*old+t*new
   if abs(t-1.+1./steps)<1.e-9:old=new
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
        above=nf,crossings=crossed,added=done-initial,total=done,memory=memory(),
        sha256=digest.hexdigest(),elapsed=time.monotonic()-start)
 return worst


def fit(setup,grid,plan,groups,E,cycles,goal,mu):
 D=Domain(setup,setup.sites,60,1)
 mask=prepare(setup,D,plan)
 G=Cart(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,Y in enumerate(positions(D,mask)):
  rows=groups[i]
  if not rows:continue
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([w for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(1,Y+G.apply(base[i]))
  M=G.maps[0]
  Z=H+.00003*G.reg+.05*sum(A.T@A for A in M)
  if i==71:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu
  solve=factor(B.T@B+reg*Z+W.T@W)
  parts.append((i,idx,coeff,B,W,limit,w,solve,np.zeros(len(idx)),limit.copy()))
  np.add.at(denom,idx,coeff*coeff)
 assert denom.min()>0.
 x=np.zeros((72,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b in parts:
   r=solve(B.T@a+W.T@(b-L))
   x[i]=C@r if i==71 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.9985*w)-v)
  if it==0 or (it+1)%20==0:
   report('ROUND',it=it+1,peak=float(motion.max()*1.e6),above=int((motion>goal).sum()),
          memory=memory(),elapsed=time.monotonic()-start)
 return x

def main():
 global activate,base
 activate=kernel()
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 base=np.load('joint-iterated.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='fceb54d289d63a558c3a6ac30af589452b2ce3ca805dfa27776fbe0c055ddf85'
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(600,5,2,goal-1.5,2200),(720,6,2,goal-.5,1900),(600,6,3,goal-.25,1800),
         (720,7,3,goal,1800),(840,7,3,goal,1700),(960,8,4,goal,1600)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=inspect(setup,grid,plan,base,x,groups,batches,az,n,steps,cut,limit,10)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases) or peak<=goal:break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 out=Path('pressure-position.npz')
 np.savez(out,x=base+saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256((base+saved).astype('<f8').tobytes()).hexdigest())
 del groups,batches
 peak=inspect(setup,grid,plan,base,saved,None,[],960,9,4,goal-3.,0,8,False)
 digest=validate(setup,grid,plan,base+saved,960,9,4,[1.])
 report('DONE',sha256=digest,peak=peak,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
