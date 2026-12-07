"""Whole S4-reflected strong-spindle sphere with exact reciprocal upper/lower Cartesian two-jet ports.
Axis controls and all fit coefficients are generated externally. Row averages use the physical world.
"""
import json,argparse
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
from spindle_s4_axes import trace,A,R
from generate_spindle_clock_movie import C4,hjet,hsecond,rjets,quarter,inner,qder,spindle,raw
class S4(C4):
 def __init__(self,a,w,j,m,nt,nq,times=None,offset=0.):
  super().__init__(a,w,j,m,nt,nq,None,times=times,offset=offset);q=self.q;t=self.t;h,ht=hjet(t);h2=hsecond(t);dim=[np.stack((h[:,i],ht[:,i],h2[:,i])) for i in range(6)];inter=[rjets(t,i,m) for i in range(m)]
  for v in [1,-1]:
   info=[];ids=[]
   def add(r,k,hor,tag):
    om=np.stack((0*q,np.cos(k*q),np.sin(k*q)),axis=-1) if hor else np.stack((np.cos(k*q),0*q,0*q),axis=-1);info.append((r,om,hor,k));ids.append((hor,k,tag))
   for k in range(j+1):
    if (1 if k%2==0 else -1)!=v:continue
    if k==0:add(dim[3],0,False,'center')
    if v==1:add(dim[4],2*k,False,'waistd')
    else:
     add(dim[3],2*k,False,'waist');add(dim[5],2*k,False,'waistdd')
    for i,r in enumerate(inter):add(r,2*k,False,'b'+str(i))
   for k in range(-2*j-1,2*j+2,2):
    if (1 if (k-1)%4==0 else -1)!=v:continue
    if v==1:
     add(dim[3],k,True,'waist');add(dim[5],k,True,'waistdd')
    else:add(dim[4],k,True,'waistd')
    for i,r in enumerate(inter):add(r,k,True,'b'+str(i))
   self.info[v]=info;self.ids[v]=ids
def seedworld(g,axis):
 t,ax=trace(axis,180,world=True);coords=[CubicSpline(t,np.array(a[:2]).T,axis=0)(g.t) for a in ax];xm=(coords[0][:,0]+coords[1][:,0])/2;dx=(coords[0][:,0]-coords[1][:,0])/2;r0=coords[0][:,1];r1=coords[1][:,1];pg=np.linspace(0,2*np.pi,513);world=[];radii=[]
 for i,v in enumerate(g.t):
  sp=np.sqrt(4*dx[i]**2*np.sin(2*pg)**2+r0[i]**2*np.sin(pg)**2+r1[i]**2*np.cos(pg)**2);f=cumulative_simpson(sp,x=pg,initial=0);a=np.interp(g.q,2*np.pi*f/f[-1],pg);X=np.stack((xm[i]+dx[i]*np.cos(2*a),r0[i]*np.cos(a),r1[i]*np.sin(a)),axis=-1);radii.append(f[-1]/(2*np.pi));d=np.clip(v/.24,0,1);d=d**3*(10-15*d+6*d*d)
  if d<1:X=d*X+(1-d)*spindle(g.a,R+g.W*v,g.q)
  world.append(X)
 return np.array(world),np.array(radii)
class Joint:
 def __init__(self,g,S0,U0,Dgoal,budget):
  self.g=g;self.p0=np.r_[S0,U0];self.ns=len(S0);self.Dgoal=Dgoal;self.budget=budget;self.shapes=[];self.base=[];self.parts=[]
  idx=np.arange(len(g.q)//2) if g.fullmode else np.arange(len(g.q)//4+1);self.card=len(g.q)//4;self.idx=idx;self.g=type('Wedge',(),{'t':g.t,'q':g.q[idx],'W':g.W})();self.gridsize=len(g.t)*len(idx)
  for u in [1,-1]:
   base,shapes=g.wedge(u,idx);self.base.append(base);self.shapes.append(shapes)
  self.ref=self.geos(self.p0);X0=self.ref[0];self.rlist=np.sqrt(np.mean(np.sum(X0[2]**2,axis=-1),axis=1))[:,None]
  ret=[];idx=len(g.t[-1:]);self.dxc=np.r_[self.shapes[0][0][:,-len(self.g.q),0],self.shapes[1][0][:,-len(self.g.q),0]];self.sig=self.ref[1]
 def geos(self,p):
  v=[p[:self.ns],p[self.ns:]];Y=[]
  for j in range(2):Y.append([b+np.tensordot(v[j],A,axes=(0,0)).reshape(b.shape) for A,b in zip(self.shapes[j],self.base[j])])
  return [a+b for a,b in zip(*Y)],Y
 def eval(self,p,jac=False):
  g=self.g;xs,Y=self.geos(p);x,u,v,uu,uv,vv=xs;size=self.gridsize;ns=self.ns;npv=len(p);w=g.W;rn=self.rlist;rows=[];J=[]
  dot=inner
  def put(value,partA,partB,sd=0):
   flat=value.ravel();rows.append(flat)
   if not jac:return
   columns=[]
   for shape,co0 in zip(self.shapes,[partA,partB]):
    js=np.zeros((len(shape[0]),len(flat)))
    for j,vec in co0:
     t=np.broadcast_to(vec,x.shape).reshape(-1,3)
     if len(flat)==size:js+=np.einsum('pnc,nc->pn',shape[j],t,optimize=True)
     else:raise ValueError('bad length')
    columns.append(js)
   acc=np.concatenate(columns,axis=0);acc-=self.dxc[:,None]*np.broadcast_to(sd,value.shape).ravel();J.append(acc.T)
  ge,gf,gg=self.gref;al=np.sqrt(ge)[...,None];be=(gf/ge)[...,None];ga=np.sqrt(np.maximum(1e-12,gg-gf*gf/ge))[...,None];at=u/al;aq=(v-be*u)/ga;fx=np.sqrt(2)
  co=[(1,2*at/al)];put(dot(at,at)-1,co,co)
  co=[(1,fx*(aq/al-be*at/ga)),(2,fx*at/ga)];put(fx*dot(at,aq),co,co)
  co=[(1,-2*be*aq/ga),(2,2*aq/ga)];put(dot(aq,aq)-1,co,co)
  xc=self.dxc@p;vec=x-[xc,0,0];rad=np.linalg.norm(vec,axis=2);vecu=vec/rad[...,None];cd=self.Dgoal;targetC=self.budget/cd;rw,sw,cw,mw=self.weights
  rr=rad-cd/2;co=rw*(rr>0)[...,None]*vecu;put(rw*np.maximum(0,rr),[(0,co)],[(0,co)],co[:,:,0])
  cap=self.cap;cv=cap-[xc,0,0];capr=np.linalg.norm(cv,axis=2);rr=capr-cd/2;rows.append((rw*np.maximum(rr,0)).ravel())
  if jac:J.append((-rw*(rr>0)*cv[:,:,0]/capr).ravel()[:,None]*self.dxc[None,:])
  E,F,G=dot(u,u),dot(u,v),dot(v,v);normal=np.cross(u,v);det=dot(normal,normal);nu=normal/np.sqrt(np.maximum(1e-18,det))[...,None]
  def proj(s):a,b=dot(s,u),dot(s,v);return (G*a-F*b)/det,(E*b-F*a)/det
  h=dot(vec,nu)-cd*.1;hn=sw*(h<0)[...,None]*nu;sa,sb=proj(vec);co=[(0,hn),(1,-sa[...,None]*hn),(2,-sb[...,None]*hn)];put(sw*np.minimum(0,h),co,co,hn[:,:,0])
  L,B,N=dot(uu,nu),dot(uv,nu),dot(vv,nu);H=(L*G+N*E-2*B*F)/(2*det);D=np.sqrt(np.maximum(0,H*H-(L*N-B*B)/det))
  for c,sg in [(H-D,False),(H+D,False),(H-D,True)]:
   a=B-c*F;b=-L+c*E;mask=np.abs(a)+np.abs(b)<1e-8;a=np.where(mask,N-c*G,a);b=np.where(mask,-B+c*F,b)
   mask=np.abs(a)+np.abs(b)<1e-12;a=np.where(mask,1.,a);b=np.where(mask,0.,b)
   sh=np.sqrt(np.maximum(1e-18,E*a*a+2*F*a*b+G*b*b));a/=sh;b/=sh
   xd=a[...,None]*u+b[...,None]*v;xdd=(a*a)[...,None]*uu+(2*a*b)[...,None]*uv+(b*b)[...,None]*vv;va,vb=proj(xdd)
   er=c if sg else np.abs(c)-targetC;wt=self.sign_weight if sg else cw;mask=wt*(er>0)*(1 if sg else np.sign(c));hn=mask[...,None]*nu;co=[(1,-va[...,None]*hn-(2*c*a*mask)[...,None]*xd),(2,-vb[...,None]*hn-(2*c*b*mask)[...,None]*xd),(3,(a*a)[...,None]*hn),(4,(2*a*b)[...,None]*hn),(5,(b*b)[...,None]*hn)]
   put(wt*np.maximum(0,er),co,co)
  # Fixed positive signed area for the midpoint and for both endpoint images.
  for vv0,ww0,rr0,ss0 in [(Y[0][1],Y[0][2],self.sig[0][1],self.sig[0][2]),(u,v,self.ref[0][1],self.ref[0][2])]:
   nr=np.cross(rr0,ss0);mr=np.linalg.norm(nr,axis=2);nr/=mr[...,None];vcur=dot(np.cross(vv0,ww0),nr);er=vcur-.35*mr;ad=.7*(er<0)[...,None]/mr[...,None];co=[(1,ad*np.cross(ww0,nr)),(2,ad*np.cross(nr,vv0))]
   put(.7*np.minimum(0,er)/mr,co,co if vv0 is u else [])
  i=np.argmin(abs(g.t-.17));k=self.card;dif=np.array([x[i,0,0]-x[i,k,0],x[i,0,1]-x[i,k,2]]);md=np.linalg.norm(dif);den=max(1e-10,md);wmark=np.sqrt(size)*mw;rows.append(np.array([wmark*min(0,md-.202*cd)]))
  if jac:
   idx=i*len(g.q);jz=np.concatenate([(dif[0]*(A[0][:,idx,0]-A[0][:,idx+k,0])+dif[1]*(A[0][:,idx,1]-A[0][:,idx+k,2]))/den for A in self.shapes]);J.append((wmark*(md<.202*cd)*jz)[None,:])
  return np.concatenate(J,axis=0) if jac else np.concatenate(rows)


def axport(g,x):
 yy=g.geos(x)[0][0];k=g.card;return np.stack((yy[:,0,0],yy[:,0,1],yy[:,k,0],yy[:,k,2]),axis=0)
def physical(g,p,u):
 x,t,q,tt,tq,qq=raw(g,p,u);z=inner(t,t);f=inner(t,q);h=inner(q,q);dt=z*h-f*f;nu=np.cross(t,q)/np.sqrt(dt)[:,:,None];L,M,N=[inner(v,nu) for v in [tt,tq,qq]];H=(h*L+z*N-2*f*M)/(2*dt);K=(L*N-M*M)/dt;cv=abs(H)+np.sqrt(np.maximum(0,H*H-K));xc=np.mean(x[-1,:,0]);xx=x-[xc,0,0];cap=spindle(g.a,np.linspace(0,R,48)[:,None],g.q[None,:]);D=2*max(np.max(np.linalg.norm(xx,axis=2)),np.max(np.linalg.norm(cap-[xc,0,0],axis=2)));kap=np.sqrt(1-g.a*g.a*np.sin(R)**2)/(g.a*np.cos(R));C=max(np.max(cv),kap);s=inner(xx,nu);rol=np.roll(x,-len(g.q)//4,axis=1);marks=np.hypot(abs(x[:,:,0]-xc)-abs(rol[:,:,0]-xc),np.linalg.norm(x[:,:,1:],axis=2)-np.linalg.norm(rol[:,:,1:],axis=2));en=np.mean(z,axis=1,keepdims=True);gn=np.mean(h,axis=1,keepdims=True);de=z/en-1;df=f/np.sqrt(en*gn);dg=h/gn-1;err=abs(de+dg)/2+np.hypot((de-dg)/2,df)
 def flip(w):
  w=quarter(w);w[:,:,0]*=-1;return w
 jets=[np.max(abs(xx[-1:]-flip(xx[-1:]))),np.max(abs(t[-1:]+flip(t[-1:]))),np.max(abs(tt[-1:]-flip(tt[-1:])))]
 return {k:float(v) for k,v in dict(gram=np.max(err),rms=np.sqrt(np.mean(err**2)),D=D,C=C,CD=C*D,support=np.min(s),mark=np.max(marks),markrel=np.max(marks)/D,xc=xc,S4X=jets[0],S4t=jets[1],S4tt=jets[2],waist_half_height=(x[-1,:,0].max()-x[-1,:,0].min())/2,emin=np.min(en),emax=np.max(en)).items()}
def main():
 pp=argparse.ArgumentParser();pp.add_argument('axis');pp.add_argument('--J',type=int,default=4);pp.add_argument('--M',type=int,default=6);pp.add_argument('--nt',type=int,default=26);pp.add_argument('--nq',type=int,default=48);pp.add_argument('--steps',type=int,default=28);pp.add_argument('--D',type=float,default=2.72);pp.add_argument('--budget',type=float,default=9.45);pp.add_argument('--cw',default='.06,.22,.70');pp.add_argument('--aw',type=float,default=.05);pp.add_argument('--sw',type=float,default=.09);pp.add_argument('--resume');pp.add_argument('--name',default='s4body');args=pp.parse_args();axis=json.loads(Path(args.axis).read_text())[0]['p'];W=axis[0];g=S4(A,W,args.J,args.M,args.nt,args.nq);world,radius=seedworld(g,axis);pu=g.fitworld(1,world);pv=g.fitworld(-1,world)
 if args.resume:
  r=json.loads(Path(args.resume).read_text())[-1];og=S4(A,W,r['J'],r['M'],args.nt,args.nq,times=g.t);old=raw(og,r['p'],r['u'])[0];pu=g.fitworld(1,old);pv=g.fitworld(-1,old)
 fit=Joint(g,pu,pv,args.D,args.budget);fit.dxc=np.r_[np.array([float(i[2]=='center') for i in g.ids[1]]),np.zeros(len(pv))];fit.sign_weight=args.sw;fit.cap=spindle(A,np.linspace(0,R,24)[:,None],fit.g.q[None,:]);state=fit.p0;ga=S4(A,W,args.J,args.M,112,128);j=g.nq//4;axes=np.stack((world[:,0,0],world[:,0,1],world[:,j,0],world[:,j,2]));aw=args.aw*np.sqrt(g.nq/4);J0=np.concatenate([np.stack([bg[0][:,i::len(fit.g.q),k] for i,k in [(0,0),(0,1),(fit.card,0),(fit.card,2)]],axis=1).reshape(len(bg[0]),-1) for bg in fit.shapes],axis=0).T;out=[]
 def residual(p):return np.r_[fit.eval(p),aw*(axport(fit,p)-axes).ravel()]
 def jac(p):return np.vstack((fit.eval(p,True),aw*J0))
 print('initial',physical(ga,pu,pv),flush=True)
 for u,cw in enumerate(map(float,args.cw.split(','))):
  x,t,q,*_=raw(g,state[:len(pu)],state[len(pu):]);en=np.mean(inner(t,t),axis=1,keepdims=True);gn=np.mean(inner(q,q),axis=1,keepdims=True);en=np.maximum(.10*W*W,en);fit.gref=(en,0*en,gn);fit.weights=(3.,1.1,cw,0.);res=least_squares(residual,state,jac=jac,method='lm',max_nfev=args.steps,ftol=1e-11,xtol=1e-11,gtol=1e-11);state=res.x;pu,pv=state[:len(pu)],state[len(pu):];r=physical(ga,pu,pv);out.append(dict(J=g.J,M=g.M,W=W,p=pu.tolist(),u=pv.tolist(),audit=r));Path(args.name+'.json').write_text(json.dumps(out));print(cw,r,flush=True)
if __name__=='__main__':main()
