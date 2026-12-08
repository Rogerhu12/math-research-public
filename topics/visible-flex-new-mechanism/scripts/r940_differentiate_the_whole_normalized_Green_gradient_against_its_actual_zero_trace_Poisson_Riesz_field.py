"""Weak angular variation of the normalized harmonic gradient and its complete physical shape load."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from true_two_ends import screen,wall_screen


def weak_transnormal(V,F,u,n,height,gradient=True):
    # Keep the cyclic orientation of all material triangles. The two boundary
    # circles are Dirichlet for the test potential, and transmit for the true u.
    X=V[F]
    a=X[:,1]-X[:,0]
    b=X[:,2]-X[:,0]
    cross=np.cross(a,b)
    twice_area=np.linalg.norm(cross,axis=1)
    if np.min(twice_area)<=0:raise ArithmeticError('degenerate physical triangle')
    area=twice_area/2
    basis=np.stack((np.cross(a-b,cross),np.cross(b,cross),np.cross(cross,a)),axis=1)/twice_area[:,None,None]**2
    du=u[F]-u[F][:,:1]
    P=np.einsum('nij,ni->nj',basis,du)
    speed=np.linalg.norm(P,axis=1)
    if not np.all(np.isfinite(speed)) or np.min(speed)<=1e-12:
        raise ArithmeticError('normalized physical potential gradient undefined')
    D=(np.roll(du,1,axis=1)-np.roll(du,-1,axis=1))/2
    rhs=np.bincount(F.ravel(),weights=(D/speed[:,None]).ravel(),minlength=len(V))
    stiffness=area[:,None,None]*(basis@basis.swapaxes(1,2))
    rr=np.repeat(F,3,axis=1).ravel()
    cc=np.tile(F,(1,3)).ravel()
    K=coo_matrix((stiffness.ravel(),(rr,cc)),shape=(len(V),len(V))).tocsc()
    free=np.arange(n,len(V)-n)
    interior=K[free][:,free].tocsc()
    psi=np.zeros(len(V))
    solver=splu(interior)
    psi[free]=solver.solve(rhs[free])
    residue=float(np.max(np.abs(interior@psi[free]-rhs[free])))
    del solver,interior
    value=float(rhs@psi/2)
    data=dict(weak_half_energy=value,interior_residual=residue,minimum_speed=float(speed.min()))
    if value<0 or not np.isfinite(value) or residue>1e-7:
        raise ArithmeticError(data)
    if not gradient:return value,psi,None,data
    dp=psi[F]-psi[F][:,:1]
    Q=np.einsum('nij,ni->nj',basis,dp)
    M=np.sum(D*dp,axis=1)
    bP=np.einsum('nij,nj->ni',basis,P)
    bQ=np.einsum('nij,nj->ni',basis,Q)
    local=(np.roll(dp,-1,axis=1)-np.roll(dp,1,axis=1))/(2*speed[:,None])
    local-=M[:,None]*bP/speed[:,None]**3
    ru=np.bincount(F.ravel(),weights=local.ravel(),minlength=len(V))
    edges=np.arange(len(V)-n,len(V));waists=np.arange(n)
    PD=screen(n)[0];PW=wall_screen(n,height)[0]
    rt=np.r_[np.repeat(edges,n),np.repeat(waists,n)]
    ct=np.r_[np.tile(edges,n),np.tile(waists,n)]
    K+=coo_matrix((np.r_[PD.ravel(),PW.ravel()],(rt,ct)),shape=K.shape).tocsc()
    pulse=splu(K).solve(ru)
    data['harmonic_adjoint_residual']=float(np.max(np.abs(K@pulse-ru)))
    S=np.einsum('nij,ni->nj',basis,pulse[F]-pulse[F][:,:1])
    bS=np.einsum('nij,nj->ni',basis,S)
    direct=(M/speed**3)[:,None,None]*bP[:,:,None]*P[:,None,:]
    direct+=area[:,None,None]*(bQ[:,:,None]*Q[:,None,:]-
                                .5*np.sum(Q*Q,axis=1)[:,None,None]*basis)
    direct-=area[:,None,None]*(np.sum(P*S,axis=1)[:,None,None]*basis-
                              bP[:,:,None]*S[:,None,:]-bS[:,:,None]*P[:,None,:])
    G=np.stack([np.bincount(F.ravel(),weights=direct[:,:,j].ravel(),minlength=len(V)) for j in range(3)],axis=1)
    data.update(dilation=float(np.sum(G*V)),expected_dilation=2*value,
                translation=np.sum(G,axis=0).tolist(),rotation=np.sum(np.cross(V,G),axis=0).tolist())
    if abs(data['dilation']-2*value)>2e-7*max(1.,value):
        raise ArithmeticError(('dilation',data))
    return value,psi,G,data
