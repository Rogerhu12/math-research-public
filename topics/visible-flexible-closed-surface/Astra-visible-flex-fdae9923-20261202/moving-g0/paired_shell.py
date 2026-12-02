"""Exact separable two-jet evaluator of the frozen shell at paired (y_i,u_i)."""
import numpy as np
from accurate_meridian import positions
from reference_audit import rot
from window_fixed_fit import angular

class PairedShell:
    def __init__(self,f,u):
        self.f=f; self.u=u; self.F=f.field.F
        desc,self.ang=angular(u,f.modes); assert desc==f.desc
        self.low=np.empty((3,2,len(u),3))
        for a in range(3):
            for h in range(2):
                m=3*(h+1); phase=m*u+a*np.pi/2; c=np.cos(phase)
                self.low[a,h]=f.field.q**(h+1)*m**a*np.stack((c,np.sin(phase),c),axis=-1)
        self.wdelta=f.field.window_delta(u)
    def at(self,y):
        f=self.f; F=self.F; y=np.broadcast_to(np.asarray(y),(len(self.u),)); p=positions(y)
        angle=np.where(y<.5,2*np.pi*y,np.pi*(2*y-1)); c=np.where(y<.5,F.c,F.d); k=np.where(y<.5,F.k,0.)
        s,t=np.sin(angle),np.cos(angle)
        phi=np.pi*y*y*(3-2*y)+c*s**3+k*s**3*t
        p1=6*np.pi*y*(1-y)+6*np.pi*c*s*s*t+2*np.pi*k*(3*s*s*t*t-s**4)
        p2=6*np.pi*(1-2*y)+12*np.pi**2*c*(2*s*t*t-s**3)+4*np.pi**2*k*(6*s*t**3-10*s**3*t)
        ell=1+F.g*(np.hypot(p1,.5)-4); ell1=F.g*p1*p2/np.hypot(p1,.5)
        sn,cs=np.sin(phi),np.cos(phi)
        inputs=((p[:,0],p[:,1]),(ell*sn,ell*cs),(ell1*sn+ell*p1*cs,ell1*cs-ell*p1*sn))
        cf=[f.field.sp(y,nu=d).reshape(len(y),2,3) for d in range(3)]
        final=[f.spline(y,nu=d) for d in range(3)]
        chi=np.clip(y/.4,0,1.); win=((1-chi)**3*(1+3*chi+6*chi**2),-30*chi**2*(1-chi)**2/.4,-60*chi*(1-chi)*(1-2*chi)/.4**2)
        def native(d,a):
            v=np.einsum('uhc,huc->uc',cf[d],self.low[a]);
            if not a:v[:,0]+=inputs[d][0]; v[:,2]+=inputs[d][1]
            return v
        x,v,b,w,z,c=native(0,0),native(1,0),native(2,0),native(0,1),native(1,1),native(0,2)
        jets=(x,v,w+rot(x),b,z+rot(v),c+2*rot(w)+rot(rot(x)))
        return [o+win[d][:,None]*self.wdelta[a]+np.einsum('uk,ukc->uc',final[d],self.ang[a]) for o,(d,a) in zip(jets,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))]
