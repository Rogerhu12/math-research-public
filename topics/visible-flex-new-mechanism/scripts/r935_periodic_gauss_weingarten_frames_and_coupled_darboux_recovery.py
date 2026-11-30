"""Periodic physical frames for a warped metric; the Cartesian map is recovered by the existing joint spline fit."""
import numpy as np
from scipy.spatial.transform import Rotation

from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import curvature_pair


def proper(M):
    a,_,b=np.linalg.svd(M)
    a[...,:,2]*=np.where(np.linalg.det(a@b)>0,1.,-1.)[...,None]
    return a@b


def signed_sheet(values,K,cap,sign):
    # For positive determinant restrict the eigenvalues to one connected definite component.
    # Unconstrained curvature_pair must not be called to choose another sign on the same sleeve.
    A=np.asarray(values,float)*sign
    k=K/cap**2;d=A/cap
    if np.any((k<=0)|(k>1)):raise ValueError('invalid positive curvature component')
    best=np.full(len(k),np.inf);out=np.zeros_like(d)
    for i,j in ((0,1),(1,0)):
        C=np.zeros((len(k),4,4));C[:,1,0]=1;C[:,2,1]=1;C[:,3,2]=1
        C[:,0,3]=k**2;C[:,1,3]=-k*d[:,j];C[:,3,3]=d[:,i]
        roots=np.linalg.eigvals(C);lo=np.sqrt(k)
        choices=[lo,np.ones_like(k)]+[np.where(abs(c.imag)<=2e-8*(1+abs(c.real)),c.real,np.nan) for c in roots.T]
        for raw in choices:
            ok=np.isfinite(raw)&(raw>=lo-2e-8)&(raw<=1+2e-8)
            x=np.maximum(lo,np.minimum(1.,np.where(ok,raw,1.)));v=k/x
            e=(d[:,i]-x)**2+(d[:,j]-v)**2
            good=ok&(e<best);out[good,i]=x[good];out[good,j]=v[good];best[good]=e[good]
    return sign*cap*out


def choose_forms(H,Q,K,cap,groups,hard):
    old=np.sum(H*Q[:,None,2,:],axis=-1);old=old[:,[0,1,1,2]].reshape(-1,2,2)
    d,V=np.linalg.eigh(old);ev=curvature_pair(d,K,cap)
    logs=[]
    for gr in sorted(set(groups)-{-1}):
        I=groups==gr
        if not np.any(I):continue
        options=[signed_sheet(d[I],K[I],cap,k) for k in (-1.,1.)]
        scores=[float(np.sum((h-d[I])**2)) for h in options]
        j=(1 if hard[gr]>0 else 0) if gr in hard else int(np.argmin(scores));ev[I]=options[j]
        logs.append(dict(component=int(gr),chosen_sign=[-1,1][j],other_squared_cost=scores[1-j],chosen_squared_cost=scores[j],
                         samples=int(np.sum(I)),hard_end_sign_used=gr in hard))
    S=(V*ev[:,None,:])@V.transpose(0,2,1)
    return S,logs


def exp_rows(w):
    shape=w.shape[:-1]
    return Rotation.from_rotvec(w.reshape(-1,3)).as_matrix().reshape(*shape,3,3)


def surface_frames(T,H,K,D,Dy,m,y,p,cap,G,hard,rho,stiffness,sweeps):
    ny,nphi=len(y),len(p)
    if ny<3 or nphi<4 or np.any(np.diff(y)<=0) or np.any(np.diff(p)<=0) or p[-1]-p[0]>=2*np.pi:
        raise ValueError('invalid periodic labelled mesh')
    O,_,V=np.linalg.svd(T,full_matrices=False);E=O@V
    Q=np.concatenate((E,np.cross(E[:,0],E[:,1])[:,None,:]),axis=1).reshape(ny,nphi,3,3)
    seed=Q.copy()
    groups=np.broadcast_to(np.asarray(G,int)[:,None],(ny,nphi)).ravel()
    S,sl=choose_forms(H,Q.reshape(-1,3,3),K,cap,groups,hard)
    S=S.reshape(ny,nphi,2,2)
    # Q has rows e1,e2,n.  dQ = [w]_cross Q in each actual material direction.
    m=m.reshape(ny,nphi);D=D.reshape(ny,nphi);Dy=Dy.reshape(ny,nphi)
    vy=np.stack((-m*S[...,0,1],m*S[...,0,0],np.zeros_like(m)),axis=-1)
    vp=np.stack((-D*S[...,1,1],D*S[...,0,1],-Dy/m),axis=-1)
    dy=np.diff(y);dp=np.diff(np.r_[p,p[0]+2*np.pi]);cellp=(dp+np.roll(dp,1))/2
    celly=np.gradient(y)
    U=exp_rows(.5*dy[:,None,None]*(vy[:-1]+vy[1:]))
    V=exp_rows(.5*dp[None,:,None]*(vp+np.roll(vp,-1,axis=1)))
    wy=(D[:-1]+D[1:])/(m[:-1]+m[1:])*cellp[None,:]/dy[:,None]
    wp=(m+np.roll(m,-1,axis=1))/(D+np.roll(D,-1,axis=1))*celly[:,None]/dp[None,:]
    keep=stiffness*m*D*celly[:,None]*cellp[None,:]
    def edge_error(Z):
        ey=Z[1:]-U@Z[:-1];ep=np.roll(Z,-1,axis=1)-V@Z
        return float(np.sum(wy[...,None,None]*ey**2)+np.sum(wp[...,None,None]*ep**2)+np.sum(keep[...,None,None]*(Z-seed)**2))
    before=edge_error(Q);rr=np.arange(ny)[:,None];pp=np.arange(nphi)[None,:]
    colors=(rr+pp)%2
    if nphi%2:colors[:,-1]=2+(np.arange(ny)%2)
    inside=(rr>0)&(rr<ny-1)
    for _ in range(sweeps):
        for color in np.unique(colors):
            use=(colors==color)&inside
            M=keep[...,None,None]*seed
            M[1:]+=wy[...,None,None]*(U@Q[:-1])
            M[:-1]+=wy[...,None,None]*(U.swapaxes(-1,-2)@Q[1:])
            M+=np.roll(wp[...,None,None]*(V@Q),1,axis=1)
            M+=wp[...,None,None]*(V.swapaxes(-1,-2)@np.roll(Q,-1,axis=1))
            Q[use]=proper(M[use])
    eye=np.eye(3)
    circ=np.broadcast_to(eye,(ny,3,3)).copy()
    for j in range(nphi):circ=V[:,j]@circ
    radial=seed[0].copy()
    for i in range(ny-1):radial=U[i]@radial
    strip=np.linalg.norm(radial-seed[-1],axis=(1,2))
    period=np.linalg.norm(circ-eye,axis=(1,2))
    ring_bound=float(np.sum(period**2/np.sum(1/wp,axis=1)))
    rim_bound=float(np.sum(strip**2/np.sum(1/wy,axis=0)))
    # Compare first y then p with first p then y at every physical mesh face.
    cup=V[1:]@U-np.roll(U,-1,axis=1)@V[:-1]
    per_face=1/wy+1/np.roll(wy,-1,axis=1)+1/wp[1:]+1/wp[:-1]
    face_bound=float(.5*np.sum(np.sum(cup*cup,axis=(2,3))/per_face))
    B=Q.reshape(-1,3,3);bn=B[:,2]
    a=S.reshape(-1,4)[:,[0,1,3]]
    Hstar=a[...,None]*bn[:,None]
    E=B[:,:2];err=np.sum((T-E)**2,axis=(1,2))+rho**2*np.einsum('nki,k,nki->n',H-Hstar,[1.,2.,1.],H-Hstar)
    return E,Hstar,err,dict(definite_components=sl,arc_rotation_error_before=before,arc_rotation_error_after=edge_error(Q),
           angular_period_chord=float(period.max()),prescribed_rim_transport_chord=float(strip.max()),
           angular_and_radial_graph_energy_floor=ring_bound+rim_bound,plaquette_graph_energy_floor=face_bound,
           combined_graph_energy_floor=max(ring_bound+rim_bound,face_bound),
           worst_plaquette_chord=float(np.max(np.linalg.norm(cup,axis=(2,3)))),
           hard_frame_debt=float(np.max(abs(Q[[0,-1]]-seed[[0,-1]]))),sweeps=sweeps)


def components(y,K,T,H,anchors):
    # Sign groups are sampled radial intervals. Known possible boundaries are explicit and kept separate.
    ny,nphi=len(y),len(K)//len(y)
    rad=K.reshape(ny,nphi)[:,0];tol=1.e-11*max(1.,float(abs(rad).max()))
    ids=np.full(ny,-1,int);group=-1;prev=False
    for i,r in enumerate(rad):
        at_anchor=any(abs(y[i]-a)<1e-13 for a in anchors)
        if r>tol:
            if not prev or at_anchor:group+=1
            ids[i]=group
            prev=not at_anchor
        else:prev=False
    t=T.reshape(ny,nphi,2,3)[-1]
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    q=np.einsum('nki,ni->nk',H.reshape(ny,nphi,3,3)[-1],n)
    eig=np.linalg.eigvalsh(q[:,[0,1,1,2]].reshape(nphi,2,2))
    hard={}
    strength=float(max(abs(eig.min()),abs(eig.max())))
    wall=1.e-8*max(1.,strength)
    loc=np.flatnonzero(ids>=0)
    if len(loc) and (loc[-1]>=ny-2) and strength>wall:
        gr=int(ids[loc[-1]])
        if eig.min()>=-wall and eig.max()>wall:hard[gr]=1
        if eig.max()<=wall and eig.min()<-wall:hard[gr]=-1
    return ids,hard,dict(end_measured_signed_principal_factor_range=[float(eig.min()),float(eig.max())],
                    end_points=nphi,sign_threshold=wall,generic_sampled_gaps=True,required=hard)


def direction(W,basis,y,p,cap,rho,stiffness,sweeps,damping,trust,iters,anchors,polar_weight):
    from scipy import sparse
    from scipy.sparse.linalg import lsmr
    from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import operator,scaled

    y=np.asarray(y,float);p=np.asarray(p,float)
    yy,pp=np.meshgrid(y,p,indexing='ij');yu=yy.ravel();pu=pp.ravel()
    T,H,K,mats=operator(W,yu,pu,basis)
    D,Dy,_,m,_=W.base.radial_data(yu)
    groups,hard,label=components(y,K,T,H,anchors)
    B,hstar,error,read=surface_frames(T,H,K,D,Dy,m,y,p,cap,groups,hard,rho,stiffness,sweeps)
    w=(np.gradient(y)[:,None]*np.diff(np.r_[p,p[0]+2*np.pi])[None,:]).ravel()*m*D
    w*=1+np.minimum(12.,error/max(1.e-9,float(np.average(error,weights=w))))
    w=np.sqrt(w/w.sum())
    fac=(1.,1.,rho,np.sqrt(2.)*rho,rho)
    A=sparse.vstack([scaled(M,w*k) for M,k in zip(mats,fac,strict=True)],format='csr')
    data=np.concatenate((B-T,hstar-H),axis=1)
    rhs=np.concatenate([w[:,None]*k*data[:,i] for i,k in enumerate(fac)])
    from r935_polarized_darboux_tensor_and_common_cartesian_plane import tensor,symmetric_vectors,differential,plane_diagnostic
    planes=plane_diagnostic(T,H,K,yu,pu)
    d=[];stats=[]
    for col in rhs.T:
        sol=lsmr(A,col,damp=damping,atol=1e-9,btol=1e-9,maxiter=iters)
        d.append(sol[0]);stats.append([int(sol[1]),int(sol[2]),float(sol[3])])
    def clipped(x):
        amount=min(1.,trust/max(1.e-14,float(np.linalg.norm(x,axis=1).max())))
        return x*amount,amount
    first,t0=clipped(np.column_stack(d))
    C=tensor(T,H,K);dc=differential(T,H,K,mats);z=symmetric_vectors(C)
    dw=np.tile(w,6)*polar_weight
    J=scaled(dc,dw)
    combo=sparse.vstack((sparse.block_diag((A,A,A),format='csr'),J),format='csr')
    combined_rhs=np.r_[rhs.T.ravel(),-z.T.ravel()*dw]
    sol=lsmr(combo,combined_rhs,damp=damping,atol=1e-8,btol=1e-8,maxiter=iters)
    second,t1=clipped(sol[0].reshape(3,-1).T)
    ds=[first,second]
    probe=np.cos(np.arange(basis.count)*np.sqrt(11)+.36).reshape(3,-1).T
    delta=np.stack([a@probe for a in mats],axis=1);eps=2.e-7
    cp=tensor(T+eps*delta[:,:2],H+eps*delta[:,2:],K)
    cm=tensor(T-eps*delta[:,:2],H-eps*delta[:,2:],K)
    numeric=symmetric_vectors((cp-cm)/(2*eps)).T.ravel();exact=dc@probe.T.ravel()
    denom=np.maximum(1,np.maximum(abs(numeric),abs(exact)))
    signed=float(np.max(abs(numeric-exact)/denom))
    if not all(np.isfinite(d).all() for d in ds) or signed>2.e-4:raise ValueError('nonfinite or unverified joint Darboux differential')
    read.update(hard_and_sign_label=label,metric_curvature=[float(K.min()),float(K.max())],polarized_darboux=planes,
                sign_test=signed,fixed_frame_shared_cost=[float(np.sum(rhs*rhs))]+[float(np.sum((A@x-rhs)**2)) for x in ds],
                darbouxs_squared_cost=[float(np.sum((z.T.ravel()*dw)**2))]+[float(np.sum((J@x.T.ravel()+z.T.ravel()*dw)**2)) for x in ds],
                trust_factors=[t0,t1],linear_iterations=stats,common_3d_iterations=[int(sol[1]),int(sol[2]),float(sol[3])],
                samples=len(yu),all_spatial_controls=basis.count,cap=cap,polar_weight=polar_weight)
    return ds,read
