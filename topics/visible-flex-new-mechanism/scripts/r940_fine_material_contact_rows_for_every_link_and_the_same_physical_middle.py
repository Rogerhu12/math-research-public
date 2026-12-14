"""Fine active eigenvalue contacts at all links sharing one true middle.
The endpoints of each time link and the middle participate in a row.
This is a numerical proposal generator.
"""
from r940_joint_low_mode_normal_and_tangential_positions_against_one_moving_physical_middle import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 positions,symmetric,validate,Cart,dot,factor)

def joint_rows(g,i,j):
 # Row-wise Kronecker product on a true sampled material point set.
 U,V,_=g
 x=U[i];y=V[j]
 a=np.argpartition(np.abs(x),-4,axis=1)[:,-4:]
 b=np.argpartition(np.abs(y),-4,axis=1)[:,-4:]
 z=np.arange(len(i))[:,None]
 w=(x[z,a][:,:,None]*y[z,b][:,None,:]).ravel()
 k=(a[:,:,None]*V.shape[1]+b[:,None,:]).ravel()
 S=sp.csr_matrix((w,k,np.arange(len(i)+1)*16),shape=(len(i),U.shape[1]*V.shape[1]))
 S.eliminate_zeros();return S

def contact(V,F,threshold,limit):
 X=V.X
 A,B=whiten(F,V.mult)
 E=err(A,B)
 peak=normop(E).ravel()
 hits=np.flatnonzero(peak>threshold)
 if not len(hits):return
 if len(hits)>limit:hits=hits[np.argpartition(-peak[hits],limit-1)[:limit]]
 i,j=np.unravel_index(hits,V.shape)
 a,b,c=E[:,i,j]
 sign=np.where(a+c>=0.,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+np.where(sign<0.,.5*np.pi,0.)
 u=np.cos(theta);v=np.sin(theta)
 r,s,t=V.mult
 q=r[i,j]*u+s[i,j]*v
 z=t[i,j]*v
 T=V.maps
 J=joint_rows(T[1][0],i,j).multiply(q[:,None])+joint_rows(T[2][0],i,j).multiply(z[:,None])
 W=[J@g[2] for g in T[1]]
 pol=V.pol[1,i,j]*q[:,None]+V.pol[2,i,j]*z[:,None]
 def make(Y,g):
  speed=(q*Y[1][:,i,j]+z*Y[2][:,i,j])*g
  M=sum(Q.multiply(w[:,None]) for Q,w in zip(W,speed))
  return sp.hstack([M,sp.csr_matrix(pol*speed[2,:,None])],format='csr')
 P=make(F,2.*sign)
 Q=make(X,2.*sign*(1.+peak[hits]*sign))
 return peak[hits],P,Q

def assemble(setup,grid,plan,az,n,steps,threshold,limit):
 D=Domain(setup,setup.sites,az,n)
 masks=prepare(setup,D,plan);V=Cart(D,grid,False)
 C=symmetric(grid)
 groups=[[] for _ in range(72)];errors=[]
 done=0
 for group,k,t,Y,X,B in D.visit(steps):
  if t==1.:continue
  l=k+43*int(group=='cubic')
  if group=='affine':
   X=update(X,masks,l);B=update(B,masks,l+1);Y=(1.-t)*X+t*B
  z=contact(V,Y,threshold,limit)
  if z is None:continue
  e,P,Q=z
  idx=np.arange(done,done+len(e))
  groups[l].append((idx,1.-t,P))
  if t:
   if l+1==71:groups[71].append((idx,t,P@C))
   else:groups[l+1].append((idx,t,P))
  groups[71].append((idx,-1.,Q@C))
  errors.append(e)
  done+=len(e)
  if not t and l%10==0:report('CONTACTS',link=l,count=done,memory=memory(),elapsed=time.monotonic()-start)
 return groups,np.concatenate(errors)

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
  coeff=np.concatenate([np.full(len(u),w) for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(1,Y)
  M=G.maps[0]
  Z=H+.00003*G.reg+.05*sum(A.T@A for A in M)
  if i==71:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu*(28. if i==71 else 1.)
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
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:5]:
  plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[5]);goal=float(sys.argv[6]);mu=float(sys.argv[7])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 G,E=assemble(setup,grid,plan,720,6,2,82.e-6,4500)
 report('ACTIVE',count=len(E),peak=float(E.max()*1.e6),memory=memory(),elapsed=time.monotonic()-start)
 x=fit(setup,grid,plan,G,E,cycles,goal*1.e-6,mu)
 out=Path('joint-contacts.npz')
 np.savez(out,x=x)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 digest=validate(setup,grid,plan,x,960,9,4,[0.,.25,.5,1.])
 report('DONE',sha256=digest,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
