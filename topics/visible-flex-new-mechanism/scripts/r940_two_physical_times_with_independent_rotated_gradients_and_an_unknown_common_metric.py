"""Two physical times, with no prescribed target metric. Both
derivative corrections are measured at the old middle. The fitted
rotated potentials cancel the unknown common tensor algebraically.
Numerical moment estimates with independent rechecks.
"""
from r940_rotated_gradient_stresses_for_the_original_middle_and_independent_static_corrections import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,
    sample,memory,tr,mul,Nodes,Test)
class PairNodes(Nodes):
 def __init__(self,setup,m):
  super().__init__(setup,m)
  self.dofs=np.hstack([self.dofs,self.dofs+self.size])
  self.active=np.r_[self.active,self.active+self.size]
  self.size*=2

class Pair(Test):
 def __init__(self,D,X,Y,mesh,n):
  super().__init__(D,X,mesh,n)
  trial=Test(D,Y,mesh,n)
  self.E-=trial.E
  self.U=np.concatenate((self.U,trial.U),axis=1)
  self.small=self.F
  if n==2:
   z=np.zeros_like(self.F)
   self.F=np.concatenate((np.concatenate((self.F,z),axis=1),
                          np.concatenate((z,self.F),axis=1)),axis=1)
 def reduce(self,mu):
  U=self.U;F=self.F
  V=np.linalg.inv(np.eye(3)+mu*(tr(U)@U))
  Y=mu*V@tr(U)
  Fw=tr(F)*self.w[:,None,None]
  H=Fw@(F-U@(Y@F))
  g=mul(Fw,mul(U,mul(V,self.E)))
  mesh=self.nodes
  return mesh.solve(H.reshape(len(mesh.dofs),-1,24,24).sum(axis=1),
                    g.reshape(len(mesh.dofs),-1,24).sum(axis=1))
 def score(self,x,mu):
  U=self.U
  local=np.repeat(x[self.nodes.dofs],self.n**2,axis=0)
  q=np.hstack([mul(self.small,local[:,j:j+12]) for j in (0,12)])
  T=mul(np.linalg.inv(np.eye(3)+mu*(tr(U)@U)),self.E+mu*mul(tr(U),q))
  Z=mul(U,T)-q
  a,b,c=T.T
  mass=self.w@np.maximum(abs(a+c),np.sqrt((a-c)**2+2*b*b))
  net=0.
  for j in (0,6):
   d=Z[:,j:j+6]
   r,s=d[:,:3],d[:,3:]
   net+=self.w@np.sqrt(np.sum(d*d,axis=1)+2*np.linalg.norm(np.cross(r,s),axis=1))/mass
  work=(self.w@np.sum(T*self.E,axis=1))/mass
  pressure=max(0.,work-360.*net-.1296)
  s=np.sqrt(1+.000106)
  cost=pressure/(2*(s+.00036)**2+pressure*1.e-6)
  def threshold(eta):
   r=2.*eta/(1.e6-eta)
   b=net+2*r*s
   y=max(work*1.e-6-r*s*s,0.)
   return 2.e6*y/(b+np.sqrt(b*b+4*(1.+r)*y))
  return dict(work=work,cost=net,at360=cost,derivative035=threshold(.35),derivative1=threshold(1.))

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 m=int(sys.argv[3]);keys=[tuple(map(int,p.split(','))) for p in sys.argv[4:]]
 setup=Files(cfg,af);mesh=PairNodes(setup,m)
 work={};digest=hashlib.sha256()
 for n in [2,3]:
  D=Domain(setup,setup.sites,2*m*n,2*n)
  Y=sample(D,sorted({min(j,284-j) for pair in keys for j in pair}))
  def at(i):
   if i<=142:return Y[i]
   F=Y[284-i][:,[1,0,2],:,::-1].copy()
   F[[2,4]]*=-1.
   return F
  report('START',n=n,unknowns=len(mesh.active),memory=memory(),elapsed=time.monotonic()-start)
  for i,j in keys:
   S=Pair(D,at(i),at(j),mesh,n)
   for mu in (80.,500.,5000.,50000.):
    if n==2:
     x=work[i,j,mu]=S.reduce(mu)
     digest.update(np.asarray(x,dtype='<f8').tobytes())
    report('PAIR',n=n,i=i,j=j,mu=mu,elapsed=time.monotonic()-start,**S.score(work[i,j,mu],mu))
   del S
  del D,Y
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
