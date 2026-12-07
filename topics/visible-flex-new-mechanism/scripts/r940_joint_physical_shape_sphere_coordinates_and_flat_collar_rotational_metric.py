"""Exact joint first variation of a physical sphere and a rotational target metric.

The physical embedding, the sphere coordinate map and the one-variable target
density are independent unknowns. The metric residual differentiates its current
mean normalization. A fixed flat cylinder is represented exactly on the target;
the free radial coefficients vanish there with all derivatives. No existence,
injectivity, reach or convergence claim is made by this algebraic module.
"""
import numpy as np
from scipy.special import expit
from numpy.polynomial.legendre import legvander,legval,legder
from metric_jacobian import CommonMetricResidual

def flat_step(t):
    t=np.asarray(t,float);u=np.clip(t,1e-12,1-1e-12)
    a=1/(1-u)-1/u;s=expit(a)
    d=s*(1-s)*(1/u**2+1/(1-u)**2)
    dd=s*(1-s)*((1-2*s)*(1/u**2+1/(1-u)**2)**2-2/u**3+2/(1-u)**3)
    inside=(t>0)&(t<1)
    return np.where(t<=0,0.,np.where(t>=1,1.,s)),np.where(inside,d,0.),np.where(inside,dd,0.)

class FlatCollarRadialDensity:
    def __init__(self,period,hard_halfwidth=1.08,coefficients=15):
        self.sigma=2*np.pi/float(period)
        self.z0=float(np.tanh(self.sigma*hard_halfwidth))
        self.z1=.55
        self.count=int(coefficients)
        if not 0<self.z0<self.z1<.65:raise ValueError("The fixed flat collar must precede the free radial transition")
        self.degrees=2*np.arange(self.count)
    @staticmethod
    def cutoff(z,lo,hi):
        a,b,c=flat_step((z*z-lo*lo)/(hi*hi-lo*lo))
        scale=2*z/(hi*hi-lo*lo)
        return a,b*scale,c*scale*scale+b*2/(hi*hi-lo*lo)
    def evaluate(self,z,coeff):
        z=np.asarray(z,float);coeff=np.asarray(coeff,float)
        if coeff.shape!=(self.count,):raise ValueError("Radial coefficient shape")
        mask,mask_z,_=self.cutoff(z,self.z0,self.z1)
        cut,cut_z,_=self.cutoff(z,.65,.85);chi=1-cut;chi_z=-cut_z
        active=abs(z)<.85
        safe=np.where(active,z,0.)
        f=-np.log1p(-safe*safe);fz=2*safe/(1-safe*safe)
        base=-2*np.log(self.sigma)+chi*f
        base_z=chi_z*f+chi*fz
        poly=legvander(z,int(self.degrees[-1]))[:,self.degrees]
        polyd=np.zeros_like(poly)
        for i,k in enumerate(self.degrees[1:],1):
            unit=np.zeros(k+1);unit[-1]=1.
            polyd[:,i]=legval(z,legder(unit))
        design=mask[:,None]*poly
        log_density=base+design@coeff
        derivative=base_z+(mask_z[:,None]*poly+mask[:,None]*polyd)@coeff
        return log_density,derivative,design

def sphere_six(Y):
    Y=np.asarray(Y,float)
    length=np.linalg.norm(Y[:,0],axis=1)
    if not np.isfinite(Y).all() or length.min()<1e-8:raise ArithmeticError("Sphere coordinate normalization is singular")
    q=Y[:,0]/length[:,None]
    alpha=np.einsum("ni,nji->nj",q,Y[:,1:3])
    Q=np.zeros_like(Y);Q[:,0]=q
    Q[:,1:3]=(Y[:,1:3]-alpha[:,:,None]*q[:,None,:])/length[:,None,None]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        v=Y[:,k];projection=v-q*np.einsum("ni,ni->n",q,v)[:,None]
        Q[:,k]=(projection-alpha[:,j-1,None]*Q[:,i]-alpha[:,i-1,None]*Q[:,j])/length[:,None]
        Q[:,k]-=q*np.einsum("ni,ni->n",Q[:,i],Q[:,j])[:,None]
    return Q,length,alpha

def normalized_first_jvp(Y,Q,length,alpha,dY):
    q=Q[:,0];dY=np.asarray(dY,float)
    dl=np.einsum("ni,ni->n",q,dY[:,0])
    dq=(dY[:,0]-q*dl[:,None])/length[:,None]
    out=np.zeros_like(Y);out[:,0]=dq
    for i in (1,2):
        da=np.einsum("ni,ni->n",dq,Y[:,i])+np.einsum("ni,ni->n",q,dY[:,i])
        out[:,i]=(dY[:,i]-dq*alpha[:,i-1,None]-q*da[:,None]-Q[:,i]*dl[:,None])/length[:,None]
    return out

def normalized_first_vjp(Y,Q,length,alpha,load):
    q=Q[:,0];load=np.asarray(load,float)
    qload=load[:,0].copy();rload=np.zeros(len(Y));out=np.zeros_like(Y)
    for i in (1,2):
        a=load[:,i];qa=np.einsum("ni,ni->n",q,a)
        out[:,i]=(a-q*qa[:,None])/length[:,None]
        qload-=(alpha[:,i-1,None]*a+Y[:,i]*qa[:,None])/length[:,None]
        rload-=np.einsum("ni,ni->n",Q[:,i],a)/length
    out[:,0]=(qload-q*np.einsum("ni,ni->n",q,qload)[:,None])/length[:,None]+rload[:,None]*q
    return out

class JointRotationalMetric:
    def __init__(self,physical_six,coordinate_six,radial,coeff,weights=None):
        self.F=np.asarray(physical_six,float);self.Y=np.asarray(coordinate_six,float)
        if self.F.shape!=self.Y.shape:raise ValueError("Physical and coordinate six-jets must use the same true material chart")
        self.radial=radial;self.coeff=np.asarray(coeff,float)
        self.Q,self.length,self.alpha=sphere_six(self.Y)
        self.h,self.hz,self.design=radial.evaluate(self.Q[:,0,1],self.coeff)
        if not np.isfinite(self.h).all() or abs(self.h).max()>60:raise ArithmeticError("Unbounded trial radial metric")
        self.root_density=np.exp(self.h/2)
        target=np.zeros_like(self.F);target[:,0]=self.Q[:,0]
        target[:,1:3]=self.root_density[:,None,None]*self.Q[:,1:3]
        self.target=target
        self.common=CommonMetricResidual(np.stack([self.F,target]),weights=weights)
    def residual(self):return self.common.residual()
    def value(self):return self.common.value()
    def jvp(self,dF,dY,dc):
        dQ=normalized_first_jvp(self.Y,self.Q,self.length,self.alpha,dY)
        dh=self.hz*dQ[:,0,1]+self.design@np.asarray(dc)
        dt=np.zeros_like(self.F);dt[:,0]=dQ[:,0]
        dt[:,1:3]=self.root_density[:,None,None]*(dQ[:,1:3]+.5*dh[:,None,None]*self.Q[:,1:3])
        return self.common.jvp(np.stack([dF,dt]))
    def vjp(self,load):
        pair=self.common.vjp(load)
        lF=pair[0];lt=pair[1]
        lQ=np.zeros_like(self.Y)
        lQ[:,1:3]=self.root_density[:,None,None]*lt[:,1:3]
        lh=.5*np.einsum("nji,nji->n",lt[:,1:3],self.target[:,1:3])
        lQ[:,0,1]+=lh*self.hz
        lY=normalized_first_vjp(self.Y,self.Q,self.length,self.alpha,lQ)
        lc=self.design.T@lh
        return lF,lY,lc
    def diagnostics(self):
        G=self.F[:,1:3]@self.F[:,1:3].swapaxes(1,2)
        H=self.target[:,1:3]@self.target[:,1:3].swapaxes(1,2)
        ev,U=np.linalg.eigh(H)
        if ev.min()<=0:
            error=float("inf")
        else:
            inv=(U/np.sqrt(ev)[:,None,:])@U.swapaxes(1,2)
            error=float(np.max(abs(np.linalg.eigvalsh(inv@G@inv-np.eye(2)))))
        oriented=np.einsum("ni,ni->n",self.Q[:,0],np.cross(self.Q[:,1],self.Q[:,2]))
        return dict(**self.common.diagnostics(),relative_error_to_actual_radial_target=error,
            minimum_sphere_chart_oriented_area=float(oriented.min()),
            minimum_coordinate_normalizer=float(self.length.min()),
            log_density_range=[float(self.h.min()),float(self.h.max())],
            metric_coefficients_frozen=False,global_coordinate_diffeomorphism_not_certified=True)

def audit(physical_six,coordinate_six,radial,coeff,weights,seed=202612071239):
    rng=np.random.default_rng(seed)
    state=JointRotationalMetric(physical_six,coordinate_six,radial,coeff,weights)
    dF=rng.normal(size=state.F.shape)*.03
    dY=rng.normal(size=state.Y.shape)*.02
    dc=rng.normal(size=state.coeff.shape)*.01
    load=rng.normal(size=state.residual().shape)
    j=state.jvp(dF,dY,dc);lf,ly,lc=state.vjp(load)
    left=float(np.sum(load*j));right=float(np.sum(lf*dF)+np.sum(ly*dY)+lc@dc)
    adjoint=abs(left-right)/max(1.,abs(left),abs(right))
    step=2e-6
    plus=JointRotationalMetric(state.F+step*dF,state.Y+step*dY,radial,coeff+step*dc,weights).residual()
    minus=JointRotationalMetric(state.F-step*dF,state.Y-step*dY,radial,coeff-step*dc,weights).residual()
    fd=float(np.linalg.norm((plus-minus)/(2*step)-j)/max(np.linalg.norm(j),1e-30))
    if adjoint>2e-11 or fd>2e-6:raise ArithmeticError(("Joint physical-coordinate-radial chain audit failed",adjoint,fd))
    return dict(adjoint_relative_error=adjoint,centered_derivative_relative_error=fd,
                finite_difference_step=step,actual_nonzero_physical_coordinate_and_radial_directions=True)
