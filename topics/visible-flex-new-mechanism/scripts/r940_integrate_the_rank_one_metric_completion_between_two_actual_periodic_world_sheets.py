"""Use a whole scalar material field to mix two noncongruent periodic physical sheets."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg


class SheetBlend:
    def __init__(self,shape):
        self.shape=shape
        self.k=2j*np.pi*np.fft.fftfreq(shape[0],1/shape[0])[:,None]
        self.l=2j*np.pi*np.fft.fftfreq(shape[1],1/shape[1])[None,:]
        self.sq=abs(self.k)**2+abs(self.l)**2

    def grad(self,x):
        z=np.fft.fft2(x)
        return np.stack([np.fft.ifft2(f*z).real for f in (self.k,self.l)],axis=-1)

    def negdiv(self,v):
        return -np.fft.ifft2(self.k*np.fft.fft2(v[:,:,0])+self.l*np.fft.fft2(v[:,:,1])).real

    def integrate(self,weights,amplitude,distance,want):
        sh=self.shape;weights=weights.reshape(sh);a=amplitude.reshape(sh);d=distance.reshape(sh)
        u=want.reshape(*sh,2);size=int(np.prod(sh))
        mass=8.*weights;d2=weights*d*d;reg=.0015*max(.001,float(d2.mean()))
        def mat(y):
            z=y.reshape(sh)
            high=np.fft.ifft2(self.sq**2*np.fft.fft2(z)).real
            return (mass*z+self.negdiv(d2[:,:,None]*self.grad(z))+reg*high).ravel()
        rhs=(mass*a+self.negdiv((weights*d)[:,:,None]*u)).ravel()
        pre=1./(mass.mean()+d2.mean()*self.sq+reg*self.sq**2)
        M=LinearOperator((size,size),matvec=lambda x:np.fft.ifft2(pre*np.fft.fft2(x.reshape(sh))).real.ravel())
        x,info=cg(LinearOperator((size,size),matvec=mat),rhs,M=M,rtol=4.e-5,atol=0.,maxiter=16)
        if info<0 or not np.isfinite(x).all():raise ArithmeticError('nonfinite periodic blending field')
        return .65*np.tanh(x/.65)

    def step(self,raw,first,L):
        """raw, first carry positions and true material tangents on the same flat sampling grid."""
        F=raw[:,0];F0=first[:,0];u,_,vh=np.linalg.svd((F0-F0.mean(0)).T@(F-F.mean(0)))
        orient=np.linalg.det(u@vh);rot=(u*np.array([1.,1.,1. if orient>0 else -1.]))@vh
        d=(F0-F0.mean(0))@rot+F.mean(0)-F
        tangent=raw[:,1:3];other=first[:,1:3]@rot
        T=np.linalg.solve(L,tangent);difference=np.linalg.solve(L,other-tangent)
        norm=np.linalg.norm(d,axis=1);regular=norm>2e-11
        n=d/np.maximum(norm,1e-30)[:,None]
        a=np.zeros(len(F));best=np.full(len(F),np.inf)
        for v in (-.20,0.,.125,.25,.45,.65):
            E=T+v*difference;p=E@n[:,:,None];P=E-p*n[:,None,:]
            vals=np.linalg.eigvalsh(P@P.swapaxes(1,2))
            floor=abs(vals[:,1]-1.)
            floor[~regular]=np.max(abs(vals[~regular]-1.),axis=1)
            cost=floor+.025*abs(v);use=cost<best;best[use]=cost[use];a[use]=v
        E=T+a[:,None,None]*difference
        along=(E@n[:,:,None]).squeeze(-1);P=E-along[:,:,None]*n[:,None,:]
        e,V=np.linalg.eigh(P@P.swapaxes(1,2));v=V[:,:,0]
        z=np.sqrt(np.maximum(0.,e[:,1]-e[:,0]))[:,None]*v
        # Choose the pointwise sign closest to the derivative of the preferred blend.
        ga=self.grad(a.reshape(self.shape)).reshape(-1,2)
        direction=along+norm[:,None]*np.linalg.solve(L,ga[:,:,None]).squeeze(-1)
        z*=np.where(np.sum(z*direction,axis=1)<0.,-1.,1.)[:,None]
        model=(P@P.swapaxes(1,2))+z[:,:,None]*z[:,None,:]
        paid=float(np.max(abs(model-e[:,1,None,None]*np.eye(2))))
        if paid>3.e-9:raise ArithmeticError(('rank-one material completion',paid))
        desired=(L@(z-along)[:,:,None]).squeeze(-1)
        # Vanishing displacement leaves the gradient powerless and must use the direct Gram of E.
        desired[~regular]=0.
        v0=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        error=np.max(abs(v0-1.),axis=1);weight=.2+(error/max(float(error.max()),1.e-8))**4
        w=self.integrate(weight,a,norm,desired)
        return w[:,None]*d,dict(rank_one_identity_error=paid,gradient_inactive=int((~regular).sum()),
             maximum_pointwise_floor=float(np.max(np.where(regular,abs(e[:,1]-1.),np.max(abs(e-1.),axis=1)))),blend_range=[float(w.min()),float(w.max())])
