"""Discrete Lie-group propagation from both true end frames with one physical midpoint alignment."""
import numpy as np
from scipy.spatial.transform import Rotation
from c9e73f4a_true_volterra import box,dot,base_cap

def theta(v):
    k=np.fft.rfftfreq(v.shape[1],d=1/v.shape[1]);k[-1]=0 if v.shape[1]%2==0 else k[-1]
    return np.fft.irfft(1j*k.reshape((1,-1)+(1,)*(v.ndim-2))*np.fft.rfft(v,axis=1),n=v.shape[1],axis=1)
class Directional:
    def __init__(self,m,angles=72):
        self.m=m;self.r=m.r;self.s=m.s;self.q=q=np.arange(angles)*2*np.pi/angles;self.n=angles
        p,ec,self.left,self.right=m.body.ends(q);self.Hcap=ec[0];self.Ls=m.body.w.base(angles);self.Ls0=self.Ls[0]
        self.rc=[base_cap(m.body,s,q) for s in m.s];self.RX=np.stack([v[0] for v in self.rc]);self.RQ=np.stack([v[2] for v in self.rc])
        s=m.s;lo=.32*s[-1];hi=.72*s[-1];t=np.clip((s-lo)/(hi-lo),0,1);self.w=box(t)[:,None,None]
        self.ds=30*t*t*(1-t)**2/(hi-lo);self.id=np.unique(np.r_[np.arange(0,len(s),2),len(s)-1])
    def shoot(self,aa,bb,bound,rev,links):
        o,x=bound;N=len(self.s);O=np.empty((N,self.n,3,3));X=np.empty((N,self.n,3));i=N-1 if rev else 0;O[i],X[i]=o,x;d=-1 if rev else 1
        for i in range(i,0 if rev else N-1,d):
            j=i+d;dt=self.s[j]-self.s[i];w=dt*np.stack([(bb[i]+bb[j])*.5,-(aa[i]+aa[j])*.5,0*aa[i]],axis=-1)
            rot=Rotation.from_rotvec(w).as_matrix();half=Rotation.from_rotvec(.5*w).as_matrix();on=o@rot
            x=x+dt*(o[:,:,0]+4*(o@half)[:,:,0]+on[:,:,0])/6;o=on;O[j],X[j]=o,x
        return O,X,[]
    def build(self,z,links):
        m=self.m;s=self.s;r=self.r[:,None];h,b,p=m.values(m.fields(z),self.q)
        h+=box((s[:,None]-.8*s[-1])/(.2*s[-1]))*(self.Hcap-h[-1])[None,:]
        ol,xl,_=self.shoot(h/r,b/r**2,self.left,False,links);orr,xr,_=self.shoot(h/r,b/r**2,self.right,True,links)
        mid=len(s)//2;rot=ol[mid,0]@orr[mid,0].T;rx=(xr-xr[mid,0])@rot.T+xl[mid,0];ro=rot@orr
        lu=self.Ls[1][None]+theta(xl-self.Ls0[None]);ru=(self.RQ+theta(xr-self.RX))@rot.T
        a=self.w;dt=(1-a)*ol[:,:,:,0]+a*ro[:,:,:,0]+self.ds[:,None,None]*(rx-xl);du=((1-a)*lu+a*ru)/r[:,:,None]
        E,F,G=dot(dt,dt)-1,dot(dt,du),dot(du,du)-1;op=.5*(abs(E+G)+np.hypot(E-G,2*F));defect=(h*p-b*b/r**2+r*m.rpp[:,None])/r
        kap=.5*(abs((h+p)/r)+np.hypot((h-p)/r,2*b/r**2))
        return dict(E=E,F=F,G=G,op=op,D=defect,K=kap,ret=(rx-xl)/(.25+s[-1]),dt=dt,du=du,OL=ol,OR=orr,rot=rot,mid=mid,ro=ro,h=h,b=b,p=p,xl=xl,xr=xr)
    def read(self,o,weights):
        s=self.id
        return np.r_[(o['E'][s]*weights).ravel(),(1.414*o['F'][s]*weights).ravel(),(o['G'][s]*weights).ravel(),
                     (.035*o['D'][s]).ravel(),(.22*np.maximum(0,o['K'][s]-3.88)).ravel(),(.4*o['ret'][s]).ravel()]
