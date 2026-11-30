"""Derivative of the actual all-edge SO(3), position and two-jet recovery with respect to mean field."""
import numpy as np
from scipy import sparse
from scipy.linalg import cho_solve
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def hat(x):
    a=np.zeros(x.shape[:-1]+(3,3))
    a[...,0,1]=-x[...,2];a[...,1,0]=x[...,2]
    a[...,0,2]=x[...,1];a[...,2,0]=-x[...,1]
    a[...,1,2]=-x[...,0];a[...,2,1]=x[...,0]
    return a


def vee(M):return np.stack((M[...,2,1],M[...,0,2],M[...,1,0]),axis=-1)


def right_jacobian(v):
    h=np.linalg.norm(v,axis=1);x=hat(v)
    a=np.full_like(h,.5);b=np.full_like(h,1/6);live=h>.001
    t=h[live];a[live]=2*np.sin(t/2)**2/t**2;b[live]=(t-np.sin(t))/t**3
    q=h[~live]**2;a[~live]=.5-q/24+q*q/720;b[~live]=1/6-q/120+q*q/5040
    return np.eye(3)-a[:,None,None]*x+b[:,None,None]*(x@x)


def edge_variation(g,bs):
    # bs[n,2,2,k] -> edge[nedge,3,k]
    m=g.mean;i,j=g.i,g.j
    b=np.einsum('nabk,nbd->nkad',bs,g.E,optimize=True)
    omega=-np.cross(m.n[:,None,None,:],b)
    side=np.einsum('nd,nad->na',g.dx,g.E[i]);end=np.einsum('nd,nad->na',g.dx,g.E[j])
    return .5*(np.einsum('nkad,na->ndk',omega[i],side)+np.einsum('nkad,na->ndk',omega[j],end))


@measured('B11_derivative_of_actual_all_edge_SO3_normal_equations_and_signed_polar_frames')
def frames(g,b,bs):
    i,j=g.i,g.j;E=len(i);n=g.n
    v=edge_variation(g,b[:,:,:,None])[:,:,0];dv=edge_variation(g,bs)
    C=Rotation.from_rotvec(v).as_matrix()
    J=right_jacobian(v);dC=C[:,None]@hat(np.einsum('nij,njk->nki',J,dv))
    weights=g.edge;val=-C.swapaxes(1,2)*weights[:,None,None];row=np.arange(3*E);col=(3*j[:,None]+np.arange(3)).ravel()
    M=sparse.csr_matrix((np.r_[val.ravel(),np.repeat(weights,3)],(np.r_[g.normals.ravel(),row],np.r_[g.idx3.ravel(),col])),shape=(3*E,3*n))
    F=M[:,3:];root=M[:,:3];lu=splu((F.T@F).tocsc())
    t=lu.solve((-F.T@root).toarray());Y=np.vstack((np.eye(3),t)).reshape(n,3,3)
    res=(M@Y.reshape(3*n,3)).reshape(E,3,3)
    m=bs.shape[-1];DM=-weights[:,None,None,None]*(dC.swapaxes(-1,-2)@Y[i,None])
    B=-(F.T@DM.transpose(0,2,1,3).reshape(3*E,m*3)).reshape(n-1,3,m,3)
    # The normal equations include the measured least-squares residual even far from frame compatibility.
    extra=weights[:,None,None,None]*(dC@res[:,None])
    live=i!=0;np.add.at(B,i[live]-1,extra[live].transpose(0,2,1,3))
    Dt=lu.solve(B.reshape(3*(n-1),m*3)).reshape(n-1,3,m,3)
    DY=np.zeros((n,m,3,3));DY[1:]=Dt.transpose(0,2,3,1)
    raw=Y.swapaxes(1,2);u,s,w=np.linalg.svd(raw);u[:,:,-1]*=np.linalg.det(u@w)[:,None];Q=u@w
    stretch=Q.swapaxes(1,2)@raw
    system=np.trace(stretch,axis1=1,axis2=2)[:,None,None]*np.eye(3)-stretch
    margin=np.linalg.eigvalsh(system)[:,0].min()
    if margin<=1e-8:raise ValueError('the selected physical polar derivative is unresolved')
    v=Q[:,None].swapaxes(-1,-2)@DY;omega=vee(v-v.swapaxes(-1,-2))
    dQ=Q[:,None]@hat(np.linalg.solve(system,omega.transpose(0,2,1)).transpose(0,2,1))
    return Q,dQ,dict(frame_residual_max=float(np.linalg.norm(res,axis=(1,2)).max()),polar_gap=float(margin))


@measured('B11_global_mean_coordinates_to_the_true_Cartesian_position_and_both_derivative_columns')
def recovery(g,c,width,seed,prior_weight=.3):
    q,base=g.reconstruct(c,width,seed,prior_weight)
    h=g.mean;b=h.form(c);k=len(c);I=np.eye(k)
    bs=np.stack([h.form(v) for v in I],axis=-1)
    Q,dQ,report=frames(g,b,bs);i,j=g.i,g.j;W=g.w
    edge=.5*np.einsum('nkij,nj->nik',dQ[i]+dQ[j],g.dx,optimize=True)
    x=g.posfactor.solve(g.J.T@(g.edge[:,None,None]*edge).reshape(len(i),-1))
    x=np.vstack((np.zeros((1,3*k)),x)).reshape(g.n,3,k);x-=np.einsum('n,ndk->dk',W,x)
    dT=np.einsum('nai,nkdi->nadk',g.E,dQ);normal=np.einsum('nij,nj->ni',Q,h.n)
    dN=np.einsum('nkij,nj->nik',dQ,h.n);hnew=h.b0+b
    dH=np.einsum('nabk,nd->nabdk',bs,normal)+np.einsum('nab,ndk->nabdk',hnew,dN)
    d0=1./g.a.D**2;d2=(width*g.a.D)**2
    rhs=d0*np.einsum('nm,n,ndk->mdk',g.x,W,x,optimize=True)
    rhs+=np.einsum('nim,n,nidk->mdk',g.first,W,dT,optimize=True)
    rhs+=d2*np.einsum('nijm,n,nijdk->mdk',g.second,W,dH,optimize=True)
    y=cho_solve(g.cache[(width,prior_weight)],rhs.reshape(rhs.shape[0],-1))
    dq=(g.M@y).reshape(q.shape+(k,))
    return q,dq,base|report
