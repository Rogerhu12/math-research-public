"""A free annulus modulus with the two true hard metric two-jets retained.

The final radial coefficient is alpha=log(c/c0). The other coefficients are
the original internal cubic controls. Coordinates must simultaneously use the
actual axial map below; changing only this density is not a hard isometry.
"""
import numpy as np
from hard_locked_radial import HardLockedRadialDensity
from joint_rotational_metric import sphere_six,normalized_first_jvp,normalized_first_vjp
from joint_log_metric import BinaryLogMetric

def dot(a,b):return np.einsum("...i,...i->...",a,b)

class FreeModulusHardLockedRadial(HardLockedRadialDensity):
    def __init__(self,period,atlas):
        super().__init__(period,atlas)
        self.reference_c=self.c
        self.reference_eta1=self.eta1
        self.reference_knots=self.knots.copy()
        self.reference_base=self.base.copy()
        self.L0=self.eta1-self.eta0
        self.internal_count=self.count
        self.count+=1
        m=len(self.base)
        self.left_ids=np.arange(3);self.right_ids=np.arange(m-3,m)
        self.lock=[]
        for e,idx,w in [(self.eta0,self.left_ids,self.knots[4]-self.knots[3]),
                        (self.eta1,self.right_ids,self.knots[-4]-self.knots[-5])]:
            mat=np.stack([self.functions(e,nu=j)[idx]*w**j for j in range(3)])
            self.lock.append((idx,float(w),np.linalg.inv(mat)))
        self.low=np.array([v.item() for v in self._lower(np.array([self.eta0]))])
        self.rho_star=self.c*np.exp(-self.eta1)
        rr=self.rho_star**2/(4*self.R**2)
        self.cap_endpoint_B=(1-rr)/(1+rr)
    def coefficient_state(self,coeff):
        a=np.asarray(coeff,float)
        if a.shape!=(self.count,):raise ValueError("Expected internal radial controls and one actual modulus")
        alpha=float(a[-1]);t=1+alpha/self.L0
        if not np.isfinite(t) or t<=.2:raise ValueError("The two hard latitude intervals have crossed")
        c=self.reference_c*np.exp(alpha);eta1=self.reference_eta1+alpha
        C=self.reference_base.copy();C[3:-3]+=a[:-1]
        dc=np.zeros_like(C)
        h,he,hee=self.low
        idx,w,inv=self.lock[0]
        C[idx]=inv@np.array([h,t*w*he,t*t*w*w*hee])
        dc[idx]=inv@np.array([0.,w*he/self.L0,2*t*w*w*hee/self.L0])
        z=np.tanh(eta1);j=1-z*z;B=self.cap_endpoint_B
        D=1+z+c*c/(4*self.R*self.R)*(1-z)
        h=2*np.log(c/D);he=2*(z-B);hee=2*(B*B-z*z)
        idx,w,inv=self.lock[1]
        C[idx]=inv@np.array([h,t*w*he,t*t*w*w*hee])
        dc[idx]=inv@np.array([2*z,w*(he/self.L0+2*t*j),
                             w*w*(2*t*hee/self.L0-4*t*t*z*j)])
        return C,dc,alpha,t,c,eta1
    def snapshot(self,coeff):
        C,dc,alpha,t,c,eta1=self.coefficient_state(coeff)
        knots=self.eta0+(self.reference_knots-self.eta0)*t
        # Store the same declared clamped endpoints by assignment; the true
        # affine interval and every physical parameter are unchanged.
        knots[:4]=self.eta0
        knots[-4:]=eta1
        return dict(coefficients=C,knots=knots,
                    modulus_c=c,eta_boundaries=np.array([self.eta0,eta1]),alpha=alpha)
    def _free_values(self,z,coeff,second):
        C,dc,alpha,t,c,eta1=self.coefficient_state(coeff)
        zz=np.asarray(z,float);shape=zz.shape;x=zz.reshape(-1)
        if np.any(abs(x)>1+8*np.finfo(float).eps):raise ValueError("Coordinate outside the actual sphere")
        r=np.clip(abs(x),0,1);sg=np.sign(x)
        h=np.empty_like(r);hz=np.empty_like(r);hzz=np.empty_like(r) if second else None
        design=np.zeros((len(r),self.count))
        lower=r<=self.z0;upper=r>=np.tanh(eta1);middle=~(lower|upper)
        if lower.any():
            a=r[lower];fac=1/(1-a*a);hv,he,hee=self._lower(np.arctanh(a))
            h[lower]=hv;hz[lower]=sg[lower]*he*fac
            if second:hzz[lower]=(hee+2*a*he)*fac*fac
        if upper.any():
            a=r[upper];k=c*c/(4*self.R*self.R);D=1+a+k*(1-a)
            ratio=(1-k)/D
            h[upper]=2*np.log(c/D);hz[upper]=-2*sg[upper]*ratio
            design[upper,-1]=2*((1+a)-k*(1-a))/D
            if second:hzz[upper]=2*ratio*ratio
        if middle.any():
            a=r[middle];eta=np.arctanh(a);xi=self.eta0+(eta-self.eta0)/t
            B=self.functions(xi);B1=self.functions(xi,nu=1)
            he=(B1@C)/t;fac=1/(1-a*a)
            h[middle]=B@C;hz[middle]=sg[middle]*he*fac
            design[middle,:-1]=B[:,3:-3]
            design[middle,-1]=B@dc-he*(eta-self.eta0)/(self.L0+alpha)
            if second:hzz[middle]=(self.functions(xi,nu=2)@C/(t*t)+2*a*he)*fac*fac
        ans=(h.reshape(shape),hz.reshape(shape),design.reshape(shape+(self.count,)))
        return ans+(hzz.reshape(shape),) if second else ans
    def evaluate(self,z,coeff=None):
        if coeff is None:coeff=np.zeros(self.count)
        return self._free_values(z,coeff,False)
    def evaluate_second(self,z,coeff=None):
        if coeff is None:coeff=np.zeros(self.count)
        return self._free_values(z,coeff,True)

class AxialModulusMap:
    """The true C2 axial sphere map and the transpose of its first spatial jets."""
    def __init__(self,Q,alpha,eta0,eta1):
        self.old=np.asarray(Q,float);self.alpha=float(alpha)
        z=self.old[:,0,1];r=np.clip(abs(z),0,1);sg=np.sign(z)
        ch=np.zeros_like(z);cr=np.zeros_like(z);crr=np.zeros_like(z)
        lo,hi=np.tanh([eta0,eta1]);mid=(r>lo)&(r<hi);ch[r>=hi]=1.
        L=eta1-eta0
        if 1-abs(alpha)*15/(8*L)<=0:raise ValueError("The actual modulus coordinate map is not monotone")
        if mid.any():
            a=r[mid];v=(np.arctanh(a)-eta0)/L;j=1-a*a
            ch[mid]=v**3*(10-15*v+6*v*v)
            d=30*v*v*(1-v)**2;dd=60*v*(1-v)*(1-2*v)
            cr[mid]=d/(L*j);crr[mid]=(dd/(L*L)+2*a*d/L)/(j*j)
        cz=sg*cr;b=alpha*ch;bz=alpha*cz;bzz=alpha*crr
        C=np.cosh(b);S=np.sinh(b)
        D=C+r*S;Dz=bz*(S+r*C)+sg*S
        Dzz=bzz*(S+r*C)+bz*bz*(C+r*S)+2*sg*C*bz
        Da=ch*(S+r*C);Dza=cz*(S+r*C)+ch*(bz*(C+r*S)+sg*C)
        u=1/D;uz=-Dz*u*u;uzz=2*Dz*Dz*u**3-Dzz*u*u
        ua=-Da*u*u;uza=2*Dz*Da*u**3-Dza*u*u
        N=z*C+sg*S;Nz=C+bz*(z*S+sg*C)
        Nzz=2*bz*S+bzz*(z*S+sg*C)+bz*bz*N
        Na=ch*(z*S+sg*C);Nza=cz*(z*S+sg*C)+ch*(S+bz*N)
        v=N*u;vz=Nz*u+N*uz;vzz=Nzz*u+2*Nz*uz+N*uzz
        va=Na*u+N*ua;vza=Nza*u+Nz*ua+Na*uz+N*uza
        self.u,self.uz,self.uzz,self.ua,self.uza=u,uz,uzz,ua,uza
        self.vz,self.vzz,self.va,self.vza=vz,vzz,va,vza
        old=self.old;P=np.zeros_like(old)
        for k in (0,2):
            P[:,0,k]=u*old[:,0,k]
            for i in (1,2):P[:,i,k]=u*old[:,i,k]+uz*old[:,i,1]*old[:,0,k]
            for slot,i,j in ((3,1,1),(4,1,2),(5,2,2)):
                P[:,slot,k]=u*old[:,slot,k]+uz*(old[:,i,1]*old[:,j,k]+old[:,j,1]*old[:,i,k]+old[:,slot,1]*old[:,0,k])
                P[:,slot,k]+=uzz*old[:,i,1]*old[:,j,1]*old[:,0,k]
        P[:,0,1]=v
        for i in (1,2):P[:,i,1]=vz*old[:,i,1]
        for slot,i,j in ((3,1,1),(4,1,2),(5,2,2)):
            P[:,slot,1]=vz*old[:,slot,1]+vzz*old[:,i,1]*old[:,j,1]
        self.Q=P
    def jvp(self,dQ,da):
        old=self.old;dQ=np.asarray(dQ,float);da=float(da)
        dz=dQ[:,0,1];du=self.uz*dz+self.ua*da
        duz=self.uzz*dz+self.uza*da;dvz=self.vzz*dz+self.vza*da
        out=np.zeros_like(dQ)
        for k in (0,2):
            out[:,0,k]=self.u*dQ[:,0,k]+du*old[:,0,k]
            for i in (1,2):
                out[:,i,k]=self.u*dQ[:,i,k]+du*old[:,i,k]
                out[:,i,k]+=self.uz*(dQ[:,i,1]*old[:,0,k]+old[:,i,1]*dQ[:,0,k])
                out[:,i,k]+=duz*old[:,i,1]*old[:,0,k]
        out[:,0,1]=self.vz*dz+self.va*da
        for i in (1,2):out[:,i,1]=self.vz*dQ[:,i,1]+dvz*old[:,i,1]
        return out
    def vjp(self,load):
        L=np.asarray(load,float);old=self.old;out=np.zeros_like(L)
        da=0.
        out[:,0,1]=self.vz*L[:,0,1]
        da+=float(np.sum(self.va*L[:,0,1]))
        for k in (0,2):
            out[:,0,k]=self.u*L[:,0,k]
            out[:,0,1]+=self.uz*old[:,0,k]*L[:,0,k]
            da+=float(np.sum(self.ua*old[:,0,k]*L[:,0,k]))
        for i in (1,2):
            out[:,i,1]+=self.vz*L[:,i,1]
            out[:,0,1]+=self.vzz*old[:,i,1]*L[:,i,1]
            da+=float(np.sum(self.vza*old[:,i,1]*L[:,i,1]))
            for k in (0,2):
                out[:,i,k]+=self.u*L[:,i,k]
                out[:,i,1]+=self.uz*old[:,0,k]*L[:,i,k]
                out[:,0,k]+=self.uz*old[:,i,1]*L[:,i,k]
                out[:,0,1]+=(self.uz*old[:,i,k]+self.uzz*old[:,i,1]*old[:,0,k])*L[:,i,k]
                da+=float(np.sum((self.ua*old[:,i,k]+self.uza*old[:,i,1]*old[:,0,k])*L[:,i,k]))
        return out,da

class JointFreeModulusMetric:
    """Full log-matrix chain, including the actual Q and radial modulus terms."""
    def __init__(self,physical_six,coordinate_six,radial,coeff,weights=None):
        self.F=np.asarray(physical_six,float);self.Y=np.asarray(coordinate_six,float)
        if self.F.shape!=self.Y.shape:raise ValueError("The actual physical and coordinate charts differ")
        self.radial=radial;self.coeff=np.asarray(coeff,float)
        self.Q0,self.length,self.alpha=sphere_six(self.Y)
        self.modulus_alpha=float(self.coeff[-1])
        self.warp=AxialModulusMap(self.Q0,self.modulus_alpha,radial.eta0,radial.reference_eta1)
        self.Q=self.warp.Q
        self.h,self.hz,self.design=radial.evaluate(self.Q[:,0,1],self.coeff)
        if not np.isfinite(self.h).all() or abs(self.h).max()>60:raise ArithmeticError("Unbounded actual radial target")
        self.root_density=np.exp(self.h/2)
        self.target=np.zeros_like(self.F);self.target[:,0]=self.Q[:,0]
        self.target[:,1:3]=self.root_density[:,None,None]*self.Q[:,1:3]
        self.common=BinaryLogMetric(np.stack([self.F,self.target]),weights)
    def residual(self):return self.common.residual()
    def value(self):return self.common.value()
    def coordinate_jvp(self,dY,dc):
        dQ0=normalized_first_jvp(self.Y,self.Q0,self.length,self.alpha,dY)
        return self.warp.jvp(dQ0,np.asarray(dc)[-1])
    def jvp(self,dF,dY,dc):
        dQ=self.coordinate_jvp(dY,dc)
        dh=self.hz*dQ[:,0,1]+self.design@np.asarray(dc)
        dt=np.zeros_like(self.F);dt[:,0]=dQ[:,0]
        dt[:,1:3]=self.root_density[:,None,None]*(dQ[:,1:3]+.5*dh[:,None,None]*self.Q[:,1:3])
        return self.common.jvp(np.stack([dF,dt]))
    def vjp(self,load):
        pair=self.common.vjp(load);lF=pair[0];lt=pair[1]
        lQ=np.zeros_like(self.Y);lQ[:,1:3]=self.root_density[:,None,None]*lt[:,1:3]
        lh=.5*np.einsum("nji,nji->n",lt[:,1:3],self.target[:,1:3])
        lQ[:,0,1]+=lh*self.hz
        lQ0,extra=self.warp.vjp(lQ)
        lY=normalized_first_vjp(self.Y,self.Q0,self.length,self.alpha,lQ0)
        lc=self.design.T@lh;lc[-1]+=extra
        return lF,lY,lc
