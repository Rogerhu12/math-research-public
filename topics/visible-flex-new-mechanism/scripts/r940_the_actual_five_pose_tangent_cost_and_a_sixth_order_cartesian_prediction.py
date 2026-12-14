"""Minimum regularized infinitesimal strain at unit marked rate.
Higher Cartesian terms use the exact quadratic convolution and
the same factor, retaining the exact linear clock in the waist gap.
The spatial tests are numerical and use a fresh material grid.
"""
from r940_transport_the_true_sixteen_level_pose_changes_across_the_original_continuous_motion import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,memory,whiten,create,factor,normop,quad,Five,gap,stats)

def bilinear(z,w):
 u,v=z;a,b=w
 return np.stack([dot(u,a),(dot(u,b)+dot(v,a))/np.sqrt(2.),dot(v,b)])

def coefficient(L,j):
 return sum(bilinear(L[i],L[j-i]) for i in range(max(0,j+1-len(L)),min(j+1,len(L))))

def predict(G,X,Q,Y,id,mu,count):
 G.mult=create(None,X);Q.mult=create(None,Y)
 _,B,_,_,_,_=G.normal(1,X)
 H=sum(P.T@P for P in B)
 work=factor(H+mu*G.reg)
 m=G.mark.toarray().ravel()
 x=work(m);x/=m@x
 direction=1. if id==18 else -1.
 coefficients=[direction*x]
 L=[whiten(X,G.mult),whiten(G.apply(coefficients[0]),G.mult)]
 for k in range(2,count+1):
  e=coefficient(L,k)
  d=work(-sum(P.T@z.ravel() for P,z in zip(B,e)))
  d-=x*(m@d)
  coefficients.append(d)
  L.append(whiten(G.apply(d),G.mult))
 del H,work,B
 return coefficients

def audit(Q,Y,id,mu,coefficients):
 y=[Y]+[Q.apply(z) for z in coefficients]
 L=[whiten(F,Q.mult) for F in y]
 peaks=[float(normop(coefficient(L,k)).max()) for k in range(1,2*len(L)-1)]
 dy=max(0.,float(gap(y[1])) if id==18 else -float(gap(y[1])))
 assert abs(dy-1.)<1.e-7
 for t in y[2:]:assert abs(gap(t))<2.e-8*max(1.,np.max(abs(t[0])))
 shape=[float(np.sqrt(dot(t[0],t[0])).max()) for t in y[1:]]
 gram=[float(np.sqrt(normop(quad(*p)).max())) for p in L[1:]]
 lo=0.;hi=.5
 for _ in range(57):
  s=.5*(lo+hi)
  if sum(z*s**k for k,z in enumerate(peaks,1))<1.e-6:lo=s
  else:hi=s
 def trial(s):
  F=Y+sum(Z*s**k for k,Z in enumerate(y[1:],1))
  m=stats(Y,F,.298654)
  return [float(m[0]),float(m[1])]
 return dict(id=id,mu=mu,first_ppm=peaks[0]*1.e6,second_ppm=peaks[1]*1.e6,
      velocity=shape[0],slope=gram[0],rate_one_ppm=lo,
      at_one=trial(lo),at_001=trial(.001),at_01=trial(.01),
      at_05=trial(.05),at_10=trial(.1),last_size=shape[-1]**(1./len(coefficients)))

def main():
 cfg,af,five=[json.loads(Path(p).read_text()) for p in sys.argv[1:4]]
 setup=Files(cfg,af);new=Five(five)
 extra=set(v for g,_ in new.history for v in g['knots'] if .043<v<.055 or .11<v<.149 or .167<v<.198)
 sites=sorted(set(setup.sites)|extra)
 D=Domain(setup,sites,144,2)
 V=Domain(setup,sites,384,4)
 A=new.poses(D);B=new.poses(V)
 D.N.cfg['R']=V.N.cfg['R']=.298654
 grid=dict(knots=sites,angular=56)
 G=Cart(D,grid,True);Q=Cart(V,grid,False)
 report('SITES',count=len(sites),dims=G.n,memory=memory(),elapsed=time.monotonic()-start)
 digest=hashlib.sha256()
 for i in [0,9,18]:
  for mu in (1.e-4,1.e-6,1.e-8):
   x=predict(G,A[i],Q,B[i],i,mu,6)
   digest.update(np.asarray(x,dtype='<f8').tobytes())
   report('PREDICT',**audit(Q,B[i],i,mu,x),elapsed=time.monotonic()-start,memory=memory())
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
