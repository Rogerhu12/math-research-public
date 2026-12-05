"""Closed geometric-half ansatz with actual Cauchy position, first and second radial jet, and a spatial Gauss check."""
from pathlib import Path
import numpy as np,sys,json,os
from scipy.optimize import least_squares
from scipy.integrate import cumulative_simpson
from numpy.polynomial import Polynomial,Legendre
D=json.loads(Path(os.environ.get("E68_GEOM_INPUT","/tmp/e68-geom-in.json")).read_text());f0=np.array(D['f']);w0=D.get("w0",1.5753619775962326);u0=D.get("u0",.546859082626234);k0=D.get("k0",-.1521)
q0=np.array(D['q']);p0=np.array(D['p']);dp0=np.array(D['dp']);n=len(p0)
def phi_der(v,order):
 freq=4*np.arange(len(v)//2+1);return np.fft.irfft((1j*freq)**order*np.fft.rfft(v),n=len(v))
def orth(v):return np.sqrt(np.sum(v*v,axis=-1))
def poly(k):
 return Polynomial([0,0,16,-32,16])*Legendre.basis(k,domain=[0,1]).convert(kind=Polynomial)
class Direct:
 def __init__(self,L,Q,nt,nd):
  self.L=L;self.Q=Q;self.ng=4+L;self.nc=3*L+2;self.t=np.linspace(0,1,nt);self.th=np.linspace(0,np.pi/4,nd)
  self.thint=np.linspace(0,np.pi/4,(nd-1)*8+1); self.nint=nd
  wh=4*np.arange(1,L+2);self.ybasis=np.sin(self.thint[:,None]*wh);self.yd=np.cos(self.th[:,None]*wh)*wh
  f=f0[np.rint(self.th/(np.pi/4)*(len(f0)-1)).astype(int)];ids=np.rint(4*self.th/(2*np.pi)*n).astype(int)%n
  self.F=f[:,:3];self.U=f[:,3:6];self.V=f[:,6:9]*w0;self.N=f[:,9:12];N=self.N;q=q0[ids];p=p0[ids];dp=dp0[ids]
  self.Ut=u0*f[:,6:9]+p[:,None]*N;self.Vt=w0*(-u0*self.U+q[:,None]*N)
  self.Utt=-(u0*u0+p*p)[:,None]*self.U-(p*q)[:,None]*f[:,6:9]+(u0*q+dp)[:,None]*N
  S=(p0*p0+k0)/(q0*w0);l=S[ids];lp=phi_der(S,1)[ids];lpp=phi_der(S,2)[ids]
  Nt=-p[:,None]*self.U-q[:,None]*f[:,6:9];qtt=phi_der(q0,1)[ids]
  Ntt=(-dp+q*u0)[:,None]*self.U+(-p*u0-qtt)[:,None]*f[:,6:9]-(p*p+q*q)[:,None]*N
  self.A=l[:,None]*N;self.At=lp[:,None]*N+l[:,None]*Nt;self.Att=lpp[:,None]*N+2*lp[:,None]*Nt+l[:,None]*Ntt
  B=[];B1=[];B2=[];th=self.th;er=np.array([np.cos(th),np.sin(th),th*0]).T;et=np.array([-np.sin(th),np.cos(th),th*0]).T;ez=er*0;ez[:,2]=1
  self.et=et;self.ez=ez
  for j in range(L+1):
   m=4*j;c=np.cos(m*th)[:,None];s=np.sin(m*th)[:,None];B.append(c*er);B1.append(-m*s*er+c*et);B2.append(-(1+m*m)*c*er-2*m*s*et)
   if j:B.append(s*et);B1.append(m*c*et-s*er);B2.append(-(1+m*m)*s*et-2*m*c*er)
   B.append(c*ez);B1.append(-m*s*ez);B2.append(-m*m*c*ez)
  self.B=np.array(B);self.Bt=np.array(B1);self.Btt=np.array(B2)
  p=[poly(k) for k in range(Q)];self.sh=np.array([[[z.deriv(der)(t) for z in p] for t in self.t] for der in range(3)]);self.sh20=np.array([z.deriv(2)(0) for z in p])
  self.tpow=[Polynomial([0,0,3,-2]),Polynomial([0,1,-2,1]),Polynomial([0,0,-1,1])]
 def field(self,x):
  S,w,h=x[:3];cs=x[3:self.ng];coeff=x[self.ng:].reshape(self.Q,self.nc);a=4*np.arange(1,len(cs)+1)
  yaw=self.thint+self.ybasis@cs;gth=w*np.array([-np.sin(yaw),np.cos(yaw),yaw*0]).T
  ga=cumulative_simpson(gth,x=self.thint,axis=0,initial=0);ga[:,0]+=ga[-1,1]-ga[-1,0];ga[:,2]=h;ga=ga[::8];gth=gth[::8]
  yaw=yaw[::8];gt2=-w*np.array([np.cos(yaw),np.sin(yaw),yaw*0]).T*(1+self.yd@cs)[:,None]
  Bn=[coeff@B.reshape(self.nc,-1) for B in [self.B,self.Bt,self.Btt]]
  body=[]
  for der,bb in enumerate(Bn):
   Fi=[self.F,self.V,self.Vt][der];Ui=[self.U,self.Ut,self.Utt][der];eb=[self.ez,np.zeros_like(self.ez),np.zeros_like(self.ez)][der]
   ge=[ga,gth,gt2][der];A=[self.A,self.At,self.Att][der];c0=(6*(ge-Fi)-4*S*Ui-2*S*eb+(self.sh20@bb).reshape(Fi.shape))/(S*S);remove=A-c0
   L=[]
   for k in range(3 if der<2 else 1):
    cb,ib,ob=(p.deriv(k)(self.t)[:,None,None] for p in self.tpow)
    t=self.t;po=Polynomial([0,0,.5,-1.5,1.5,-.5]);sc=.055
    shape=po(t) if k==0 else po.deriv()(t)-po(t)/sc if k==1 else po.deriv(2)(t)-2*po.deriv()(t)/sc+po(t)/sc**2
    jet=(S*S*shape*np.exp(-t/sc))[:,None,None]*remove
    uu=(self.sh[k]@bb).reshape(len(t),len(self.th),3)
    v=(cb*(ge-Fi)+ib*S*Ui+ob*S*eb+uu+jet)/(S**k)
    if k==0:v+=Fi
    L.append(v)
   body.append(L)
  (F,U,Us),(V,Ut,Ust),(Vt,)=body;return F,U,V,Us,Ut,Vt,Ust
 def quantities(self,x):
  F,U,V,Us,Ut,Vt,Ust=self.field(x);N=np.cross(U,V);N/=orth(N)[:,:,None];E=np.sum(U*U,-1);B=np.sum(U*V,-1);G=np.sum(V*V,-1)
  av=lambda A:(np.sum(A,axis=1)-.5*(A[:,0]+A[:,-1]))/(A.shape[1]-1)
  w=np.sqrt(av(G));wu=av(np.sum(V*Ut,-1));u=wu/w
  k=u*u-av(np.sum(Ut*Ut+V*Ust,-1));L=np.sum(N*Us,-1);M=np.sum(N*Ut,-1);C=np.sum(N*Vt,-1)
  ga=L*C-M*M-k[:,None];det=E*G-B*B;tr=(L*G-2*M*B+C*E)/det;kg=(L*C-M*M)/det;cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2
  return F,U,V,E-1,B/w[:,None],G/w[:,None]**2-1,ga,cur,w,u,k
 def residual(self,x,params):
  gauss,reg,fg=params;F,U,V,e,b,g,ga,cur,w,u,k=self.quantities(x);S,we,h=x[:3];z=F[:,:,2];xx=F[:,:,0];yy=F[:,:,1];d=np.sqrt((xx-1.6449273)**2+yy**2+(z-1.37952286)**2)
  metric=np.array([e,b,g]);out=[metric.ravel(),gauss*ga.ravel(),fg*.02*np.maximum(cur-5.75,0).ravel(),np.array([max(S-1.72,0),max(h-2.84,0),max(1.88-h,0),max(we-2.68,0)]),.1*np.minimum(d-.288,0).ravel(),reg*x[3:]]
  return np.concatenate(out)
 def summary(self,x):
  F,U,V,e,b,g,ga,cur,w,u,k=self.quantities(x);met=np.array([e,b,g]);d=np.sqrt((F[:,:,0]-1.6449273)**2+F[:,:,1]**2+(F[:,:,2]-1.37952286)**2)
  return dict(metric=float(np.max(abs(met))),metric_rms=float(np.sqrt(np.mean(met**2))),gauss=float(np.max(abs(ga))),gauss_rms=float(np.sqrt(np.mean(ga**2))),curv=float(np.max(cur)),ball=float(np.min(d)),S=x[0],we=x[1],hh=x[2],k_range=[min(k),max(k)],entrance=k[0])
def lift(x,L,Q,l,q):
 y=np.zeros(4+l+q*(3*l+2));y[:min(4+L,4+l)]=x[:min(4+L,4+l)];xx=x[4+L:].reshape(Q,3*L+2);yy=y[4+l:].reshape(q,3*l+2);yy[:min(q,Q),:min(3*L+2,3*l+2)]=xx[:min(q,Q),:min(3*L+2,3*l+2)];return y
if __name__=='__main__':
 L,Q,nt,nd=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);obj=Direct(L,Q,nt,nd);high=Direct(L,Q,61,65)
 x=lift(np.array(D['x']),5,4,L,Q);print('init',high.summary(x),flush=True)
 for w,ne in [(float(sys.argv[5]),60),(float(sys.argv[5])*2,80),(float(sys.argv[5])*4,95)]:
  opt=(w,2e-4,1);res=least_squares(lambda x:obj.residual(x,opt),x,method='trf',max_nfev=ne,x_scale='jac',ftol=5e-10,xtol=5e-10,gtol=5e-10)
  x=res.x;print(w,high.summary(x),flush=True);case=Path(os.environ.get("E68_GEOM_INPUT","default")).stem;np.save('/tmp/e68-geometry-candidate-'+case+'-'+str(L)+'-'+str(Q)+'-'+sys.argv[5],x)

