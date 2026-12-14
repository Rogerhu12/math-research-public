"""Finite-amplitude seed search on actual alternating-height closed position fields."""
import sys,json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
START=time.monotonic()
def log(t,**d):print(t,json.dumps(d),flush=True)
def dot(a,b):return np.sum(a*b,axis=0)
def cross(a,b):return np.moveaxis(np.cross(np.moveaxis(a,0,-1),np.moveaxis(b,0,-1)),-1,0)
def normop(a,b,c):return .5*(abs(a+c)+np.sqrt((a-c)**2+4*b*b))
def profile(par,n):
 a,h,b,j,c,k=par
 state=np.array([1.,0.,0.,0.,1.]);rows=[];Bs=[]
 for rate,phase in [(a,h),(-b,j),(-c,k)]:
  v=abs(rate);f,p,z,Y,W=state
  t=np.linspace(0,phase,n)
  if rate>0:C=np.cosh(t);S=np.sinh(t)
  else:C=np.cos(t);S=np.sin(t)
  ff=C*f+S*p/v;pp=C*p+rate*S*f;zz=z+S/(v*f*ff)
  YY=(2*C*C-1)*Y+2*C*S*W/v;WW=(2*C*C-1)*W+2*rate*C*S*Y
  if ff.min()<.25 or pp.min()<-.0001:return None
  vls=np.array([ff,pp,zz,YY,WW]);rows.append(vls);Bs.extend([rate*v]*n);state=vls[:,-1]
 F,P,Z,Y,W=state
 if Y<=.1 or W>=0:return None
 q=-W/Y
 if not .12<q<2.5:return None
 C=(F+P/q)/2;D=(F-P/q)/2
 if C<=0 or D<=0:return None
 Zi=Z+1/(2*q*C*F)
 rho=np.geomspace(1,1.e-5,n*2)
 f=C/rho+D*rho;p=q*(C/rho-D*rho);z=Zi-rho*rho/(2*q*C*(C+D*rho*rho))
 yy=Y*rho*rho;ww=-q*yy
 rows.append(np.array([f,p,z,yy,ww]));Bs.extend([q*q]*len(rho))
 f,p,z,Y,W=np.concatenate(rows,axis=1);B=np.array(Bs)
 r=1/f;rp=-p/f**2;zp=1/f**2;rpp=2*p*p/f**3-B/f;zpp=-2*p/f**3
 U=Y/(3*f);Up=2*W/(3*f)-p*Y/(3*f*f)
 Upp=B*Y/f-4*p*W/(3*f*f)+2*p*p*Y/(3*f**3)
 V=p*U-W/6;Vp=p*Up;Vpp=B*f*Up+p*Upp
 cap=1/q
 return (r,z,rp,zp,rpp,zpp,U,V,Up,Vp,Upp,Vpp),dict(q=q,pole=Zi,cap=cap,end=[F,P,Z,Y[-1],W[-1]],par=list(par))
def fields(data,na):
 r,z,rp,zp,rpp,zpp,U,V,Up,Vp,Upp,Vpp=data
 ph=np.linspace(0,np.pi/2,na);c=np.cos(ph);s=np.sin(ph);C=np.cos(2*ph);S=np.sin(2*ph)
 A=.25*np.cos(3*ph)+.75*c;B=.25*np.sin(3*ph)-.75*s
 A1=-.75*np.sin(3*ph)-.75*s;B1=.75*np.cos(3*ph)-.75*c
 A2=-2.25*np.cos(3*ph)-.75*c;B2=-2.25*np.sin(3*ph)+.75*s
 def o(v,w):return v[:,None]*w[None,:]
 zero=np.zeros((len(r),len(ph)));one=np.ones(len(ph))
 base=np.array([[o(r,c),o(r,s),o(z,one)],
  [o(rp,c),o(rp,s),o(zp,one)],[-o(r,s),o(r,c),zero],
  [o(rpp,c),o(rpp,s),o(zpp,one)],[-o(rp,s),o(rp,c),zero],[-o(r,c),-o(r,s),zero]])
 wave=np.array([[o(U,A),o(U,B),o(V,C)],
  [o(Up,A),o(Up,B),o(Vp,C)],[o(U,A1),o(U,B1),-2*o(V,S)],
  [o(Upp,A),o(Upp,B),o(Vpp,C)],[o(Up,A1),o(Up,B1),-2*o(Vp,S)],
  [o(U,A2),o(U,B2),-4*o(V,C)]])
 return base,wave
def marks(data,e):
 r,z,_,_,_,_,U,V,*_=data
 good=(r>1.e-7)&((r-e*abs(U))>0)
 g=np.sqrt((2*e*U)**2+(abs(z+e*V)-abs(z-e*V))**2)
 g[~good]=0
 return float(g.max())
def evaluate(data,B,W,e):
 F,A,C,D,E,G=B+e*W
 a,b,c=dot(A,A),dot(A,C),dot(C,C);det=a*c-b*b
 if np.any(det<=0):return None
 N=cross(A,C)/np.sqrt(det)
 p,q,r=[dot(N,H) for H in [D,E,G]]
 x=p/a;y=(q-p*b/a)/np.sqrt(det);z=(r*a-2*q*b+p*b*b/a)/det
 curv=normop(x,y,z);radius=np.sqrt(dot(F,F)).max()
 E0=dot(B[1],B[1]);G0=dot(B[2],B[2])
 u=a/E0;v=b/np.sqrt(E0*G0);w=c/G0
 mean=np.trapezoid(u,dx=1/(u.shape[1]-1),axis=1)[:,None]
 err=normop((u-mean)/mean,v/np.sqrt(mean),w-1)
 focus=float(.2*radius*curv.max());gap=marks(data,e)
 return dict(focus=focus,curvature=float(curv.max()),radius=float(radius),amplitude=e,marked=gap,
     ratio=gap/(2*radius),error=float(err.max()))
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
 rng=np.random.default_rng(cfg['seed']);best=[];valid=0
 baseline=[1.43,1.06,.627,.545,.311,2*np.pi*217*np.sqrt(2)/2000-.545]
 for i in range(cfg['trials']):
  if i==0:par=baseline
  elif i<cfg['trials']//2:
   par=np.array(baseline)*np.exp(rng.normal(size=6)*[.24,.18,.30,.25,.35,.32])
  else:
   a=rng.uniform(.8,2.1);h=rng.uniform(.50,1.25);b=rng.uniform(.25,.90);c=rng.uniform(.15,.80)
   total=rng.uniform(.72,1.35);j=rng.uniform(.15,total-.10);par=[a,h,b,j,c,total-j]
  result=profile(par,cfg['radial_per_block'])
  if result is None:continue
  data,meta=result;B,W=fields(data,cfg['angles'])
  r,z,_,_,_,_,U,V,*_=data
  pos=abs(U)>1.e-5
  upper=min(1.,.92*float(np.min(r[pos]/abs(U[pos]))))
  def ratio(e):
   radius=np.sqrt(dot(B[0]+e*W[0],B[0]+e*W[0])).max()
   return marks(data,e)/(2*radius)
  if upper<.005 or ratio(upper)<cfg['ratio']:continue
  e=brentq(lambda v:ratio(v)-cfg['ratio'],.0001,upper,xtol=2.e-10)
  val=evaluate(data,B,W,e)
  if val is None:continue
  valid+=1;rec=dict(index=i,**meta,**val)
  score=val['focus']+.035*np.log1p(val['error'])
  rec['score']=float(score)
  if len(best)<cfg['keep'] or score<best[-1]['score']:
   best.append(rec);best.sort(key=lambda t:t['score']);best=best[:cfg['keep']]
   log('SEED_ACCEPT',**rec,valid=valid,seconds=time.monotonic()-START)
  if i%250==0:log('SEED_PROGRESS',index=i,valid=valid,best=best[0] if best else None,seconds=time.monotonic()-START)
 p=out/'seeds.json';p.write_text(json.dumps(best))
 log('SEED_COMPLETE',sha=hashlib.sha256(p.read_bytes()).hexdigest(),trials=cfg['trials'],valid=valid,best=best[:5],seconds=time.monotonic()-START)
if __name__=='__main__':main()
