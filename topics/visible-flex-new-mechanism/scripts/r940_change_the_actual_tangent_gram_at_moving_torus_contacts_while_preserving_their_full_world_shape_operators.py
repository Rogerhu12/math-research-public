"""Compact C4 ambient charts for independent finite tangent-Gram changes.
At every selected center XYZ, outward normal and the full physical Weingarten
bilinear form in a fixed orthonormal world tangent frame are preserved.
"""
import numpy as np

def frame(W):
    T=W[:,1:3]
    n=np.cross(T[:,1],T[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]
    a=T[:,0]/np.linalg.norm(T[:,0],axis=1)[:,None]
    b=np.cross(n,a)
    U=np.stack((a,b),axis=2)
    sig=np.linalg.inv(T@U)
    II=np.einsum('pid,pd->pi',W[:,3:6],n)[:,[0,1,1,2]].reshape(-1,2,2)
    return n,U,sig@II@sig.swapaxes(1,2)

def radii(center,maximum=.92,fraction=.44,power=8):
    dist=np.linalg.norm(center[:,None,:]-center[None,:,:],axis=2)
    np.fill_diagonal(dist,np.inf)
    if np.any(dist<=0):raise ArithmeticError('two required contact centers coincide')
    return (maximum**(-power)+np.sum((fraction*dist)**(-power),axis=1))**(-1/power)

def parameters(W,e,delta=None):
    n,U,S=frame(W)
    E=e[:,[0,1,1,2]].reshape(-1,2,2)
    beta=np.trace(E,axis1=1,axis2=2)+e[:,3]
    angle=e[:,4] if e.shape[1]==5 else np.zeros(len(e))
    co,si=np.cos(angle),np.sin(angle)
    R=np.stack((co,-si,si,co),axis=1).reshape(-1,2,2)
    A=R@(np.eye(2)+E)
    if np.linalg.det(A).min()<=0:raise ValueError('center tangent transform reversed')
    if delta is None:
        Q=A.swapaxes(1,2)@S@A-(1+beta)[:,None,None]*S
        tangent=A-np.eye(2)
    else:
        Z=delta[:,[0,1,1,2]].reshape(-1,2,2)
        db=np.trace(Z,axis1=1,axis2=2)+delta[:,3]
        dangle=delta[:,4] if delta.shape[1]==5 else np.zeros(len(e))
        J=np.array([[0.,-1.],[1.,0.]])
        tangent=R@Z+dangle[:,None,None]*(J@A)
        k=tangent.swapaxes(1,2)@S@A
        Q=k+k.swapaxes(1,2)-db[:,None,None]*S
        beta=db
    L=U@tangent@U.swapaxes(1,2)+beta[:,None,None]*(n[:,:,None]*n[:,None,:])
    return n,L,U@Q@U.swapaxes(1,2),S

class ContactMap:
    def __init__(self,anchor,control,radius=None):
        self.anchor=anchor
        self.control=np.asarray(control)
        self.radius=radii(anchor[:,0]) if radius is None else np.array(radius)
        self.n,self.B,self.Q,self.S=parameters(anchor,control)
        centers=anchor[:,0]
        if len(centers)>1:
            distance=np.linalg.norm(centers[:,None,:]-centers[None,:,:],axis=-1)
            np.fill_diagonal(distance,np.inf)
            if not np.all(self.radius[:,None]+self.radius[None,:]<distance):
                raise ArithmeticError('disjoint material balls required')
    def norms(self):
        a=np.linalg.norm(self.B,ord=2,axis=(1,2));q=np.linalg.norm(self.Q,ord=2,axis=(1,2))
        return dict(ambient_lipschitz=float(np.max(1.25*a+self.radius*q)),
                    ambient_hessian=float(np.max(14.2*a/self.radius+10.2*q)))
    def apply(self,W,direction=None):
        """Complete nonlinear six jet, or its exact coefficient JVP."""
        if direction is None:
            out=W.copy();B,Q=self.B,self.Q
        else:
            out=np.zeros_like(W);_,B,Q,_=parameters(self.anchor,self.control,np.asarray(direction))
        for j,(center,r) in enumerate(zip(self.anchor[:,0],self.radius)):
            ux=W[:,0]-center
            s=np.sum(ux**2,axis=1)/r**2
            mask=s<1
            if not np.any(mask):continue
            w=ux[mask];z=s[mask];y=W[mask];n=self.n[j]
            chi=(1-z)**5;first=-5*(1-z)**4;second=20*(1-z)**3
            qw=w@Q[j].T
            b=w@B[j].T+.5*np.sum(w*qw,axis=1)[:,None]*n
            def ad(a):
                return a@B[j].T+np.sum(a*qw,axis=1)[:,None]*n
            def sd(a):
                return 2*np.sum(w*a,axis=1)/r**2
            def derivative(a):
                return chi[:,None]*ad(a)+(first*sd(a))[:,None]*b
            def hessian(a,v):
                sa,sv=sd(a),sd(v)
                av=np.einsum('pd,df,pf->p',a,Q[j],v)
                ff=(first*(2*np.sum(a*v,axis=1)/r**2)+second*sa*sv)[:,None]*b
                return chi[:,None]*av[:,None]*n+(first*sa)[:,None]*ad(v)+(first*sv)[:,None]*ad(a)+ff
            inc=[chi[:,None]*b,derivative(y[:,1]),derivative(y[:,2])]
            for k,(i,l) in enumerate(((1,1),(1,2),(2,2))):
                inc.append(derivative(y[:,3+k])+hessian(y[:,i],y[:,l]))
            out[mask]+=np.stack(inc,axis=1)
        return out

def inspect_centers(W,control):
    f=ContactMap(W,control);Y=f.apply(W)
    n,U,S=frame(W);m,V,P=frame(Y)
    B0=U@S@U.swapaxes(1,2);B1=V@P@V.swapaxes(1,2)
    t0=W[:,1:3];t1=Y[:,1:3]
    return dict(position=float(np.max(abs(W[:,0]-Y[:,0]))),normal=float(np.max(abs(n-m))),
        full_world_shape=float(np.max(abs(B0-B1))),changed_gram=float(np.max(abs(t1@t1.swapaxes(1,2)-t0@t0.swapaxes(1,2)))),
        minimum_separation_radius=float(min(f.radius)),**f.norms())
