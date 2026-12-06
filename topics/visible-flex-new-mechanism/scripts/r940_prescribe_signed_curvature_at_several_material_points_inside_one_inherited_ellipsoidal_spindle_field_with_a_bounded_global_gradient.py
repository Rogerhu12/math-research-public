"""Smooth changes of an existing spatial field with prescribed Hessians at separated points."""
import numpy as np


def product(first,second):
    a,da,ha=first
    b,db,hb=second
    cross=da[:,:,None]*db[:,None,:]
    return a*b,da*b[:,None]+db*a[:,None],ha*b[:,None,None]+hb*a[:,None,None]+cross+cross.transpose(0,2,1)


def psd_root_profile(x,Q,epsilon):
    qx=x@Q
    q=np.maximum(np.einsum('ni,ni->n',qx,x),0.)
    s=np.hypot(1.,np.sqrt(q)/epsilon)
    # q/(s+1) is epsilon**2*(s-1) without loss near the center.
    grad=qx/s[:,None]
    hess=(Q[None,:,:]-(grad[:,:,None]/epsilon)*(grad[:,None,:]/epsilon))/s[:,None,None]
    return q/(s+1),grad,hess


class InheritedEllipsoid:
    """The scalar support is contained in (X-C)^T form (X-C)<1."""
    def __init__(self,center,form):
        self.center=np.asarray(center,float)
        a=np.asarray(form,float)
        if self.center.shape!=(3,) or a.shape!=(3,3) or not np.allclose(a,a.T,rtol=0,atol=2.e-15):
            raise ValueError('An ellipsoid needs a symmetric three-dimensional positive form')
        self.form=(a+a.T)/2
        self.eigen=np.linalg.eigvalsh(self.form)
        if self.eigen[0]<=0.:raise ValueError('A bounded physical ellipsoid is required')

    def squared_radius(self,x):
        v=np.asarray(x)-self.center
        return np.einsum('...i,ij,...j->...',v,self.form,v)

    def plateau(self,x,anchor):
        v=x-self.center
        gap=1.-self.squared_radius(anchor)
        if gap<=0:raise ValueError('The prescribed center is outside the inherited physical support')
        raw=(1.-self.squared_radius(x))/gap
        t=np.clip(raw,0.,1.)
        value=t**3*(10.+t*(6.*t-15.))
        first=30.*(t*(1.-t))**2
        second=60.*t*(1.-t)*(1.-2.*t)
        dx=-2.*(v@self.form)/gap
        h=second[:,None,None]*dx[:,:,None]*dx[:,None,:]-2.*first[:,None,None]*self.form/gap
        return value,first[:,None]*dx,h

    def derivative_bounds(self,anchor):
        gap=1.-self.squared_radius(anchor)
        if gap<=0.:raise ValueError('No positive clearance within the inherited field')
        rate=self.eigen[-1]
        return 15./4*np.sqrt(rate)/gap,15./4*rate/gap+40./np.sqrt(3.)*rate/gap**2


class PrescribedHessians:
    def __init__(self,ellipsoid,anchors,hessians,epsilon,protected=(),floor=0.):
        self.support=ellipsoid
        self.anchors=np.asarray(anchors,float).reshape(-1,3)
        self.hessians=np.asarray(hessians,float).reshape(-1,3,3)
        self.epsilon=float(epsilon)
        if not len(self.anchors) or len(self.hessians)!=len(self.anchors) or self.epsilon<=0 or floor<0:
            raise ValueError('Each anchor requires a Hessian and a positive length parameter')
        fixed=np.asarray(protected,float).reshape(-1,3)
        fixed=fixed[self.support.squared_radius(fixed)<1.]
        self.sites=np.vstack([self.anchors,fixed])
        self.parts=[]
        for i,(a,h) in enumerate(zip(self.anchors,self.hessians)):
            if not np.allclose(h,h.T,rtol=0,atol=2.e-13):raise ValueError('The prescribed Hessian is not symmetric')
            if self.support.squared_radius(a)>=1.:raise ValueError('A prescribed anchor is outside the open ellipsoid')
            e,V=np.linalg.eigh((h+h.T)/2)
            positive=(V*(np.maximum(e,0.)+floor))@V.T
            negative=(V*(np.maximum(-e,0.)+floor))@V.T
            ids=np.delete(np.arange(len(self.sites)),i)
            separation=a-self.sites[ids]
            norm2=np.einsum('ni,ni->n',separation,separation)
            if np.any(norm2<=0.):raise ValueError('Distinct true protection points are required')
            rates=(np.pi/2)*separation/norm2[:,None]
            self.parts.append((positive,negative,self.sites[ids],rates))

    def jet(self,X):
        X=np.asarray(X,float).reshape(-1,3)
        n=len(X);value=np.zeros(n);grad=np.zeros((n,3));hess=np.zeros((n,3,3))
        active=np.flatnonzero(self.support.squared_radius(X)<1.)
        if not len(active):return value,grad,hess
        x=X[active]
        for a,(plus,minus,others,rates) in zip(self.anchors,self.parts):
            w=self.support.plateau(x,a)
            for site,k in zip(others,rates):
                arg=(x-site)@k;sn=np.sin(arg);cs=np.cos(arg);t=sn**2
                dc=4.*sn**3*cs
                dd=12.*t-16.*t**2
                w=product(w,(t**2,dc[:,None]*k,dd[:,None,None]*np.outer(k,k)))
            pos=psd_root_profile(x-a,plus,self.epsilon)
            neg=psd_root_profile(x-a,minus,self.epsilon)
            g=product(w,tuple(l-r for l,r in zip(pos,neg)))
            value[active]+=g[0];grad[active]+=g[1];hess[active]+=g[2]
        return value,grad,hess

    def bounds(self):
        # Floating evaluations of the explicit analytic inequalities. Directed
        # bounds on the actual saved constants are needed for a rigorous report.
        lipschitz=0.;lower=0.;upper=0.;detail=[]
        for a,(plus,minus,others,rates) in zip(self.anchors,self.parts):
            c1,c2=self.support.derivative_bounds(a)
            rate=np.linalg.norm(rates,axis=1)
            ls=np.r_[c1,3*np.sqrt(3)/4*rate]
            # Sum ordered off-diagonal products without a cancellation of squares.
            mixed=2.*sum(ls[i]*ls[:i].sum() for i in range(1,len(ls)))
            first=float(ls.sum());second=float(c2+4.*(rate@rate)+mixed)
            radius=np.linalg.norm(a-self.support.center)+1./np.sqrt(self.support.eigen[0])
            lp=max(np.linalg.eigvalsh(plus)[-1],0.)
            lm=max(np.linalg.eigvalsh(minus)[-1],0.)
            slope=self.epsilon*(np.sqrt(lp)+np.sqrt(lm))
            lip=slope*(1.+radius*first)
            rem=slope*(2.*first+radius*second)
            lipschitz+=lip;lower-=lm+rem;upper+=lp+rem
            detail.append(dict(gradient=lip,cutoff_hessian_remainder=rem,positive_core_hessian=lp,negative_core_hessian=lm))
        return dict(gradient=float(lipschitz),lower_hessian=float(lower),upper_hessian=float(upper),components=detail)

    def apply(self,W,axis):
        e=np.asarray(axis,float)
        if e.shape!=(3,):raise ValueError('The physical displacement direction must have three components')
        value,g,h=self.jet(W[0]);out=W.copy();out[0]+=value[:,None]*e
        for i in (1,2):out[i]+=np.einsum('ni,ni->n',g,W[i])[:,None]*e
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            v=np.einsum('ni,ni->n',g,W[k])+np.einsum('ni,nij,nj->n',W[i],h,W[j])
            out[k]+=v[:,None]*e
        return out
