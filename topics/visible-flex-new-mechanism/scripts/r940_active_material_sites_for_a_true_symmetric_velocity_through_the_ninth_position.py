"""A shared free target on original corrected positions and the true affine interval.
Floating-grid exploration with Bernstein controls for the entire extra interval.
"""
from r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats,bilinear,
 project,Material,controls,lin,advance,price,focal,applied,gc)

from r940_cooptimizing_both_endpoints_of_a_short_interval_at_the_ninth_anchor_with_focal_constraints import gram,face,tensors,envelopes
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

def find(work,W,margin,penalty,steps):
 def obj(lam):
  a=work(W.T@lam)
  z=W@a+penalty*lam
  return lam@(.5*z-margin),z-margin
 x=minimize(obj,np.zeros(len(margin)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(margin),
            options=dict(ftol=1.e-12,gtol=1.e-6,maxiter=steps,maxcor=9))
 d=-work(W.T@x.x)
 return d*1.e-6,int(x.nit),np.max(margin+W@d)


def oldcenter(A,m):
 # Equal weights for 0,9,18,36,27 before any new velocity.
 Y=tensors(A,m)[[0,1,2,5,6]]
 z=Y.mean(axis=0)
 for i in range(0,Y.shape[2],80):
  ix=slice(i,i+80)
  X=Y[:,:,ix].transpose(1,0,2,3)
  h=z[:,ix]
  for j in range(46):
   e=X-h[:,None]
   f=normop(e)
   r=.982*f.max(axis=0)
   delta=e-project(e,r[None])
   h+=delta.sum(axis=1)/np.maximum(1,(f>r[None]).sum(axis=0))
 A0=Y[1]-z
 p=max(normop(y-z).max() for y in Y)
 return A0,p
def pressures(Q,X,Z,E):
 B=whiten(Z,Q.mult)
 D=2*bilinear(whiten(X,Q.mult),B)
 F=quad(*B)
 return [E+D+F,E-D+F,E-F]
def score(Q,X,Z,E):
 a=pressures(Q,X,Z,E)
 norm=np.stack([normop(y) for y in a])*1.e6
 return norm.max(),np.sqrt(np.sum(np.maximum(0.,norm-.95)**2))
def cuts(Q,X,Z,E,tau,limit):
 e=np.stack(pressures(Q,X,Z,E),axis=1)
 norm=normop(e)
 high=norm.ravel()
 k=min(limit,len(high))
 far=np.argpartition(-high,k-1)[:k]
 small=far[high[far]>tau*1.e-6]
 if not len(small):return None,None
 ids=small
 tag,I,J=np.unravel_index(ids,norm.shape)
 a,b,c=e[:,tag,I,J]
 sign=np.where(a+c>=0,1.,-1.)
 theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+(sign<0)*np.pi/2
 u=np.cos(theta);v=np.sin(theta)
 A,B=whiten(X,Q.mult);C,D=whiten(Z,Q.mult)
 t=np.choose(tag,[1.,-1.,0.])
 l=np.choose(tag,[1.,1.,-1.])
 P=t*A[:,I,J]+l*C[:,I,J]
 R=t*B[:,I,J]+l*D[:,I,J]
 L=2*sign*(u*P+v*R)
 a,b,c=Q.mult
 dx=u*a[I,J]+v*b[I,J];dy=v*c[I,J]
 M=sum(W.multiply((z*h)[:,None]) for k,z in [(1,dx),(2,dy)] for W,h in zip(selected(Q,k,I,J),L)).tocsr()
 M.eliminate_zeros()
 return M,high[ids]*1.e6-tau

def main():
 data=Five(json.loads(Path(sys.argv[1]).read_text()))
 sites=sorted(set(v for g,_ in data.history for v in g['knots']))
 fit=sorted(set(sites[::3])|set(data.history[0][0]['knots'])|{sites[-1]})
 grid=dict(knots=fit,angular=56)
 D=Material(data,fit,144,2);A=D.fields()
 G=Cart(D,grid,True)
 P,X,C,_=A
 K,d=face(G,X)
 B=lin(G,X,G.mult)
 H=sum(w.T@w for w in B)+1.e-5*G.reg+1.e-6*(K.T@K)
 inv=factor(H)
 m=G.mark.toarray().ravel()
 z=inv(m)
 z/=m@z
 def work(y):
  u=inv(y)
  return u-z*(m@u)
 del K,B,H,D,G,A
 gc.collect()
 V=Material(data,sites,252,3)
 Q=Cart(V,grid,False)
 A=V.fields();P,X,C,_=A
 E,p=oldcenter(A,Q.mult)
 report('BASE',ppm=p*1.e6,peak=normop(E).max()*1.e6,rate=gap(Q.apply(z)),mem=memory(),elapsed=time.monotonic()-start)
 result=[]
 digest=hashlib.sha256()
 V0=z.copy()
 for h in [.00003,.00005,.00008,.00012]:
  v=h*V0
  Z=Q.apply(v)
  peak,ex=score(Q,X,Z,E)
  report('BEGIN',h=h,peak=peak,excess=ex,mem=memory(),elapsed=time.monotonic()-start)
  for k in range(12):
   tau=.974 if k<6 else .986
   M,a=cuts(Q,X,Z,E,tau,5000)
   if M is None:break
   y,it,left=find(work,M,a,.00006,55)
   Y=Q.apply(y)
   lo=peak+.01*ex;step=0.
   for c in (1.,.72,.48,.31,.18,.1,.05):
    pp,ee=score(Q,X,Z+c*Y,E)
    if pp+.01*ee<lo:
     peak,ex,step,lo=pp,ee,c,pp+.01*ee
   if not step:break
   Z+=step*Y;v+=step*y
  F=[P,X-Z,C,2*Z]
  out=envelopes(F,Q.mult)
  report('RESULT',h=h,peak=peak,excess=ex,k=k,mem=memory(),elapsed=time.monotonic()-start,**out)
  digest.update(v.astype('<f8').tobytes())
  result.append((h,v,out))
  V0=v/h
 report('END',digest=digest.hexdigest(),mem=memory(),elapsed=time.monotonic()-start)
 valid=[(h,v) for h,v,r in result if r['relative']<1. and r['affine_bound']<1.]
 h,v=valid[-1] if valid else result[0][:2]
 del V,Q,A,P,X,C,Z,F
 gc.collect()
 T=Material(data,sites,438,4)
 S=Cart(T,grid,False)
 P,X,C,_=T.fields()
 Z=S.apply(v)
 out=envelopes([P,X-Z,C,2*Z],S.mult)
 report('VERIFY',h=h,mem=memory(),elapsed=time.monotonic()-start,**out)
if __name__=='__main__':main()
