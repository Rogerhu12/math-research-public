"""Co-optimize the true sixteen-level anchors and an extra affine interval.
Scores are sampled, with a common freely chosen tensor at each sampled label.
"""
from r940_the_actual_five_pose_tangent_cost_and_a_sixth_order_cartesian_prediction import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear)
from r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces import Sheet
def project(E,t):
 a,b,c=E
 h=.5*(a+c);d=.5*(a-c)
 r=np.sqrt(d*d+b*b*.5)
 left=np.clip(h-r,-t,t)
 right=np.clip(h+r,-t,t)
 mid=.5*(left+right)
 l=.5*(right-left)/np.maximum(r,1.e-30)
 return np.stack([mid+d*l,b*l,mid-d*l])
import gc

def reflect(X):
 Y=X[:,[1,0,2],:,::-1].copy()
 Y[[2,4]]*=-1.
 return Y

class Material:
 def __init__(self,data,sites,az,noff):
  self.cfg=cfg=data.cfg
  st=dict(sites=sites,az=az,off=np.arange(noff)/noff)
  self.test=S=Sheet(cfg,data.parent,data.history[-1][0],st,data.history,False)
  self.base=dict(zip(cfg['ids'],S.base))
  self.N=S.N
  self.N.cfg['R']=.298654
 def fields(self):
  X=[self.base[i].copy() for i in [0,9,18]]
  X.append(np.zeros_like(X[0]))
  assert np.max(abs(reflect(X[2])-X[2]))<1.e-6
  return X

def gram(X,m):return quad(*whiten(X,m))

def controls(A,m):
 P,X,C,W=A
 a,b,c,w=[gram(Y,m) for Y in A]
 z=bilinear(whiten(X,m),whiten(W,m))
 return [a,b,c,b+z,b+2*z+w]

def tensors(A,m):
 L=controls(A,m)
 flip=np.array([1.,-1.,1.])[:,None,None]
 return np.array(L+[flip*L[k][:,:,::-1] for k in [0,1,3,4]])

def price(A,m):
 Y=tensors(A,m)
 center=Y.mean(axis=0)
 n=np.array([normop(e-center) for e in Y])
 top=n.max()
 I,J=np.where(n.max(axis=0)>min(1.e-6,top*.8))
 if len(I)>15000:
  peak=n.max(axis=0)
  flat=np.argpartition(-peak.ravel(),14999)[:15000]
  I,J=np.unravel_index(flat,peak.shape)
  threshold=peak[I,J].min()
 else:threshold=min(1.e-6,top*.8)
 Y=Y[:,:,I,J].transpose(1,0,2)
 z=center[:,I,J]
 for k in range(36):
  err=Y-z[:,None,:]
  u=normop(err)
  radius=u.max(axis=0)
  clipped=project(err,.965*radius[None,:])
  delta=err-clipped
  denom=(u>.965*radius[None,:]).sum(axis=0)
  z+=delta.sum(axis=1)/np.maximum(denom,1)
 residual=normop(Y-z[:,None,:]).max()
 best=max(residual,threshold)
 return [best*1.e6,top*1.e6,threshold*1.e6,np.sqrt(np.mean(n*n))*1.e6]

def lin(G,X,m,center=False):
 a,b,c=m
 E,F=whiten(X,m)
 n=E.shape[1]*E.shape[2]
 mats=G.maps
 if center:
  perm=np.arange(n).reshape(E.shape[1:])[:,::-1].ravel()
  mats=[None]+[[.5*(z+sign*mats[k][h][perm]) for z,h in zip(mats[k],[1,0,2])]
     for k,sign in [(1,1.),(2,-1.)]]
 def row(u,v):
  return sum(P.multiply(w.ravel()[:,None]) for dd,L in [(1,u),(2,v)] for P,w in zip(mats[dd],L)).tocsr()
 return [row(2*a*E,np.zeros_like(E)),row(np.sqrt(2.)*(a*F+b*E),np.sqrt(2.)*c*E),row(2*b*F,2*c*F)]

def solve(G,A,mu,h,rho):
 m=G.mult
 P,X,C,W=A
 n=G.n
 b=controls(A,m)
 p,x,y,w=lin(G,P,m),lin(G,X,m),lin(G,C,m,True),lin(G,W,m)
 # W is a separate increment. C carries the exchange symmetry.
 F=np.zeros((4,n))
 H=[[None]*4 for j in range(4)]
 for j in range(4): H[j][j]=mu*G.reg
 for slot in [0,1,3,4]:
  e=b[slot]-b[2]
  weight=np.minimum(4.,np.sqrt(1.+rho*(e**2).sum(axis=0)*1.e12)).ravel()[:,None]
  for j in range(3):
   if slot==0:blocks={0:p[j]}
   elif slot==1:blocks={1:x[j]}
   elif slot==3:blocks={1:x[j]+.5*w[j],3:.5*x[j]}
   else:blocks={1:x[j]+w[j],3:x[j]+w[j]}
   blocks[2]=-y[j]
   for i,L in blocks.items():
    u=L.T.multiply(weight.T).tocsr()
    F[i]-=u@e[j].ravel()
    for k,M in blocks.items():
     if k<i:continue
     add=u@M
     H[i][k]=add if H[i][k] is None else H[i][k]+add
 del p,x,y,w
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

def applied(G,x):
 Z=[G.apply(t) for t in x]
 Z[2]=.5*(Z[2]+reflect(Z[2]))
 return Z

def focal(A):
 P,X,C,W=A
 return max(stats(Y,Y,.298654)[1] for Y in [P,X,C,X+.5*W,X+W])
def advance(A,U,t):
 return [x+t*d for x,d in zip(A,U)]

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
 for k,(h,mu,rho) in enumerate([
   (-.00025,3.e-5,0.),(-.00025,5.e-6,.2),(-.00025,1.e-6,.7),
   (-.0005,5.e-6,.1),(-.0005,1.e-6,.5),(-.0005,3.e-7,.7),
   (-.001,1.e-6,.1),(-.001,3.e-7,.7),(-.001,1.e-7,1.)]):
  x=solve(G,A,mu,h,rho)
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
