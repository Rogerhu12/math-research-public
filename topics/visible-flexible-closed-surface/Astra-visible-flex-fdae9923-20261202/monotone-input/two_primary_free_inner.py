"""Change real inner waist curvatures at fixed full g0 and match two central Cauchy sections."""
import argparse
from functools import lru_cache
import numpy as np
from two_primary_cuffs import Family
from two_primary_splice import SavedPosition
from two_primary_time import dot

def J(x):return np.stack((-x[...,1],x[...,0],np.zeros(x.shape[:-1])),axis=-1)

class InnerShots:
    def __init__(self,raw,old,N,cap,rate):
        self.f=raw;self.old=old;self.N=N;self.cap=cap;self.rate=rate
        self.u=2*np.pi*np.arange(N)/(3*N)
        self.w0=raw.windows(self.u,0.)
        freq=3*np.fft.rfftfreq(N,1/N);self.freq=freq;self.active=freq<=cap
        self.end=15/32
        assert rate%32==0
        self.check={int(7*rate/16):.45,int(self.end*rate):1.}
        self.center_jet=lru_cache(maxsize=3*rate)(lambda y:raw.jets(y,self.u,0.,self.w0))
    def native_der(self,v,d):
        a=np.fft.rfft(v,axis=-2)
        a*=((1j*self.freq)**d*self.active)[None,:,None]
        return np.fft.irfft(a,n=self.N,axis=-2)
    def run(self,t,alpha):
        n=len(alpha);raw=self.f;u=self.u;rate=self.rate;h=t*np.pi/3
        radius=raw.rim[0];Ms=np.array([3.,12.])
        lam=(Ms-1/Ms)*raw.sp(0)[[0,3]]/radius
        oldf=lam[0]*np.sin(3*(u+h))+lam[1]*np.sin(12*(u+h)+np.pi*t)
        oldd=3*lam[0]*np.cos(3*(u+h))+12*lam[1]*np.cos(12*(u+h)+np.pi*t)
        modes=np.array([3,6,9]);arg=modes[:,None]*u
        bs=np.stack((np.sin(arg),np.cos(arg)),axis=1).reshape(6,-1)
        db=np.stack((modes[:,None]*np.cos(arg),-modes[:,None]*np.sin(arg)),axis=1).reshape(6,-1)
        f=oldf[None,:]+alpha@bs;turn=1+oldd[None,:]+alpha@db
        native=1j*radius*np.exp(1j*f)
        k=3*np.fft.fftfreq(self.N,1/self.N)
        # Centered integral in the rotating frame from (d/du+i)W=iR exp(if).
        cp=np.fft.ifft(np.fft.fft(native,axis=1)/(1j*(1+k))[None,:],axis=1)
        x0,a0,*_=self.center_jet(0.)
        start=np.stack((cp.real,cp.imag,np.zeros_like(cp.real)),axis=-1)
        start[...,:2]-=x0[None,:,:2]
        d=self.native_der(start,0)
        e=np.zeros_like(d);pack=self.old.at(t,u);w=raw.windows(u+h,np.pi*t)
        def actual(y,d,e,data=False):
            x,a,b,aa,ab,bb=self.center_jet(y)
            a,b,aa,ab,bb=[v[None,:,:] for v in (a,b,aa,ab,bb)]
            dv=self.native_der(d,1);d1=dv+J(d);d2=self.native_der(d,2)+2*J(dv)+J(J(d))
            e1=self.native_der(e,1)+J(e)
            v=a+e;w=b+d1;cc=bb+d2;m=ab+e1
            cv=np.cross(v,w);den=dot(cv,cc)
            if not data:
                f1=-dot(e,aa);f2=-dot(d1,aa);f3=dot(e1,2*ab+e1)-dot(d2,aa)
                dyy=(np.cross(w,cc)*f1[...,None]+np.cross(cc,v)*f2[...,None]+cv*f3[...,None])/den[...,None]
                return e,self.native_der(dyy,0)
            return [x[None,:,:]+d,v,w],np.min(abs(den)/np.linalg.norm(cv,axis=-1),axis=1)
        dt=1/rate;res=[];summary=[]
        for j in range(int(self.end*rate)+1):
            y=j/rate
            if j in self.check:
                obs,det=actual(y,d,e,True)
                cur=[v+z for v,z in zip(raw.jets(y,u+h,np.pi*t,w),self.old.jets(y,pack))]
                errors=[a-b[None,:,:] for a,b in zip(obs,cur)]
                vals=[np.sqrt(np.mean(np.sum(de*de,axis=-1),axis=1)) for de in errors]
                summary.append(np.stack(vals+[det],axis=1))
                res.extend([self.check[j]*sc*de.reshape(n,-1) for sc,de in zip((1.,.06,.25),errors)])
            if j==int(self.end*rate):break
            d1,e1=actual(y,d,e);d2,e2=actual(y+dt/2,d+dt*d1/2,e+dt*e1/2)
            d3,e3=actual(y+dt/2,d+dt*d2/2,e+dt*e2/2);d4,e4=actual(y+dt,d+dt*d3,e+dt*e3)
            d+=dt*(d1+2*d2+2*d3+d4)/6;e+=dt*(e1+2*e2+2*e3+e4)/6
        return np.concatenate(res,axis=1),np.stack(summary,axis=1),turn
    def tune(self,t,steps,seed=None):
        coeff=np.zeros(6) if seed is None else np.asarray(seed)
        for step in range(steps+1):
            eps=2e-7;X=np.vstack((coeff,coeff+eps*np.eye(6)))
            residual,obs,turn=self.run(t,X);r=residual[0]
            merit=np.sqrt(np.mean(r*r))
            print('actual free inner Cauchy',t,step,'tangent controls',coeff,'merit',merit,
                  'two central sections XYZ/Y/U/N',obs[0].tolist(),'waist curvature range',
                  float(turn[0].min()/self.f.rim[0]),float(turn[0].max()/self.f.rim[0]),flush=True)
            if step==steps:break
            A=(residual[1:]-r[None,:]).T/eps
            dx=np.linalg.lstsq(A,-r,rcond=1e-7)[0]
            dx*=min(1,.015/max(1e-14,np.abs(dx).max()))
            hs=np.array([1,.5,.25,.125,.0625,.03125])
            trial=coeff[None,:]+hs[:,None]*dx
            rr,oo,tr=self.run(t,trial);cost=np.sqrt(np.mean(rr*rr,axis=1))
            # Uniform-in-angle curvature guard from the exact trigonometric derivative.
            L=(3*abs((3-1/3)*self.f.sp(0)[0]/self.f.rim[0])+
               12*abs((12-1/12)*self.f.sp(0)[3]/self.f.rim[0])+
               np.sum(np.hypot(trial[:,::2],trial[:,1::2])*np.array([3,6,9]),axis=1))
            ok=(cost<merit*(1-1e-6))&((1+L)/self.f.rim[0]<7.45)
            if not np.any(ok):break
            j=np.argmin(np.where(ok,cost,np.inf));coeff=trial[j]
        return coeff

def main():
    p=argparse.ArgumentParser();p.add_argument('--parent',required=True)
    p.add_argument('--angles',type=int,default=96);p.add_argument('--cut',type=int,default=45)
    p.add_argument('--rate',type=int,default=1024);p.add_argument('--steps',type=int,default=3)
    p.add_argument('--phases',nargs='+',type=float,default=[.25,.5,.75,1.]);a=p.parse_args()
    obj=InnerShots(Family(),SavedPosition(np.load(a.parent)),a.angles,a.cut,a.rate)
    allc=[np.zeros(6)]
    for t in a.phases:allc.append(obj.tune(t,a.steps))
    print('true physical time control knots',[0]+a.phases,'inner native tangent sin/cos3,6,9',np.asarray(allc).tolist(),flush=True)
if __name__=='__main__':main()
