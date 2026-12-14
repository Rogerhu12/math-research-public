"""Joint infinitesimal bending search with free corrections to all three independent spheres.
No exact time integration is assumed.
"""
from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear,
 project,Material,controls,lin,advance,price,focal,applied,gc)

from r940_cooptimizing_both_endpoints_of_a_short_interval_at_the_ninth_anchor_with_focal_constraints import face,gram,price
def solve(G,A,mu,h,rho):
 m=G.mult
 P,X,C,W=A
 n=G.n
 b=controls(A,m)
 p,x,y,w=lin(G,P,m),lin(G,X,m),lin(G,C,m,True),lin(G,W,m)
 # W is a separate increment. C carries the exchange symmetry.
 F=np.zeros((4,n))
 H=[[None]*4 for j in range(4)]
 for j in range(4): H[j][j]=(mu if j<3 else .15*mu)*G.reg
 for slot in [0,1,3]:
  e=(b[slot]-b[2]) if slot<2 else 2*(b[3]-b[1])
  weight=np.minimum(4.,np.sqrt(1.+rho*(e**2).sum(axis=0)*1.e12)).ravel()[:,None]
  for j in range(3):
   if slot==0:blocks={0:p[j]}
   elif slot==1:blocks={1:x[j]}
   else:blocks={1:w[j],3:x[j]}
   if slot<2:blocks[2]=-y[j]
   for i,L in blocks.items():
    u=L.T.multiply(weight.T).tocsr()
    F[i]-=u@e[j].ravel()
    for k,M in blocks.items():
     if k<i:continue
     add=u@M
     H[i][k]=add if H[i][k] is None else H[i][k]+add
 del p,x,y,w
 for i,field in enumerate(A[:3]):
  Z=G
  if i==2:
   from types import SimpleNamespace
   perm=np.arange(m[0].size).reshape(m[0].shape)[:,::-1].ravel()
   Z=SimpleNamespace(maps=[None]+[[.5*(z+sign*G.maps[k][h][perm]) for z,h in zip(G.maps[k],[1,0,2])]
        for k,sign in [(1,1.),(2,-1.),(3,1.),(4,-1.),(5,1.)]])
  R,t=face(Z,field)
  fac=.00045
  H[i][i]+=fac**2*(R.T@R)
  F[i]+=fac**2*(R.T@np.minimum(t,0.))
 for i in range(4):
  for k in range(i):
   if H[k][i] is not None:H[i][k]=H[k][i].T
 J=sp.bmat(H,format='csc')
 del H
 gc.collect()
 report('SYSTEM',shape=J.shape,nnz=J.nnz,mu=mu,mem=memory(),elapsed=time.monotonic()-start)
 inv=factor(J)
 del J
 base=inv(F.ravel())
 mark=G.mark.toarray().ravel()
 K=np.zeros((3,4*n))
 for i,l in enumerate([0,1,3]):K[i,l*n:(l+1)*n]=mark
 R=np.array([inv(v) for v in K])
 delta=np.array([0.,0.,h-gap(W)])
 out=base+R.T@np.linalg.solve(K@R.T,delta-K@base)
 report('SOLVED',rate=np.max(abs(out)),mem=memory(),elapsed=time.monotonic()-start)
 return out.reshape(4,n)

def main():
 data=Five(json.loads(Path(sys.argv[1]).read_text()))
 sites=sorted(set(v for g,_ in data.history for v in g['knots']))
 fit=sorted(set(sites[::3])|set(data.history[0][0]['knots'])|{sites[-1]})
 grid=dict(knots=fit,angular=26)
 report('GRID',sites=len(sites),fit=len(fit),angular=26)
 D=Material(data,fit,92,3)
 G=Cart(D,grid,True)
 A=D.fields()
 V=Material(data,sites,218,2)
 Q=Cart(V,grid,False)
 B=V.fields()
 report('INITIAL',n=G.n,err=price(B,Q.mult),peak=focal(B),marks=[gap(X) for X in B],
        memory=memory(),elapsed=time.monotonic()-start)
 digest=hashlib.sha256()
 total=np.zeros((4,G.n))
 for k,(h,mu,rho) in enumerate([
  (.0006,3.e-5,0.),(.0006,2.e-5,.03),(.0012,3.e-5,.05),
  (.0012,1.e-5,.02),(.0025,2.e-5,0.),(.0025,1.e-5,.03)]):
  x=solve(G,A,mu,h,rho)
  U=applied(G,x);Z=applied(Q,x)
  A=advance(A,U,1.);B=advance(B,Z,1.)
  total+=x
  digest.update(total.astype('<f8').tobytes())
  P,X,C,W=B
  E=2*bilinear(whiten(X,Q.mult),whiten(W,Q.mult))/h
  F=[P,X,C,W*0.]
  report('JET',step=k,h=h,static=price(F,Q.mult),peak=focal(F),
      marks=[gap(Y) for Y in B],first=normop(E).max(),rms=np.sqrt(np.mean(E*E)),
      slope=np.sqrt(normop(gram(W,Q.mult)).max())/h,mem=memory(),elapsed=time.monotonic()-start)
 del D,V,G,Q,A,B,U,Z
 gc.collect()
 T=Material(data,sites,448,4)
 S=Cart(T,grid,False)
 B=advance(T.fields(),applied(S,total),1.)
 P,X,C,W=B
 E=2*bilinear(whiten(X,S.mult),whiten(W,S.mult))/h
 F=[P,X,C,0.*W]
 report('FINAL',static=price(F,S.mult),peak=focal(F),first=normop(E).max(),
     rms=np.sqrt(np.mean(E*E)),slope=np.sqrt(normop(gram(W,S.mult)).max())/h,
     elapsed=time.monotonic()-start,digest=digest.hexdigest())
if __name__=='__main__':main()
