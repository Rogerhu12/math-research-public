"""Fixed H1 from the repaired middle of the forty-span input.
Interpolate actual Cartesian corrections on each time link. Select
material and curvature rows on the whole motion and revisit them on
different clocks and spatial grids. Numerical search only.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed

from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
import gc

R=.29869
fweight=.0015
margin=56.
tolerance=58.
stretch_unit=0.
width=.012
frac=.42
base=np.arcsinh(1./width)
def geodesic(r):
 t=1./np.hypot(r,width)
 return (1.-frac)*r+frac/base*np.arcsinh(r/width),1.-frac+frac/base*t,-frac/base*r*t**3

def grid(radial,angular,L,C,fixed):
 global nr,na,block,size,symmetry,amplitude,lock
 nr=radial;na=angular
 block=3*(nr+1)*(na+1)+3
 size=block*(3 if fixed else 4)
 lock=fixed
 # Physical coefficient amplitudes depend only on their own indices.
 x=np.linspace(0.,1.,50001)
 r=np.interp(np.arange(nr+1)/nr,geodesic(x)[0],x)
 amplitude=1.7e-6/np.hypot(nr*geodesic(r)[1]/L,2.*na/(np.pi*C*np.maximum(1.-r,1./nr)))
 # A single independent jet across the quarter turn of the middle.
 ids=np.arange(block)
 q=ids[:-3].reshape(nr+1,na+1,3)
 q[:,:,1]=q[:,::-1,0].copy()
 q[:,:,2]=np.minimum(q[:,:,2],q[:,::-1,2])
 ids[-2]=ids[-3]
 symmetry=ids

def basis(x):
 y=1.-x
 def mat(*a):return np.stack(a,axis=1)/6.
 return [mat(y**3,4.-6.*x*x+3.*x**3,4.-6.*y*y+3.*y**3,x**3),
         mat(-3.*y*y,-12.*x+9.*x*x,12.*y-9.*y*y,3.*x*x),
         mat(6.*y,-12.+18.*x,-12.+18.*y,6.*x)]


def design(P):
 r,p,L,M=P.T
 y,g,d2=geodesic(r)
 u=np.clip(y*nr,0.,nr)
 v=np.clip(p*na*(2./np.pi),0.,na)
 i=np.minimum(nr-1,u.astype(np.int32));j=np.minimum(na-1,v.astype(np.int32))
 wr=basis(u-i);wa=basis(v-j)
 a=i[:,None]+np.arange(-1,3);b=j[:,None]+np.arange(-1,3)
 c=abs(a);d=np.minimum(abs(b),2*na-b)
 interior=(c<=nr-2)[:,:,None]
 signs=np.stack([np.broadcast_to(np.sign(na-b)[:,None,:],(len(r),4,4)),
                 np.broadcast_to(np.sign(b)[:,None,:],(len(r),4,4)),
                 np.broadcast_to(np.sign(a)[:,:,None],(len(r),4,4))],axis=3)*interior[:,:,:,None]
 c=np.minimum(nr,c)
 ids=(c[:,:,None]*(na+1)+d[:,None,:])*3
 ids=ids[:,:,:,None]+np.arange(3)
 H=[]
 for x,y in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  h=wr[x]*(nr*g/L)[:,None]**x
  if x==2:h+=wr[1]*(nr*d2/(L*L))[:,None]
  k=wa[y]*(2.*na/(np.pi*M))[:,None]**y
  H.append(((amplitude[c]*h)[:,:,None]*k[:,None,:])[:,:,:,None]*signs)
 return ids.reshape(len(r),16,3),np.stack(H,axis=1).reshape(len(r),6,16,3)

def direction(G,E):
 a,b,c=G.T
 t=E.T
 sign=np.where(t[0]<0.,-1.,1.)
 w=.5*np.arctan2(sign*t[2],sign*t[1])
 y=np.sin(w)*np.sqrt(a/(a*c-b*b))
 x=np.cos(w)/np.sqrt(a)-b/a*y
 return x,y,sign


def profile(x,w):
 u=x/w
 t=np.maximum(0.,1.-u**2)
 return t**4,-8.*u*t**3/w,8.*(7.*u**2-1.)*t**2/(w*w)

def patch(P):
 v,p,L,M=P.T
 a,b,c=profile(v-.07319,.00276)
 X=np.zeros((len(v),6,3))
 for flip in (0,1):
  z=-p if flip else p-np.pi/2
  f,g,h=profile(z,np.pi/480.)
  D=np.stack([.67*.1916496287*z,np.full_like(z,-.9795842459),np.full_like(z,.2010340898)],axis=1)
  D1=np.array([.67*.1916496287,0.,0.])
  if flip:
   D=D[:,[1,0,2]]
   D1=D1[[1,0,2]]
   g=-g
   D1=-D1
  K=lambda t:t[:,None]*D
  J=lambda t:t[:,None]*D1
  X+=np.stack([K(a*f),K(b*f/L),K(a*g/M)+J(a*f/M),
     K(c*f/(L*L)),K(b*g/(L*M))+J(b*f/(L*M)),K(a*h/(M*M))+2.*J(a*g/(M*M))],axis=1)
 return 594.e-9*X

def dot3(a,b):return np.sum(a*b,axis=-1)
def tensor(Y):
 U,V=Y[:,1],Y[:,2]
 return np.stack([dot3(U,U),dot3(U,V),dot3(V,V)],axis=1)
def facts(Y,H):
 U,V=Y[:,1],Y[:,2]
 G=tensor(Y)
 normal=np.cross(U,V)
 normal/=np.sqrt(dot3(normal,normal))[:,None]
 sec=np.stack([dot3(Y[:,j],normal) for j in (3,4,5)],axis=1)
 e=np.stack(sym_frame(H.T,(G-H).T),axis=1)*1.e6
 k=np.stack(sym_frame(G.T,sec.T),axis=1)
 def norm(a):return abs(a[:,0])+np.hypot(a[:,1],a[:,2])
 return norm(e),1.e6*(R*norm(k)-1.),e,k,G,normal

def partial(Y,H,focal):
 cost,curv,e,k,G,N=facts(Y,H)
 x,y,sign=direction(G if focal else H,k if focal else e)
 x=x[:,None];y=y[:,None];s=sign[:,None]
 X,W=Y[:,1],Y[:,2]
 V=x*X+y*W
 grad=np.zeros_like(Y)
 if not focal:
  grad[:,1]=2.e6*s*x*V;grad[:,2]=2.e6*s*y*V
  return grad,cost
 Z=x*x*Y[:,3]+2.*x*y*Y[:,4]+y*y*Y[:,5]
 a,b,c=G.T;det=a*c-b*b
 m=dot3(Z,X);n=dot3(Z,W)
 u=((m*c-n*b)/det)[:,None];v=((n*a-m*b)/det)[:,None]
 out=R*s*N;q=2.*(1.+1.e-6*curv[:,None])*V
 grad[:,1]=-x*q-u*out;grad[:,2]=-y*q-v*out
 grad[:,3]=x*x*out;grad[:,4]=2.*x*y*out;grad[:,5]=y*y*out
 return grad*(1.e6*fweight),fweight*(curv+margin)

def setup_grid(P,stage):
 grid(stage[0],stage[1],P[0,2],axis_scale,True)
 return design(P)

def spatial_map(P,stage):
 ids,G=setup_grid(P,stage)
 col=np.broadcast_to(ids[:,None],G.shape).transpose(0,1,3,2)
 M=sp.csr_matrix((G.transpose(0,1,3,2).ravel(),col.ravel(),np.arange(0,G.size+1,16)),
      shape=(len(P)*18,block))
 M.sum_duplicates();M.eliminate_zeros()
 return M

def interp(t):
 i=min(int(t),70)
 return i,t-i

def pose(F):
 return np.moveaxis(F.reshape(6,3,-1),-1,0).copy()

def visit(inputs,n,az,steps,fields,lo=0.,hi=71.):
 global axis_scale
 setup,old,plan,base=inputs
 width=max(1,63000//(n*(az+1)))
 for first in range(0,102,width):
  last=min(first+width,102)
  D=Domain(setup,setup.sites[first:last+1],az,n)
  G=geometry_basis(D,old,False)
  r,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
  P=np.stack([np.broadcast_to(a,r.shape).ravel() for a in (r,p,D.N.L,D.lam)],axis=-1)
  if not first:axis_scale=float(P[0,3])
  delta=patch(P)
  for k,t,F in seed(D,plan,1):
   if k+t==71:break
  assert k+t==71
  Y=pose(F+G.apply(base[71]))+delta
  H=tensor(Y)
  if first==0:
   assert np.max(abs(Y[:az+1,0]-Y[az::-1,0][:,[1,0,2]]))<1.e-8
  maps=[(spatial_map(P,stage),z) for stage,z in fields]
  for k,t,F in seed(D,plan,steps):
   s=k+t
   assert 0.<=s<=71.
   if s<lo:continue
   if s>hi:break
   X=pose(F+G.apply((1.-t)*base[k]+t*base[k+1]))
   Y=X+max(0.,1.-128.*(71.-s))*delta
   for M,z in maps:
    w=(1.-t)*z[k]+t*z[k+1]
    Y=Y+(M@w).reshape(-1,6,3)+X*(stretch_unit*w[-3:])
   yield first,s,P,X,Y,H
  del X,Y,F,P,H,maps,G,delta,D
  gc.collect()

def take(a,lo,num):
 i=np.flatnonzero(a>lo)
 if len(i)>num:i=i[np.argpartition(a[i],-num)[-num:]]
 return i

def inspect(inputs,n,az,steps,fields,train):
 selected=[];rec=[]
 for first,s,P,X,Y,H in visit(inputs,n,az,steps,fields):
  cost,curv=facts(Y,H)[:2]
  dist=np.linalg.norm(Y[:,0]-X[:,0],axis=1)
  idx=int(np.argmax(cost))
  rec.append([s,cost[idx],curv.max(),dist.max(),np.linalg.norm(Y[:,0],axis=1).max(),
              P[idx,0],P[idx,1],Y[0,0,0]-Y[az,0,1] if first==0 else 0.,len(P)])
  if s==71:assert cost.max()<.0001
  if train and s<71:
   hotspots=maximum_filter(cost.reshape(-1,az+1),size=(3,3),mode='nearest').ravel()
   a=take(cost,69.,150)
   b=take(np.where(cost>=hotspots,cost,-1.),71.,110)
   c=take(curv,-640.,70)
   ids=np.unique(np.r_[a,b,c])
   if len(ids):selected.append((P[ids],np.full(len(ids),s),X[ids],Y[ids],H[ids]))
 q=np.array(rec);at=q[q[:,1].argmax()]
 initial=q[q[:,0]==0.]
 summary=dict(n=n,az=az,steps=steps,stage=len(fields),top=at[1],where=[at[0],at[5],at[6]],
  focal=q[:,2].max(),motion=q[:,3].max(),first=initial[:,3].max(),radius=initial[:,4].max(),
  axis=initial[0,7],rows=q[:,8].sum(),selected=sum(len(x[0]) for x in selected))
 report('RETEST',**summary,memory=memory(),elapsed=time.monotonic()-start)
 if not train:return summary
 return summary,tuple(np.concatenate(v) for v in zip(*selected))

def matrix(P,T,A,stage):
 rows=[]
 for a in range(0,len(P),4600):
  sl=slice(a,a+4600);m=len(P[sl])
  ids,G=setup_grid(P[sl],stage)
  col=np.broadcast_to(ids[:,None],G.shape).transpose(0,1,3,2)
  col=np.concatenate([col,np.broadcast_to(np.arange(block-3,block)[None,None,:,None],(m,6,3,1))],axis=3)
  raw=np.concatenate([G.transpose(0,1,3,2),A[sl,:,:,None]*stretch_unit],axis=3)
  k=T[sl].astype(np.int64);t=T[sl]-k
  data=[]
  for i in (0,1):
   index=col+block*(k+i)[:,None,None,None]
   W=(1.-t if not i else t)*(k+i<71)
   Z=raw*W[:,None,None,None]
   data.append(sp.csr_matrix((Z.ravel(),index.ravel(),np.arange(0,Z.size+1,17)),
           shape=(18*m,72*block)))
  M=data[0]+data[1]
  M.sum_duplicates();M.eliminate_zeros()
  rows.append(M)
 return sp.vstack(rows,format='csr')

def solve(data,stage,count,tolerance):
 P,T,X,A,H=data
 D=matrix(P,T,X,stage)
 D.sum_duplicates();D.sort_indices()
 z=np.zeros(72*block)
 initial=T==0.
 def status(w):
  Y=A+(D@w).reshape(-1,6,3)
  cost,curv=facts(Y,H)[:2]
  dist=np.linalg.norm(Y[:,0]-X[:,0],axis=1)
  val=cost.max()+.01*max(0.,curv.max()+15.)+.25*max(0.,dist.max()*1.e6-75.)
  if np.any(initial):val+=.45*max(0.,dist[initial].max()*1.e6-38.)
  return Y,cost,curv,val
 Y,cost,curv,best=status(z)
 def jac(ids,focal):
  grad,num=partial(Y[ids],H[ids],focal)
  index=18*ids[:,None]+np.arange(18)
  Q=sp.csr_matrix((grad.ravel(),index.ravel(),np.arange(0,grad.size+1,18)),shape=(len(ids),D.shape[0]))
  Q.eliminate_zeros()
  J=Q@D
  J.sum_duplicates();J.eliminate_zeros()
  return J,num
 rng=np.random.default_rng(1927)
 u=rng.standard_normal(len(z));u[-block:]=0.
 dy=(D@u).reshape(-1,6,3);hh=.0001
 for f in (False,True):
  reference=curv if f else cost
  ids=np.argsort(-reference)[:800]
  a=facts(Y[ids]+hh*dy[ids],H[ids])[int(f)]
  b=facts(Y[ids]-hh*dy[ids],H[ids])[int(f)]
  dv=(a-b)/(2.*hh)*(fweight if f else 1.)
  err=np.max(abs(jac(ids,f)[0]@u-dv))
  report('DIRECTION',focal=f,error=err,maximum=abs(dv).max())
  assert err<.12
 del u,dy
 cache=[];delta=2.1;eta=.009;stalls=0
 for it in range(count):
  peak=cost.max()
  report('PROGRESS',iteration=it,price=peak,focus=curv.max(),clock=T[cost.argmax()],
         objective=best,elapsed=time.monotonic()-start,memory=memory())
  if peak<=tolerance or stalls>=4:break
  target=max(tolerance,peak-delta)
  cut=[]
  for f in (False,True):
   ids=take(curv if f else cost,-margin if f else target-.35,1400 if f else 7500)
   if not len(ids):continue
   J,h=jac(ids,f)
   cut.append((J,h-J@z,np.full(len(ids),float(not f))))
   if f:continue
   # The other sign and tangents around a repeated eigenvalue
   # must be inserted even when the first directional test fails.
   c0,k0,e,_,_,_=facts(Y[ids],H[ids])
   gap=np.hypot(e[:,1],e[:,2])
   lo=gap-np.abs(e[:,0])
   for rot in (1,2,3,4,5):
    where=np.flatnonzero((lo>target-.6) if rot==1 else (2.*gap<c0-target+1.))
    if not len(where):continue
    a=ids[where]
    signed=e[where].copy()
    if rot==1:signed[:,0]=-np.where(signed[:,0]<0.,-1.,1.)
    else:
     w=rot*np.pi/2.
     signed[:,1]=np.cos(w)
     signed[:,2]=np.sin(w)
    xx,yy,sg=direction(H[a],signed)
    Cx,Cy=Y[a,1],Y[a,2]
    vv=xx[:,None]*Cx+yy[:,None]*Cy
    price=sg*1.e6*(dot3(vv,vv)-1.)
    grad=np.zeros_like(Y[a])
    grad[:,1]=2.e6*(sg*xx)[:,None]*vv
    grad[:,2]=2.e6*(sg*yy)[:,None]*vv
    index=18*a[:,None]+np.arange(18)
    Q=sp.csr_matrix((grad.ravel(),index.ravel(),np.arange(0,grad.size+1,18)),shape=(len(a),D.shape[0]))
    Q.eliminate_zeros()
    J=Q@D;J.sum_duplicates();J.eliminate_zeros()
    cut.append((J,price-J@z,np.ones(len(a))))
  if not cut:break
  cache.append(cut)
  if len(cache)>4:cache.pop(0)
  flat=sum(cache,[])
  C=sp.vstack([v[0] for v in flat],format='csr')
  free,index=np.unique(C.indices,return_inverse=True)
  B=sp.csr_matrix((C.data,index,C.indptr),shape=(C.shape[0],len(free)))
  rhs=np.concatenate([v-target*r for _,v,r in flat])+B@z[free]
  def obj(y):
   w=B.T@y
   return .5*(w@w+eta*(y@y))-rhs@y,B@w+eta*y-rhs
  res=minimize(obj,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(rhs),
               options=dict(maxiter=180,ftol=1.e-11))
  change=-(B.T@res.x)
  step=1.;success=False
  for retry in range(8):
   trial=z.copy();trial[free]+=step*change
   cand=status(trial)
   if cand[-1]<best-1.e-6:
    gain=best-cand[-1]
    Y,cost,curv,best=cand
    z=trial;success=True;stalls=0
    eta=max(1.e-5,.86*eta)
    delta=np.clip(delta*.45+gain,.2,4.)
    break
   step*=.5
  if not success:
   stalls+=1;delta=max(.08,.62*delta);eta*=.48
  report('ACCEPT',accepted=success,length=step,rows=len(rhs),freedom=len(free),target=target)
 assert not z[-block:].any()
 return z.reshape(72,block)


# Every complete training grid is kept until the end of the solve.
# There are no world scalings. The exact spline support permits
# sharing all unaffected prices, including sites never selected.
class Atlas:
 def __init__(self,P,H,stage):
  self.P=P;self.H=H
  maps=[spatial_map(P[a:a+5500],stage) for a in range(0,len(P),5500)]
  self.M=sp.vstack(maps,format='csr')
  self.j=np.minimum(na-1,np.floor(P[:,1]*na*(2./np.pi)).astype(int))
  self.i=np.minimum(nr-1,np.floor(geodesic(P[:,0])[0]*nr).astype(int))

 def delta(self,w):
  # Cubics on a cell at i,j use indices from i-1 to i+2
  # and j-1 to j+2, reflected at the four rectangle boundaries.
  mark=np.any(w[:-3].reshape(nr+1,na+1,3)!=0.,axis=2)
  on=maximum_filter(mark,size=5,mode='nearest')
  ix=np.flatnonzero(on[self.i,self.j])
  if not len(ix):return None,None
  k=(18*ix[:,None]+np.arange(18)).ravel()
  d=(self.M[k]@w if len(ix)<len(self.P)//5 else (self.M@w)[k])
  return ix,d.reshape(-1,6,3)

class Block:
 def __init__(self,atlas,t,X,Y):
  self.grid=atlas;self.t=t;self.Y=Y
  self.A=X[:,0,:].copy()
  self.E,self.K=facts(Y,atlas.H)[:2]
  self.watch=np.empty(0,dtype=int)
  self.peak=self.E.max();self.focal=self.K.max()
  self.heat=float(self.peak)
  self.motion=np.sqrt(dot3(self.Y[:,0]-self.A,self.Y[:,0]-self.A)).max()
  assert self.motion<.00003 and self.focal<-50.

 def row(self,ids):
  P,H=self.grid.P,self.grid.H
  return P[ids],np.full(len(ids),self.t),self.Y[ids],self.Y[ids],H[ids]

 def price(self):
  i=np.argmax(self.E)
  return [self.t,self.peak,self.focal,self.motion,*self.grid.P[i,:2]]

 def choose(self,gate,gap):
  regular=take(self.E,gate,650)
  focus=take(self.K,-gap,250)
  ids=np.unique(np.r_[regular,focus,self.watch])
  return ids

 def changes(self,z):
  i,t=interp(self.t)
  w=(1.-t)*z[i]+t*z[i+1]
  if not np.any(w):return None,None
  return self.grid.delta(w)

 def trial(self,z,scales,results,gate):
  idx,d=self.changes(z)
  if idx is None:
   results[:,0]=np.maximum(results[:,0],self.peak)
   return 0
  other=self.E.copy();other[idx]=0.
  results[:,0]=np.maximum(results[:,0],other.max())
  W=self.Y[idx];H=self.grid.H[idx]
  captured=[]
  for j,alpha in enumerate(scales):
   Y=W+alpha*d
   e,k=facts(Y,H)[:2]
   shift=Y[:,0]-self.A[idx]
   dist=np.sqrt(dot3(shift,shift)).max()
   results[j,0]=max(results[j,0],e.max())
   results[j,1]=max(results[j,1],k.max())
   results[j,2]=max(results[j,2],dist*1.e6)
   if self.t==0.:results[j,3]=max(results[j,3],dist*1.e6)
   if j<=2:
    captured.extend((idx[take(e,gate,190)],idx[take(k,-210.,60)]))
  self.watch=np.unique(np.r_[self.watch,np.concatenate(captured)])
  return len(idx)

 def advance(self,z):
  idx,d=self.changes(z)
  if idx is not None:
   self.Y[idx]+=d
   self.E[idx],self.K[idx]=facts(self.Y[idx],self.grid.H[idx])[:2]
   v=self.Y[:,0]-self.A
   self.motion=np.sqrt(dot3(v,v)).max()
   self.peak=self.E.max();self.focal=self.K.max()
   assert self.focal<-90. and self.motion<.00008

def construct(inputs,stage,levels,warm):
 bank=[];previous=None
 for n,az,steps,lo,hi in levels:
  for first,s,P,X,Y,H in visit(inputs,n,az,steps,[((148,78),warm)],lo,hi):
   if previous is not P:
    atlas=Atlas(P,H,stage)
    previous=P
   slab=Block(atlas,s,X,Y)
   assert slab.peak<110.
   bank.append(slab)
  mark=np.array([r.price() for r in bank])
  peaks=np.array([max(row[1] for row in mark if abs(row[0]-i)<=.501) for i in range(72)])
  report('INITIAL',n=n,az=az,steps=steps,count=sum(len(r.E) for r in bank),peak=peaks.max(),
         clocks=[float(peaks[i:i+8].max()) for i in range(0,72,8)],
         memory=memory(),elapsed=time.monotonic()-start)
 return bank

def allsteps(inputs,stage,levels,records,outer):
 path=Path('warm-cartesian.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='6f77fd3156d9b97a898c4ff1121f2c75d7da45a33b415a7b6417d497d3f07cbc'
 with np.load(path,allow_pickle=False) as data:
  assert np.array_equal(data['stages'],np.array([[148,78]]))
  z=data['level0'].copy()
 warm=z
 bank=construct(inputs,stage,levels,warm)
 assert abs(max(r.peak for r in bank)-97.5153284580318)<1.e-5
 grid(stage[0],stage[1],bank[0].grid.P[0,2],axis_scale,True)
 z=np.zeros((72,block))
 stalled=0
 for j in range(outer):
  current=np.array([r.price() for r in bank])
  worst=current[current[:,1].argmax()]
  peak=worst[1]
  gate=max(68.,peak-17.)
  ids=[r.choose(gate,210.) for r in bank]
  limit=55000
  if sum(map(len,ids))>limit:
   for h in [11.,8.,6.,4.,2.]:
    gate=peak-h
    ids=[r.choose(gate,180.) for r in bank]
    if sum(map(len,ids))<limit:break
  if sum(map(len,ids))>limit*1.7:
   report('LIMIT',size=sum(map(len,ids)))
   break
  data=[r.row(i) for i,r in zip(ids,bank) if len(i)]
  merged=tuple(np.concatenate(v) for v in zip(*data));del data
  assert len(merged[0])>0
  step=solve(merged,stage,8,peak-max(2.,8.-stalled))
  del merged
  assert not step[71].any() and not step[:,-3:].any()
  scales=[1.,.625,.375,.1875,.085,.035,.013,.004]
  results=np.tile(np.array([0.,-1.e6,0.,0.]),(len(scales),1))
  num=sum(r.trial(step,scales,results,peak-6.) for r in bank)
  ok=(results[:,1]<-105.)&(results[:,2]<76.)&(results[:,3]<35.)
  choice=np.argmin(np.where(ok,results[:,0],np.inf))
  success=ok[choice] and results[choice,0]<peak-1.e-6
  if success:
   change=step*scales[choice]
   for r in bank:r.advance(change)
   z+=change
   updated=max(r.peak for r in bank)
   assert abs(updated-results[choice,0])<1.e-5
   stalled=0
  else:
   updated=peak
   stalled+=1
  rec=dict(iteration=j,old=peak,new=updated,before=worst.tolist(),step=scales[choice] if success else 0.,
           training=sum(map(len,ids)),tested=num,focus=max(r.focal for r in bank),motion=max(r.motion for r in bank),
           watched=sum(len(r.watch) for r in bank),trial=results.tolist())
  records.append(rec)
  report('BACKTRACK',**rec,memory=memory(),elapsed=time.monotonic()-start)
  if j%6==5:np.savez_compressed('retained.npz',stages=np.array([[148,78],stage]),level0=warm,level1=z)
  if stalled>=4 or updated<=70.:break
 return warm,z

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'

 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)

 inputs=setup,old,plan,base

 records=[]
 stage=(238,125)
 levels=[(5,360,2,0.,71.),(7,600,4,36.,38.),(9,720,2,0.,1.)]
 warm,z=allsteps(inputs,stage,levels,records,34)
 gc.collect()
 fields=[((148,78),warm),(stage,z)]
 np.savez_compressed('retained.npz',stages=np.array([[148,78],stage]),level0=warm,level1=z)
 for n,az,t in [(5,360,2),(6,480,3),(7,600,4),(9,720,2),(8,840,2)]:
  records.append(inspect(inputs,n,az,t,fields,False))
 raw=json.dumps(records,sort_keys=True,default=float).encode()
 Path('summary.json').write_bytes(raw)
 report('SAVE',weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        summary=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()