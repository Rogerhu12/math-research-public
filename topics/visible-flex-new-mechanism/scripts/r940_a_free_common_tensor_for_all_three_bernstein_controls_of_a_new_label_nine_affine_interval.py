"""A shared free target on original corrected positions and the true affine interval.
Floating-grid exploration with Bernstein controls for the entire extra interval.
"""
from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear,
 project,Material,controls,lin,advance,price,focal,applied,gc)

def prox(Y,tau,center,steps):
 # The center is measured from the actual central tensor, whose residual is zero.
 # Project to its allowed ball and the exact exchange symmetry after each update.
 flip=np.array([1.,-1.,1.])[:,None,None]
 for _ in range(steps):
  r=Y-center[:,None]
  delta=r-project(r,tau)
  grad=delta.sum(axis=1)
  active=(normop(r)>tau).sum(axis=0)
  raw=center+(grad+flip*grad[:,:,::-1])/np.maximum(1,active+active[:,::-1])
  center=project(raw,tau)
 return project(Y-center[:,None],tau)+center[:,None],center

def constrained(G,A,mu,h,target,it):
 m=G.mult
 P,X,C,W=A
 n=G.n
 b=controls(A,m)
 p,x,y,w=lin(G,P,m),lin(G,X,m),lin(G,C,m,True),lin(G,W,m)
 E=np.stack([b[q]-b[2] for q in [0,1,3,4]],axis=1)
 O=sp.csr_matrix(p[0].shape)
 def blocks(j):
  return sp.bmat([
   [p[j],O,-y[j],O],
   [O,x[j],-y[j],O],
   [O,x[j]+.5*w[j],-y[j],.5*x[j]],
   [O,x[j]+w[j],-y[j],x[j]+w[j]]],format='csr')
 J=[blocks(j) for j in range(3)]
 del p,x,y,w
 def mat(x):return np.stack([(L@x).reshape(E.shape[1:]) for L in J])
 def adj(y):return sum(L.T@u.ravel() for L,u in zip(J,y))
 H=sum(L.T@L for L in J)+mu*sp.block_diag([G.reg]*4,format='csc')
 report('SYSTEM',shape=H.shape,nnz=H.nnz,mu=mu,mem=memory(),elapsed=time.monotonic()-start)
 inv=factor(H.tocsc())
 del H
 gc.collect()
 mark=G.mark.toarray().ravel()
 K=np.zeros((3,4*n))
 for i,l in enumerate([0,1,3]):K[i,l*n:(l+1)*n]=mark
 R=np.array([inv(v) for v in K])
 delta=np.array([0.,0.,h-gap(W)])
 RK=R.T@np.linalg.inv(K@R.T)
 def apply(y):
  z=inv(adj(y))
  return z+RK@(delta-K@z)
 q=apply(-E)
 z=E+mat(q)
 center=np.zeros_like(E[:,0])
 second=np.zeros_like(E)
 for step in range(it):
  v,center=prox(z,target,center,6 if step else 18)
  q=apply(2*v-z-E-second)
  linear=mat(q)
  if step%3==0:
   U=applied(G,q.reshape(4,n))
   r=controls(U,m)
   second=np.stack([r[i]-r[2] for i in [0,1,3,4]],axis=1)
  z+=1.45*(E+linear+second-v)
 report('SOLVED',rate=np.max(abs(q)),mem=memory(),elapsed=time.monotonic()-start)
 return q.reshape(4,n)
def main():
 data=Five(json.loads(Path(sys.argv[1]).read_text()))
 sites=sorted(set(v for g,_ in data.history for v in g['knots']))
 fit=sorted(set(sites[::3])|set(data.history[0][0]['knots'])|{sites[-1]})
 grid=dict(knots=fit,angular=22)
 report('GRID',sites=len(sites),fit=len(fit),angular=22)
 D=Material(data,fit,86,3)
 G=Cart(D,grid,True)
 A=D.fields()
 V=Material(data,sites,218,2)
 Q=Cart(V,grid,False)
 B=V.fields()
 report('INITIAL',n=G.n,err=price(B,Q.mult),peak=focal(B),marks=[gap(X) for X in B],
        memory=memory(),elapsed=time.monotonic()-start)
 digest=hashlib.sha256()
 total=np.zeros((4,G.n))
 for k,(h,mu,tau) in enumerate([
   (-.00012,6.e-6,.92),(-.00025,2.e-6,.94),(-.00040,8.e-7,1.),
   (-.00055,5.e-7,1.1),(-.00075,5.e-7,1.3)]):
  x=constrained(G,A,mu,h,tau*1.e-6,42)
  U=applied(G,x);Z=applied(Q,x)
  A=advance(A,U,1.);B=advance(B,Z,1.)
  total+=x
  digest.update(total.astype('<f8').tobytes())
  report('STEP',step=k,h=h,price=price(B,Q.mult),peak=focal(B),
      marks=[gap(X) for X in B],size=np.sqrt(dot(B[-1][0],B[-1][0])).max(),
      mem=memory(),elapsed=time.monotonic()-start)
 del D,V,G,Q,A,B,U,Z
 gc.collect()
 T=Material(data,sites,448,4)
 S=Cart(T,grid,False)
 B=advance(T.fields(),applied(S,total),1.)
 report('FINAL',price=price(B,S.mult),peak=focal(B),mem=memory(),
     elapsed=time.monotonic()-start,digest=digest.hexdigest())
if __name__=='__main__':main()
