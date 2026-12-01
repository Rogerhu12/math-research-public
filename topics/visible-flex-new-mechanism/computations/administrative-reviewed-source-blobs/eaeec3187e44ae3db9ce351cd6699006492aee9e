"""Fit one group of real transverse spatial maps to orthonormal frames, bounded Gauss forms and finite contacts."""
import numpy as np
from scipy.optimize import minimize
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import covariant
from r938_quadratic_transverse_ambient_shears_of_the_attained_seven_update_helical_field import physical_weight,dyadic_axes
from r938_joint_compact_transverse_two_jets_at_both_helical_contact_points import joint


def three_axes(shell,e,h,proto):
    _,_,Y,_=shell.actual(e,h)
    labels={tuple(v):i for i,v in enumerate(shell.mesh.labels)}
    tangent=Y[labels[tuple(proto['label'])],1:3]
    u=tangent[0]/np.linalg.norm(tangent[0])
    n=np.cross(*tangent);n/=np.linalg.norm(n)
    return [dict(proto,axes=dyadic_axes(v)) for v in (n,n+.85*u,n+.85*np.cross(n,u))]


def frame_equations(shell,edge,fraction,group,row,tau):
    # observe(...,group) has just constructed these scalar material two-jets.
    _,phys,Y,_=shell.actual(edge,fraction)
    mesh=shell.mesh
    axes=np.repeat(np.asarray([physical_weight(phys,s)*np.asarray(s['axes'][2]) for s in group]),6,axis=0)
    scalar=shell.parent.B
    lookup={tuple(v):i for i,v in enumerate(mesh.labels)}
    active=[lookup[tuple(v)] for v in (row['gram_peak'][0],row['minimum'][0],row['curvature'][1],*row['balls'][1:3])]
    for s in group:
        if physical_weight(phys,s):
            distances=np.sum((Y[:,0]-s['center'])**2,axis=1)
            active.extend(np.argsort(distances)[:7])
    idx=np.unique(active)
    W=mesh.W[idx];f=mesh.f[idx];yy=Y[idx];bb=scalar[idx]
    T=W@yy[:,1:3];H=covariant(mesh,yy,idx)
    H0=covariant(mesh,f,idx);N0=np.cross(f[:,1],f[:,2]);N0/=np.linalg.norm(N0,axis=1)[:,None]
    II=np.einsum('nkd,nd->nk',H0,N0)
    K=II[:,0]*II[:,2]-II[:,1]**2
    cap=1./tau;rho=.42*tau
    B,Hstar,_,meta=frame_target(T,H,np.clip(K,-cap**2,cap**2),cap,rho,2)
    weights=np.full(len(idx),.55)
    weights[np.isin(idx,active[:5])]=1.
    weights/=np.sqrt(np.sum(weights**2))
    factors=np.array([1.,1.,rho,np.sqrt(2.)*rho,rho])
    jets=np.concatenate((W@bb[:,1:3],covariant(mesh,bb,idx)),axis=1)
    A=jets[:,:,None,:]*axes.T[None,None,:,:]
    b=np.concatenate((B-T,Hstar-H),axis=1)
    w=weights[:,None]*factors
    A=(w[:,:,None,None]*A).reshape(-1,len(axes))
    b=(w[:,:,None]*b).ravel()
    meta.update(sites=len(idx),fixed_K_range=[float(K.min()),float(K.max())],
                clipped_reference_sites=int((abs(K)>cap*cap).sum()),physical_time=phys)
    return A,b,meta


def constrained_frames(cuts,frame_rows,peaks,family,trust):
    """Shared affine fit, with the actual contact and both spectral epigraphs as constraints."""
    if not frame_rows:return joint(cuts,peaks,family,trust)
    A=np.vstack([v[0] for v in frame_rows])/np.sqrt(len(frame_rows))
    b=np.concatenate([v[1] for v in frame_rows])/np.sqrt(len(frame_rows))
    n=A.shape[1]
    J=np.stack([row/peaks[k] for k,_,row in cuts])
    baselines=np.asarray([value/peaks[k] for k,value,_ in cuts])
    costs=np.ones(4);costs[family]=2.3
    indicators=np.eye(4)[[k for k,_,_ in cuts]]
    scales=np.maximum(1.,np.maximum(np.max(abs(J),axis=0),np.linalg.norm(A,axis=0)))
    A=A/scales;J=J/scales
    inequalities=np.column_stack((-J,indicators))
    normal=A.T@A+.0016*np.diag(1./scales**2)
    rhs=A.T@b
    rho=.055
    def objective(x):
        z=x[:n]
        return .5*(z@normal@z)-rhs@z+rho*(costs@x[n:])
    def gradient(x):
        return np.r_[normal@x[:n]-rhs,rho*costs]
    x0=np.r_[np.zeros(n),np.maximum(1.,[max([v for v,d in zip(baselines,indicators[:,j],strict=True) if d],default=0.) for j in range(4)])]
    result=minimize(objective,x0,jac=gradient,method='SLSQP',
        bounds=[(-trust*v,trust*v) for v in scales]+[(0.,None)]*4,
        constraints=[dict(type='ineq',fun=lambda x:inequalities@x-baselines,jac=lambda x:inequalities)],
        options={'ftol':2.e-9,'maxiter':130})
    meta=dict(status=int(result.status),message=str(result.message),rows=len(cuts),frame_columns=n,
              frame_rows=len(b),frames=[v[2] for v in frame_rows],iterations=int(result.nit))
    if result.success and np.isfinite(result.x).all():
        z=result.x[:n];meta['epigraphs']=result.x[n:].tolist()
        meta['weighted_frame_residual']=[float(b@b),float(np.sum((A@z-b)**2))]
        return z/scales,meta
    fallback,base=joint(cuts,peaks,family,trust)
    meta['finite_contact_fallback']=base
    return fallback,meta
