"""A radial spherical metric with the exact cylindrical shoulder and stereographic disk.

evaluate(z, free_coeff) returns log(lambda), d log(lambda)/dz, and the derivative
of log(lambda) with respect to each free coefficient. The same object serves both
hemispheres. z denotes the signed unit-sphere axial coordinate.
"""
import os
import numpy as np
from scipy.interpolate import BSpline


class HardLockedRadialDensity:
    def __init__(self, period, atlasNPZ):
        archive=np.load(atlasNPZ) if isinstance(atlasNPZ,(str,bytes,os.PathLike)) else atlasNPZ
        self.sigma=2*np.pi/float(period)
        self.c=float(archive["modulus_c"])
        self.R=float(archive["spindle_R"])
        self.cap_scale=self.c**2/(4*self.R**2)
        self.eta0,self.eta1=np.asarray(archive["radial_log_density_eta_boundaries"],dtype=float)
        self.z0,self.z1=np.tanh([self.eta0,self.eta1])
        self.knots=np.array(archive["radial_log_density_knots"],dtype=float,copy=True)
        self.original=np.array(archive["radial_log_density_coefficients"],dtype=float,copy=True)
        m=len(self.original)
        if int(archive["radial_log_density_degree"])!=3 or len(self.knots)!=m+4 or m<7:
            raise ValueError("Expected a clamped cubic spline with two triples of boundary coefficients")
        # A snapshot computes eta1 by addition and the affine knot image by
        # multiplication. Those mathematically identical endpoints can differ
        # by one rounding unit. Restore the declared clamped endpoint exactly,
        # only after verifying a strict serialization-roundoff bound.
        end_error=max(float(np.max(abs(self.knots[:4]-self.eta0))),
                      float(np.max(abs(self.knots[-4:]-self.eta1))))
        roundoff_gate=4*np.finfo(float).eps*max(1.,abs(self.eta0),abs(self.eta1))
        if end_error>roundoff_gate:
            raise ValueError(("The spline interval does not match the declared hard boundaries",
                              end_error,roundoff_gate))
        if end_error:
            print("CLAMPED_RADIAL_ENDPOINT_SERIALIZATION",dict(
                maximum_endpoint_change=end_error,roundoff_gate=roundoff_gate,
                physical_parent_metric_gate_unchanged=True),flush=True)
        self.knots[:4]=self.eta0
        self.knots[-4:]=self.eta1
        self.count=m-6
        self.base=self.original.copy()
        self.functions=BSpline(self.knots,np.eye(m),3,extrapolate=False)
        # J=sum a_i v^(4i), J''=.12^2 v^2 J. coef_inv contains the
        # reciprocal power series and gives the genuine isothermal integral.
        self.coef_J=np.ones(10)
        for i in range(1,len(self.coef_J)):
            self.coef_J[i]=.12**2*self.coef_J[i-1]/((4*i)*(4*i-1))
        self.coef_inv=np.zeros_like(self.coef_J);self.coef_inv[0]=1.
        for i in range(1,len(self.coef_J)):
            self.coef_inv[i]=-np.dot(self.coef_J[1:i+1],self.coef_inv[i-1::-1])
        self.coef_I=self.coef_inv/(4*np.arange(len(self.coef_inv))+1)
        # Endpoint second derivatives of a cubic clamped B-spline can depend
        # only on the three nearest controls. Solve the scaled 3-by-3 systems.
        for e,indices,want,width in [(self.eta0,np.arange(3),self._lower(np.array([self.eta0])),self.knots[4]-self.knots[3]),
                                     (self.eta1,np.arange(m-3,m),self._cap_eta(np.array([self.eta1])),self.knots[-4]-self.knots[-5])]:
            rows=np.stack([self.functions(e,nu=k)*width**k for k in range(3)])
            rhs=np.array([want[k].item()*width**k for k in range(3)])
            self.base[indices]+=np.linalg.solve(rows[:,indices],rhs-rows@self.base)
        self.endpoint_adjustment=float(np.max(np.abs(self.base-self.original)))

    def _lower(self,e):
        from numpy.polynomial.polynomial import polyval
        e=np.asarray(e,dtype=float)
        target=np.maximum(e/self.sigma-1.08,0.)
        v=target.copy()
        for _ in range(3):
            v4=v**4
            v-=(v*polyval(v4,self.coef_I)-target)*polyval(v4,self.coef_J)
        v4=v**4;J=polyval(v4,self.coef_J)
        j=4*v**3*polyval(v4,np.arange(1,len(self.coef_J))*self.coef_J[1:])
        h=2*np.log(J*np.cosh(e)/self.sigma)
        a=2*j/self.sigma+2*np.tanh(e)
        b=2*(.12*v)**2*J**2/self.sigma**2+2/np.cosh(e)**2
        return h,a,b

    def _cap_z(self,z):
        D=1+z+self.cap_scale*(1-z)
        a=(1-self.cap_scale)/D
        return 2*np.log(self.c/D),-2*a,2*a*a

    def _cap_eta(self,e):
        z=np.tanh(e);j=1-z*z
        h,a,b=self._cap_z(z)
        return h,a*j,b*j*j-2*z*j*a

    def _values(self,z,free_coeff,second):
        xx=np.asarray(z,dtype=float);shape=xx.shape;x=xx.reshape(-1)
        if np.any(np.abs(x)>1+8*np.finfo(float).eps):raise ValueError("z lies outside the unit sphere")
        ab=np.clip(np.abs(x),0,1);sg=np.sign(x)
        coeff=self.base.copy()
        if free_coeff is not None:
            free=np.asarray(free_coeff,dtype=float)
            if free.shape!=(self.count,):raise ValueError("Incorrect number of free radial density coefficients")
            coeff[3:-3]+=free
        h=np.empty_like(ab);d=np.empty_like(ab);dd=np.empty_like(ab) if second else None
        design=np.zeros((len(ab),self.count))
        low=ab<=self.z0;cap=ab>=self.z1;mid=~(low|cap)
        if np.any(low):
            a=ab[low];factor=1/(1-a*a);hv,he,hee=self._lower(np.arctanh(a))
            h[low]=hv;d[low]=sg[low]*he*factor
            if second:dd[low]=(hee+2*a*he)*factor**2
        if np.any(cap):
            hv,hz,hzz=self._cap_z(ab[cap]);h[cap]=hv;d[cap]=sg[cap]*hz
            if second:dd[cap]=hzz
        if np.any(mid):
            a=ab[mid];factor=1/(1-a*a);e=np.arctanh(a)
            vals=self.functions(e);he=self.functions(e,nu=1)@coeff
            h[mid]=vals@coeff;d[mid]=sg[mid]*he*factor;design[mid]=vals[:,3:-3]
            if second:dd[mid]=(self.functions(e,nu=2)@coeff+2*a*he)*factor**2
        ans=(h.reshape(shape),d.reshape(shape),design.reshape(shape+(self.count,)))
        return ans+(dd.reshape(shape),) if second else ans

    def evaluate(self,z,free_coeff=None):
        return self._values(z,free_coeff,False)

    def evaluate_second(self,z,free_coeff=None):
        return self._values(z,free_coeff,True)
