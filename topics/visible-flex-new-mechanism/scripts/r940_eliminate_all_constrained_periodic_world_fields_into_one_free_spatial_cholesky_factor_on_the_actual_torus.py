"""One shared smooth Cholesky correction coupled to every independent XYZ field."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve


class MaterialBasis:
    # The correction factor has a spatially constant term. Its global
    # positivity is checked on the full continuous material domain.
    def __init__(self,basis):self.base=basis;self.size=basis.size+1
    def __call__(self,x):
        return np.column_stack([np.ones(len(x)),self.base.six(x)[:,0]])


def relative_factor(phi,beta):
    q=phi@beta.reshape(-1,3)
    K=np.zeros((len(phi),2,2))
    K[:,0,0]=1+q[:,0];K[:,1,0]=q[:,1];K[:,1,1]=1+q[:,2]
    return K


def global_diagonal_margin(beta):
    b=beta.reshape(-1,3)
    return (1+b[0]-np.sum(abs(b[1:]),axis=0))[[0,2]]


def common(Hbase,phi,beta):
    L0=np.linalg.cholesky(Hbase)
    L=L0@relative_factor(phi,beta)
    return L@L.swapaxes(1,2)


def lower_columns(phi,E,scale):
    N=len(phi);M=phi.shape[1]
    q=np.zeros((N,2,3,M,3))
    q[:,0,:,:,0]=E[:,0,:,None]*phi[:,None,:]
    q[:,1,:,:,1]=E[:,0,:,None]*phi[:,None,:]
    q[:,1,:,:,2]=E[:,1,:,None]*phi[:,None,:]
    Q=q.reshape(N,2,3,-1)
    return np.einsum('pij,pjdk->pidk',scale,Q,optimize=True)


def constrained_block(T,L0,L,E,dB,phi,Kregular,rows,values,peak_exponent):
    N,C=T.shape[0],dB.shape[-1];P=3*phi.shape[1];inv=np.linalg.inv(L)
    S=inv@T
    eig=np.linalg.eigvalsh(S@S.swapaxes(-1,-2))
    peak=np.max(abs(np.log(eig)),axis=1)
    weights=1+20*(peak/max(peak.max(),1e-14))**peak_exponent
    weights/=weights.mean();root=np.sqrt(weights/N)[:,None,None]
    A=(root*(inv@dB)).reshape(-1,C)
    target=(root*(E-S)).reshape(-1,3)
    Q=(root[...,None]*lower_columns(phi,E,inv@L0)).reshape(2*N,3,P)
    factor=cho_factor(A.T@A+np.diag(Kregular),lower=True,check_finite=False)
    goals=np.concatenate([target[...,None],Q],axis=2)
    direct=A.T@goals.reshape(len(A),-1)
    free=cho_solve(factor,direct,check_finite=False).reshape(C,3,1+P)
    constraints=np.array(rows,dtype=float).reshape(-1,C,3)
    n=np.linalg.norm(constraints.reshape(len(rows),-1),axis=1)
    constraints/=np.maximum(n,1e-20)[:,None,None]
    values=np.asarray(values)/np.maximum(n,1e-20)
    ci=cho_solve(factor,constraints.transpose(1,0,2).reshape(C,-1),check_finite=False)
    ci=ci.reshape(C,-1,3).transpose(1,0,2)
    gram=np.einsum('rcd,scd->rs',ci,constraints,optimize=True)
    raw=np.einsum('rcd,cdp->rp',constraints,free,optimize=True);raw[:,0]-=values
    multipliers=np.linalg.lstsq(gram,raw,rcond=2e-11)[0]
    coeff=free-np.einsum('rcd,rp->cdp',ci,multipliers,optimize=True)
    rest=goals-(A@coeff.reshape(C,-1)).reshape(len(A),3,1+P)
    schur=Q.reshape(-1,P).T@rest[:,:,1:].reshape(-1,P)
    rhs=-Q.reshape(-1,P).T@rest[:,:,0].ravel()
    residual=np.einsum('rcd,cdp->rp',constraints,coeff,optimize=True);residual[:,0]-=values
    return coeff,schur,rhs,dict(equality_error=float(abs(residual).max()),max_log=float(peak.max()),
        sym_error=float(np.max(abs(schur-schur.T))))


def solve(blocks,regular):
    # The material regularizer is strictly positive, including the constant
    # mode, and only affects this trial direction. The nonlinear objective
    # and independent holdout use the unregularized relative tensor.
    a=np.mean([b[1] for b in blocks],axis=0);b=np.mean([z[2] for z in blocks],axis=0)
    S=.5*(a+a.T)+np.diag(regular)
    beta=np.linalg.solve(S,b)
    c=np.array([z[0][:,:,0]+z[0][:,:,1:]@beta for z in blocks])
    return c,beta,dict(free_factor_update_norm=float(np.linalg.norm(beta)),
        equality_error_max=max(z[3]['equality_error'] for z in blocks),
        schur_asymmetry_max=max(z[3]['sym_error'] for z in blocks),
        smallest_eigenvalue=float(np.linalg.eigvalsh(S)[0]),
        linear_system_residual=float(abs(S@beta-b).max()))


def svec(A):
    return np.stack([A[:,0,0],np.sqrt(2)*A[:,0,1],A[:,1,1]],axis=1)


def metric_block(W,L0,L,B,material,phi,world_regular,material_regular,rows,values,power,probe=None):
    """True log Gram residual whitened by the *current* common L. In this
    chart both tensors are first conjugated by the current L^-1, and the
    full symmetric inverse-square-root derivative of the varying metric is
    included. The resulting log matrix has the true relative eigenvalues.
    """
    T=W[:,1:3];N=len(T);kw=B.shape[-1];km=material.shape[-1];kf=phi.shape[1]
    Z=np.linalg.inv(L);S=Z@T
    eig,V=np.linalg.eigh(S@S.swapaxes(1,2))
    logs=np.log(eig);R=(V*logs[:,None,:])@V.swapaxes(1,2)
    peak=np.max(abs(logs),axis=1)
    weights=1+24*(peak/max(float(peak.max()),1e-12))**power
    w=np.sqrt(weights/weights.mean()/N)
    # Each column of delta-T is a true world coefficient or a true material
    # flow coefficient. Reparametrization has both Hessian and first-order terms.
    bc=Z@B[:,1:3]
    dw=(bc[:,:,:,None,None]*np.eye(3)[None,None,None,:,:]).transpose(0,1,4,2,3).reshape(N,2,3,3*kw)
    DD=W[:,[3,4,4,5]].reshape(N,2,2,3)
    mt=(material[:,0,None,None,:,None]*DD.transpose(0,1,3,2)[:,:,:,None,:]
        +material[:,1:3,None,:,None]*T.transpose(0,2,1)[:,None,:,None,:])
    mt=np.einsum('pij,pjdka->pidka',Z,mt).reshape(N,2,3,2*km)
    dT=np.concatenate((dw,mt),axis=3)
    dc=np.einsum('pidk,pjd->pijk',dT,S,optimize=True)
    dc+=dc.transpose(0,2,1,3).copy()
    de=np.einsum('pia,pijk,pjb->pabk',V,dc,V,optimize=True)
    gap=eig[:,1]-eig[:,0];ratio=np.empty(N);near=gap<1e-8*eig.mean(axis=1)
    ratio[near]=1/eig[near].mean(1)
    ratio[~near]=np.log1p(gap[~near]/eig[~near,0])/gap[~near]
    div=np.stack((1/eig[:,0],ratio,ratio,1/eig[:,1]),axis=1).reshape(N,2,2)
    lg=np.einsum('pia,pabk,pjb->pijk',V,de*div[...,None],V,optimize=True)
    F=svec(lg)*w[:,None,None]
    A=F.reshape(3*N,-1)
    # In the current normalized chart the metric factor equals I. The
    # differential of H^-1/2 at I is -dH/2 even for a repeated eigenvalue.
    invbase=Z@L0
    delta=lower_columns(phi,np.broadcast_to(np.eye(2,3),(N,2,3)),invbase)[:,:,:2]
    dH=delta+delta.transpose(0,2,1,3)
    he=np.einsum('pia,pijk,pjb->pabk',V,dH,V,optimize=True)
    he*=.5*(eig[:,:,None]+eig[:,None,:])[...,None]*div[...,None]
    hload=np.einsum('pia,pabk,pjb->pijk',V,he,V,optimize=True)
    P=(svec(hload)*w[:,None,None]).reshape(3*N,-1)
    if probe is not None:
        return ((A@probe[0]-P@probe[1]).reshape(N,3)/w[:,None])
    y=(-w[:,None]*svec(R)).reshape(3*N)
    rhs=np.column_stack([y,P])
    reg=np.r_[np.repeat(world_regular,3),np.repeat(material_regular,2)]
    factor=cho_factor(A.T@A+np.diag(reg),lower=True,check_finite=False)
    free=cho_solve(factor,A.T@rhs,check_finite=False)
    constraints=np.asarray(rows,dtype=float)
    n=np.linalg.norm(constraints,axis=1)
    constraints/=np.maximum(n,1e-20)[:,None];values=np.array(values)/np.maximum(n,1e-20)
    ci=cho_solve(factor,constraints.T,check_finite=False)
    raw=constraints@free;raw[:,0]-=values
    dual=constraints@ci
    mult=np.linalg.lstsq(dual,raw,rcond=2e-11)[0];coeff=free-ci@mult
    rest=rhs-A@coeff
    schur=P.T@rest[:,1:];load=-P.T@rest[:,0]
    res=constraints@coeff;res[:,0]-=values
    return coeff,schur,load,dict(equality_error=float(abs(res).max()),max_log=float(peak.max()),
        sym_error=float(np.max(abs(schur-schur.T))))


def solve_metric(blocks,regular):
    a=np.mean([b[1] for b in blocks],axis=0);b=np.mean([z[2] for z in blocks],axis=0)
    S=.5*(a+a.T)+np.diag(regular)
    beta=np.linalg.solve(S,b)
    c=np.array([z[0][:,0]+z[0][:,1:]@beta for z in blocks])
    return c,beta,dict(free_factor_update_norm=float(np.linalg.norm(beta)),
        equality_error_max=max(z[3]['equality_error'] for z in blocks),
        schur_asymmetry_max=max(z[3]['sym_error'] for z in blocks),
        smallest_eigenvalue=float(np.linalg.eigvalsh(S)[0]),
        linear_system_residual=float(abs(S@beta-b).max()))


def coordinate_bound(clock,C,basis):
    from scipy.interpolate import CubicSpline
    sp=CubicSpline(clock,C,axis=0)
    dc=sp(clock,1);wh=np.diff(clock)[:,None,None]/3
    edges=np.stack((C[:-1],C[:-1]+wh*dc[:-1],C[1:]-wh*dc[1:],C[1:]),axis=1)
    return float(np.max(np.linalg.norm(edges,axis=-1)@np.linalg.norm(basis.freq,axis=-1)))


class Total:
    def __init__(self,scene,bw,bq,clock,V,Q):
        from scipy.interpolate import CubicSpline
        self.scene=scene;self.bw=bw;self.bq=bq;self.clock=clock
        self.v=CubicSpline(clock,V,axis=0);self.q=CubicSpline(clock,Q,axis=0)
    def six(self,h,x):
        dq=self.bq.six(x)@self.q(h)
        y=(x+dq[:,0])%1
        W=self.scene.six(h,y)+self.bw.six(y)@self.v(h)
        T=W[:,1:3];P=np.eye(2)[None]+dq[:,1:3]
        DD=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        out=W.copy();out[:,1:3]=P@T
        d=np.einsum('pia,pjb,pabd->pijd',P,P,DD,optimize=True)
        out[:,3:]=d.reshape(-1,4,3)[:,[0,1,3]]+dq[:,3:]@T
        return out
