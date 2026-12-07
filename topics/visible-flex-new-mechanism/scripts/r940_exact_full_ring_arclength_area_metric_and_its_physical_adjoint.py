"""Canonical arclength-area ring residual with exact discrete derivatives.

Input is the actual physical six-jet in common (s,v) material coordinates,
not independently normalized tangent charts. Every group is a complete
equally spaced periodic ring. Poles require their regular hard charts.
Quadrature is a fixed periodic trapezoidal rule; any final continuous
statement must additionally certify/refine the true angular integrals.
"""
import numpy as np
from joint_log_metric import BinaryLogMetric

def prefix(x,ds):
    return ds*(np.cumsum(x,axis=1)-.5*x-.5*x[:,0,None])
def prefix_transpose(y,ds):
    z=ds*(np.flip(np.cumsum(np.flip(y,axis=1),axis=1),axis=1)-.5*y)
    z[:,0]-=.5*ds*np.sum(y,axis=1)
    return z

class CanonicalRingMetric:
    def __init__(self,F,period,weights=None):
        F=np.asarray(F,float)
        if F.ndim!=4 or F.shape[-2:]!=(6,3):
            raise ValueError("Expected complete material rings with true six-jets")
        self.F=F;self.nr,self.na=F.shape[:2];self.ds=float(period)/self.na
        self.U=F[:,:,1];self.V=F[:,:,2];self.W=F[:,:,4]
        self.h=np.linalg.norm(self.U,axis=-1)
        if self.h.min()<=0:raise ArithmeticError("A regular ring contains a singular pole")
        self.T=self.U/self.h[...,None]
        self.a=np.sum(self.T*self.V,axis=-1)
        bsq=np.sum(self.V*self.V,axis=-1)-self.a*self.a
        if bsq.min()<=0:raise ArithmeticError("The actual material immersion has collapsed")
        self.b=np.sqrt(bsq);self.hv=np.sum(self.T*self.W,axis=-1)
        self.ell=prefix(self.h,self.ds);self.ellv=prefix(self.hv,self.ds)
        self.C=self.ds*np.sum(self.h,axis=1,keepdims=True)
        self.Cv=self.ds*np.sum(self.hv,axis=1,keepdims=True)
        self.average_b=self.ds*np.sum(self.h*self.b,axis=1,keepdims=True)/self.C
        self.angle_shear=self.ellv-self.ell*self.Cv/self.C
        self.delta=self.a-self.angle_shear
        # A v-dependent angular origin is a legitimate gauge. It is chosen
        # by the true arclength mean, and vanishes on the symmetric hard cores.
        self.phase=self.ds*np.sum(self.h*self.delta,axis=1,keepdims=True)/self.C
        self.p=(self.delta-self.phase)/self.average_b
        self.r=self.b/self.average_b
        n=self.nr*self.na
        virtual=np.zeros((2,n,6,3))
        virtual[:,:,1,0]=1.
        virtual[0,:,2,0]=self.p.ravel();virtual[0,:,2,1]=self.r.ravel()
        virtual[1,:,2,1]=1.
        self.common=BinaryLogMetric(virtual,None if weights is None else np.asarray(weights).ravel())
    def residual(self):return self.common.residual()
    def value(self):return self.common.value()
    def pr_jvp(self,dF):
        dF=np.asarray(dF,float)
        dU=dF[:,:,1];dV=dF[:,:,2];dW=dF[:,:,4]
        dh=np.sum(self.T*dU,axis=-1)
        dT=(dU-self.T*dh[...,None])/self.h[...,None]
        da=np.sum(dT*self.V+self.T*dV,axis=-1)
        db=(np.sum(self.V*dV,axis=-1)-self.a*da)/self.b
        dhv=np.sum(dT*self.W+self.T*dW,axis=-1)
        dC=self.ds*np.sum(dh,axis=1,keepdims=True)
        dCv=self.ds*np.sum(dhv,axis=1,keepdims=True)
        dB=(self.ds*np.sum(dh*self.b+self.h*db,axis=1,keepdims=True)-self.average_b*dC)/self.C
        dell=prefix(dh,self.ds);dellv=prefix(dhv,self.ds)
        dbar=dellv-dell*self.Cv/self.C-self.ell*(dCv-self.Cv*dC/self.C)/self.C
        dd=da-dbar
        dphase=(self.ds*np.sum(dh*self.delta+self.h*dd,axis=1,keepdims=True)-self.phase*dC)/self.C
        dp=(dd-dphase-self.p*dB)/self.average_b
        dr=(db-self.r*dB)/self.average_b
        return dp,dr
    def pr_vjp(self,lp,lr):
        lp=np.asarray(lp).reshape(self.p.shape);lr=np.asarray(lr).reshape(self.r.shape)
        ld=lp/self.average_b
        lphase=-np.sum(lp/self.average_b,axis=1,keepdims=True)
        lb=lr/self.average_b
        lB=-np.sum((lp*self.p+lr*self.r)/self.average_b,axis=1,keepdims=True)
        lh=lphase*self.ds*self.delta/self.C+lB*self.ds*self.b/self.C
        ld=ld+lphase*self.ds*self.h/self.C
        lb=lb+lB*self.ds*self.h/self.C
        lC=-lphase*self.phase/self.C-lB*self.average_b/self.C
        la=ld.copy();lbar=-ld
        lellv=lbar
        lell=-lbar*self.Cv/self.C
        lCv=-np.sum(lbar*self.ell/self.C,axis=1,keepdims=True)
        lC=lC+np.sum(lbar*self.ell*self.Cv/(self.C*self.C),axis=1,keepdims=True)
        lh=lh+prefix_transpose(lell,self.ds)+self.ds*lC
        lhv=prefix_transpose(lellv,self.ds)+self.ds*lCv
        lv=lb[...,None]*self.V/self.b[...,None]
        la=la-lb*self.a/self.b
        lt=la[...,None]*self.V+lhv[...,None]*self.W
        lv=lv+la[...,None]*self.T
        lw=lhv[...,None]*self.T
        lu=(lt-self.T*np.sum(self.T*lt,axis=-1)[...,None])/self.h[...,None]+lh[...,None]*self.T
        out=np.zeros_like(self.F)
        out[:,:,1]=lu;out[:,:,2]=lv;out[:,:,4]=lw
        return out
    def jvp(self,dF):
        dp,dr=self.pr_jvp(dF)
        dvirtual=np.zeros_like(self.common.W)
        dvirtual[0,:,2,0]=dp.ravel();dvirtual[0,:,2,1]=dr.ravel()
        return self.common.jvp(dvirtual)
    def vjp(self,load):
        v=self.common.vjp(load)
        return self.pr_vjp(v[0,:,2,0],v[0,:,2,1])
    def diagnostics(self):
        d=self.common.diagnostics()
        d.update(maximum_dimensionless_shear=float(abs(self.p).max()),
            normal_spacing_ratio_range=[float(self.r.min()),float(self.r.max())],
            circumference_range=[float(self.C.min()),float(self.C.max())],
            arclength_mean_phase_range=[float(self.phase.min()),float(self.phase.max())],
            actual_material_rings=self.nr,angular_samples=self.na,
            continuous_angular_quadrature_certified=False,
            scope="Full two-ended log spectrum of the canonical arclength-area metric for the actual common-chart physical ring jets. Periodic quadrature and the angular-origin gauge are differentiated.")
        return d

def audit(F,period,weights=None,seed=202612071533):
    rng=np.random.default_rng(seed);state=CanonicalRingMetric(F,period,weights)
    dF=rng.normal(size=F.shape)*.02
    load=rng.normal(size=state.residual().shape)
    left=float(np.sum(load*state.jvp(dF)));right=float(np.sum(state.vjp(load)*dF))
    adj=abs(left-right)/max(1.,abs(left),abs(right))
    differences=[]
    for step in (2e-6,1e-6,5e-7):
        fd=(CanonicalRingMetric(F+step*dF,period,weights).residual()-CanonicalRingMetric(F-step*dF,period,weights).residual())/(2*step)
        differences.append(dict(step=step,relative_error=float(np.linalg.norm(fd-state.jvp(dF))/max(np.linalg.norm(state.jvp(dF)),1e-30))))
    if adj>2e-9 or min(x["relative_error"] for x in differences)>5e-6:
        raise ArithmeticError(("Canonical full-ring metric derivative audit failed",adj,differences))
    return dict(adjoint_relative_error=adj,centered_derivatives=differences,
                complete_rings_and_mean_phase_differentiated=True)
