"""A smooth congruence-natural center of arbitrarily many full 2x2 metrics.

The smooth minimizer is defined on each material fiber. Bounds on its value
compare with every SPD target, including a target varying freely in space.
The arrays have sites first and phases second; matrix entries are symmetric.
"""
import numpy as np
from scipy.special import logsumexp

def normalized(data):
    g=np.asarray(data,float)
    if g.ndim!=4 or g.shape[2:]!=(2,2):raise ValueError('expected site, phase, 2, 2')
    ref=np.linalg.cholesky(g[:,0])
    inv=np.linalg.inv(ref)
    z=inv[:,None]@g@inv[:,None].swapaxes(-1,-2)
    z=.5*(z+z.swapaxes(-1,-2))
    sign,ld=np.linalg.slogdet(z)
    if np.any(sign<=0) or np.any(z[...,0,0]<=0):raise ArithmeticError('nonpositive material metric')
    a=.5*ld
    x=z*np.exp(-a)[...,None,None]
    X=np.stack(((x[...,0,0]+x[...,1,1])*.5,(x[...,0,0]-x[...,1,1])*.5,x[...,0,1]),axis=-1)
    X[...,0]=np.hypot(1.,np.linalg.norm(X[...,1:],axis=-1))
    return ref,z,a,X

def basis(y):
    return np.concatenate([y[:,None,1:],np.eye(2)[None]+
        np.einsum('pi,pj->pij',y[:,1:],y[:,1:])/(1+y[:,0,None,None])],axis=1)

def move(y,frame,v):
    norm=np.linalg.norm(v,axis=-1)
    scale=np.ones_like(norm);np.divide(np.sinh(norm),norm,out=scale,where=norm>0)
    z=np.cosh(norm)[:,None]*y+scale[:,None]*np.einsum('pij,pj->pi',frame,v)
    z[:,0]=np.hypot(1.,np.linalg.norm(z[:,1:],axis=-1))
    return z

def distances(x,y,eta):
    d=x-y[:,None]
    delta=np.maximum(0.,.5*(np.sum(d[...,1:]**2,axis=-1)-d[...,0]**2))
    extra=2*np.sinh(.5*eta)**2
    lifted=delta+(1+delta)*extra
    dist=2*np.arcsinh(np.sqrt(.5*lifted))
    d0=2*np.arcsinh(np.sqrt(.5*delta))
    return d0,dist,1+delta,np.sqrt(lifted*(2+lifted))

def model(a,X,y,beta,eta,full=True):
    d0,d,c0,den=distances(X,y,eta)
    up=beta*(d+a);lo=beta*(d-a)
    l0=logsumexp(up,axis=1);l1=logsumexp(lo,axis=1)
    u,v=l0/beta,l1/beta;f=.5*(u+v)
    if not full:return f
    p=np.exp(up-l0[:,None]);q=np.exp(lo-l1[:,None])
    B=basis(y);co=np.cosh(eta)
    work=np.einsum('pti,pik->ptk',X*np.array([1.,-1.,-1.]),B)
    gd=work*(co/den)[...,None];weights=.5*(p+q)
    grad=np.einsum('pt,pti->pi',weights,gd)
    gu=np.einsum('pt,pti->pi',p,gd);gv=np.einsum('pt,pti->pi',q,gd)
    coth=c0*co/den
    # A sum of explicit positive terms avoids O(beta) cancellation when
    # the two most expensive phases are on one hyperbolic geodesic.
    perp=gd[:,:,[1,0]]*np.array([-1.,1.])
    unit=np.eye(2)[None]*np.sum(weights*coth*(np.sinh(eta)/den)**2,axis=1)[:,None,None]
    outer=np.einsum('pt,pti,ptj->pij',weights*coth,perp,perp)
    cvp=gd-gu[:,None];cvq=gd-gv[:,None]
    hess=unit+outer+.5*beta*(np.einsum('pt,pti,ptj->pij',p,cvp,cvp)+
                             np.einsum('pt,pti,ptj->pij',q,cvq,cvq))
    return f,.5*(u-v),grad,hess,B,(p,q,d0,d,c0,den,work)

def solve(data,stages=((24.,.01),(96.,.002),(450.,.0004),(2000.,.00008)),initial=None,need_load=False):
    ref,z,a,x=normalized(data)
    if initial is None:
        y=np.mean(x,axis=1)
        y/=np.sqrt(y[:,0]**2-np.sum(y[:,1:]**2,axis=1))[:,None]
    else:
        t=np.linalg.inv(ref)@initial@np.linalg.inv(ref).swapaxes(1,2)
        t/=np.sqrt(np.linalg.det(t))[:,None,None]
        y=np.stack([.5*(t[:,0,0]+t[:,1,1]),.5*(t[:,0,0]-t[:,1,1]),t[:,0,1]],axis=1)
    steps=[]
    for beta,eta in stages:
        for k in range(32):
            f,b,g,H,B,details=model(a,x,y,beta,eta)
            gnorm=np.linalg.norm(g,axis=1)
            if gnorm.max()<8e-8:break
            ev,V=np.linalg.eigh(H)
            invH=(V/np.maximum(ev,1e-10)[:,None,:])@V.swapaxes(1,2)
            v=-np.einsum('pij,pj->pi',invH,g)
            norm=np.linalg.norm(v,axis=1)
            v*=np.minimum(1.,.38/np.maximum(norm,1e-30))[:,None]
            predicted=np.sum(g*v,axis=1)
            todo=(gnorm>3e-8)&(predicted<-1e-22)
            new=y.copy();size=np.ones(len(y))
            for _ in range(23):
                ids=np.flatnonzero(todo)
                if not len(ids):break
                trial=move(y[ids],B[ids],v[ids]*size[ids,None])
                f1=model(a[ids],x[ids],trial,beta,eta,False)
                ok=f1<=f[ids]+1e-4*size[ids]*predicted[ids]+2e-16
                new[ids[ok]]=trial[ok];todo[ids[ok]]=False
                size[ids[~ok]]*=.5
            if np.max(np.abs(new-y))<2e-14:break
            y=new
        steps.append(k+1)
    beta,eta=stages[-1]
    f,b,g,H,B,(p,q,d0,d,c0,den,work)=model(a,x,y,beta,eta)
    Y=np.stack((y[:,0]+y[:,1],y[:,2],y[:,2],y[:,0]-y[:,1]),axis=1).reshape(-1,2,2)
    target=ref@(np.exp(b)[:,None,None]*Y)@ref.swapaxes(1,2)
    # Two dual witnesses are valid independently of minimizer convergence.
    # Projection to the convex hull decreases all phase distances, so every
    # center may be compared to a minimizer within max_i d(Y,X_i).
    maxdist=d0.max(axis=1)
    smooth_lower=f-maxdist*np.linalg.norm(g,axis=1)-eta-np.log(a.shape[1])/beta
    weights=.5*(p+q);sign=.5*(p-q)
    true_grad=np.zeros_like(work)
    np.divide(work,np.sinh(d0)[...,None],out=true_grad,where=d0[...,None]>0.)
    support_lower=np.sum(sign*a+weights*d0,axis=1)-maxdist*np.linalg.norm(
        np.einsum('pt,pti->pi',weights,true_grad),axis=1)
    upper=np.max(abs(a-b[:,None])+d0,axis=1)
    lower=np.maximum(0.,np.maximum(smooth_lower,support_lower))
    info=dict(log_upper=upper,unrestricted_log_lower=lower,soft_value=f,
              grad_norm=np.linalg.norm(g,axis=1),hyperbolic_center=y,steps=steps,
              mathematical_smoothing_gap=eta+np.log(a.shape[1])/beta)
    if need_load:
        # Envelope derivative at the fiber minimizer. A finite solve reports
        # its remaining material gradient and a direct independent FD check.
        zi=np.linalg.inv(z)
        residual=(np.exp(-a)[...,None,None]*np.linalg.inv(Y)[:,None]-c0[...,None,None]*zi)
        J=.5*(sign[...,None,None]*zi+(weights*np.cosh(eta)/den)[...,None,None]*residual)
        ri=np.linalg.inv(ref)
        info['metric_load']=ri[:,None].swapaxes(-1,-2)@J@ri[:,None]
    return target,info

def directed_load_to_world(shape,metric_load):
    """Return tangential six-jet loads for a prescribed Gram covector."""
    tangent=shape[...,1:3,:]
    return 2*metric_load@tangent

def lorentz_matrix(v):
    return np.stack((v[...,0]+v[...,1],v[...,2],v[...,2],v[...,0]-v[...,1]),axis=-1).reshape(v.shape[:-1]+(2,2))

def target_pullback(data,y,target_load,beta,eta):
    """Adjoint of the smoothly minimized target itself, at a true phase query.

    target_load is a covector on the material SPD matrix in the original
    chart. No assumption that the query phase helped define the center.
    """
    ref,z,a,x=normalized(data)
    f,b,grad,Hess,B,(p,q,d0,d,c0,den,work)=model(a,x,y,beta,eta)
    wi=.5*(p+q);si=.5*(p-q);co=np.cosh(eta)
    gd=work*(co/den)[...,None]
    gp=np.einsum('pt,pti->pi',p,gd);gq=np.einsum('pt,pti->pi',q,gd)
    L=ref.swapaxes(1,2)@target_load@ref
    H=np.exp(b)[:,None,None]*lorentz_matrix(y)
    tb=np.sum(L*H,axis=(1,2))
    E=lorentz_matrix(B.swapaxes(1,2))
    dy=np.exp(b)[:,None]*np.einsum('pij,pkij->pk',L,E)+.5*tb[:,None]*(gp-gq)
    k=-np.linalg.solve(Hess,dy[...,None])[...,0]
    plus=np.einsum('pti,pi->pt',gd-gp[:,None,:],k)
    minus=np.einsum('pti,pi->pt',gd-gq[:,None,:],k)
    ca=tb[:,None]*wi+.5*beta*(p*plus-q*minus)
    cd=tb[:,None]*si+.5*beta*(p*plus+q*minus)
    length=np.linalg.norm(work,axis=2)
    radial=np.zeros_like(work);radial[...,0]=1.
    np.divide(work,length[...,None],out=radial,where=length[...,None]>0.)
    perp=radial[:,:,[1,0]]*np.array([-1.,1.])
    kr=np.einsum('pti,pi->pt',radial,k);kp=np.einsum('pti,pi->pt',perp,k)
    radial_response=co*c0*np.sinh(eta)**2/den**3
    tangent=cd[...,None]*gd+wi[...,None]*(
        radial*(radial_response*kr)[...,None]+perp*((co/den)*kp)[...,None])
    # This is minus the covector, as a tangent vector at X. Hyperbolic
    # parallel transport and the radial/transverse cross Hessian avoid
    # subtracting large terms from the implicit inverse Hessian.
    tang3=np.einsum('pij,ptj->pti',B,tangent)
    ip=np.sum(tang3*x*np.array([1.,-1.,-1.]),axis=2)
    moved=tang3-(ip/(1+c0))[...,None]*(x+y[:,None])
    J=.5*(ca[...,None,None]*np.linalg.inv(z)+
          np.exp(-a)[...,None,None]*lorentz_matrix(moved*np.array([1.,-1.,-1.])))
    ri=np.linalg.inv(ref)
    return ri[:,None].swapaxes(-1,-2)@J@ri[:,None]

def query_loads(fit_grams,all_grams,target,info,beta,eta):
    # Any eigenvector of a repeated generalized value supplies a supporting
    # directional row. The held objective checks both eigenvalues anew.
    ii=np.linalg.inv(np.linalg.cholesky(target))
    C=ii[:,None]@all_grams@ii[:,None].swapaxes(-1,-2)
    val,V=np.linalg.eigh(C);log=np.log(val)
    n=len(target)
    flat=np.argmax(abs(log).reshape(n,-1),axis=1)
    times,indices=flat//2,flat%2
    j=np.arange(n);lam=val[j,times,indices];sig=np.sign(log[j,times,indices])
    eig=V[j,times,:,indices]
    u=np.einsum('pij,pi->pj',ii,eig)
    uu=u[:,:,None]*u[:,None,:]
    direct=(sig/lam)[:,None,None]*uu
    fitted=target_pullback(fit_grams,info['hyperbolic_center'],-sig[:,None,None]*uu,beta,eta)
    return fitted,direct,times,sig,u,abs(np.log(lam))
