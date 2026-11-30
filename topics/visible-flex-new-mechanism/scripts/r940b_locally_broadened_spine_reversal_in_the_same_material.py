"""Broaden only the physical S-bend reversal and retain the original R940B target and earlier controls."""
from functools import lru_cache
import numpy as np
import r940b_returned_vertical_spine_and_registered_equal_length_meridians as s
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
from r940b_full_latitude_length_centers_and_physical_second_derivatives import compose,spatial_field
from r940b_one_finite_circumference_and_full_angular_inverse import Canonical


class Broad(Canonical):
    def __init__(self,q,order,coeff,radial_count,width):
        super().__init__(q,order,coeff,radial_count)
        self.width=width
        self.bare=q.copy();self.bare[base.POSE:base.EDGE]=0.
        self.W=s.total_length();self.split=self.W*(.5+.08*np.tanh(q[1]))
        self.amplitude=.5*s.K*self.W*(1-base.DELTA)*np.exp(q[0])
        self.cuts=tuple(sorted({0.,base.DELTA*self.split,(1-width)*self.split,self.split,
                              self.split+width*(self.W-self.split),self.W-base.DELTA*(self.W-self.split),self.W}))

    def spine_angle(self,x):
        first=x<=self.split;span=np.where(first,self.split,self.W-self.split)
        y=np.clip(np.where(first,x,self.W-x)/span,0.,1.)
        d=base.DELTA;e=self.width
        H=np.where(y<d,d*base.integrate_smooth(y/d),
                   np.where(y>1-e,1-(d+e)/2-e*base.integrate_smooth((1-y)/e),y-d/2))
        z=np.clip(np.minimum(y/d,(1-y)/e),0.,1.)
        Hp=z**3*(10+z*(-15+6*z))
        Hpp=np.where(y<d,1/d,np.where(y>1-e,-1/e,0.))*30*z*z*(1-z)**2
        f=self.amplitude/(1-d)
        return f*H,f*np.where(first,1.,-1.)*Hp/span,f*Hpp/span**2

    @lru_cache(maxsize=40)
    def center(self,data):
        sig=np.frombuffer(data)
        return np.stack((s.integrate_piecewise(sig,self.cuts,lambda q:np.sin(self.spine_angle(q)[0])),
            -s.integrate_piecewise(sig,self.cuts,lambda q:np.cos(self.spine_angle(q)[0]))),axis=1)

    def raw_profile(self,t,p,kind):
        if kind!='tube':
            X=s.spatial_jets(t,p,self.q,kind).copy()
            if kind.startswith('lower'):
                end=s.number([self.W]);d=self.center(end)[0]-s.centers(end,float(self.q[0]),float(self.q[1]))[0]
                X[:,0,0]+=d[0];X[:,0,2]+=d[1]
            return X
        U=s.material_integral(s.number(t));co=np.cos(p);sn=np.sin(p)
        lo=np.zeros_like(t);hi=np.full_like(t,self.W)
        for _ in range(51):
            x=(lo+hi)/2
            left=x-base.A*self.spine_angle(x)[0]*co<U
            lo=np.where(left,x,lo);hi=np.where(left,hi,x)
        sig=np.where(t==0.,0.,np.where(t==base.L,self.W,(lo+hi)/2))
        olda=s.angle_data(sig,float(self.q[0]),float(self.q[1]));ang,k,kp=self.spine_angle(sig)
        h=1-base.A*k*co
        if np.any(h<=0) or not np.all(np.isfinite(h)):raise ArithmeticError('nonpositive broadened meridian speed')
        st=s.density(t)/h;sp=-base.A*ang*sn/h
        bss=-base.A*kp*co;bsp=base.A*k*sn;bpp=base.A*ang*co
        J=np.zeros((len(t),2,2));J[:,0,0]=st;J[:,0,1]=sp;J[:,1,1]=1
        H=np.zeros((len(t),2,2,2))
        H[:,0,0,0]=(s.density_prime(t)-bss*st**2)/h
        H[:,0,0,1]=H[:,0,1,0]=-(bss*sp+bsp)*st/h
        H[:,0,1,1]=-(bss*sp**2+2*bsp*sp+bpp)/h
        Y=[s.rows(z) for z in s.shell_raw(sig,p,self.bare,'tube').transpose(2,0,1)]
        raw=s.number(sig);orig=s.centers(raw,float(self.q[0]),float(self.q[1]));new=self.center(raw)
        def axes(C,theta,kap):
            return (s.onevar(C[:,0],np.sin(theta),np.cos(theta)*kap),
                    s.onevar(C[:,1],-np.cos(theta),np.sin(theta)*kap))
        xo,zo=axes(orig,*olda[:2]);xn,zn=axes(new,ang,k)
        dt=s.onevar(ang-olda[0],k-olda[1],kp-olda[2])
        sa,ca=dt.sincos();rx=Y[0]-xo;rz=Y[2]-zo
        Y[0],Y[2]=xn+ca*rx-sa*rz,zn+sa*rx+ca*rz
        if np.any(self.q[base.POSE:base.EDGE]):
            w=base.smooth(s.variable(sig,(1,0,0))/self.W);e=self.center(s.number([self.W]))[0];origin=(e[0],0.,e[1])
            Y=[a-b for a,b in zip(Y,origin,strict=True)]
            for j,(i,kj) in enumerate(((1,2),(2,0),(0,1))):
                sr,cr=(self.q[base.POSE+3+j]*w).sincos();Y[i],Y[kj]=cr*Y[i]-sr*Y[kj],sr*Y[i]+cr*Y[kj]
            Y=[a+b+w*d for a,b,d in zip(Y,origin,self.q[base.POSE:base.POSE+3],strict=True)]
        return compose(s.six_arrays(Y,t.shape),J,H)

    @lru_cache(maxsize=24)
    def saved_raw(self,tk,pk,kind):
        t=np.frombuffer(tk);p=np.frombuffer(pk)
        if kind!='tube' or not(np.any(self.q[base.SLICES[2]]) or np.any(self.q[base.SLICES[3]])):
            return self.raw_profile(t,p,kind)
        dv=base.dictionary(t,p)@self.q[base.SLICES[2]];v=t+dv[:,0]
        dp=base.dictionary(v,p)@self.q[base.SLICES[3]]
        a=1+dv[:,1];b=dv[:,2];J=np.zeros((len(t),2,2));H=np.zeros((len(t),2,2,2))
        J[:,0,0]=a;J[:,0,1]=b;J[:,1,0]=dp[:,1]*a;J[:,1,1]=1+dp[:,2]+dp[:,1]*b
        H[:,0]=dv[:,[3,4,4,5]].reshape(-1,2,2)
        H[:,1,0,0]=dp[:,3]*a*a+dp[:,1]*dv[:,3]
        H[:,1,0,1]=H[:,1,1,0]=dp[:,3]*a*b+dp[:,4]*a+dp[:,1]*dv[:,4]
        H[:,1,1,1]=dp[:,3]*b*b+2*dp[:,4]*b+dp[:,5]+dp[:,1]*dv[:,5]
        return compose(self.raw_profile(v,p+dp[:,0],kind),J,H)

    def raw(self,t,p,kind):
        if self.width==base.DELTA:return super().raw(t,p,kind)
        Y=self.saved_raw(s.number(t),s.number(p),kind)
        if kind=='tube' and np.any(self.coeff):Y=Y+spatial_field(t,p,self.coeff)
        return Y
