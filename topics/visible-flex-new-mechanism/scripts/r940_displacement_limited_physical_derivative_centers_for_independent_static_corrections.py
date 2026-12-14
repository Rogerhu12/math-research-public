"""Move the derivative center at selected times on the physical sphere.
Only the position window and the original focal and support tests
are imposed in a least-squares fit. No interval estimates.
"""
from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
    Cart,sample,describe,memory,err,whiten,factor,normop,quad)

def length(X):return np.sqrt(dot(X,X))

def change(G,F,base):
 U,V=whiten(F-base,G.mult)
 a,b,c=quad(U,V)
 op=np.sqrt(.5*(a+c+np.sqrt((a-c)**2+2*b*b)))
 return dict(position=float(length(F[0]-base[0]).max()*1.e6),
             derivative=float(op.max()*1.e6),
             derivative_rms=float(np.sqrt(np.mean(op**2))*1.e6))

def solve(G,F,base,mu,wt,limit,maxit):
 H,B,e,W,k,scale=G.normal(1,F)
 C=G.maps[0]
 H=H+mu*G.reg+wt**2*sum(P.T@P for P in C)
 work=factor(H)
 M=lambda rows,v:sum(P.T@x.ravel() for P,x in zip(rows,v))
 J=lambda rows,x:np.asarray([(P@x).reshape(G.shape) for P in rows])
 d=wt*(F[0]-base[0])
 h=k.copy()
 u=d.copy();p=h.copy()
 z=np.zeros_like(d);q=np.zeros_like(h)
 r=wt*limit
 s=np.zeros_like(e)
 for it in range(maxit):
  x=work(-M(B,e+s)+wt*M(C,u-z-d)+W.T@(p-q-k))
  y=d+wt*J(C,x)
  h=k+W@x
  a=y+z;u=a*np.minimum(1.,r/np.maximum(1.e-14,length(a)))
  p=np.minimum(scale*.9973,h+q)
  z+=1.4*(y-u);q+=1.4*(h-p)
  sn=G.squared(x)
  if np.max(sn)>1.e-3:break
  s=.68*s+.32*sn
 return x,it+1

def merit(m):
 return (m['rms']+.012*m['ppm']+3.e4*max(0.,m['focal']-.9985)+
         3.*max(0.,m['position']-98.)+.03*max(0.,m['position']-94.))

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 keys=list(map(int,sys.argv[3:]))
 setup=Files(cfg,af)
 D=Domain(setup,setup.sites,180,3)
 V=Domain(setup,setup.sites,480,5)
 baseline=sample(D,keys);fine=sample(V,keys)
 original={i:baseline[i].copy() for i in keys}
 first={i:fine[i].copy() for i in keys}
 digest=hashlib.sha256()
 for i in keys:
  report('ORIGINAL',id=i,**describe(V,fine[i]))
 for level,(grid,stages) in enumerate([
    (setup.history[1][0],[(2.e-4,.24,81),(6.e-5,.28,94)]),
    (dict(knots=setup.history[2][0]['knots'],angular=64),[(9.e-5,.24,84),(3.e-5,.29,100)])]):
  G=Cart(D,grid,True);Z=Cart(V,grid,False)
  report('START',level=level,dim=G.n,memory=memory(),elapsed=time.monotonic()-start)
  for i in keys:
   F=baseline[i];P=fine[i]
   info=dict(**describe(V,P),**change(Z,P,first[i]))
   for mu,wt,n in stages:
    x,j=solve(G,F,original[i],mu,wt,91.e-6,n)
    d=Z.apply(x);cost=merit(info);step=0.
    for a in [1.,.875,.75,.625,.5,.375,.25,.125,.0625,.03125]:
     v=P+a*d
     m=dict(**describe(V,v),**change(Z,v,first[i]))
     if merit(m)<cost:cost=merit(m);step=a;info=m
    if step:
     P+=step*d;F+=step*G.apply(x)
    digest.update(np.asarray(step*x,dtype='<f8').tobytes())
    report('STEP',id=i,level=level,step=step,cycles=j,maxit=n,
           elapsed=time.monotonic()-start,**info)
   report('LEVEL',id=i,level=level,**info)
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
