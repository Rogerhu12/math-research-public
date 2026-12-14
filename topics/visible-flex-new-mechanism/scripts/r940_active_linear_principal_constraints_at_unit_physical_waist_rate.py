"""Keep the unit physical gap exactly while trading linear peak
strain against first differential and focal costs. All checks
here use floating grids at the real sixteen-level static inputs.
"""
from r940_the_actual_five_pose_tangent_cost_and_a_sixth_order_cartesian_prediction import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,
 bilinear,coefficient,audit)
from scipy.optimize import minimize
def selected(Z,i,rows,cols):
 U,V,_=Z.maps[i][0]
 def sparse4(U,rows):
  q=np.argpartition(-abs(U),3,axis=1)[:,:4][rows]
  return q,U[rows[:,None],q]
 a,w=sparse4(U,rows);b,z=sparse4(V,cols)
 ij=(a[:,:,None]*V.shape[1]+b[:,None,:]).reshape(-1)
 data=(w[:,:,None]*z[:,None,:]).reshape(-1)
 M=sp.csr_matrix((data,ij,np.arange(0,len(data)+1,16)),shape=(len(rows),U.shape[1]*V.shape[1]))
 zero=sp.csr_matrix((len(rows),3))
 out=[]
 for k,(_,_,P) in enumerate(Z.maps[i]):
  polar=sp.csr_matrix(Z.pol[i,rows,cols]) if k==2 else zero
  J=sp.hstack([M@P,polar],format='csr');J.eliminate_zeros();out.append(J)
 return out

def cuts(Z,P,V,ratio):
 A,B=whiten(P,Z.mult)
 e=2*bilinear((A,B),whiten(V,Z.mult));a,b,c=e
 t=normop(e).ravel();top=t.max();target=min(top*(1.-1.e-8),max(ratio*top,np.partition(t,-3500)[-3500]))
 half=.5*(a+c);h=.5*(a-c)
 r=np.sqrt(h*h+.5*b*b)
 high=np.argwhere(half+r>target)
 low=np.argwhere(-half+r>target)
 m=len(high)+len(low)
 assert m
 I,J=np.concatenate([high,low]).T
 t=np.where(np.arange(m)<len(high),1.,-1.)
 phi=.5*np.arctan2(np.sqrt(2.)*b[I,J],2.*h[I,J])+np.where(t<0.,np.pi/2,0.)
 u=np.cos(phi);v=np.sin(phi)
 L=2*t*(u*A[:,I,J]+v*B[:,I,J])
 e,f,g=Z.mult
 Dx=u*e[I,J]+v*f[I,J];Dy=v*g[I,J]
 W=sum(M.multiply((w*q)[:,None]) for k,w in [(1,Dx),(2,Dy)] for q,M in zip(L,selected(Z,k,I,J))).tocsr()
 W.eliminate_zeros()
 return W,(t*half[I,J]+r[I,J]-target)*1.e6

def find(work,W,margin,penalty,steps):
 def obj(lam):
  a=work(W.T@lam)
  z=W@a+penalty*lam
  return lam@(.5*z-margin),z-margin
 x=minimize(obj,np.zeros(len(margin)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(margin),
            options=dict(ftol=1.e-12,gtol=1.e-6,maxiter=steps,maxcor=9))
 d=-work(W.T@x.x)
 return d*1.e-6,int(x.nit),np.max(margin+W@d)

def score(Q,Y,V,direction):
 E=2*bilinear(whiten(Y,Q.mult),whiten(V,Q.mult))
 first=normop(E)
 slope=np.sqrt(normop(quad(*whiten(V,Q.mult))).max())
 h=1.e-6/first.max()
 end=Y+h*V
 focus=stats(Y,end,.298654)[1]
 peak=first.max()
 return peak+.035*np.sqrt(np.mean(first**2))+.05*max(0.,focus-.999),peak,slope,focus

def predict(G,X,Q,Y,Z,O,i,mu,beta):
 direction=1. if i==18 else -1.
 G.mult=create(None,X);Q.mult=create(None,Y);Z.mult=create(None,O)
 _,B,_,W,_,_=G.normal(1,X)
 H=sum(P.T@P for P in B)
 inv=factor(H+beta*(W.T@W)+mu*G.reg)
 m=G.mark.toarray().ravel();z=inv(m);z/=m@z
 def work(rhs):
  d=inv(rhs)
  return d-z*(m@d)
 v=direction*z
 V=Q.apply(v)
 price,first,slope,focus=score(Q,Y,V,direction)
 report('BEGIN',id=i,mu=mu,beta=beta,first=first,slope=slope,focus=focus)
 for step in range(12):
  ratio=[.55,.75,.90][step%3]
  M,b=cuts(Q,Y,V,ratio)
  d,n,left=find(work,M,b,.0009,82)
  DV=Q.apply(d)
  alpha=0.
  for a in [1.,.75,.5,.375,.25,.125,.0625]:
   new=score(Q,Y,V+a*DV,direction)
   if new[0]<price:price,first,slope,focus=new;alpha=a
  if alpha:
   v+=alpha*d;V+=alpha*DV
  if step%3==2:report('ACTIVE',id=i,count=M.shape[0],step=step,alpha=alpha,first=first,
          slope=slope,focus=focus,elapsed=time.monotonic()-start)
 coefficients=[v]
 L=[whiten(X,G.mult),whiten(G.apply(v),G.mult)]
 for k in range(2,7):
  e=coefficient(L,k)
  d=work(-sum(P.T@a.ravel() for P,a in zip(B,e)))
  coefficients.append(d)
  L.append(whiten(G.apply(d),G.mult))
 report('HELDOUT',**audit(Z,O,i,mu,coefficients),beta=beta,elapsed=time.monotonic()-start)
 return coefficients

def main():
 cfg,af,five=[json.loads(Path(p).read_text()) for p in sys.argv[1:4]]
 setup=Files(cfg,af);new=Five(five)
 extra=set(v for g,_ in new.history for v in g['knots'] if .043<v<.055 or .11<v<.149 or .167<v<.198)
 sites=sorted(set(setup.sites)|extra)
 D=Domain(setup,sites,144,2);A=new.poses(D)
 V=Domain(setup,sites,252,3);B=new.poses(V)
 R=Domain(setup,sites,480,5);C=new.poses(R)
 D.N.cfg['R']=V.N.cfg['R']=R.N.cfg['R']=.298654
 grid=dict(knots=sites,angular=56)
 G=Cart(D,grid,True);Q=Cart(V,grid,False);Z=Cart(R,grid,False)
 report('SITES',count=len(sites),dims=G.n,memory=memory(),elapsed=time.monotonic()-start)
 digest=hashlib.sha256()
 for i in [0,9,18]:
  for mu,beta in [(1.e-5,1.),(1.e-6,9.)]:
   x=predict(G,A[i],Q,B[i],Z,C[i],i,mu,beta)
   digest.update(np.asarray(x,dtype='<f8').tobytes())
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
