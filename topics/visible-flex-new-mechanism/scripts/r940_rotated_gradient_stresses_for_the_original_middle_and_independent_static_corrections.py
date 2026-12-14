"""Diagnostic for a small derivative correction at the true middle
metric. A continuous bilinear vector potential has a divergence-free
rotated gradient. All integrals in this script use ordinary floating
quadrature. The numbers are not certified lower bounds.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,
    sample,memory,err,whiten,create,factor,sp)
def tr(A):return A.swapaxes(-1,-2)
def mul(A,x):return (A@x[...,None])[...,0]

class Nodes:
 def __init__(self,setup,m):
  h=len(setup.sites)-1
  self.s=np.asarray(setup.sites)
  self.h=h;self.m=m
  # w has three spatial components. Its tangential derivative on
  # each boundary is paired with the displacement in the boundary term.
  # v=0 fixes the first two components of w. At v=1 the horizontal
  # displacement vanishes, the vertical one is constant along angle,
  # and the vertical potential agrees at both angular ends.
  index=np.arange(3*(h+1)*(m+1)).reshape(h+1,m+1,3)
  keep=np.ones_like(index,dtype=bool)
  keep[0,:,:2]=False
  keep[:,0,0]=False;keep[:,0,2]=False
  keep[:,m,1:]=False
  self.active=np.flatnonzero(keep.ravel())
  self.size=index.size
  self.dofs=np.concatenate((index[:-1,:-1],index[1:,:-1],index[:-1,1:],index[1:,1:]),axis=-1).reshape(-1,12)
 def solve(self,H,b):
  i=self.dofs
  rows=np.broadcast_to(i[:,:,None],H.shape).ravel()
  cols=np.broadcast_to(i[:,None,:],H.shape).ravel()
  M=sp.csr_matrix((H.ravel(),(rows,cols)),shape=(self.size,self.size))
  r=np.bincount(i.ravel(),weights=b.ravel(),minlength=self.size)
  x=np.zeros_like(r);k=self.active
  H=M[k][:,k]
  x[k]=factor(H)(r[k])
  return x

class Test:
 def __init__(self,D,X,mesh,n):
  self.nodes=mesh;self.n=n
  h=mesh.h;m=mesh.m;N=D.N
  def sites(A):
   if A.ndim==2:A=A[None]
   d=A.shape[0]
   return A[:,1::2,1::2].reshape(d,h,n,m,n).transpose(1,3,2,4,0).reshape(-1,d)
  M=create(N,D.base[18])
  A,B=whiten(X,M)
  E=sites(err(A,B))*1.e6
  A,B=sites(A),sites(B)
  a,b,c=sites(np.stack(M)).T
  C=sites(np.broadcast_to(D.lam,X.shape[-2:]))[:,0]
  # The working frames are [X_v, X_phi] D with D=diag(1/L,1/C) M.
  # Rotate each bilinear potential to [w_phi, -w_v] and multiply by
  # D^{-T}. In these frames a correction with derivative Q has pairing
  # <Q, [w_phi,-w_v]D^{-T}> integrating to zero in dv dphi.
  uv=(np.arange(n)+.5)/n
  u=np.tile(np.repeat(uv,n),h*m);v=np.tile(uv,h*m*n)
  ds=np.repeat(np.diff(mesh.s),m*n*n);dt=.5*np.pi/m
  self.w=ds*(dt/n**2)
  p=np.stack((u-1.,-u,1.-u,u),axis=1)/dt
  q=np.stack((1.-v,v-1.,v,-v),axis=1)/ds[:,None]
  t=p*(N.L/a)[:,None]-q*(C*b/(a*c))[:,None]
  z=q*(C/c)[:,None]
  F=np.zeros((len(u),6,12))
  for j in range(3):
   F[:,j,j::3]=t
   F[:,j+3,j::3]=z
  self.F=F;self.E=E
  # Vectorize a symmetric matrix as (T11,sqrt(2) T12,T22).
  U=np.zeros((len(u),6,3))
  U[:,:3,0]=2*A;U[:,3:,2]=2*B
  U[:,:3,1]=np.sqrt(2.)*B;U[:,3:,1]=np.sqrt(2.)*A
  self.U=U
 def reduce(self,mu):
  U=self.U;F=self.F
  V=np.linalg.inv(np.eye(3)+mu*(tr(U)@U))
  Y=mu*V@tr(U)
  Fw=tr(F)*self.w[:,None,None]
  H=Fw@(F-U@(Y@F))
  g=mul(Fw,mul(U,mul(V,self.E)))
  mesh=self.nodes
  return mesh.solve(H.reshape(len(mesh.dofs),-1,12,12).sum(axis=1),
                    g.reshape(len(mesh.dofs),-1,12).sum(axis=1))
 def score(self,x,mu):
  U=self.U;F=self.F
  local=np.repeat(x[self.nodes.dofs],self.n**2,axis=0)
  q=mul(F,local)
  T=mul(np.linalg.inv(np.eye(3)+mu*(tr(U)@U)),self.E+mu*mul(tr(U),q))
  Z=mul(U,T)-q
  a,b,c=T.T
  tau=.5*(a+c);r=np.sqrt(.25*(a-c)**2+.5*b*b)
  pos=tau+r;neg=tau-r
  mass=self.w@(abs(pos)+abs(neg))
  minus=self.w@(np.maximum(-pos,0.)+np.maximum(-neg,0.))/mass
  r,s=Z[:,:3],Z[:,3:]
  net=self.w@np.sqrt(np.sum(Z*Z,axis=1)+2*np.linalg.norm(np.cross(r,s),axis=1))/mass
  work=(self.w@np.sum(T*self.E,axis=1))/mass
  pressure=work-360.*net-.1296*minus
  v=max(work-.35,0.)
  required=2*v/(net+np.sqrt(net*net+4.e-6*minus*v))
  return dict(work=work,normal=minus,cost=net,at360=pressure,derivative=required)

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 m=int(sys.argv[3]);keys=list(map(int,sys.argv[4:]))
 setup=Files(cfg,af);mesh=Nodes(setup,m)
 work={};digest=hashlib.sha256()
 for n in [2,3]:
  D=Domain(setup,setup.sites,2*m*n,2*n)
  Y=sample(D,keys)
  report('START',n=n,unknowns=len(mesh.active),memory=memory(),elapsed=time.monotonic()-start)
  for i in keys:
   S=Test(D,Y[i],mesh,n)
   for mu in (.5,3.,16.,80.,500.,5000.):
    if n==2:
     x=work[i,mu]=S.reduce(mu)
     digest.update(np.asarray(x,dtype='<f8').tobytes())
    report('TEST',n=n,id=i,mu=mu,elapsed=time.monotonic()-start,**S.score(work[i,mu],mu))
   del S
  del D,Y
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
