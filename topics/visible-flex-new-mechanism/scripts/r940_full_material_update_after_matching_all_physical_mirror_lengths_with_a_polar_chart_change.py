"""Fit both material coordinates after nonlinear physical calibration.
Use a two-axis adjustment in the polar chart and a bounded update in
the tensor product material fields. Numerical tests of the true
arc lengths, physical areas and the shifted frame Taylor estimate.
"""
from r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,factor,basis,pack,ambient,witness,ThreadPoolExecutor)
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import kernel,blend

import r940_two_component_material_diffeomorphisms_and_ambient_cubics_with_the_axial_labels_fixed as material
from r940_two_component_material_diffeomorphisms_and_ambient_cubics_with_the_axial_labels_fixed import arrays,lie,center,fit,scan

def compute(setup,grid,plan,controls,n,az,steps):
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False)
 # Open radial end at the polar chart. Integrate each radial
 # interpolation polynomial on the left n labels of the fine span.
 m,p=V.shape
 a=np.arange(n,dtype=float)
 wt=np.linalg.solve((a[None,:]/n)**a[:,None],1./(a+1.))
 dr=np.kron(np.diff(setup.sites),wt)*D.N.L
 # Each original angular span uses a full closed Newton-Cotes
 # rule. Combine endpoint weights at the common knots.
 div=az//240
 assert div*240==az
 a=np.arange(div+1,dtype=float)
 co=np.linalg.solve((a[None,:]/div)**a[:,None],1./(a+1.))
 da=np.zeros(az+1)
 for j in range(240):da[j*div:j*div+div+1]+=co
 da*=D.N.C*np.pi/480.
 edges=[(np.arange(m),np.zeros(m,dtype=int),1,dr),
        (np.arange(m),np.full(m,p-1),1,dr),
        (np.zeros(p,dtype=int),np.arange(p),2,da)]

 slopes=[];out=[];height=[];maximum=0.;init=0.
 dr=np.asarray(dr)*D.N.radial[:,0]
 for k,(l,t,F,Z) in enumerate(corrected(D,V,plan,controls,steps)):
  speeds=[(F[q][:,i,j]**2,w) for i,j,q,w in edges]
  if k==0:
   target=np.array([2.286706,2.286706,da@np.sqrt(speeds[2][0].sum(axis=0))])
  z=np.zeros(3)
  for rep in range(4):
   rows=[];error=[]
   scales=np.exp(2.*z)
   for goal,(P,w) in zip(target,speeds):
    A=scales[:,None]*P;v=np.sqrt(A.sum(axis=0))
    length=w@v
    rows.append(A@(w/v)/length)
    error.append(np.log(goal/length))
   z+=np.linalg.solve(np.array(rows),error)
  maximum=max(maximum,float(np.max(np.abs(error))))
  out.append(z)
  # One actual sphere area. All eight congruent material disks.
  Y=np.exp(z)[:,None,None]*F[1]
  X=np.exp(z)[:,None,None]*F[2]
  Q=np.sqrt(dot(X,X)*dot(Y,Y)-dot(X,Y)**2)
  height.append(float(8.*dr@Q@da))
  # Also price three world polynomial changes vanishing identically
  # on the mirror network. Evaluate the complete tangential divergence.
  U=F[0]*np.exp(z)[:,None,None]
  N=np.cross(X,Y,axis=0)/Q
  slope=[]
  for h in range(3):
   i=(h+1)%3;j=(h+2)%3
   p=U[i]*U[j]
   w=p*p*(1.-N[h]**2)-2.*U[h]*p*N[h]*(N[i]*U[j]+N[j]*U[i])
   slope.append(float(8.*dr@(Q*w)@da/height[-1]))
  slopes.append(slope)
 report('AREA',minima=np.min(slopes,axis=0).tolist(),maxima=np.max(slopes,axis=0).tolist(),
        average=np.mean(slopes,axis=0).tolist(),least=float(np.min(np.linalg.norm(slopes,axis=1))),
        sum_min=float(np.min(np.sum(slopes,axis=1))),sum_max=float(np.max(np.sum(slopes,axis=1))))
 np.savez('calibrated-area.npz',log=np.asarray(out),area=np.asarray(height),slope=np.asarray(slopes))
 report('DIAGNOSTIC',sha256=hashlib.sha256(Path('calibrated-area.npz').read_bytes()).hexdigest())
 out=np.array(out)
 out[-1,1]=out[-1,0]
 assert out.shape==(71*steps+1,3)
 report('CALIBRATED',n=n,az=az,steps=steps,target=target.tolist(),residual=maximum,log=float(abs(out).max()),
        area_min=float(min(height)),area_max=float(max(height)),at_min=int(np.argmin(height)),
        at_max=int(np.argmax(height)),area_price=1.e6*(max(height)-min(height))/(max(height)+min(height)),
        memory=memory(),elapsed=time.monotonic()-start)
 return out

def polar(D,F,z,jet=None):
 # At the pole the horizontal differential of this change is the
 # inverse of the physical diagonal change. Use this exact material
 # chart, composed after the tensor product coordinate change.
 L=D.N.L;W=D.lam
 if jet is None:u=uv=up=v=vv=vp=0.
 else:u,uv,up,v,vv,vp=jet
 r=D.N.v[:,None]+u
 phi=D.N.phi[None,:]+v
 q=np.clip((r-.51)/.32,0.,1.)
 f=q**3*(10.+q*(-15.+6.*q));df=30.*q*q*(1.-q)**2/.32
 a=np.exp(-z[0]*f);b=np.exp(-z[1]*f)
 c=np.cos(phi);s=np.sin(phi)
 x=a*c;y=b*s
 h2=x*x+y*y;h=np.sqrt(h2)
 vs=h+(1.-r)*df*(z[0]*x*x+z[1]*y*y)/h
 vt=-(1.-r)*(b*b-a*a)*s*c/h
 ps=df*(z[0]-z[1])*x*y/h2
 pt=a*b/h2
 du=u+(1.-r)*(1.-h)
 dp=v+np.arctan2((b-a)*s*c,a*c*c+b*s*s)
 # The complete two-jet Taylor estimate is local at the unshifted
 # material point. The composition and its Jacobian are not linearized.
 A=F[1]+F[3]*(L*du)+F[4]*(W*dp)
 B=F[2]+F[4]*(L*du)+F[5]*(W*dp)
 K=np.exp(z)[:,None,None]
 X=K*(A*(vs*(1.+uv)+vt*vv)+B*((W/L)*(ps*(1.+uv)+pt*vv)))
 Y=K*(A*((L/W)*(vs*up+vt*(1.+vp)))+B*(ps*up+pt*(1.+vp)))
 return (None,X,Y)

def gather(setup,old,plan,x,lamb,az,n,steps):
 # Chunk the physical evaluation. Duplicate boundary labels are
 # harmless. The same order is used for the three response matrices.
 H=[];A=[];v=[];prev=71*steps+1
 for lo in range(0,102,14):
  D=Domain(setup,setup.sites[lo:lo+15],az,n)
  V=basis(D,old,False);m,w=V.shape
  assert w==az+1
  J=lie(D,V)
  F=np.empty((m,az//2+1,2*prev,3))
  for i,(k,t,U,Z) in enumerate(corrected(D,V,plan,x,steps)):
   Y=polar(D,U,lamb[i*(6//steps)])
   F[:,:,i],F[:,:,prev+i]=pack(Y,V.mult)
  assert i+1==prev
  v.extend(D.N.v)
  H.append(F);A.append(J)
 del D,V
 return np.concatenate(H),[sp.vstack(K,format='csr') for K in zip(*A)],np.asarray(v)

def audit(setup,old,plan,x,lamb,coords,az,n,steps):
 # Use each physical map, including its polar chart, for this
 # test. Approximate its old differential at the shifted material
 # point by Taylor through the two-jet. Retain the product with
 # the full coordinate Jacobian and the actual quadratic Gram.
 q=71*steps+1
 best=0.;where=None;peak=0.;gradient=0.;d=hashlib.sha256()
 for lo in range(0,102,8):
  D=Domain(setup,setup.sites[lo:lo+9],az,n)
  V=basis(D,old,False);m,t=V.shape
  T=arrays(D.N.v,D.N.phi)
  sz=T[0][0].shape[1]
  L=D.N.L;W=D.lam
  out=np.empty((m,az//2+1,2*q,3))
  for j,(k,a,F,_) in enumerate(corrected(D,V,plan,x,steps)):

   y=1.e-6*sum(w*coords[2*k+i] for i,w in enumerate(blend(a)))
   u,uv,up=[(M@y[:sz]).reshape(m,t) for M in T[0]]
   v,vv,vp=[(M@y[sz:]).reshape(m,t) for M in T[1]]
   peak=max(peak,float(np.max(u*u+v*v)))
   gradient=max(gradient,float(np.max(uv*uv+up*up+vv*vv+vp*vp)))
   Y=polar(D,F,lamb[j],(u,uv,up,v,vv,vp))
   out[:,:,j],out[:,:,j+q]=pack(Y,V.mult)
  S=np.zeros((m,az//2+1,5))
  score(out,m,az//2+1,2*q,max(52.,best),S)
  a,b=np.unravel_index(np.argmax(S[:,:,2]),S.shape[:2])
  if S[a,b,2]>best:
   best=float(S[a,b,2]);where=[float(D.N.v[a]),float(D.N.phi[b])]
  d.update(np.asarray(S,dtype='<f8').tobytes())
  report('TAYLOR',lo=lo,peak=best,where=where,size=float(np.sqrt(peak)),gradient=float(np.sqrt(gradient)),
         sha256=d.hexdigest(),memory=memory(),elapsed=time.monotonic()-start)


def main():
 global score,sym
 pool=ThreadPoolExecutor(max_workers=4)
 from r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors import kernel as quicker
 f=kernel();fast=quicker()
 def parallel(data,m,t,n,cut,S):
  use=f if not searching else fast
  futures=[]
  for i in range(0,m*t,460):
   futures.append(pool.submit(use,data.ctypes.data+24*n*i,min(460,m*t-i),n,cut,S.ctypes.data+40*i))
  for r in futures:r.result()
 score=parallel;material.score=parallel
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 lamb=compute(setup,old,plan,x,6,480,6)
 sym=center();material.sym=sym
 groups=[[] for _ in range(143)];batches=[]
 z=np.zeros((143,sym.shape[0]))
 reg=None
 for az,n,steps,count,limit in [(240,2,2,10,1150),(360,3,3,8,1050),(480,4,6,6,1000)]:
  data=gather(setup,old,plan,x,lamb,az,n,steps)
  if reg is None:
   A=data[1]
   reg=(sum(M.T@M for M in A)/32.+.01*sp.eye(sym.shape[0])).tocsr()
   del A
  searching=True
  best,at,_=scan(data,z,steps,30.,0,groups,batches)
  saved=z.copy()
  report('START',az=az,peak=best,at=at,elapsed=time.monotonic()-start,memory=memory())
  for i in range(count):
   searching=False
   peak,at,rows=scan(data,z,steps,max(58.,best-3.5),limit,groups,batches)
   if not rows:break
   step=fit(groups,batches,reg,max(58.,best-3.),.22,48)
   motion=step-saved
   # Estimate a trust limit in the selected frame, measuring
   # the three independent components of the material derivative.
   bound=max(float(np.max(abs(W[::17]@motion.T))) for W in data[1])
   scale=min(1.,6./max(1.,bound))
   searching=True
   accepted=False
   values=[]
   for j in range(3):
    z=saved+scale*motion
    if abs(z).max()>115.:z*=115./float(abs(z).max())
    level,at,_=scan(data,z,steps,30.,0,groups,batches)
    values.append(level)
    if level<best:
     accepted=True;best=level;saved=z.copy();break
    scale*=.32
   report('TRIAL',az=az,step=i,peak=level,best=best,accepted=accepted,values=values,scale=scale,bound=bound,
          at=at,size=float(abs(z).max()),elapsed=time.monotonic()-start,memory=memory())
   # Also collect near-active rows at rejected proposals.
  del data
  z=saved
 path=Path('polar-chart.npz')
 np.savez(path,velocity=z,diagonal=lamb)
 report('SAVED',size=float(abs(z).max()),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        array=hashlib.sha256(z.astype('<f8').tobytes()).hexdigest())
 del groups,batches
 searching=True
 audit(setup,old,plan,x,lamb,z,720,6,6)
 pool.shutdown()

if __name__=='__main__':main()