"""Fixed middle. Physical C^2 Cartesian correction in the original labels.
A nonlinear Gram update is inside each projected iteration. No proof
by sampling is intended. Input file pins are in the workflow.
"""
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,stats,dot,polar_rows)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
    sp, Dual, normop, factor, whiten, create, one_apply, quad, project, err, memory)

def sample(D,keys):
 out={}
 for group,k,a,Y,X,Z in D.visit(2):
  i=(k+(43 if group=='cubic' else 0))*2+int(round(2*a))
  if i in keys:out[i]=Y
  if len(out)==len(keys):break
 return out

def describe(D,F):
 U=D.base[18];m=D.N.residual(U,F,False,False,True)
 return dict(ppm=1.e6*m['peak'][0],rms=1.e6*m['rms'],at=m['peak'][1:],
             focal=m['focus'][0],at_focal=m['focus'][1:],
             gap=F[0,0,0,0]-F[0,1,0,-1],radius=m['radius'][0],
             height=-m['height'][0],cylinder=-m['cylinder'][0])

def prices(m,endpoint):
 f=m['focal'];p=m['ppm'];u=m['rms']
 b=0.
 if endpoint:
  b=max(0.,m['radius']-1.49357,.89646-m['gap'],.6*m['radius']+.000035-m['gap'])
 return p+.16*u+2.e3*max(0.,f-.997)+8.e5*b+8.e5*max(0.,f-.9997)

class Cart(Dual):
 def __init__(self,D,grid,fit):
  self.N=D.N;self.X=D.base[18];self.shape=D.test.geometry
  self.mult=create(self.N,self.X);self.sparse=fit
  self.pol=polar_rows(self.N)
  S=D.test;codes=S.ids;S.ids=[0]
  self.maps=S.basis(grid,fit)[0];S.ids=codes
  if not fit:return
  M=self.maps
  # Pure height, mean quadratic, and anisotropic quadratic at the pole.
  n=M[0][0].shape[0]
  for j,block in enumerate(M):
   for i,A in enumerate(block):
    q=sp.csr_matrix(self.pol[j].reshape(n,3)) if i==2 else sp.csr_matrix((n,3))
    block[i]=sp.hstack([A,q],format='csr')
  self.n=M[0][0].shape[1]
  self.mark=M[0][0][0]-M[0][1][len(self.N.phi)-1]
  self.Hmark=.1*(self.mark.T@self.mark)
  self.reg=sp.eye(self.n,format='csr')*1.e-10
  for block,w in zip(M,(.0001,1.,1.,.000025,.00005,.000025)):
   for P in block:self.reg+=w*(P.T@P)
 def apply(self,x):
  if self.sparse:return one_apply(self.maps,x,self.shape)
  G=one_apply(self.maps,x[:-3],self.shape)
  G[:,2]+=self.pol@x[-3:]
  return G
 def squared(self,x):
  J=np.array([[(P@x).reshape(self.shape) for P in row] for row in self.maps[1:3]])
  a,b,c=self.mult
  return quad(a*J[0],b*J[0]+c*J[1])
 def solve(self,F,endpoint,mu,target,cycles,guard):
  H,B,e,W,k,w=self.normal(0 if endpoint else 1,F)
  work=factor(H+mu*self.reg)
  WT=W.T.tocsr()
  def adj(z):return sum(P.T@u.ravel() for P,u in zip(B,z))
  z=e.copy();q=k.copy();s=np.zeros_like(z)
  gamma=1.57
  for j in range(cycles):
   p=project(z,target);r=np.minimum(q,w*guard)
   x=work(adj(2*p-z-e-s)+WT@(2*r-q-k))
   # Keep the least-squares solve linear. Refresh the exact square
   # in both the next right hand side and the current Gram defect.
   sn=self.squared(x)
   if np.max(sn)>.0004:break
   s=sn
   actual=e+np.asarray([(P@x).reshape(self.shape) for P in B])+s
   z+=gamma*(actual-p);q+=gamma*(k+W@x-r)
  return x,j+1

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 keys=list(map(int,sys.argv[3:]))
 setup=Files(cfg,af)
 D=Domain(setup,setup.sites,144,2)
 V=Domain(setup,setup.sites,384,4)
 baseline=sample(D,keys);fine=sample(V,keys)
 digest=hashlib.sha256()
 for i in keys:
  report('ORIGINAL',id=i,**describe(V,fine[i]))
 for level,(grid,stages) in enumerate([
    (setup.history[1][0],[(2.5e-4,.75,41),(4.e-5,.74,60),(2.e-5,.82,86)]),
    (dict(knots=setup.history[2][0]['knots'],angular=64),[(6.e-5,.72,62),(2.e-5,.8,81),(5.e-6,.81,92)])]):
  G=Cart(D,grid,True);Z=Cart(V,grid,False)
  report('START',level=level,dim=G.n,memory=memory(),elapsed=time.monotonic()-start)
  for i in keys:
   F=baseline[i];P=fine[i];end=i==0
   for it,(mu,ratio,cycles) in enumerate(stages):
    info=describe(V,P);cost=prices(info,end)
    target=ratio*min(info['ppm'],describe(D,F)['ppm'])*1.e-6
    x,n=G.solve(F,end,mu,target,cycles,.9962)
    v=Z.apply(x)
    step=0.;chosen=info
    for a in (1.,.875,.75,.625,.5,.375,.25,.125,.0625,.03125):
     m=describe(V,P+a*v);value=prices(m,end)
     if value<cost:cost=value;step=a;chosen=m
    if step:
     F+=step*G.apply(x);P+=step*v
     digest.update(np.asarray(step*x,dtype='<f8').tobytes())
    report('TRIAL',id=i,level=level,it=it,step=step,cycles=n,max_change=np.max(np.sqrt(dot(v[0],v[0]))),
           elapsed=time.monotonic()-start,goal=target*1.e6,**chosen)
   report('LEVEL',id=i,level=level,**describe(V,P))
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
