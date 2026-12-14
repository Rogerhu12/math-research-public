"""Use every fine-grid principal value above a threshold as a
linearized constraint. Minimize a positive dual quadratic in these
constraints. Check the true position, metric, and focal values.
Numerical comparison on the 142-piece input. No enclosure.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
    Cart,sample,describe,prices,memory,err,whiten,factor)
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

def cuts(Z,P,target):
 A,B=whiten(P,Z.mult);a,b,c=err(A,B)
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

def attempt(D,V,G,Z,F,P,end,ratio,penalty,steps):
 info=describe(V,P);goal=info['ppm']*ratio
 W,margin=cuts(Z,P,goal*1.e-6)
 H=G.normal(0 if end else 1,F)[0]
 work=factor(H+6.e-5*G.reg)
 d,n,worst=find(work,W,margin,penalty,steps)
 actual=Z.apply(d);coarse=G.apply(d)
 score=prices(info,end)-.15*info['rms']
 step=0.;best=info;test=None
 for h in [1.,.75,.5,.35,.25,.175,.125,.08,.05,.03,.02,.0125]:
  m=describe(V,P+h*actual)
  if test is None:test=m['ppm']
  q=prices(m,end)-.15*m['rms']
  if q<score:score=q;step=h;best=m
 P+=step*actual;F+=step*coarse
 report('CUT',count=W.shape[0],goal=goal,linear=worst+goal,iteration=n,step=step,trial=test,
        max_change=step*np.sqrt(dot(actual[0],actual[0])).max(),elapsed=time.monotonic()-start,**best)
 return step*d

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 keys=list(map(int,sys.argv[3:]))
 setup=Files(cfg,af)
 D=Domain(setup,setup.sites,128,2)
 V=Domain(setup,setup.sites,384,4)
 baseline=sample(D,keys);fine=sample(V,keys)
 digest=hashlib.sha256()
 for i in keys:
  report('ORIGINAL',id=i,**describe(V,fine[i]))
 for level,(grid,stages) in enumerate([
    (setup.history[1][0],[(.968,.003,100),(.987,.001,150),(.994,.0004,180)]),
    (dict(knots=setup.history[2][0]['knots'],angular=64),[(.96,.003,94),(.984,.001,150),(.994,.0004,160)])]):
  G=Cart(D,grid,True);Z=Cart(V,grid,False)
  report('START',level=level,dim=G.n,memory=memory(),elapsed=time.monotonic()-start)
  for i in keys:
   F=baseline[i];P=fine[i];end=i==0
   for ratio,penalty,steps in stages:
    x=attempt(D,V,G,Z,F,P,end,ratio,penalty,steps)
    digest.update(np.asarray(x,dtype='<f8').tobytes())
   report('LEVEL',id=i,level=level,**describe(V,P))
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
