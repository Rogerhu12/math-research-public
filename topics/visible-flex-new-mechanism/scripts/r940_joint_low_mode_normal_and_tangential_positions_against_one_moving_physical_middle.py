"""Simultaneous correction of all 72 physical poses, one real middle.
Each step finds low mode Cartesian displacements in the original
labels. The normal and tangential displacement costs are independent.
Only sampled arithmetic. Verify the true induced tensors separately.
"""
from r940_adaptive_small_support_columns_at_the_actual_cartesian_gram_gradients import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update)
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
 Cart,dot,factor,project)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
 operators,cross)

def symmetric(grid):
 g=grid['knots'];m=grid['angular']
 O=sp.vstack(operators(g,m,False),format='csr')
 P=sp.vstack(operators(g,m,True),format='csr')
 d=np.asarray(O.power(2).sum(axis=0)).ravel()
 R=sp.diags(1./d)@(O.T@P)
 assert np.max(np.abs(O@R-P))<1.e-10
 return sp.block_diag([R,sp.eye(3,2)],format='csr')
def positions(D,masks):
 for group,l,t,Y,X,Z in D.visit(1):
  if group=='affine':
   if t:continue
   yield update(Y,masks,l)
  else:yield Y

def controls(G,Y,middle,mu,normal,tangent):
 # Normalize the differential at the unmodified true middle
 # for this joint solve. Test the proposed positions at the
 # actual new physical middle after applying the correction.
 H,B,E,W,L,w=G.normal(1,Y)
 K=sp.vstack(B,format='csr')
 H+=mu*G.reg
 N=cross(Y[2],Y[1]);N=N/np.sqrt(dot(N,N))
 M=G.maps[0]
 P=sum(A.multiply(v.ravel()[:,None]) for A,v in zip(M,N)).tocsr()
 H+=tangent**2*sum(A.T@A for A in M)+(normal**2-tangent**2)*(P.T@P)
 if middle is not None:
  H=middle.T@(H@middle);K=(K@middle).tocsr();W=(W@middle).tocsr()
 solve=factor(H)
 def prox(a,z):
  x=solve(K.T@(a-E.ravel())+W.T@(z-L))
  return (K@x+E.ravel(),W@x+L,middle@x if middle is not None else x)
 return prox,E.ravel(),L,w

def train(G,grid,Y,cycles,mu,norm,tang,ppm):
 m=len(Y)-1;assert m==71
 fun=[];obs=[];guard=[];weights=[]
 for i,F in enumerate(Y):
  solve,y,k,w=controls(G,F,symmetric(grid) if i==m else None,mu,norm,tang)
  fun.append(solve);obs.append(y);guard.append(k.copy());weights.append(w)
  if i%18==17:report('FACTOR',done=i+1,memory=memory(),elapsed=time.monotonic()-start)
 assert np.max(abs(obs[-1]))<1.e-9
 a=np.array(obs[:-1]);b=np.tile(obs[-1],(m,1))
 x=np.zeros((m+1,G.n));P=np.zeros_like(a)
 for it in range(cycles):
  g=[]
  for i in range(m):
   P[i],w,x[i]=fun[i](a[i],guard[i]);g.append(w)
  Q,w,x[-1]=fun[-1](b.mean(axis=0),guard[-1]);g.append(w)
  # Orthogonal projection of each copy pair onto the constraint
  # that their symmetric strain difference lies in the target ball.
  p=2.*P-a;q=2.*Q-b
  D=(p-q).reshape(m,3,-1).transpose(1,0,2)
  delta=.5*(D-project(D,ppm*1.e-6)).transpose(1,0,2).reshape(m,-1)
  gamma=1.45
  a+=gamma*(P-a-delta)
  b+=gamma*(Q-b+delta)
  for i in range(m+1):
   v=2.*g[i]-guard[i]
   guard[i]+=gamma*(np.minimum(v,.9978*weights[i])-g[i])
  if it==0 or (it+1)%16==0 or it+1==cycles:
   R=(P-Q).reshape(m,3,-1).transpose(1,0,2)
   u=normop(R)*1.e6
   report('ROUND',it=it+1,linear=float(u.max()),rms=float(np.mean(u*u)**.5),
          mean_center=float(np.mean(Q*Q)**.5*1.e6),center=float(normop(Q.reshape(3,-1)).max()*1.e6),
          memory=memory(),elapsed=time.monotonic()-start)
 return x.copy()

def score(U,Y,R,Z):
 # Generalized eigenvalue relative to the true current middle.
 a=stats(U,Y,R)
 V,W=whiten(Z,create(None,U))
 peak=np.max(normop(quad(V,W)))**.5
 return np.array([a[0],a[1],np.max(np.sqrt(dot(Z[0],Z[0]))),peak])
def validate(setup,grid,plan,x,az,n,links,blends):
 rows=[];angles={}
 for lo in range(0,len(setup.sites)-1,20):
  D=Domain(setup,setup.sites[lo:lo+21],az,n)
  mask=prepare(setup,D,plan);G=Cart(D,grid,False)
  U=D.base[18];Z=G.apply(x[-1])
  targets=[U+f*Z for f in blends]
  old=G.apply(x[0]);tab=[]
  for group,l,t,Y,X,B in D.visit(links):
   if group=='affine' and t==1.:continue
   i=l+(43 if group!='affine' else 0)
   if group=='affine':
    X=update(X,mask,i);B=update(B,mask,i+1)
    Y=(1.-t)*X+t*B
   if not t:next_delta=G.apply(x[i+1])
   C=(1.-t)*old+t*next_delta
   vals=[score(T,Y+f*C,setup.cfg['R'],f*C) for T,f in zip(targets,blends)]
   if abs(t-1.+1./links)<1.e-9:old=next_delta
   tab.append(vals)
  a=np.asarray(tab)
  assert len(tab)==71*links+1
  rows.append(a)
  report('VALIDATE',first=lo,peak=a[:,:,0].max(axis=0).tolist(),
         elapsed=time.monotonic()-start,memory=memory())
  del D,G,mask
 v=np.maximum.reduce(rows)
 for i,f in enumerate(blends):
  u=v[:,i]
  report('PEAK',blend=f,ppm=float(u[:,0].max()),focus=float(u[:,1].max()),
         amplitude=float(u[:,2].max()),differential=float(u[:,3].max()),
         at=(np.argmax(u,axis=0)/links).tolist(),
         bygroup=[float(s[:,0].max()) for s in (u[:43*links],u[43*links:])])
 return hashlib.sha256(v.astype('<f8').tobytes()).hexdigest()

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=json.loads(Path(sys.argv[3]).read_text())
 cycles=int(sys.argv[4]);ppm=float(sys.argv[5])
 # Extra nodes on the narrow waist and first shoulder.
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid=dict(knots=[setup.sites[i] for i in ids],angular=20)
 D=Domain(setup,setup.sites,60,1);mask=prepare(setup,D,plan)
 G=Cart(D,grid,True)
 Y=list(positions(D,mask));assert len(Y)==72
 report('GRID',variables=G.n,geometry=G.shape,elapsed=time.monotonic()-start)
 x=train(G,grid,Y,cycles,.00003,.10,.40,ppm)
 out=Path('joint.npz')
 np.savez(out,x=x)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
 del D,G,mask,Y
 digest=validate(setup,grid,plan,x,360,3,2,[0.,.125,.5,1.])
 report('DONE',sha256=digest,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
