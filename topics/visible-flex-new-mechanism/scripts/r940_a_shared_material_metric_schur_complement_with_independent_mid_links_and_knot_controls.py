"""Sampled joint solve by a material Schur complement.
Each half-link has an additional position control. Full time dependence
of the new correction is quadratic through three consecutive positions.
All comparisons use actual derivatives in the original material frame.
"""
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,positions,kernel,lift,cross)
from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import pack
from scipy.sparse.linalg import LinearOperator,cg

def physical(D,plan,steps):
 masks=prepare(D.f,D,plan)
 for name,k,t,Y,X,Z in D.visit(steps):
  if name=='affine' and t==1.:continue
  i=k+43*(name=='cubic')
  if name=='affine':
   X=update(X,masks,i);Z=update(Z,masks,i+1)
   Y=(1.-t)*X+t*Z
  yield i,t,Y

def corrected(D,G,plan,x,steps):
 for i,t,Y in physical(D,plan,steps):
  a=2*t
  # Lagrange interpolation at 0, 1/2 and 1.
  w=(.5*(a-1)*(a-2))*x[2*i]+a*(2-a)*x[2*i+1]+.5*a*(a-1)*x[2*i+2]
  Z=G.apply(w)
  yield i,t,Y+Z,Z

def mirror(h,shape,positive=False):
 r=h.reshape((3,)+shape)
 s=r[:,:,::-1].copy()
 if not positive:s[1]*=-1.
 return (.5*(r+s)).ravel()

def benchmark(D,G,plan,x):
 data=[];hits=np.zeros(4)
 for i,t,F,Z in corrected(D,G,plan,x,2):
  u,v=whiten(F,G.mult)
  data.append(err(u,v).ravel())
  hits[0]=max(hits[0],D.N.residual(G.X,F,False,False,True)['focus'][0])
  hits[1]=max(hits[1],float(np.sqrt(dot(Z[0],Z[0])).max()))
  if not i and not t:
   hits[2]=float(np.sqrt(dot(F[0],F[0])).max())
   hits[3]=float(F[0,0,0,0]-F[0,1,0,-1])
 return np.asarray(data),hits

def energy(error,g,shape):
 w=(error-g).reshape((len(error),3,-1)).transpose(1,0,2)
 y=normop(w)*1.e6
 return float(y.max()),float(np.mean(y*y)**.5),float(np.mean(y**8)**.125)

def schur(D,G,plan,grid,x,g,power,mu,beta,cycles):
 C=symmetric(grid);n=g.size
 blocks=[];rhs=np.zeros_like(g);total=np.zeros_like(g)
 reg=G.reg+.1*sum(P.T@P for P in G.maps[0])
 for i,(_,_,F,Z) in enumerate(corrected(D,G,plan,x,2)):
  H,B,e,W,k,w=G.normal(1 if i else 0,F)
  d=normop(e-g.reshape(e.shape))*1.e6/53.
  wt=np.minimum(16.,np.maximum(.03,d**power))
  w3=np.tile(wt.ravel(),3)
  K=sp.vstack(B,format='csr')
  if i==142:
   K=(K@C).tocsr();W=(W@C).tocsr()
   reg0=C.T@(reg@C)
  else:reg0=reg
  # Minimize weighted squared Frobenius residual. Discourage
  # further approach to an active focal value or endpoint limit.
  K=K.multiply(np.sqrt(w3)[:,None]).tocsr()
  W=W*3.
  b0=3.*np.maximum(k-.99755*w,0.)
  A=K.T@K+mu*reg0+W.T@W
  solve=factor(A)
  f=np.sqrt(w3)*e.ravel()
  r=np.asarray(K.T@f+W.T@b0)
  rhs+=np.sqrt(w3)*(f-K@solve(r))
  total+=w3
  blocks.append((K,solve,np.sqrt(w3),r))
  if i%48==47:report('ASSEMBLY',i=i,memory=memory(),elapsed=time.monotonic()-start)
 assert len(blocks)==143
 total=mirror(total,G.shape,True)
 root=np.sqrt(total)
 rhs=mirror(rhs,G.shape)/root+beta*root*g
 def op(a):
  y=mirror(a,G.shape)/root
  out=np.zeros_like(y)
  for K,solve,weight,r in blocks:
   out+=weight*(K@solve(K.T@(weight*y)))
  return (1.+beta)*a-mirror(out,G.shape)/root
 M=LinearOperator((n,n),matvec=op,dtype=float)
 z,status=cg(M,rhs,x0=root*g,rtol=2.e-5,maxiter=cycles)
 assert np.isfinite(z).all() and status>=0
 g1=mirror(z,G.shape)/root
 report('SCHUR',power=power,status=status,weighted_residual=float(np.linalg.norm(op(z)-rhs)/np.linalg.norm(rhs)),
        anchor=beta,regularization=mu,memory=memory(),elapsed=time.monotonic()-start)
 step=[]
 for i,(K,solve,weight,r) in enumerate(blocks):
  u=solve(K.T@(weight*g1)-r)
  step.append(C@u if i==142 else u)
 return np.asarray(step),g1

def audit(setup,grid,plan,x,az,n,steps):
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel
 f=kernel()
 best=0.;where=None;focus=0.;dist=0.;nerr=0.;radius=0.;gap=1.e6;rawpeak=0.
 digest=hashlib.sha256()
 for lo in range(0,len(setup.sites)-1,10):
  D=Domain(setup,setup.sites[lo:lo+11],az,n)
  G=Cart(D,grid,False);h=az//2+1;m=len(D.N.v)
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

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid0=dict(knots=[setup.sites[i] for i in ids],angular=20)
 base=np.load('safeguarded-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='2c5d4dddb7fa902c6e9ff529696229a7b73a8557c0e379f69ba441450ca4d5c7'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=lift(base,grid0,grid)
 x=np.zeros((143,base.shape[1]))
 x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 D=Domain(setup,setup.sites,120,1)
 G=Cart(D,grid,True)
 e,hits=benchmark(D,G,plan,x)
 g=mirror(e.mean(axis=0),G.shape)
 report('INITIAL',score=energy(e,g,G.shape),hits=hits.tolist(),memory=memory(),elapsed=time.monotonic()-start)
 def value(pair,h):
  p,a,b=pair
  return .085*p+.4*a+b+4.e5*max(0.,h[0]-.9991,h[1]-.0011,h[2]-1.49329,.89634-h[3])
 path=Path('schur-midpoints.npz')
 best=1.e20
 for it,power in enumerate((0.,.7,1.4,2.,2.8,3.5,4.,5.)):
  step,h=schur(D,G,plan,grid,x,g,power,.00005,.015,24)
  trial=[]
  for alpha in (1.,.5,.25,.125,.0625):
   E,hits=benchmark(D,G,plan,x+alpha*step)
   cost=energy(E,g+alpha*(h-g),G.shape)
   trial.append((value(cost,hits),alpha,cost,hits.tolist()))
  val,alpha,cost,hh=min(trial)
  x+=alpha*step;g+=alpha*(h-g)
  report('TRIAL',it=it,val=val,alpha=alpha,score=cost,hits=hh,candidates=[v[0] for v in trial],
         elapsed=time.monotonic()-start,memory=memory())
  if val<best:
   best=val;np.savez(path,x=x,g=g)
 report('SAVED',best=best,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
 audit(setup,grid,plan,np.load(path)['x'],720,7,4)
if __name__=='__main__':main()
