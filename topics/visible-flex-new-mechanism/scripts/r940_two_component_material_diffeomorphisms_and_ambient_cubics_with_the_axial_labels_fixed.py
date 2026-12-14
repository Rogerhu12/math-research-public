"""Numerical search over all 143 two-component material maps.
The maps fix each of the marked labels and the old polar charts.
Use a common reference Lie derivative for the training model.
Audit separately using each actual ambient two-jet and the full
differential of the coordinate change. This is a Taylor audit.
"""
from r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,factor,basis,pack,ambient,witness,ThreadPoolExecutor)
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import kernel,blend
from scipy.interpolate import BSpline

RADI,ANG=25,30
dv=.032;da=.5*np.pi/ANG
def along(x,n,h,odd,last):
 # Truncated uniform C2 cubics. A coefficient at index i is
 # centered at ih. Mirror in 0 and, for angular fields, also nh.
 raw=np.arange(-1,n+2)
 j=np.where(raw<0,-raw,np.where(raw>n,2*n-raw,raw))
 sign=np.where((raw<0)|(raw>n),-1. if odd else 1.,1.)
 keep=(j>=int(odd))&(j<=(n-2 if last else n-int(odd)))
 if last:keep&=(raw<=n-2)
 E=sp.csr_matrix((sign[keep],(np.flatnonzero(keep),j[keep]-int(odd))),
    shape=(len(raw),int(j[keep].max())+1-int(odd)))
 B=BSpline(np.arange(-3,n+4)*h,E.toarray(),3,extrapolate=False)
 return [sp.csr_matrix(np.nan_to_num(B(np.clip(x,0.,n*h),d))) for d in range(2)]

def arrays(v,phi):
 T=[]
 for k in range(2):
  R=along(v,RADI,dv,k==0,True)
  A=along(phi,ANG,da,k==1,False)
  T.append([sp.kron(R[i],A[j],format='csr') for i,j in [(0,0),(1,0),(0,1)]])
 return T

def center():
 U=[]
 for k in range(2):
  j=np.arange(k,ANG+1-k);a=np.minimum(j,ANG-j)-k
  s=np.ones(len(j)) if k==0 else np.sign(ANG-2*j)
  idx=np.flatnonzero(s)
  B=sp.csr_matrix((s[idx],(idx,a[idx])),shape=(len(j),int(max(a[idx]))+1))
  U.append(sp.kron(sp.eye(RADI-2+k),B,format='csr'))
 return sp.block_diag(U,format='csr')

def lie(D,V):
 _,X,Y,P,Q,S=V.X
 a,b,c=V.mult
 L=D.N.L;W=D.lam
 U,H=whiten(V.X,V.mult)
 T=arrays(D.N.v,D.N.phi)
 M=[[],[],[]]
 for field,z in enumerate(T):
  # Columns are the material velocity and its two derivatives.
  cols=[[],[],[]]
  J=[(L*P,L*Q),(X,0.),(0.,(L/W)*X)] if field==0 else [(W*Q,W*S),((W/L)*Y,0.),(0.,Y)]
  for A,B in J:
   u=a*A;w=b*A+c*B
   i=dot(U,u);k=dot(H,w)
   for col,F in zip(cols,(i+k,i-k,dot(U,w)+dot(H,u))):
    col.append(F)
  for m,C in zip(M,cols):
   m.append(sum(g.multiply(w.ravel()[:,None]) for g,w in zip(z,C)))
 return [sp.hstack(pair,format='csr') for pair in M]

def gather(setup,old,plan,x,lamb,az,n,steps):
 # Chunk the physical evaluation. Duplicate boundary labels are
 # harmless. The same order is used for the three response matrices.
 H=[];A=[];v=[];prev=71*steps+1
 for lo in range(0,102,14):
  D=Domain(setup,setup.sites[lo:lo+15],az,n)
  V=basis(D,old,False);m,w=V.shape
  assert w==az+1
  J=lie(D,V)
  F=np.empty((m,az//2+1,2*prev,3))
  for i,(k,t,U,Z) in enumerate(corrected(D,V,plan,x,steps)):
   Y=ambient(U,(1.-t)*lamb[k]+t*lamb[k+1])
   F[:,:,i],F[:,:,prev+i]=pack(Y,V.mult)
  assert i+1==prev
  v.extend(D.N.v)
  H.append(F);A.append(J)
 del D,V
 return np.concatenate(H),[sp.vstack(K,format='csr') for K in zip(*A)],np.asarray(v)

def scan(data,x,steps,cut,limit,groups,batches):
 H,A,v=data
 m,t,n,d=H.shape
 az=2*(t-1);prev=71*steps+1
 T=np.arange(prev)/steps
 l=np.minimum(70,np.floor(T).astype(int))
 coeff=sum(z[:,None]*x[2*l+i] for i,z in enumerate(blend(T-l)))
 def field(lo,end):
  p=slice(lo*(az+1),end*(az+1))
  U=H[lo:end].copy()
  for g,R in enumerate(A):
   raw=(R[p]@coeff.T).reshape(end-lo,az+1,prev)
   U[:,:,:prev,g]+=raw[:,:t]
   U[:,:,prev:,g]+=raw[:,::-1][:,:t]*(-1. if g==2 else 1.)
  return U
 best=0.;where=None;out=[]
 for lo in range(0,m,23):
  end=min(lo+23,m)
  U=field(lo,end)
  S=np.zeros((end-lo,t,5))
  score(U,end-lo,t,n,cut,S)
  a,b=np.unravel_index(np.argmax(S[:,:,2]),(end-lo,t))
  if S[a,b,2]>best:
   best=float(S[a,b,2]);where=[float(v[a+lo]),b]
  i,j=np.where(S[:,:,2]>cut)
  initial=np.argsort(-S[i,j,2])[:limit]
  if len(initial):
   i=i[initial];j=j[initial]
   out.append((U[i,j],S[i,j],i+lo,j))
 if not out:return best,where,0
 U,S,i,j=[np.concatenate(B) for B in zip(*out)]
 ids=np.argsort(-S[:,2])[:limit]
 i=i[ids];j=j[ids]
 val,clk,rays,gamma=witness(U[ids],S[ids])
 keep=val*1.e6>cut
 val=val[keep]*1.e6
 if not len(val):return best,where,0
 h,r=np.where(gamma[keep]!=0.)
 c=clk[keep][h,r]
 idx=i[keep][h]*(az+1)+np.where(c<prev,j[keep][h],az-j[keep][h])
 g=.5*gamma[keep][h,r]
 xray,yray=rays[keep][h,r].T
 B=A[0][idx].multiply(g[:,None])+A[1][idx].multiply((g*xray)[:,None])+A[2][idx].multiply((g*yray*np.where(c<prev,1.,-1.))[:,None])
 B=B.tocsr()
 q=c%prev
 u=l[q]
 origin=sum(map(len,batches))
 for jump,b in enumerate(blend(T[q]-u)):
  for i in np.unique(u[b!=0.]):
   pick=np.flatnonzero((u==i)&(b!=0.))
   k=2*i+jump;w=b[pick];M=B[pick]
   j=h[pick]
   np.add.at(val,j,-w*(M@x[k]))
   groups[k].append((j+origin,w,M@sym if k==142 else M))
 batches.append(val)
 return best,where,len(val)

def fit(groups,batches,reg,goal,mu,cycles):
 E=np.concatenate(batches);parts=[]
 denom=np.zeros_like(E)
 for i,data in enumerate(groups):
  if not data:continue
  idx=np.concatenate([p[0] for p in data])
  coeff=np.concatenate([p[1] for p in data])
  B=sp.vstack([p[2] for p in data],format='csr')
  R=sym.T@(reg@sym) if i==142 else reg
  solve=factor(B.T@B+mu*R)
  parts.append((i,idx,coeff,B,solve,np.zeros(len(idx))))
  np.add.at(denom,idx,coeff**2)
 assert denom.min()>0.
 x=np.zeros((143,reg.shape[0]))
 for it in range(cycles):
  resid=E-goal
  actual=[];cost=E.copy()
  for i,idx,h,B,solve,a in parts:
   r=solve(B.T@a)
   x[i]=sym@r if i==142 else r
   y=B@r
   np.add.at(resid,idx,h*(2.*y-a));actual.append(y)
   np.add.at(cost,idx,h*y)
  update=np.maximum(resid,0.)/denom
  for part,y in zip(parts,actual):
   i,idx,h,B,solve,a=part
   a+=1.72*(y-a-h*update[idx])
 report('FIT',rows=len(E),peak=float(cost.max()),above=int((cost>goal).sum()),
        size=float(abs(x).max()),memory=memory(),elapsed=time.monotonic()-start)
 assert np.isfinite(x).all()
 return x

def audit(setup,old,plan,x,lamb,coords,az,n,steps):
 # Use each physical map, including its cubic polynomial, for this
 # test. Approximate its old differential at the shifted material
 # point by Taylor through the two-jet. Retain the product with
 # the full coordinate Jacobian and the actual quadratic Gram.
 q=71*steps+1
 best=0.;where=None;peak=0.;gradient=0.;d=hashlib.sha256()
 for lo in range(0,102,8):
  D=Domain(setup,setup.sites[lo:lo+9],az,n)
  V=basis(D,old,False);m,t=V.shape
  T=arrays(D.N.v,D.N.phi)
  sz=T[0][0].shape[1]
  L=D.N.L;W=D.lam
  out=np.empty((m,az//2+1,2*q,3))
  for j,(k,a,F,_) in enumerate(corrected(D,V,plan,x,steps)):
   Y=ambient(F,(1.-a)*lamb[k]+a*lamb[k+1])
   y=1.e-6*sum(w*coords[2*k+i] for i,w in enumerate(blend(a)))
   u,uv,up=[(M@y[:sz]).reshape(m,t) for M in T[0]]
   v,vv,vp=[(M@y[sz:]).reshape(m,t) for M in T[1]]
   peak=max(peak,float(np.max(u*u+v*v)))
   gradient=max(gradient,float(np.max(uv*uv+up*up+vv*vv+vp*vp)))
   A=Y[1]+Y[3]*(L*u)+Y[4]*(W*v)
   B=Y[2]+Y[4]*(L*u)+Y[5]*(W*v)
   Y[1]=A*(1.+uv)+B*((W/L)*vv)
   Y[2]=A*((L/W)*up)+B*(1.+vp)
   out[:,:,j],out[:,:,j+q]=pack(Y,V.mult)
  S=np.zeros((m,az//2+1,5))
  score(out,m,az//2+1,2*q,max(52.,best),S)
  a,b=np.unravel_index(np.argmax(S[:,:,2]),S.shape[:2])
  if S[a,b,2]>best:
   best=float(S[a,b,2]);where=[float(D.N.v[a]),float(D.N.phi[b])]
  d.update(np.asarray(S,dtype='<f8').tobytes())
  report('TAYLOR',lo=lo,peak=best,where=where,size=float(np.sqrt(peak)),gradient=float(np.sqrt(gradient)),
         sha256=d.hexdigest(),memory=memory(),elapsed=time.monotonic()-start)

def main():
 global score,sym
 pool=ThreadPoolExecutor(max_workers=4)
 f=kernel()
 def parallel(data,m,t,n,cut,S):
  futures=[]
  for i in range(0,m*t,460):
   futures.append(pool.submit(f,data.ctypes.data+24*n*i,min(460,m*t-i),n,cut,S.ctypes.data+40*i))
  for r in futures:r.result()
 score=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 lamb=np.load('ambient-cubic.npz',allow_pickle=False)['x']
 assert hashlib.sha256(lamb.astype('<f8').tobytes()).hexdigest()=='539ac2ce34940bd078a873ba16f80557fdad76848882bd07080b2b13f3371e79'
 assert abs(lamb).max()<=15. and np.max(abs(lamb[0]))==0.
 lamb[-1,4:8]=lamb[-1,[0,2,1,3]]
 lamb[-1,10]=lamb[-1,9]
 sym=center()
 groups=[[] for k in range(143)];batches=[]
 phases=[(240,2,2,4,61.,2000),(360,3,4,4,64.,1800),(480,4,4,5,66.,1600)]
 z=np.zeros((143,sym.shape[0]))
 reg=None
 for az,n,steps,count,cut,limit in phases:
  data=gather(setup,old,plan,x,lamb,az,n,steps)
  if reg is None:
   A=data[1]
   reg=(sum(M.T@M for M in A)/32.+.01*sp.eye(sym.shape[0])).tocsr()
   del A
  best=1.e10
  for i in range(count):
   level,at,rows=scan(data,z,steps,cut,limit,groups,batches)
   report('SCAN',az=az,n=n,steps=steps,step=i,peak=level,at=at,added=rows,
          memory=memory(),elapsed=time.monotonic()-start)
   if level<best:best=level;saved=z.copy()
   if not rows or i+1==count:break
   z=fit(groups,batches,reg,65.5,.019,90)
   if abs(z).max()>160.:z*=160./float(abs(z).max())
  del data
  z=saved
 path=Path('material-axes.npz')
 np.savez(path,velocity=z,ambient=lamb)
 report('SAVED',size=float(abs(z).max()),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        array=hashlib.sha256(z.astype('<f8').tobytes()).hexdigest())
 del groups,batches
 audit(setup,old,plan,x,lamb,z,720,6,6)
 pool.shutdown()

if __name__=='__main__':main()