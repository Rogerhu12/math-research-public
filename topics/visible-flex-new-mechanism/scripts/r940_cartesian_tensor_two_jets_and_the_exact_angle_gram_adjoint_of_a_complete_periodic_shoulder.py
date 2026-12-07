"""Shared complete-periodic-shoulder Cartesian two-jets and exact angle-Gram differential.

The tensor coefficients always represent a physical XYZ correction with zero
complete second trace at both ends. The angle-Gram objective uses one fixed
reference weight; its derivative includes the angular-mean projection exactly.
"""
import numpy as np
from scipy.interpolate import BSpline

class TensorBasis:
    def __init__(self,u,theta,L,spans=24,modes=6):
        self.u=np.asarray(u,float);self.theta=np.asarray(theta,float);self.L=float(L)
        self.spans=int(spans);self.modes=int(modes)
        if self.spans<4 or self.modes<1 or self.L<=0:raise ValueError("Invalid complete tensor space")
        self.knots=np.r_[np.zeros(6),np.arange(1,self.spans)/self.spans,np.ones(6)]
        n=len(self.knots)-6;self.free=np.arange(3,n-3)
        spline=BSpline(self.knots,np.eye(n),5)
        self.radial=[spline(self.u,nu=j)[:,self.free]/self.L**j for j in range(3)]
        columns=[np.ones_like(self.theta)];first=[np.zeros_like(self.theta)];second=[np.zeros_like(self.theta)]
        self.angular_labels=[("constant",0)]
        for k in range(1,self.modes+1):
            co=np.cos(k*self.theta);si=np.sin(k*self.theta)
            columns.extend((co,si));first.extend((-k*si,k*co));second.extend((-k*k*co,-k*k*si))
            self.angular_labels.extend((("cos",k),("sin",k)))
        self.angular=[np.column_stack(x) for x in (columns,first,second)]
        self.shape=(len(self.free),1+2*self.modes,3);self.size=int(np.prod(self.shape))
        self.derivatives=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    def eval(self,c):
        C=np.asarray(c,float).reshape(self.shape)
        return np.stack([np.einsum("ui,ijx,tj->utx",self.radial[a],C,self.angular[b],optimize=True)
                         for a,b in self.derivatives],axis=2)
    def transpose(self,loads):
        W=np.asarray(loads,float)
        expected=(len(self.u),len(self.theta),6,3)
        if W.shape!=expected:raise ValueError(("Physical two-jet load shape",W.shape,expected))
        return sum(np.einsum("ui,utx,tj->ijx",self.radial[a],W[:,:,k],self.angular[b],optimize=True)
                   for k,(a,b) in enumerate(self.derivatives))
    def end_trace_error(self):
        n=len(self.knots)-6;spline=BSpline(self.knots,np.eye(n),5)
        return max(float(np.max(abs(spline(np.array([0.,1.]),nu=k)[:,self.free]))) for k in range(3))
    def diagonal_scale(self,reference_radius=1.):
        # A coefficient scale only, not a different norm or a change of field.
        B=self.radial;T=self.angular
        d=(np.sum(B[1]**2,axis=0)[:,None]*np.sum(T[0]**2,axis=0)[None,:]
           +np.sum(B[0]**2,axis=0)[:,None]*np.sum(T[1]**2,axis=0)[None,:]/reference_radius**2)
        return np.repeat((1/np.sqrt(np.maximum(d,1.e-12)))[:,:,None],3,axis=2)

def gram(W):
    T=np.asarray(W)[:,:,1:3]
    return T@T.swapaxes(-1,-2)
def sym3(A):
    return np.stack((A[:,:,0,0],np.sqrt(2)*A[:,:,0,1],A[:,:,1,1]),axis=-1)
def matrix3(v):
    A=np.empty(v.shape[:-1]+(2,2))
    A[:,:,0,0]=v[:,:,0];A[:,:,1,1]=v[:,:,2]
    A[:,:,0,1]=A[:,:,1,0]=v[:,:,1]/np.sqrt(2)
    return A
def projector(A):
    return A-A.mean(axis=1,keepdims=True)
def inverse_sqrt(A):
    d,Q=np.linalg.eigh(A)
    if np.min(d)<=0:raise ArithmeticError("Nonpositive reference material Gram")
    return (Q/np.sqrt(d)[...,None,:])@Q.swapaxes(-1,-2)

class AngleGram:
    def __init__(self,reference,u,L):
        G=gram(reference);mean=G.mean(axis=1)
        self.Q=inverse_sqrt(mean)
        u=np.asarray(u,float);du=np.empty_like(u);du[0]=(u[1]-u[0])/2;du[-1]=(u[-1]-u[-2])/2
        du[1:-1]=(u[2:]-u[:-2])/2
        self.weight=np.sqrt(du*float(L)*2*np.pi/reference.shape[1]*np.sqrt(np.linalg.det(mean)))
        self.reference_mean=mean
    def transform(self,A):
        return self.weight[:,None,None]*sym3(self.Q[:,None]@projector(A)@self.Q[:,None])
    def residual(self,W):
        return self.transform(gram(W))
    def field_forward(self,W,dW):
        T=W[:,:,1:3];dT=dW[:,:,1:3]
        return self.transform(dT@T.swapaxes(-1,-2)+T@dT.swapaxes(-1,-2))
    def field_adjoint(self,W,v):
        H=matrix3(v*self.weight[:,None,None])
        A=projector(self.Q[:,None]@H@self.Q[:,None])
        loads=np.zeros_like(W)
        loads[:,:,1:3]=2*np.einsum("utij,utjx->utix",A,W[:,:,1:3])
        return loads
    def diagnose(self,W):
        G=gram(W);mean=G.mean(axis=1)
        Q=inverse_sqrt(mean);error=Q[:,None]@G@Q[:,None]-np.eye(2)
        ev=np.linalg.eigvalsh(error);raw=self.residual(W)
        return dict(relative_angle_metric_peak=float(np.max(abs(ev))),
                    relative_angle_metric_rms=float(np.sqrt(np.mean(ev*ev))),
                    fixed_reference_objective=float(.5*np.sum(raw*raw)),
                    minimum_actual_gram_eigenvalue=float(np.linalg.eigvalsh(G).min()))

def derivative_check(basis,objective,W,seed=917263):
    rng=np.random.default_rng(seed)
    c=rng.normal(size=basis.shape);c/=np.linalg.norm(c)
    dW=basis.eval(c);v=rng.normal(size=objective.residual(W).shape)
    a=float(np.sum(objective.field_forward(W,dW)*v))
    b=float(np.sum(c*basis.transpose(objective.field_adjoint(W,v))))
    lengths=[]
    for h in (1.e-3,1.e-4,1.e-5):
        finite=(objective.residual(W+h*dW)-objective.residual(W-h*dW))/(2*h)
        exact=objective.field_forward(W,dW)
        lengths.append(dict(step=h,maximum_error=float(np.max(abs(finite-exact))),
                            normalized_error=float(np.linalg.norm(finite-exact)/max(1.,np.linalg.norm(exact)))))
    loads=rng.normal(size=W.shape)
    left=float(np.sum(basis.eval(c)*loads));right=float(np.sum(c*basis.transpose(loads)))
    return dict(zero_complete_end_trace=basis.end_trace_error(),
                full_two_jet_transpose_error=abs(left-right)/max(1.,abs(left),abs(right)),
                angle_gram_transpose_error=abs(a-b)/max(1.,abs(a),abs(b)),centered_differentials=lengths)
