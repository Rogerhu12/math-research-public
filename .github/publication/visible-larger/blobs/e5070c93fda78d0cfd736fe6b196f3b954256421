"""Real periodic Cartesian Cauchy propagation on both R873 rims and a C2 unit-speed matching interval."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss

TAU=2*np.pi
X,W=leggauss(8);X=(X+1)/2;W=W/2

def unit(x):
    length=np.linalg.norm(x,axis=-1,keepdims=True)
    if np.min(length)<1.e-12:raise ArithmeticError("physical Cauchy tangent collapsed")
    return x/length

def vectors(d):
    t,tq,tqq,b,bq,bqq=d[:6]
    zero=np.zeros_like(t);p=np.cos(b);z=np.sin(b)
    er=np.stack((np.cos(t),np.sin(t),zero),axis=-1)
    et=np.stack((-np.sin(t),np.cos(t),zero),axis=-1)
    up=np.zeros_like(er);up[...,2]=1.
    u=p[...,None]*er+z[...,None]*up;w=-z[...,None]*er+p[...,None]*up
    uq=(p*tq)[...,None]*et+bq[...,None]*w
    uqq=((p*tqq-2*z*bq*tq)[...,None]*et+bqq[...,None]*w-
          (bq*bq)[...,None]*u-(p*tq*tq)[...,None]*er)
    return u,uq,uqq

class Collar:
    def __init__(self,donor,side,phase,height,width,pad,gamma,n,panels):
        self.a=a=(2.,1.)[side];self.e=e=(1.,-1.)[side]
        self.height=height;self.donor=donor;self.phase=phase
        self.width=width;self.pad=pad;self.edge=width+pad
        self.knots=k=np.linspace(0.,width,panels+1)
        q=np.arange(n)*TAU/n;self.q=q
        core=donor.values(q,phase);u,uq,uqq=vectors(core)
        t0,tq,tqq=e*u,e*uq,e*uqq
        aq=core[7]+a*uq;aqq=core[8]+a*uqq
        self.minimum_C=np.inf;self.minimum_area=np.inf
        self.maximum_accel=0.;self.maximum_mixed=0.;self.maximum_angular=0.;self.maximum_unit=0.
        self.maximum_tilt=0.
        lam=donor.lam;d=donor.d;h=donor.h_longitude(core[0])[0]
        freq=np.fft.rfftfreq(n)*n
        ik=1j*freq
        if n%2==0:ik[-1]=0.
        def angular(x,order):
            return np.fft.irfft(np.fft.rfft(x,axis=0)*(ik if order==1 else -freq**2)[:,None],n=n,axis=0)
        def rhs(l,state):
            B,V=state.reshape(2,n,3);T=t0+V
            Fq=aq+l*tq+angular(B,1);Fqq=aqq+l*tqq+angular(B,2)
            Tq=tq+angular(V,1);area=np.linalg.norm(np.cross(T,Fq),axis=-1)
            if np.min(area)<1.e-8:raise ArithmeticError("GC physical area vanished at l=%g psi=%g area=%g"%(l,q[np.argmin(area)],np.min(area)))
            normal=e*np.cross(T,Fq)/area[:,None]
            C=np.sum(normal*Fqq,axis=-1);M=np.sum(normal*Tq,axis=-1)
            self.minimum_C=min(self.minimum_C,float(np.min(C)))
            self.minimum_area=min(self.minimum_area,float(np.min(area)))
            if np.min(C)<=1.e-7:raise ArithmeticError("GC real angular normal curvature lost positivity at l=%g psi=%g C=%g"%(l,q[np.argmin(C)],np.min(C)))
            r=a+e*l;S=np.hypot(lam*r,d);D=S+gamma*l**3
            delta=D*(lam**2*d**2/S**3+6*gamma*l)
            A=(M*M-delta)/C
            if l==0.:A=np.zeros_like(C)
            self.maximum_accel=max(self.maximum_accel,float(np.max(abs(A))))
            self.maximum_mixed=max(self.maximum_mixed,float(np.max(abs(np.sum(T*Fq,axis=-1)-e*h))))
            self.maximum_angular=max(self.maximum_angular,float(np.max(abs(np.sum(Fq*Fq,axis=-1)-h*h-D*D))))
            self.maximum_unit=max(self.maximum_unit,float(np.max(abs(np.sum(T*T,axis=-1)-1))))
            self.maximum_tilt=max(self.maximum_tilt,float(np.max(np.linalg.norm(V,axis=-1))))
            return np.stack((V,A[:,None]*normal)).ravel()
        sol=solve_ivp(rhs,(0.,width),np.zeros(6*n),method="DOP853",t_eval=k,
                rtol=2.e-9/n*112,atol=2.e-12/n*112,max_step=width/panels)
        if not sol.success:raise ArithmeticError("public radial Cauchy integration failed: "+sol.message)
        fields=sol.y.T.reshape(len(k),2,n,3)
        accelerations=np.array([rhs(l,y).reshape(2,n,3)[1] for l,y in zip(k,sol.y.T)])
        table=np.stack((fields[:,1],accelerations),axis=0)
        self.spline=CubicSpline(np.r_[q,TAU],np.concatenate((table,table[:,:,:1]),axis=2),
                              axis=2,bc_type="periodic")
        self.nfev=sol.nfev
    def sample(self,l,q):
        l=np.asarray(l);q=np.asarray(q);d=self.donor.values(q,self.phase)
        u=vectors(d)[0];start=d[6]+self.a*u;start[...,2]+=self.height;U=self.e*u
        rows=self.spline(np.mod(q,TAU));h=self.knots[1];last=len(self.knots)-2
        def direction(s):
            i=np.clip(np.floor(s/h).astype(int),0,last);x=(s-self.knots[i])/h
            x=x[...,None,None]
            V,Ap=rows
            v0=V[i];v1=V[i+1];a0=Ap[i];a1=Ap[i+1]
            correction=(1-3*x*x+2*x**3)*v0+(3*x*x-2*x**3)*v1+h*x*(1-x)**2*a0+h*x*x*(x-1)*a1
            slope=(6*x*(x-1)/h)*(v0-v1)+(1-4*x+3*x*x)*a0+(3*x*x-2*x)*a1
            vec=U+correction;T=unit(vec)
            derivative=(slope-np.sum(T*slope,axis=-1,keepdims=True)*T)/np.linalg.norm(vec,axis=-1,keepdims=True)
            return T,derivative
        upper=np.minimum(l,self.width);bulge=np.clip(l-self.width,0,self.pad)
        i=np.clip(np.floor(upper/h).astype(int),0,last);rem=upper-self.knots[i]
        full=direction(self.knots[:-1,None]+h*X)[0]
        prefix=np.concatenate((np.zeros_like(start)[None],np.cumsum(h*np.einsum("a,jaqv->jqv",W,full),axis=0)))
        partial=direction(self.knots[i,None]+rem[:,None]*X)[0]
        pos=start+prefix[i]+rem[:,None,None]*np.einsum("a,jaqv->jqv",W,partial)
        T,A=direction(upper);Tc,Ac=direction(np.array([self.width]));Tc=Tc[0];Ac=Ac[0]
        ka=np.linalg.norm(Ac,axis=-1)
        def pad_t(s):
            x=s/self.pad;v=s*(1-x)**3;g=v[...,None]*ka
            return np.cos(g)[...,None]*Tc+(v[...,None]*np.sinc(g/np.pi))[...,None]*Ac
        if np.any(bulge>0):
            pos+=bulge[:,None,None]*np.einsum("a,jaqv->jqv",W,pad_t(bulge[:,None]*X))
            mask=bulge>0;x=bulge[mask]/self.pad
            g=bulge[mask,None]*(1-x[:,None])**3*ka
            T[mask]=pad_t(bulge[mask])
            A[mask]=((1-x)**2*(1-4*x))[:,None,None]*(-ka[None,:,None]*np.sin(g)[...,None]*Tc+np.cos(g)[...,None]*Ac)
        return pos,T,A
    def report(self):
        return dict(real_cauchy_width=self.width,matching_width=self.pad,angular_nodes=len(self.q),
              radial_steps=len(self.knots)-1,rhs_evaluations=self.nfev,minimum_real_C=self.minimum_C,
              minimum_area=self.minimum_area,maximum_acceleration=self.maximum_accel,
              physical_unit_residual=self.maximum_unit,physical_mixed_residual=self.maximum_mixed,
              physical_angular_residual=self.maximum_angular,spatial_tangent_change=self.maximum_tilt)
