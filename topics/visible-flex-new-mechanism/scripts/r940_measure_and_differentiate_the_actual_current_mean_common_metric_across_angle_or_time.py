"""A scale-invariant current-mean common-Gram objective with its complete derivative.

The averaging axis may be the full material angle (for a globally radial target)
or time (for a general fixed common metric on material coordinates). The metric
mean is differentiated. No initial metric or initial area density enters the norm.
"""
import numpy as np

def actual_gram(W):
    T=np.asarray(W)[...,1:3,:]
    return T@np.swapaxes(T,-1,-2)

def inverse_square_root(M):
    e,V=np.linalg.eigh(M)
    if e.min()<=0:raise ArithmeticError("The current mean Gram is not positive definite")
    return (V/np.sqrt(e)[...,None,:])@np.swapaxes(V,-1,-2)

class CurrentMeanCommonGram:
    def __init__(self,average_axis,weights=None,fourth_weight=.4):
        self.axis=int(average_axis)
        self.weights=None if weights is None else np.asarray(weights,float)
        self.alpha=float(fourth_weight)
        if self.alpha<0:raise ValueError("The fourth-power weight must be nonnegative")

    def value_and_loads(self,W,diagnostics=False):
        W=np.asarray(W,float)
        if W.shape[-2:]!=(6,3):raise ValueError(("Expected physical complete six-jets",W.shape))
        if not(0<=self.axis<W.ndim-2):raise ValueError("Average one parameter axis, not a jet or XYZ axis")
        T=W[...,1:3,:];G=actual_gram(W)
        M=G.mean(axis=self.axis);Q=inverse_square_root(M)
        q=np.expand_dims(Q,self.axis)
        B=q@G@q-np.eye(2)
        B2=B@B;B3=B2@B;B4=B2@B2
        trace=lambda A:np.trace(A,axis1=-2,axis2=-1)
        per_point=.5*trace(B2)+self.alpha*.25*trace(B4)
        point_mean=per_point.mean(axis=self.axis)
        if self.weights is None:
            weights=np.ones_like(point_mean)/point_mean.size
        else:
            if self.weights.shape!=point_mean.shape:
                raise ValueError(("Material quadrature shape differs",self.weights.shape,point_mean.shape))
            if np.any(self.weights<0) or self.weights.sum()<=0:
                raise ValueError("Use fixed nonnegative nonzero material weights")
            weights=self.weights/self.weights.sum()
        value=float(np.sum(weights*point_mean))
        direct=B+self.alpha*B3
        common=(B2+B+self.alpha*(B4+B3)).mean(axis=self.axis)
        H=q@(direct-np.expand_dims(common,self.axis))@q
        wt=np.expand_dims(weights,self.axis)
        loads=np.zeros_like(W)
        loads[...,1:3,:]=(2*wt/W.shape[self.axis])[...,None,None]*(H@T)
        if not diagnostics:return value,loads
        ev=np.linalg.eigvalsh(B)
        stats=dict(objective=value,maximum_relative_gram_error=float(np.max(abs(ev))),
                   relative_gram_rms=float(np.sqrt(np.mean(ev*ev))),
                   minimum_actual_gram_eigenvalue=float(np.linalg.eigvalsh(G).min()),
                   minimum_mean_gram_eigenvalue=float(np.linalg.eigvalsh(M).min()),
                   average_axis=self.axis,averaged_samples=W.shape[self.axis],
                   fourth_power_weight=self.alpha,
                   scope="The current common metric is still a variable mean until explicitly frozen.")
        return value,loads,stats

def physical_directional_check(objective,W,directions):
    value,load=objective.value_and_loads(W)
    out=[]
    for index,dW in enumerate(directions):
        exact=float(np.sum(load*dW))
        for h in (1.e-3,1.e-4,1.e-5,1.e-6):
            plus=objective.value_and_loads(W+h*dW)[0]
            minus=objective.value_and_loads(W-h*dW)[0]
            fd=(plus-minus)/(2*h)
            out.append(dict(direction=index,step=h,finite_difference=float(fd),adjoint=exact,
                            absolute_error=float(abs(fd-exact)),
                            relative_error=float(abs(fd-exact)/max(1.e-12,abs(fd),abs(exact)))))
    return dict(objective=value,checks=out)
