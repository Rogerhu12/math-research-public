"""Alternate a two-frame and bounded Gauss-compatible shape targets with one clamped map."""
import numpy as np
from scipy.interpolate import BSpline

orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Tensor:
    """Derivative tables of a single physical displacement; all two-jets vanish at both rims."""
    def __init__(self,x,u,L,nr,nu,bumps=()):
        knots=np.r_[np.zeros(3),np.linspace(0,1,nr+4),np.ones(3)]
        spline=BSpline(knots,np.eye(nr+6)[:,3:-3],3)
        self.R=[spline(x,nu=i)/L**i for i in range(3)]
        self.n=nr*(nu+len(bumps))
        self.U=[]
        for a in range(3):
            k=2*np.arange(nu)+(a!=2)
            fun=np.sin if a==1 else np.cos
            columns=[fun(u[:,None]*k+j*np.pi/2)*k**j for j in range(3)]
            yy=np.sin(u)**2;yp=np.sin(2*u);ypp=2*np.cos(2*u)
            par=[np.ones_like(u),np.zeros_like(u),np.zeros_like(u)] if a==2 else [fun(u+j*np.pi/2) for j in range(3)]
            for center,width in bumps:
                z=(yy-center)/width;e=np.maximum(0.,1-z*z)
                f=e**3;fy=-6*z*e**2/width;fyy=-6*e*(1-5*z*z)/width**2
                vals=[par[0]*f,par[1]*f+par[0]*fy*yp,
                      par[2]*f+2*par[1]*fy*yp+par[0]*(fyy*yp**2+fy*ypp)]
                columns=[np.column_stack((m,c)) for m,c in zip(columns,vals,strict=True)]
            self.U.append(columns)

    def state(self,c):
        return np.array([np.stack([self.R[i]@c[a]@self.U[a][j].T for a in range(3)],axis=-1) for i,j in orders])

    def matrices(self,a,ids):
        i,j=ids
        return np.array([(self.R[r][i,:,None]*self.U[a][s][j,None,:]).reshape(len(i),self.n) for r,s in orders])


def eigen_targets(ev,K,B):
    """Nearest sampled principal pair satisfying both determinant and spectral budget."""
    if np.max(abs(K))>B**2:raise ValueError('Target Gauss curvature itself exceeds the proposed curvature budget')
    K=np.broadcast_to(K,ev.shape[:-1]);best=np.full_like(K,np.inf);ab=np.zeros_like(ev)
    def score(a,b,keep):
        err=(a-ev[...,0])**2+(b-ev[...,1])**2
        take=keep&(err<best);ab[...,0][take]=a[take];ab[...,1][take]=b[take];best[take]=err[take]
    near=abs(K)<1e-24
    for t in np.linspace(0,1,81):
        # Include both endpoints for either sign and follow broad scale changes logarithmically.
        root=np.sqrt(np.maximum(abs(K),1e-24));a=root*(B/root)**t;b=K/a
        score(np.minimum(a,b),np.maximum(a,b),~near)
        score(np.minimum(-a,-b),np.maximum(-a,-b),~near)
    # At positive scales below 1e-24 keep the actual determinant: use the nearest rank-one limit
    # for one eigenvalue, then compute the other exactly from the prescribed K.
    for k in range(2):
        a=np.clip(ev[...,k],-B,B);mag=np.maximum(abs(a),np.sqrt(abs(K)))
        a=np.where(a>=0,mag,-mag);b=np.divide(K,a,out=np.zeros_like(K),where=a!=0)
        score(np.minimum(a,b),np.maximum(a,b),near)
    return ab


def local(W,p,v,vx,d,B):
    X,T,U,A,M,C=W;pi=p[:,None,None];U=U/pi
    # p_s=-v. These are the normalized components of nabla^2X for the target g.
    M=M/pi+v[:,None,None]*U/pi
    C=C/pi**2-v[:,None,None]*T/pi
    D=np.stack((T,U),axis=-1);g=np.swapaxes(D,-1,-2)@D
    val,V=np.linalg.eigh(g)
    if np.min(val)<=1e-10:raise ValueError('Cannot polar-project a singular frame')
    Q=D@(V*(1/np.sqrt(val))[...,None,:])@np.swapaxes(V,-1,-2)
    N=np.cross(Q[...,1],Q[...,0])
    dot=lambda a,b:np.sum(a*b,axis=-1)
    a,b,c=dot(N,A),dot(N,M),dot(N,C)
    II=np.stack((a,b,b,c),axis=-1).reshape(g.shape)
    ev,Z=np.linalg.eigh(II)
    K=(vx/(p*p*d))[:,None]
    pair=eigen_targets(ev,K,B)
    target=(Z*pair[...,None,:])@np.swapaxes(Z,-1,-2)
    present=np.stack((T,U,A,M,C))
    wanted=np.stack((Q[...,0],Q[...,1],target[...,0,0,None]*N,target[...,0,1,None]*N,target[...,1,1,None]*N))
    return wanted-present,np.max(abs(val-1),axis=-1)


def linear_step(basis,W,p,v,vx,d,opt,stage):
    diff,gram=local(W,p,v,vx,d,opt['B'])
    ids=np.indices(gram.shape).reshape(2,-1);ids=tuple(ids)
    ip=1/p[ids[0],None];speed=v[ids[0],None]
    cfg=opt['steps'][stage%len(opt['steps'])]
    # A smooth upweighting of the current stretch/compression maxima retains all sites.
    w=(1+cfg['focus']*(gram/max(float(gram.max()),1e-12))**2).ravel()
    w/=np.sqrt(len(w))
    out=[]
    for a in range(3):
        X,T,U,A,M,C=basis.matrices(a,ids);U=U*ip
        rows=np.array([T,U,A,M*ip+speed*ip*U,C*ip**2-speed*ip*T])
        strengths=np.array([1,1,cfg['second'],np.sqrt(2)*cfg['second'],cfg['second']])
        LL=(rows*(strengths[:,None]*w)[...,None]).reshape(-1,basis.n)
        rhs=diff[...,a].reshape(5,-1)*(strengths[:,None]*w)
        # Regularize all second derivatives of the actual update, in physical units.
        bounds=rows[2:]*(cfg['bend_trust']/np.sqrt(len(w)))
        LL=np.vstack((LL,bounds.reshape(-1,basis.n)))
        bb=np.r_[rhs.ravel(),np.zeros(bounds.size//basis.n)]
        scale=np.maximum(np.linalg.norm(LL,axis=0),1e-14)
        dx=np.linalg.lstsq(LL/scale,bb,rcond=2e-12)[0]/scale
        out.append(dx.reshape(basis.R[0].shape[-1],basis.U[a][0].shape[-1]))
    dc=np.array(out)
    S=basis.state(dc);risk=max(1.,np.max(np.linalg.norm(S[1],axis=-1))/.27,
        np.max(np.linalg.norm(S[2],axis=-1)/p[:,None])/.27,
        np.max(np.linalg.norm(S[3],axis=-1))/2.5)
    return dc/risk,dict(raw_scale=float(risk),step_norm=float(np.linalg.norm(dc/risk)),
           mean_frame_defect=float(np.mean(np.linalg.norm(diff[:2],axis=-1))),
           worst_covariant_error=float(np.linalg.norm(diff[2:],axis=-1).max()))
