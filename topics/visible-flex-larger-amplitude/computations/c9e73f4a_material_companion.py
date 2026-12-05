"""Two C2 material fields accompanying the tangential part of a true radial displacement."""
import numpy as np
from scipy.interpolate import CubicSpline
from c9e73f4a_harmonic_guide import spectrum
import c9e73f4a_first_gram as fg


class Companion:
    """The carrier times (shape scale minus frozen anchor scale); c remains independent."""
    def __init__(self,anchor,stations,coefficients):
        self.anchor=type(anchor)(anchor.base,anchor.modes,np.unique(anchor.sp.t),anchor.z.copy())
        self.stations=np.asarray(stations);self.coefficients=np.asarray(coefficients)
        self.sp=CubicSpline(self.stations,self.coefficients,axis=0)
        self.k=2*np.arange(self.coefficients.shape[-1])

    @classmethod
    def from_state(cls,g,ch,c,rows=181,modes=32):
        # Smoothing the material carrier, rather than differentiating a C1 unit normal
        # to define a physical C2 state, retains the established Cartesian geometry.
        base=np.unique(np.r_[np.linspace(0,1,rows),np.linspace(0,.15,35),np.unique(g.sp.t)])
        t=base[np.r_[True,np.diff(base)>1.e-6]];u=np.linspace(0,np.pi/2,max(97,3*modes+1))
        z=[]
        for i in range(0,len(t),3):
            tt=t[i:i+3];bank=fg.Bank(g,ch,tt,u)
            _,vt,vu,_,qt,qu=bank.fields(c);vt,vu,qt,qu=[x.reshape(len(tt),len(u)) for x in (vt,vu,qt,qu)]
            X=g.base.at(tt,u);S=g.at(tt,u,1,0);V=g.at(tt,u,0,1)
            E,F,G=[q.reshape(len(tt),len(u)) for q in bank.I];D=E*G-F*F
            b=(X*S).sum(0);d=(X*V).sum(0)
            yt=(G*b-F*d)/D;yu=(E*d-F*b)/D
            auto=fg.cut(tt,ch.edge,.17)[0][:,None]*X[0]/ch.L
            z.append(np.stack((spectrum(vt*yt+vu*yu-auto,False,modes),
                               spectrum(qt*yt+qu*yu,True,modes)),axis=1))
        return cls(g,t,np.concatenate(z))

    def fields(self,t,u):
        a=self.sp(t);d=self.sp(t,1);k=self.k
        w=k[:,None]*u
        co,si=np.cos(w),np.sin(w)
        return [(a[:,0]@co).ravel(),(d[:,0]@co).ravel(),(-(a[:,0]*k)@si).ravel(),
                (a[:,1]@si).ravel(),(d[:,1]@si).ravel(),((a[:,1]*k)@co).ravel()]

    def apply(self,bank,g,t,u,jac,mix=1.,basis=None):
        # A zero mix includes the entire old representation, for every (z,c).
        # At the frozen nonzero physical anchor the image and material chart
        # agree for every mix, including the transported solver at mix=1.
        if not mix:return
        N=len(t)*len(u);S=[(0,0),(1,0),(0,1)]
        B=basis if basis is not None else [g.design(t,u,*k).reshape(N,g.dim) for k in S];p=self.anchor
        if g.dim==p.dim and np.array_equal(g.sp.t,p.sp.t) and g.modes==p.modes:
            dz=g.z-p.z
            if not jac and not np.any(dz):return
            delta=[a@dz for a in B]
        else:
            delta=[a@g.z-(p.design(t,u,*k)@p.z).ravel() for a,k in zip(B,S)]
        h,ht,hu=delta
        for i,(a,b,d) in enumerate(np.asarray(self.fields(t,u)).reshape(2,3,N)):
            j=3*i
            bank.base[j]+=mix*a*h;bank.base[j+1]+=mix*(b*h+a*ht);bank.base[j+2]+=mix*(d*h+a*hu)
            if jac:
                bank.dbase[j]+=mix*a[:,None]*B[0]
                bank.dbase[j+1]+=mix*(b[:,None]*B[0]+a[:,None]*B[1])
                bank.dbase[j+2]+=mix*(d[:,None]*B[0]+a[:,None]*B[2])
