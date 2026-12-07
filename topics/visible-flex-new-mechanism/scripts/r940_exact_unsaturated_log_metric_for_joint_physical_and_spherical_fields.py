"""Unbounded exact SPD log residual for a true physical and target metric pair.

This kernel has zero residual exactly when the two Gram matrices agree. It
differentiates the target inverse square root and the matrix logarithm,
including repeated eigenvalues. It is a construction residual, not a claim
that an unfrozen radial density is already the fixed target of the problem.
"""
import numpy as np
from metric_jacobian import symmetric_coordinates,symmetric_load
from joint_rotational_metric import JointRotationalMetric as BaseJointMetric

class BinaryLogMetric:
    def __init__(self,W,weights=None):
        W=np.asarray(W,float)
        if W.ndim!=4 or W.shape[0]!=2 or W.shape[-2:]!=(6,3):
            raise ValueError("Expected one physical/target pair of actual six-jets")
        self.W=W;self.T=W[:,:,1:3];self.G=self.T[0]@self.T[0].swapaxes(1,2)
        self.H=self.T[1]@self.T[1].swapaxes(1,2)
        self.he,self.hu=np.linalg.eigh(self.H)
        if not np.isfinite(self.he).all() or self.he.min()<=0:
            raise ArithmeticError("Target Gram matrix is not positive definite")
        hr=np.sqrt(self.he)
        self.S=(self.hu/hr[:,None,:])@self.hu.swapaxes(1,2)
        self.hdiv=-1/(hr[:,:,None]*hr[:,None,:]*(hr[:,:,None]+hr[:,None,:]))
        C=self.S@self.G@self.S;self.C=(C+C.swapaxes(1,2))/2
        self.ce,self.cu=np.linalg.eigh(self.C)
        if not np.isfinite(self.ce).all() or self.ce.min()<=0:
            raise ArithmeticError("Relative physical Gram matrix is not positive definite")
        self.loge=np.log(self.ce)
        self.R=(self.cu*self.loge[:,None,:])@self.cu.swapaxes(1,2)
        first=self.ce[:,:,None];second=self.ce[:,None,:]
        mid=(first+second)/2;diff=first-second
        x=diff/(2*mid)
        close=abs(x)<1e-4
        # atanh(x)/x = 1+x^2/3+x^4/5+...; at x=0 the derivative is 1/mid.
        near=(1+x*x/3+x**4/5+x**6/7)/mid
        far=np.divide(self.loge[:,:,None]-self.loge[:,None,:],diff,
                      out=np.zeros_like(diff),where=~close)
        self.cdiv=np.where(close,near,far)
        weight=np.ones(len(self.G)) if weights is None else np.asarray(weights,float)
        if weight.shape!=(len(self.G),) or not np.isfinite(weight).all() or weight.min()<0 or weight.sum()<=0:
            raise ValueError("Invalid fixed material quadrature")
        self.sqrt_weight=np.sqrt(weight/weight.sum())
        self._residual=self.sqrt_weight[:,None]*symmetric_coordinates(self.R)
    def ds(self,E):
        local=self.hu.swapaxes(1,2)@E@self.hu
        return self.hu@(self.hdiv*local)@self.hu.swapaxes(1,2)
    def dlog(self,E):
        local=self.cu.swapaxes(1,2)@E@self.cu
        return self.cu@(self.cdiv*local)@self.cu.swapaxes(1,2)
    def residual(self):return self._residual
    def value(self):return .5*float(np.sum(self._residual**2))
    def jvp(self,dW):
        dW=np.asarray(dW,float)
        if dW.shape!=self.W.shape:raise ValueError("Incorrect physical/target variation")
        dT=dW[:,:,1:3]
        dG=dT[0]@self.T[0].swapaxes(1,2)+self.T[0]@dT[0].swapaxes(1,2)
        dH=dT[1]@self.T[1].swapaxes(1,2)+self.T[1]@dT[1].swapaxes(1,2)
        dS=self.ds(dH)
        dC=dS@self.G@self.S+self.S@dG@self.S+self.S@self.G@dS
        return self.sqrt_weight[:,None]*symmetric_coordinates(self.dlog(dC))
    def vjp(self,load):
        load=np.asarray(load,float)
        if load.shape!=self._residual.shape:raise ValueError("Incorrect log residual load")
        L=self.dlog(self.sqrt_weight[:,None,None]*symmetric_load(load))
        LG=self.S@L@self.S
        LS=self.G@self.S@L+L@self.S@self.G
        LH=self.ds(LS)
        out=np.zeros_like(self.W)
        out[0,:,1:3]=2*LG@self.T[0]
        out[1,:,1:3]=2*LH@self.T[1]
        return out
    def diagnostics(self):
        return dict(objective=self.value(),maximum_absolute_log_eigenvalue=float(abs(self.loge).max()),
            log_gram_rms=float(np.sqrt(np.mean(self.loge**2))),
            maximum_relative_gram_error=float(abs(self.ce-1).max()),
            minimum_relative_gram_eigenvalue=float(self.ce.min()),
            maximum_relative_gram_eigenvalue=float(self.ce.max()),
            minimum_target_gram_eigenvalue=float(self.he.min()),
            fixed_metric_selected=False,
            scope="Exact unsaturated log(H^-1/2 G H^-1/2); all target and physical derivatives are included.")

class JointRotationalMetric(BaseJointMetric):
    def __init__(self,physical_six,coordinate_six,radial,coeff,weights=None):
        super().__init__(physical_six,coordinate_six,radial,coeff,weights)
        self.common=BinaryLogMetric(np.stack([self.F,self.target]),weights)

def audit(physical_six,coordinate_six,radial,coeff,weights,seed=202612071337):
    rng=np.random.default_rng(seed)
    state=JointRotationalMetric(physical_six,coordinate_six,radial,coeff,weights)
    dF=rng.normal(size=state.F.shape)*.03
    dY=rng.normal(size=state.Y.shape)*.02
    dc=rng.normal(size=state.coeff.shape)*.01
    load=rng.normal(size=state.residual().shape)
    j=state.jvp(dF,dY,dc);lf,ly,lc=state.vjp(load)
    left=float(np.sum(load*j));right=float(np.sum(lf*dF)+np.sum(ly*dY)+lc@dc)
    adjoint=abs(left-right)/max(1.,abs(left),abs(right))
    differences=[]
    for step in (2e-6,1e-6,5e-7):
        plus=JointRotationalMetric(state.F+step*dF,state.Y+step*dY,radial,coeff+step*dc,weights).residual()
        minus=JointRotationalMetric(state.F-step*dF,state.Y-step*dY,radial,coeff-step*dc,weights).residual()
        fd=float(np.linalg.norm((plus-minus)/(2*step)-j)/max(np.linalg.norm(j),1e-30))
        differences.append(dict(step=step,relative_error=fd))
    if adjoint>2e-9 or min(x["relative_error"] for x in differences)>5e-6:
        raise ArithmeticError(("Unsaturated joint log metric chain audit failed",adjoint,differences))
    # An actual repeated-eigenvalue point is part of the same audit, not a
    # special numerical perturbation that avoids the spectral collision.
    pair=np.zeros((2,3,6,3));pair[:,:,1,0]=1;pair[:,:,2,1]=1
    repeat=BinaryLogMetric(pair)
    variation=rng.normal(size=pair.shape)*.02
    test=rng.normal(size=repeat.residual().shape)
    rleft=float(np.sum(test*repeat.jvp(variation)))
    rright=float(np.sum(repeat.vjp(test)*variation))
    rerror=abs(rleft-rright)/max(1.,abs(rleft),abs(rright))
    step=1e-6
    repeatfd=float(np.linalg.norm((BinaryLogMetric(pair+step*variation).residual()-BinaryLogMetric(pair-step*variation).residual())/(2*step)-repeat.jvp(variation))/np.linalg.norm(repeat.jvp(variation)))
    if rerror>2e-11 or repeatfd>2e-6:raise ArithmeticError(("Repeated log eigenvalue audit",rerror,repeatfd))
    return dict(adjoint_relative_error=adjoint,centered_derivatives=differences,
        repeated_eigenvalue_adjoint_error=rerror,repeated_eigenvalue_centered_derivative_error=repeatfd,
        actual_nonzero_physical_coordinate_and_radial_directions=True)
