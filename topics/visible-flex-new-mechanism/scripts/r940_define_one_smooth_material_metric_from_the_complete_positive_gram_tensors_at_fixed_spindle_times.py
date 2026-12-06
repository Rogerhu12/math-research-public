"""A congruence-equivariant smooth common metric of measured positive two-dimensional forms."""
import numpy as np


def vector(A):
    return np.stack((A[...,0,0],A[...,1,1],A[...,0,1]),axis=-1)


def matrix(v):
    return np.stack((v[...,0],v[...,2],v[...,2],v[...,1]),axis=-1).reshape(v.shape[:-1]+(2,2))


def slacks(a,z):
    return np.concatenate((z[:,None,:3]-a,z[:,None,3:4]*a-z[:,None,:3]),axis=1)


def objective(a,z,mu):
    v=slacks(a,z);det=v[...,0]*v[...,1]-v[...,2]**2
    ok=((det>0)&(v[...,0]>0)).all(axis=1)
    return np.where(ok,z[:,3]-mu*np.log(np.maximum(det,1.e-300)).sum(axis=1),np.inf)


def derivatives(a,z,d,mu):
    v=slacks(a,z);det=v[...,0]*v[...,1]-v[...,2]**2
    if np.any(det<=0) or np.any(v[...,0]<=0):raise ArithmeticError('Central iterate outside positive cone')
    d0,d1,d2=d[:,:,0],d[:,:,1],d[:,:,2]
    detgrad=(d0*v[...,1,None]+d1*v[...,0,None]-2*d2*v[...,2,None])/det[...,None]
    grad=-mu*detgrad.sum(axis=1);grad[:,3]+=1.
    cross=d0.transpose(0,2,1)@(d1/det[...,None])
    H=mu*(detgrad.transpose(0,2,1)@detgrad-cross-cross.transpose(0,2,1)+2*d2.transpose(0,2,1)@(d2/det[...,None]))
    return grad,(H+H.transpose(0,2,1))/2


def common_metric(forms,mu=2.**-18):
    """Return the finite central solution and its measured eigenvalues in the original frame."""
    A=np.asarray(forms,dtype=float)
    if A.ndim!=4 or A.shape[2:]!=(2,2) or not 0<mu<.2:raise ValueError('Need (point,time,2,2) positive tensors and positive small mu')
    L=np.linalg.cholesky(A[:,0]);inv=np.linalg.inv(L)
    a=vector(inv[:,None]@A@inv.transpose(0,2,1)[:,None])
    n,m,_=a.shape;d=np.zeros((n,2*m,3,4));d[:,:m,:,:3]=np.eye(3);d[:,m:,:,:3]=-np.eye(3);d[:,m:,:,3]=a
    eigen=np.linalg.eigvalsh(matrix(a));bottom=eigen[...,0].min(axis=1);top=eigen[...,1].max(axis=1)
    if np.any(bottom<=0):raise ArithmeticError('An input tensor is not positive')
    z=np.zeros((n,4));z[:,0]=z[:,1]=2*top;z[:,3]=4*top/bottom
    stages=[.15]
    while stages[-1]>mu:stages.append(max(mu,stages[-1]/5))
    for step in stages:
        active=np.arange(n)
        for it in range(75):
            if not len(active):break
            aa,zz,dd=a[active],z[active],d[active]
            grad,H=derivatives(aa,zz,dd,step)
            delta=-np.linalg.solve(H,grad[...,None])[...,0]
            decrement=-(delta*grad).sum(axis=1)
            if np.any(decrement< -2.e-13):raise ArithmeticError('Negative Newton decrement')
            keep=decrement>max(4.e-19,step*2.e-13)
            active=active[keep]
            if not len(active):break
            aa,zz,delta,decrement=aa[keep],zz[keep],delta[keep],decrement[keep]
            old=objective(aa,zz,step);alpha=np.ones(len(active))
            for ls in range(65):
                new=zz+alpha[:,None]*delta
                val=objective(aa,new,step)
                bad=val>old-.015*alpha*decrement+4.e-15*(1+np.abs(old))
                if not np.any(bad):break
                alpha[bad]*=.5
            else:raise ArithmeticError(('Unfinished line search',len(active),step))
            z[active]=new
        else:raise ArithmeticError(('Unfinished Newton path',len(active),step))
    Y=matrix(z[:,:3]);t=z[:,3];V=matrix(slacks(a,z))
    dual=mu*np.linalg.inv(V);P,Q=dual[:,:m],dual[:,m:]
    residual=(P-Q).sum(axis=1);normal=(Q*matrix(a)).sum(axis=(1,2,3))
    # Convert any finite computed balance defect to a positive pair, then normalize the upper dual.
    shift=np.linalg.norm(residual,axis=(1,2))+2.e-12
    P=P.copy();Q=Q.copy();P[:,0]+=shift[:,None,None]*np.eye(2)
    Q[:,0]+=residual+shift[:,None,None]*np.eye(2)
    den=(Q*matrix(a)).sum(axis=(1,2,3));low=(P*matrix(a)).sum(axis=(1,2,3))/den
    G=L@(Y*((1+t)/(2*t))[:,None,None])@L.transpose(0,2,1)
    li=np.linalg.inv(np.linalg.cholesky(G));ev=np.linalg.eigvalsh(li[:,None]@A@li.transpose(0,2,1)[:,None])
    observed=np.max(np.abs(ev-1),axis=(1,2));upper=(t-1)/(t+1)
    if np.any(observed>upper+2.e-10) or np.any(low>t+2.e-9):raise ArithmeticError('Primal or dual normalization failed')
    return dict(metric=G,t=t,dual_lower_t=low,actual_error=observed,central_upper=upper,
        dual_balance_error=np.linalg.norm(residual,axis=(1,2)),dual_normalization_error=np.abs(normal-1),
        all_eigenvalues=ev)


class ReferenceMetric:
    """The spatial field in any regular chart, determined solely by fixed anchor Gram evaluations."""
    def __init__(self,gram_at,times,mu=2.**-18):
        self.gram_at=gram_at;self.times=tuple(times);self.mu=mu

    def at(self,x,u):
        return common_metric(np.stack([self.gram_at(t,x,u) for t in self.times],axis=1),self.mu)['metric']
