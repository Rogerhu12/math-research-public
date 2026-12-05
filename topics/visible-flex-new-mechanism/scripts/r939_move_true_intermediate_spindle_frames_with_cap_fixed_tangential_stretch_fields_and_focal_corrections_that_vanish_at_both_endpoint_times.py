"""Build physical response columns aligned with actual principal metric stretches; retain exact cap and waist collars."""
import numpy as np
import r939_bend_separate_high_curvature_points_of_the_actual_spindle_by_cap_fixed_normal_quadratics_in_their_measured_principal_directions as bend


class Strain(bend.Local):
    def __init__(self,center,axis,radius,cap,op):
        super().__init__(center,axis,axis,radius,cap,op);self.steps=1
    def traces(self,X,order):
        d=X-self.center;inv=1/self.rad**2;s=np.maximum(0.,1-(d*d).sum(axis=1)*inv)
        w=s**5;dw=(-10*inv*s**4)[:,None]*d;b=d@self.e
        f=np.ones(len(X));g=np.zeros_like(X);h=np.zeros((len(X),3,3))
        idx=np.flatnonzero(np.linalg.norm(X-self.cap['pole'],axis=1)<self.cap['S']*self.cap['cut']+self.op['external_width'])
        if len(idx):f[idx],g[idx],h[idx]=bend.spatial.barrier.gate(X[idx],self.cap,self.op['delta'],self.op['external_width'],self.op['soft_radius'])
        base=b*w;grad=w[:,None]*self.e+dw*b[:,None]
        if order<2:return f*base,f[:,None]*grad+base[:,None]*g,None
        wh=(80*inv**2*s**3)[:,None,None]*(d[:,:,None]*d[:,None,:])-(10*inv*s**4)[:,None,None]*np.eye(3)
        hh=b[:,None,None]*wh+dw[:,:,None]*self.e+self.e[None,:,None]*dw[:,None,:]
        H=f[:,None,None]*hh+h*base[:,None,None]+g[:,:,None]*grad[:,None,:]+grad[:,:,None]*g[:,None,:]
        return f*base,f[:,None]*grad+base[:,None]*g,H
    def bound(self,c):
        gate=(1+.944/np.sqrt(1-.944**2))/self.op['delta']+3.75/self.op['external_width']
        amp=self.rad*np.sqrt(1/11)*(10/11)**5
        return float(abs(c[0])*amp),float(abs(c[0])*(1+amp*gate))
    def eval(self,F,c):
        count=self.steps
        for _ in range(count):F=super().eval(F,c/count)
        return F


def choose(frames,archives,cap,op):
    candidates=[]
    for k,(F,d) in enumerate(zip(frames,archives)):
        L=np.linalg.inv(np.linalg.cholesky(d['reference_G']));P=L@F['T'];mu,V=np.linalg.eigh(P@P.transpose(0,2,1));amp=abs(mu-1)
        for m in (0,1):
            for i in np.argsort(-amp[:,m])[:op['strain_candidates']]:
                if F['X'][i,2]<.091:continue
                a=V[i,:,m]@P[i];a=a/np.linalg.norm(a)
                candidates.append((float(amp[i,m]),k,int(i),m,F['X'][i],a))
    found=[];origins=[]
    for val,k,i,m,C,e in sorted(candidates,key=lambda v:-v[0]):
        rad=min(op['strain_radius'],.88*(C[2]-.063))
        if any(np.linalg.norm(C-b.center)<op['strain_distance'] and abs(e@b.e)>.64 for b in found):continue
        f=Strain(C,e,rad,cap,op);_,g,_=f.traces(C[None,:],1)
        if abs(g[0]@e)<.08:continue
        found.append(f);origins.append((k,i,m,val))
        if len(found)==op['strain_count']:break
    return found,origins


def activation(t,lo,anchor,hi):
    if t<=lo or t>=hi:return 0.
    u=(t-lo)/(anchor-lo) if t<anchor else (hi-t)/(hi-anchor)
    return u**3*(10+u*(-15+6*u))
