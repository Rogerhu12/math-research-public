"""Three simultaneous spatial scales at each new refinement of a fixed actual middle.
All changes are actual C2 positions. The two material and two focal signs
are differentiated in the physical frame and retested at each position.
Search and independent numerical tests only.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed

from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
import gc

times=[0,30,35,71]
R=.29881
fweight=.0015
margin=60.
tolerance=79.
stretch_unit=1.e-7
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

def offset(s,ids):
 if s==3:return symmetry[ids]+s*block
 return ids+s*block

def evaluate(P,A,z):
 # P point rows, A coordinates (point,pose,jet,axis).
 Y=A.copy()
 if not np.any(z):return Y
 for i in range(0,len(P),18000):
  t=slice(i,i+18000)
  ids,H=design(P[t])
  for s in range(3 if lock else 4):
   w=z[offset(s,ids)]
   u=z[offset(s,np.arange(block-3,block))]
   Y[t,s]+=np.einsum("plba,pba->pla",H,w)+A[t,s]*(stretch_unit*u)
 return Y

def dot3(a,b):return np.sum(a*b,axis=-1)

def geom(Y):
 Z,X,W,A,B,C=np.moveaxis(Y,2,0)
 g=np.stack([dot3(X,X),dot3(X,W),dot3(W,W)],axis=1)
 N=np.cross(X,W);N/=np.sqrt(dot3(N,N))[:,:,None]
 sec=np.stack([dot3(A,N),dot3(B,N),dot3(C,N)],axis=1)
 return g,N,sec

def facts(Y):
 g,N,sec=geom(Y)
 curv=np.stack([np.asarray(sym_frame(g[:, :,i].T,sec[:,:,i].T)).T for i in range(4)],axis=1)
 err=np.stack([np.asarray(sym_frame(g[:,:,3].T,(g[:,:,i]-g[:,:,3]).T)).T for i in range(3)],axis=1)*1.e6
 def norm(T):return abs(T[:,:,0])+np.hypot(T[:,:,1],T[:,:,2])
 return norm(err),(R*norm(curv)-1.)*1.e6,g,N,err,curv

def direction(G,E):
 a,b,c=G.T
 t=E.T
 sign=np.where(t[0]<0.,-1.,1.)
 w=.5*np.arctan2(sign*t[2],sign*t[1])
 y=np.sin(w)*np.sqrt(a/(a*c-b*b))
 x=np.cos(w)/np.sqrt(a)-b/a*y
 return x,y,sign

def rows(P,A,H0,s,W):
 # Gradient of a scalar with prescribed partials w.r.t. the true jets.
 ids,D=H0
 M=np.einsum('plba,pla->pba',D,W)
 stretch=stretch_unit*np.sum(A[:,s]*W,axis=1)
 vals=np.concatenate([M.reshape(len(A),-1),stretch],axis=1)
 index=np.concatenate([ids.reshape(len(A),-1),np.broadcast_to(np.arange(block-3,block),(len(A),3))],axis=1)
 B=sp.csr_matrix((vals.ravel(),offset(s,index).ravel(),np.arange(0,51*len(A)+1,51)),shape=(len(A),size))
 B.sum_duplicates();B.eliminate_zeros()
 return B

def jac(P,A,Y,s,focal):
 cost,excess,G,N,E,K=facts(Y)
 base=design(P)
 g=G[:,:,s if focal else 3]
 x,y,sgn=direction(g,K[:,s] if focal else E[:,s])
 x=x[:,None];y=y[:,None]
 t=sgn[:,None]
 def d(s):
  X,W=Y[:,s,1],Y[:,s,2]
  return X,W,x*X+y*W
 X,W,V=d(s)
 part=np.zeros_like(Y[:,s])
 if not focal:
  part[:,1]=2.e6*t*x*V
  part[:,2]=2.e6*t*y*V
  J=rows(P,A,base,s,part)
  if not lock:
   V=d(3)[-1]
   k=-2.*(1.e6*t+cost[:,s,None])
   part[:,1]=k*x*V
   part[:,2]=k*y*V
   J+=rows(P,A,base,3,part)
  return J,cost[:,s]
 H=x*x*Y[:,s,3]+2.*x*y*Y[:,s,4]+y*y*Y[:,s,5]
 a,b,c=g.T;det=a*c-b*b
 m=dot3(H,X);n=dot3(H,W)
 u=((m*c-n*b)/det)[:,None];v=((n*a-m*b)/det)[:,None]
 out=R*t*N[:,s];q=2.*(1.+1.e-6*excess[:,s,None])*V
 part[:,1]=-x*q-u*out;part[:,2]=-y*q-v*out
 part[:,3]=x*x*out;part[:,4]=2.*x*y*out;part[:,5]=y*y*out
 return rows(P,A,base,s,part)*(1.e6*fweight),fweight*(excess[:,s]+margin)

def differential(P,A):
 rnd=np.random.default_rng(136);z=rnd.normal(size=size)
 dt=.0001
 d1=facts(evaluate(P,A,z*dt))
 d0=facts(evaluate(P,A,-dt*z))
 diff=[]
 for s in range(3 if lock else 4):
  for focal in (False,True):
   if s==3 and not focal:continue
   H,b=jac(P,A,A,s,focal)
   v=(d1[int(focal)][:,s]-d0[int(focal)][:,s])/(2*dt)
   if focal:v*=fweight
   diff.append([s,focal,float(abs(H@z-v).max()),float(abs(H@z).max())])
 report('DERIVATIVES',stats=diff)

def choose(v,limit,n):
 ids=np.flatnonzero(v>limit)
 if len(ids)>n:ids=ids[np.argpartition(v[ids],-n)[-n:]]
 return ids


def sizes(group):
 return [3*(3*(nr+1)*(na+1)+3) for nr,na,_ in group]

def merged(P,A,z,group):
 Y=A.copy()
 for c,h in zip(np.split(z,np.cumsum(sizes(group))[:-1]),group):
  nr,na,lock=h
  assert lock
  grid(nr,na,P[0,2],axis_scale,True)
  Y+=evaluate(P,A,c)-A
 return Y

def prepare(P,group):
 result=[]
 for r,a,t in group:
  grid(r,a,P[0,2],axis_scale,True)
  result.append((block,*design(P)))
 return result

def predicted(A,z,terms):
 Y=A.copy()
 for b,ids,H in terms:
  for s in range(3):
   local=z[s*b:(s+1)*b]
   u=local[ids]
   Y[:,s]+=np.einsum('plba,pba->pla',H,u)+A[:,s]*(stretch_unit*local[-3:])
  z=z[3*b:]
 assert not len(z)
 return Y

def densejac(P,A,Y,s,focal,group):
 mats=[]
 for r,a,t in group:
  grid(r,a,P[0,2],axis_scale,True)
  J,h=jac(P,A,Y,s,focal)
  mats.append(J)
 return sp.hstack(mats,format='csr'),h

def solve(P,A,steps,k,group):
 report('SOLVE',index=k,rows=len(A),group=group,memory=memory(),elapsed=time.monotonic()-start)
 z=np.zeros(sum(sizes(group)))
 terms=prepare(P,group)
 test=np.random.default_rng(167).normal(size=len(z))
 assert np.max(abs(predicted(A,test,terms)[:20]-merged(P[:20],A[:20],test,group)))<1.e-10
 delta=.9
 def status(Z):
  Y=predicted(A,Z,terms)
  cost,curv=facts(Y)[:2]
  dist=np.sqrt(dot3(Y[:,:,0]-A[:,:,0],Y[:,:,0]-A[:,:,0]))
  loss=cost.max()+.025*max(0.,curv.max()+5.)+.5*max(0.,1.e6*dist.max()-42.)
  return Y,cost,curv,dist,loss
 Y,cost,curv,dist,best=status(z)
 cache=[];stalls=0;eta=.005
 for it in range(steps):
  peak=cost.max()
  if peak<=tolerance or stalls>5:break
  target=max(tolerance,peak-delta)
  y,z0=np.unravel_index(np.argmax(cost),cost.shape)
  report('STEP',stage=k,it=it,peak=peak,pose=times[z0],where=P[y,:2].tolist(),focal=curv.max(),loss=best,
         motion=dist.max(),count=len(cache),target=target,elapsed=time.monotonic()-start)
  kk=[]
  for focal in (False,True):
   for s in range(3):
    ii=choose(curv[:,s] if focal else cost[:,s],-margin if focal else target-.4,700 if focal else 3500)
    if not len(ii):continue
    J,h=densejac(P[ii],A[ii],Y[ii],s,focal,group)
    kk.append((J,h-J@z,np.full(len(ii),float(not focal))))
  if not kk:break
  cache.append(kk)
  if len(cache)>4:cache.pop(0)
  allrows=sum(cache,[])
  C=sp.vstack([e[0] for e in allrows],format='csr')
  free,index=np.unique(C.indices,return_inverse=True)
  B=sp.csr_matrix((C.data,index,C.indptr),shape=(C.shape[0],len(free)))
  b=np.concatenate([v-target*r for M,v,r in allrows])+B@z[free]
  def f(y):
   u=B.T@y
   return .5*(u@u+eta*(y@y))-y@b,B@u+eta*y-b
  res=minimize(f,np.zeros(len(b)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(b),
               options=dict(maxiter=240,ftol=1.e-10))
  move=-(B.T@res.x)
  kept=False;wt=1.
  for attempt in range(7):
   w=z.copy()
   w[free]+=wt*move
   new=status(w)
   if new[-1]<best-1.e-6:
    gain=best-new[-1];Y,cost,curv,dist,best=new
    z=w;kept=True;stalls=0
    eta=max(.000008,eta*.88)
    delta=np.clip(.33*delta+1.15*gain,.27,2.2)
    break
   wt*=.5
  report('UPDATE',stage=k,it=it,accepted=kept,factor=wt,loss=best,cuts=len(b),free=len(free),memory=memory())
  if not kept:
   stalls+=1;delta=max(.07,.62*delta);eta*=.57
 return z


def fields(inputs,n,az):
 setup,old,plan,x=inputs
 width=max(1,340000//(n*(az+1)))
 for first in range(0,102,width):
  last=min(first+width,102)
  D=Domain(setup,setup.sites[first:last+1],az,n)
  G=geometry_basis(D,old,False)
  data=[]
  for k,t,F in seed(D,plan,1):
   if k+t not in times:continue
   i=len(data)
   assert times[i]==k+t
   data.append(F+G.apply(x[times[i]]))
  assert len(data)==4
  del G,F
  r,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
  P=np.stack([np.broadcast_to(a,r.shape).ravel() for a in (r,p,D.N.L,D.lam)],axis=-1)
  A=np.array(data).reshape(4,6,3,-1).transpose(3,0,1,2).copy()
  del data,D,r,p
  if first==0:
   err=np.max(abs(A[:az+1,3,0]-A[az::-1,3,0][:,[1,0,2]]))
   report('BASE',n=n,az=az,exchange=err,delta=A[0,0,0,0]-A[az,0,0,1],L=P[0,2],M=P[0,3])
   assert err<1.e-8
  yield P,A
  del A,P

def apply(P,A,coef,stages):
 L=P[0,2]
 Y=A.copy()
 for k,(z,group) in enumerate(zip(coef,stages)):
  if k<3:
   grid(group[0],group[1],L,axis_scale,group[2])
   Y=evaluate(P,Y,z)
  else:Y=merged(P,Y,z,group)
 return Y

def select(P,Y,az,k):
 cost,curv=facts(Y)[:2]
 price=cost.max(axis=1);gap=curv.max(axis=1)
 ids=np.zeros(len(Y),dtype=bool)
 for f,low,n in [(price,90.,6000),(gap,-550.,600)]:
  ids[choose(f,low,n)]=True
  local=maximum_filter(f.reshape(-1,az+1),size=(3,3),mode='nearest').ravel()
  ids[(f>=local)&(f>low)]=True
 return np.flatnonzero(ids)

def inspect(inputs,levels,stages,coef,training):
 global axis_scale
 labels=[];base=[];log=[]
 for n,az in levels:
  diag=[]
  for P,A in fields(inputs,n,az):
   if P[0,0]==0.:axis_scale=float(P[0,3])
   Y=apply(P,A,coef,stages)
   old=facts(A)[0]
   cost,c=facts(Y)[:2]
   dist=np.sqrt(dot3(Y[:,:,0]-A[:,:,0],Y[:,:,0]-A[:,:,0]))
   radius=np.sqrt(dot3(Y[:,0,0],Y[:,0,0]))
   item=dict(top=cost.max(),before=old.max(),focus=c.max(),max_move=dist.max(),
             first_move=dist[:,0].max(),radius=radius.max(),rows=len(Y))
   for i in range(3):
    item['clock'+str(times[i])]=cost[:,i].max()
   i,j=np.unravel_index(np.argmax(cost),cost.shape);item['position']=[times[j],*P[i,:2]]
   a,b=np.unravel_index(np.argmax(c),c.shape);item['hot']=[times[b],*P[a,:2]]
   if P[0,0]==0.:
    item['delta']=Y[0,0,0,0]-Y[az,0,0,1]
   diag.append(item)
   if training:
    touch=select(P,Y,az,len(coef))
    labels.append(P[touch]);base.append(Y[touch])
   del A,Y,P
   gc.collect()
  rec={k:max(x[k] for x in diag) for k in diag[0] if k not in ('delta','position','hot','rows')}
  rec.update(delta=diag[0]['delta'],rows=sum(x['rows'] for x in diag),
             position=max(diag,key=lambda x:x['top'])['position'],hot=max(diag,key=lambda x:x['focus'])['hot'])
  report('RETEST',stage=len(coef),n=n,az=az,elapsed=time.monotonic()-start,memory=memory(),**rec)
  log.append(dict(n=n,az=az,stage=len(coef),**rec))
 if training:return np.concatenate(labels),np.concatenate(base),log
 return log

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
 stages=[(180,80,False),(420,200,True),(800,360,True)]
 src=Path('four-poses.npz')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='4eab65b6a04e6480dba0492c0d99ab4f77ec4dd591123932fa8247f6e1e82468'
 with np.load(src,allow_pickle=False) as f:
  assert np.array_equal(f['stages'],np.array(stages))
  coef=[f['level%d'%i] for i in range(3)]
 stages.extend([[(83,42,True),(388,138,True),(980,420,True)],
                [(163,77,True),(680,288,True),(1400,580,True)]])
 levels=[[(12,960),(9,720)],[(16,1440),(7,960)]]
 for k,search in enumerate(levels,3):
  P,A,log=inspect(inputs,search,stages,coef,True)
  if k==3:assert abs(log[0]['top']-103.82315470158942)<.00005
  records.extend(log)
  z=solve(P,A,[63,57][k-3],k,stages[k])
  coef.append(z)
  del A,P
  np.savez_compressed('retained.npz',**{'level%d'%i:q for i,q in enumerate(coef)})
  gc.collect()
 records.extend(inspect(inputs,[(12,960),(16,1440),(13,1200),(19,1680),(24,1920)],stages,coef,False))
 data=json.dumps(records,sort_keys=True,default=float).encode()
 Path('summary.json').write_bytes(data)
 report('SAVE',weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        json=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
