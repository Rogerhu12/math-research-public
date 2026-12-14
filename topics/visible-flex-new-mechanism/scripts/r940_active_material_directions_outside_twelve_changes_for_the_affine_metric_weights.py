"""Extract active material directions and nonnegative multipliers for
the true average metric solve without relying on a particular local patch.
The later interval program must reconstruct all labels and verify them.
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

def optimize(T,valid,D,G,n):
 history=[]
 w=np.ones(285)/285
 bestcost=10000.;pool=[]
 prev=0.
 for it in range(60):
  result=price(T,w)
  rank=valid[np.argsort(-result[valid,0])]
  peak=float(result[rank[0],0])
  if peak<bestcost: bestcost=peak;best=w.copy()
  if it and peak-prev<.00002:break
  ids=rank[:(72 if it<10 else 20)]
  d,z,sign,u,v=result[ids].T
  z=z.astype('int64')
  rays=np.stack([np.ones_like(u),u,v],axis=1)
  P=np.einsum('ijk,ik->ij',T[ids],rays)
  base=sign*P[np.arange(len(z)),z]
  history.extend(zip(ids,z,sign,u,v))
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

 alpha=-lp.ineqlin.marginals
 assert len(history)==len(alpha) and min(alpha)>-1.e-9
 r,s,g=G.mult
 numerators=np.concatenate([z[0] for z in pool])
 out=[];sumR=0.;sumQ=np.zeros(285)
 for j,weight in enumerate(alpha):
  number=int(round(1.e12*weight))
  if number<=0:continue
  idx,z,sign,u,v=history[j]
  row,col=divmod(int(idx),G.shape[1]//2+1)
  k,i=divmod(row,n)
  m,h=divmod(col,2)
  a=.5*np.arctan2(v,u)
  x=int(round(1.e12*(r[row,col]*np.cos(a)+s[row,col]*np.sin(a))))
  y=int(round(1.e12*g[row,col]*np.sin(a)/(1.-D.N.v[row])))
  out.append([m,k,h-1,i,int(z),int(sign),x,y,number])
  sumR+=number*float(numerators[j])
  sumQ+=number*(history[j][2]+prev*1.e-6)*Q[j]
 report("PROPOSAL",cost=prev,n=len(out),check=(sumR-sumQ.max())/1.e12,
        radial=sorted(set(q[1] for q in out)),panels=sorted(set(q[0] for q in out)))
 return out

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

 assert az==480 and n==4
 G=basis(D,grid,False)
 j,k=np.meshgrid(np.arange(241)//2,np.arange(408)//4)
 ok=(k<93)&(j<120)
 for _,_,_,_,theta,z,r,_ in physical.patches+[('new',None,None,None,6,2,50,'.12191')]:
  ok&=~((theta-z-2<=j)&(j<theta+z+2)&(r-2<=k)&(k<r+3))
 out=optimize(T,np.flatnonzero(ok),D,G,n)
 data=json.dumps(out,separators=(',',':')).encode()
 Path('weighted-directions.json').write_bytes(data)
 report('HASH',sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
