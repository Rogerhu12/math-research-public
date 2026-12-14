"""A single constant convex combination of true Gram tensors across
all labels. Use the actual 570 quarter times on the eleven-change input.
Add floating point separating rows and audit the physical corrections.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore)
from scipy.optimize import linprog

def panel(D,grid,plan,base,repairs):
 G=basis(D,grid,False)
 m,n=G.shape;h=n//2+1
 t=np.empty((m,h,570,3))
 r,s,q=G.mult
 assert abs(r-r[:,::-1]).max()+abs(q-q[:,::-1]).max()+abs(s+s[:,::-1]).max()<1.e-11
 for i,(_,_,F,_) in enumerate(actual(D,G,plan,base,repairs,4)):
  t[:,:,i],t[:,:,i+285]=pack(F,G.mult)
 assert i==284
 return t.reshape(-1,570,3)

def center_map(T,w):
 return .5*(np.einsum('ijk,j->ik',T[:,:285],w)+np.einsum('ijk,j->ik',T[:,285:],w))

def price(T,w):
 lo=[]
 for i in range(0,len(T),1024):
  M=T[i:i+1024];B=center_map(M,w)
  D=M-B[:,None]
  a,p,q=D.transpose(2,0,1)
  b,r,s=B.T*1.e-6
  det=(1.+b)**2-r*r-s*s
  assert det.min()>.99
  z=a*(1.+b[:,None])-p*r[:,None]-q*s[:,None]
  dev=a*a-p*p-q*q
  cost=(abs(z)+np.sqrt(np.maximum(z*z-det[:,None]*dev,0.)))/det[:,None]
  j=cost.argmax(axis=1)
  h=np.arange(len(j))
  sign=np.where(z[h,j]<0.,-1.,1.)
  high=cost[h,j]
  u=sign*p[h,j]-high*r
  v=sign*q[h,j]-high*s
  d=np.hypot(u,v)
  mask=d==0.
  d[mask]=1.;u[mask]=1.
  lo.append(np.stack([high,j.astype(float),sign,u/d,v/d],axis=1))
 return np.vstack(lo)

def optimize(T):
 w=np.ones(285)/285
 bestcost=10000.;pool=[]
 prev=0.
 for it in range(60):
  result=price(T,w)
  rank=np.argsort(-result[:,0])
  peak=float(result[rank[0],0])
  if peak<bestcost: bestcost=peak;best=w.copy()
  if it and peak-prev<.00002:break
  ids=rank[:(72 if it<10 else 20)]
  d,z,sign,u,v=result[ids].T
  z=z.astype('int64')
  rays=np.stack([np.ones_like(u),u,v],axis=1)
  P=np.einsum('ijk,ik->ij',T[ids],rays)
  base=sign*P[np.arange(len(z)),z]
  M=.5*(P[:,:285]+P[:,285:])
  pool.append((base,M,sign))
  y=np.concatenate([p[0] for p in pool])
  Q=np.concatenate([p[1] for p in pool])
  s=np.concatenate([p[2] for p in pool])
  obj=np.r_[np.zeros(285),1.]
  eq=np.r_[np.ones(285),0.][None]
  val=peak
  for it2 in range(5):
   # For the current ratio R, maximize each signed residual minus
   # R times its denominator. The root gives the discrete minimax.
   H=(s+val*1.e-6)[:,None]*Q
   lp=linprog(obj,A_ub=np.c_[-H,-np.ones(len(H))],b_ub=-y,A_eq=eq,b_eq=[1.],
              bounds=(0,None),method='highs-ds')
   assert lp.success
   w=np.maximum(lp.x[:-1],0.);w/=w.sum()
   if abs(val-lp.fun)<1.e-7:break
   val=lp.fun
  prev=float(lp.fun)
  report("ROW",it=it,peak=peak,dual=prev,count=int((w>1.e-9).sum()),where=int(rank[0]),clock=int(z[0]),
         memory=memory(),elapsed=time.monotonic()-start)
 units=np.rint(best*1.e10).astype('int64')
 units[units.argmax()]+=10**10-int(units.sum())
 assert int(units.sum())==10**10 and min(units)>=0
 return units

def check(T,w,label):
 cost=price(T,w)
 z=cost[:,0].argmax()
 report("SPECTRUM",label=label,peak=float(cost[z,0]),clock=int(cost[z,1]),point=int(z),
        above75=int((cost[:,0]>75.).sum()),p90=float(np.quantile(cost[:,0],.90)),
        median=float(np.median(cost[:,0])),elapsed=time.monotonic()-start)

def weighted(D,grid,plan,base,repairs,w):
 T=panel(D,grid,plan,base,repairs)
 G=basis(D,grid,False)
 m,n=G.shape;h=n//2+1
 C=center_map(T,w).reshape(m,h,3)
 C=np.concatenate([C,C[:,-2::-1,:]*np.array([1.,1.,-1.])],axis=1)
 C[:,h-1,2]=0.
 a,b,d=np.moveaxis(C*1.e-6,2,0)
 x=1.+a+b;y=d;z=1.+a-b
 l=np.sqrt(x*(x*z-y*y))
 r,s,q=G.mult
 return r/np.sqrt(x),(x*s-y*r)/l,x*q/l

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 az,n,steps=map(int,sys.argv[6:9]);threshold=float(sys.argv[9])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'

 repairs=restore()
 report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
        total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
 assert len(setup.sites)==103 and az%240==0


 D=Domain(setup,setup.sites,az,n)
 T=panel(D,grid,plan,base,repairs)
 for name,w in [('average',np.ones(285)/285),('ends',np.eye(285)[0]),('middle',np.eye(285)[-1])]:
  check(T,w,name)
 units=optimize(T)
 weights=units.astype(float)*1.e-10
 check(T,weights,'weighted')
 data=json.dumps({i:int(w) for i,w in enumerate(units) if w},sort_keys=True).encode()
 Path('weights.json').write_bytes(data)
 report('HASH',sha=hashlib.sha256(data).hexdigest(),terms=int((units>0).sum()),elapsed=time.monotonic()-start)
 del T
 for a,k,h in [(az+240,n+1,8),(az+480,n+2,12)]:
  peak=0.;where=None;maxima=np.zeros(h*71+1)
  for l in range(0,102,17):
   D=Domain(setup,setup.sites[l:l+18],a,k)
   V=basis(D,grid,False)
   V.mult=weighted(D,grid,plan,base,repairs,weights)
   for i,(_,_,F,_) in enumerate(actual(D,basis(D,grid,False),plan,base,repairs,h)):
    e=normop(err(*whiten(F,V.mult)))
    maxima[i]=max(maxima[i],float(e.max()*1.e6))
    if e.max()*1.e6>peak:
     peak=e.max()*1.e6
     u,v=np.unravel_index(e.argmax(),e.shape)
     where=[i,float(D.N.v[u]),float(D.N.phi[v])]
   assert i==71*h
  report("AUDIT",az=a,n=k,s=h,peak=peak,where=where,nodes=maxima[::h].max(),
         midpoint=maxima[::(h//2)].max(),quarter=maxima[::(h//4)].max(),
         elapsed=time.monotonic()-start,memory=memory())

if __name__=='__main__':main()
