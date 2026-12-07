"""Exact residual, JVP and VJP for a current time-common two-dimensional metric.

The current mean metric is differentiated. No reference frame, reference area,
radial metric or angular isometry is imposed. The residual is identically zero
exactly when all actual metrics agree. This module does not certify a solution.
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr


def symmetric_coordinates(A):
    return np.stack([A[...,0,0], A[...,1,1],
                     np.sqrt(2.)*(A[...,0,1]+A[...,1,0])/2], axis=-1)


def symmetric_load(v):
    v=np.asarray(v,float)
    A=np.zeros(v.shape[:-1]+(2,2))
    A[...,0,0]=v[...,0]; A[...,1,1]=v[...,1]
    A[...,0,1]=A[...,1,0]=v[...,2]/np.sqrt(2.)
    return A


class CommonMetricResidual:
    def __init__(self,W,average_axis=0,weights=None):
        W=np.asarray(W,float)
        if W.shape[-2:]!=(6,3):raise ValueError("Expected true physical six-jets")
        self.axis=int(average_axis)
        if not 0<=self.axis<W.ndim-2:raise ValueError("The average axis must be a parameter axis")
        self.original_shape=W.shape
        self.W=np.moveaxis(W,self.axis,0)
        self.T=self.W[...,1:3,:]
        self.G=self.T@np.swapaxes(self.T,-1,-2)
        self.nt=self.G.shape[0]
        if self.nt<2:raise ValueError("A common-metric residual requires at least two actual times")
        self.M=self.G.mean(axis=0)
        self.e,self.U=np.linalg.eigh(self.M)
        if not np.isfinite(self.e).all() or np.min(self.e)<=0:
            raise ArithmeticError("The actual current mean metric is not positive definite")
        root=np.sqrt(self.e)
        self.Q=(self.U/root[...,None,:])@np.swapaxes(self.U,-1,-2)
        # Includes the repeated-eigenvalue derivative without a cancellation branch.
        self.divided=-1/(root[..., :,None]*root[...,None,:]*
                          (root[..., :,None]+root[...,None,:]))
        spatial=self.G.shape[1:-2]
        if weights is None:
            weight=np.ones(spatial,float)
        else:
            weight=np.asarray(weights,float)
            if weight.shape!=spatial:raise ValueError(("Incorrect fixed material weights",weight.shape,spatial))
            if not np.isfinite(weight).all() or np.any(weight<0):
                raise ValueError("Material weights must be finite and nonnegative")
        if weight.sum()<=0:raise ValueError("Material weights have zero total")
        self.sqrt_weight=np.sqrt(weight/(self.nt*weight.sum()))
        self.B=self.Q@self.G@self.Q-np.eye(2)
        self._residual=self.sqrt_weight[...,None]*symmetric_coordinates(self.B)

    def inverse_sqrt_derivative(self,E):
        E=np.asarray(E,float)
        local=np.swapaxes(self.U,-1,-2)@E@self.U
        return self.U@(self.divided*local)@np.swapaxes(self.U,-1,-2)

    def residual(self):
        return np.moveaxis(self._residual,0,self.axis)

    def value(self):
        return .5*float(np.sum(self._residual**2))

    def jvp(self,dW):
        dW=np.asarray(dW,float)
        if dW.shape!=self.original_shape:raise ValueError(("Incorrect actual variation shape",dW.shape))
        dT=np.moveaxis(dW,self.axis,0)[...,1:3,:]
        dG=dT@np.swapaxes(self.T,-1,-2)+self.T@np.swapaxes(dT,-1,-2)
        dQ=self.inverse_sqrt_derivative(dG.mean(axis=0))
        dB=dQ@self.G@self.Q+self.Q@dG@self.Q+self.Q@self.G@dQ
        return np.moveaxis(self.sqrt_weight[...,None]*symmetric_coordinates(dB),0,self.axis)

    def vjp(self,residual_load):
        residual_load=np.asarray(residual_load,float)
        if residual_load.shape!=self.residual().shape:
            raise ValueError(("Incorrect residual load shape",residual_load.shape))
        V=np.moveaxis(residual_load,self.axis,0)
        A=self.sqrt_weight[...,None,None]*symmetric_load(V)
        direct=self.Q@A@self.Q
        qload=np.sum(self.G@self.Q@A+A@self.Q@self.G,axis=0)
        shared=self.inverse_sqrt_derivative(qload)/self.nt
        H=direct+shared
        out=np.zeros_like(self.W)
        out[...,1:3,:]=2*(H@self.T)
        return np.moveaxis(out,0,self.axis)

    def gradient(self):
        return self.vjp(self.residual())

    def diagnostics(self):
        ev=np.linalg.eigvalsh(self.B)
        return dict(objective=self.value(),
                    maximum_relative_gram_error=float(np.max(abs(ev))),
                    relative_gram_rms=float(np.sqrt(np.mean(ev**2))),
                    minimum_mean_gram_eigenvalue=float(np.min(self.e)),
                    averaged_samples=self.nt,
                    fixed_metric_selected=False,
                    scope="Current mean is differentiated and remains variable until explicitly frozen.")

    def linear_operator(self,parameter_forward,parameter_transpose,nvariables):
        rshape=self.residual().shape
        def matvec(x):
            return self.jvp(parameter_forward(np.asarray(x,float).ravel())).ravel()
        def rmatvec(y):
            return np.asarray(parameter_transpose(self.vjp(np.asarray(y,float).reshape(rshape))),float).ravel()
        return LinearOperator((int(np.prod(rshape)),int(nvariables)),
                              matvec=matvec,rmatvec=rmatvec,dtype=np.dtype(float))


def gauss_newton_direction(state,parameter_forward,parameter_transpose,nvariables,
                           damping=.001,maxiter=80,tolerance=1.e-7):
    if damping<0:raise ValueError("Negative trust regularization")
    J=state.linear_operator(parameter_forward,parameter_transpose,nvariables)
    residual=state.residual().ravel()
    ans=lsmr(J,-residual,damp=float(damping),atol=float(tolerance),
             btol=float(tolerance),maxiter=int(maxiter))
    step=ans[0]
    predicted=residual+J.matvec(step)
    report=dict(stop_code=int(ans[1]),iterations=int(ans[2]),
                reported_residual_norm=float(ans[3]),
                reported_normal_residual_norm=float(ans[4]),
                estimated_operator_norm=float(ans[5]),estimated_condition=float(ans[6]),
                step_norm=float(np.linalg.norm(step)),damping=float(damping),
                initial_squared_residual=float(residual@residual),
                linearized_squared_residual=float(predicted@predicted),
                scope="One actual matrix-free Gauss-Newton direction. Geometry and nonlinear residual require separate evaluation.")
    return step,report
