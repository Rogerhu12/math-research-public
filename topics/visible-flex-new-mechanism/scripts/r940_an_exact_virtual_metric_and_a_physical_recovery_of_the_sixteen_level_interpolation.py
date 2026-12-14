"""Choose the virtual Gram tensor by convex interpolation of the
actual anchor tensors. Recover true positions and improve their
actual strain and curvature. The virtual differential is never
assumed to come from a position.
"""
from r940_transport_the_true_sixteen_level_pose_changes_across_the_original_continuous_motion import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,sp,
 Cart,sample,describe,memory,err,whiten,create,factor,normop,quad,
 Five,Anchors,frame,gap,stats,Projection)

def virtual(B,X,i):
 W,z=B.transport(X,i)
 a,b=(0,9) if i<=110 else (9,18)
 lam=np.clip((gap(X)-gap(B.A[a]))/(gap(B.A[b])-gap(B.A[a])),0.,1.)
 Y=np.concatenate((np.sqrt(1.-lam)*B.B[a],np.sqrt(lam)*B.B[b]),axis=1)
 V=W.copy()
 V[1:3]+=z
 u,v=whiten(V,create(None,V))
 x,y,z=create(None,Y)
 V[1]=u/x
 V[2]=(v-y*V[1])/z
 return W,V

def measure(B,Y,V):
 a,b,c=quad(*whiten(V-Y,B.mult))
 diff=np.sqrt(.5*(a+c+np.sqrt((a-c)**2+2*b*b)))
 out=B.D.N.residual(B.U,Y,False,False,True)
 return dict(ppm=1.e6*out['peak'][0],rms=1.e6*out['rms'],at=out['peak'][1:],
   focus=out['focus'][0],focus_at=out['focus'][1:],diff=diff.max(),
   height=-out['height'][0],cylinder=-out['cylinder'][0])

def score(m):
 return (m['rms']+.054*m['ppm']+16000*max(0.,m['focus']-.9975)+
         6000*max(0.,.012-m['height'],.02-m['cylinder']))

def improve(G,F,mu,weight):
 H,B,e,W,k,scale=G.normal(1,F)
 W=weight*W;k=weight*k
 H=H+(1.-weight**(-2))*(W.T@W)+mu*G.reg
 work=factor(H)
 b=-sum(P.T@y.ravel() for P,y in zip(B,e))
 goal=scale*weight*.995
 z=k.copy();tol=1.37
 for j in range(23):
  p=np.minimum(goal,z)
  x=work(b+W.T@(2*p-z-k))
  z+=tol*(k+W@x-p)
 return x

def main():
 cfg,af,five=[json.loads(Path(p).read_text()) for p in sys.argv[1:4]]
 keys=list(map(int,sys.argv[4:]))
 setup=Files(cfg,af);new=Five(five)
 D=Domain(setup,setup.sites,176,2)
 V=Domain(setup,setup.sites,480,4)
 A=Anchors(D,new);B=Anchors(V,new)
 D.N.cfg['R']=V.N.cfg['R']=.298654
 grid=dict(knots=setup.history[2][0]['knots'],angular=64)
 P=Projection(D,grid);Q=Cart(V,grid,False)
 P.G.mult=A.mult;P.G.X=A.U
 X=sample(D,keys);Y=sample(V,keys)
 digest=hashlib.sha256()
 for i in keys:
  W,H=virtual(A,X[i],i)
  T,Z=virtual(B,Y[i],i)
  initial=P.solve(H[1:3]-W[1:3])[1]
  F=W+P.G.apply(initial);R=T+Q.apply(initial)
  digest.update(np.asarray(initial,dtype='<f8').tobytes())
  info=measure(B,R,Z)
  report('VIRTUAL',id=i,virtual=1.e6*normop(err(*whiten(Z,B.mult))).max(),**info)
  for k,(mu,penalty) in enumerate([(.02,4.),(.004,4.),(.0015,6.),(.0004,7.),(.0001,7.)]):
   x=improve(P.G,F,mu,penalty);d=Q.apply(x)
   price=score(info);step=0.
   for h in (1.,.875,.75,.625,.5,.35,.25,.125,.0625,.03125):
    u=measure(B,R+h*d,Z)
    if score(u)<price:step=h;info=u;price=score(u)
   if step:
    R+=step*d;F+=step*P.G.apply(x)
   digest.update(np.asarray(step*x,dtype='<f8').tobytes())
   report('STEP',id=i,step=step,k=k,elapsed=time.monotonic()-start,**info)
  report('FINAL',id=i,**info)
 report('DONE',elapsed=time.monotonic()-start,memory=memory(),sha256=digest.hexdigest())
if __name__=='__main__':main()
