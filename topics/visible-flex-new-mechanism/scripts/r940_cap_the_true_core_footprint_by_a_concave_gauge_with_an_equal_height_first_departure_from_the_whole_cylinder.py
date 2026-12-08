"""A complete registered cap with a simultaneous cylinder endpoint in physical height."""
import numpy as np

from prox_regular_envelope import ProxRegularCarrier
from rounded_disk_source import const, lift, mul, smooth


def cross(a,b):
    return np.imag(np.conj(a)*b)


def dot(a,b):
    return np.real(np.conj(a)*b)


class EqualHeightCarrier(ProxRegularCarrier):
    def __init__(self,root,period,cfg,height):
        super().__init__(root,period,cfg,cfg['signed_curvature'])
        self.height=float(height)
        self.gauge_amplitude=float(height)
        if self.height<3:raise ValueError('the gauge must be inactive on a neighborhood of the spatial axis')
        self.H=1.12
        self.fillet_start=self.H-self.h
        self.plane_start=self.fillet_start+self.fillet_length
        self.center_scale=self.core*np.exp(self.sigma*(self.plane_start+self.emax))
        self.shell_constant=1.125
        self.blend_width=.035
        grid=np.linspace(0,self.period,16385)
        base,n=self.curve_data(grid)
        core=base[:,0]-self.outer_radius*n[:,0]
        angle=np.unwrap(np.angle(core))
        if np.min(np.diff(angle))<=0 or abs(angle[-1]-angle[0]-2*np.pi)>2e-12:
            raise ArithmeticError('invalid polar orientation of the complete core footprint')
        self.angles=angle
        self.stations=grid

    def foot(self,p):
        a=self.angles[0]+np.remainder(np.angle(p)-self.angles[0],2*np.pi)
        s=np.interp(a,self.angles,self.stations)
        for j in range(4):
            Z,N=self.curve_data(np.remainder(s,self.period))
            B=Z-self.outer_radius*N
            v=cross(p,B[:,0]);d=cross(p,B[:,1])
            if np.any(d<=0):raise ArithmeticError('ambiguous polar gauge inversion')
            if np.max(np.abs(v)/np.abs(p),initial=0.)<2e-13:break
            s-=v/d
        else:raise ArithmeticError('physical gauge foot did not converge')
        t=dot(p,B[:,0])/abs(B[:,0])**2
        if np.min(t,initial=1)<=0 or np.max(abs(t*B[:,0]-p),initial=0)>3e-12:
            raise ArithmeticError('physical core ray inversion residual')
        return B,N,t

    def parts(self,q):
        e=self.blend_width
        t=np.clip((q+e)/(2*e),0,1)
        f,fp,fpp=smooth((q+e)/(2*e))
        plus=2*e*(2.5*t**4-3*t**5+t**6)+np.maximum(q-e,0)
        return plus,f,fp/(2*e),fpp/(4*e*e)

    def profile_jets(self,x,z):
        # The minimum selects the analytic target before the gauge's origin singularity.
        target,fx,fz=super().profile_jets(x,z)
        p=x+1j*z
        active=np.flatnonzero(abs(p[:,0])>1e-5)
        if not len(active):return target,fx,fz
        B,N,t0=self.foot(p[active,0])
        g=self.gauge_amplitude*(1-t0*t0)
        blend=target[active,0]-g > -self.blend_width
        if not np.any(blend):return target,fx,fz
        ix=active[blend];B=B[blend];N=N[blend];t0=t0[blend]
        P=p[ix];n=len(ix);U=t0*B[:,1];V=B[:,0]
        det=cross(U,V)
        def decompose(w):
            return cross(w,V)/det,cross(U,w)/det
        S=const(0.,n);T=const(t0,n)
        for j in (1,2):
            S[:,j],T[:,j]=decompose(P[:,j])
        for j,(a,b) in enumerate(((1,1),(1,2),(2,2))):
            rhs=P[:,j+3]-t0*B[:,3]*S[:,a]*S[:,b]-B[:,1]*(S[:,a]*T[:,b]+T[:,a]*S[:,b])
            S[:,j+3],T[:,j+3]=decompose(rhs)
        den0=dot(B[:,0],N[:,0]);den1=dot(B[:,1],N[:,0])+dot(B[:,0],N[:,1])
        den2=dot(B[:,3],N[:,0])+2*dot(B[:,1],N[:,1])+dot(B[:,0],N[:,3])
        if np.min(den0)<=0:raise ArithmeticError('nonpositive genuine core support')
        den=lift(S,den0,den1,den2);inv=lift(den,1/den0,-1/den0**2,2/den0**3)
        grad=mul(lift(S,N[:,0],N[:,1],N[:,3]),inv)
        G=self.gauge_amplitude*(const(1.,n)-mul(T,T))
        DG=-2*self.gauge_amplitude*mul(T,grad)
        q=target[ix]-G;plus,a,aa,aaa=self.parts(q[:,0])
        target[ix]-=lift(q,plus,a,aa)
        ap=lift(q,a,aa,aaa)
        fx[ix]-=mul(ap,fx[ix]-DG.real)
        fz[ix]-=mul(ap,fz[ix]-DG.imag)
        return target,fx,fz

    def gradient_hessian(self,x,z):
        # Return Cartesian derivatives of the genuine world height, independent of chart.
        n=len(x);X=const(x,n);Z=const(z,n);X[:,1]=1;Z[:,2]=1
        h,fx,fz=self.profile_jets(X,Z)
        return h[:,0],fx[:,0],fz[:,0],fx[:,1],(fx[:,2]+fz[:,1])/2,fz[:,2]

    def wall_roll(self,s,v,zn=None):
        # On the entire vertical cylinder the physical metric and height are exact by construction.
        Z,N=self.curve_data(s) if zn is None else zn
        wall=v<=self.H
        result=np.empty((len(v),6,3))
        if np.any(wall):
            y=const(v[wall],np.sum(wall));y[:,2]=1
            result[wall]=np.stack((Z[wall].real,y,Z[wall].imag),axis=-1)
        if np.any(~wall):
            result[~wall]=super().wall_roll(s[~wall],v[~wall],(Z[~wall],N[~wall]))
        return result
