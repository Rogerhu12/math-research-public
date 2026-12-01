"""A positive scalar fit on a complete rotated spatial differential and its five native derivative targets."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import Bounds,LinearConstraint,minimize
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def normal_pair(x):
    t=x[:,1:3];w=np.cross(t[:,0],t[:,1]);area=np.linalg.norm(w,axis=1)
    if np.any(area<=0.):raise ValueError('a regular source chart is required at every actual sample')
    n=w/area[:,None]
    der=x[:,(3,4,4,5)].reshape(-1,2,2,3)
    dw=np.cross(der[:,:,0],t[:,None,1])+np.cross(t[:,None,0],der[:,:,1])
    dn=(dw-n[:,None]*np.sum(n[:,None]*dw,axis=-1,keepdims=True))/area[:,None,None]
    return n,dn,area


@measured('R940_full_proper_tangent_polar_frame_and_native_derivative_at_actual_material_labels')
def polar_data(x,y):
    # x and y carry the position, both first and all three second derivatives in the same local chart.
    x=np.asarray(x,float);y=np.asarray(y,float)
    if x.shape!=y.shape or x.ndim!=3 or x.shape[1:]!=(6,3):raise ValueError('two corresponding native six-jets required')
    n,nk,density=normal_pair(x);ny,nyk,_=normal_pair(y)
    tx=x[:,1:3];ty=y[:,1:3];g=tx@tx.swapaxes(1,2)
    B=np.linalg.solve(g,tx)
    A=ty.swapaxes(1,2)@B+ny[:,:,None]*n[:,None,:]
    U,sv,vt=np.linalg.svd(A);v=vt.swapaxes(1,2);R=U@vt
    if np.any(np.linalg.det(R)<=0.) or np.any(sv[:,-1]<=0.):raise ArithmeticError('singular or improper tangent polar')
    derivatives=[]
    for k,(a,b) in enumerate(((3,4),(4,5))):
        dx=x[:,[a,b]];dy=y[:,[a,b]]
        dg=dx@tx.swapaxes(1,2)+tx@dx.swapaxes(1,2)
        dA=dy.swapaxes(1,2)@B+ty.swapaxes(1,2)@np.linalg.solve(g,dx-dg@B)
        dA+=nyk[:,k,:,None]*n[:,None,:]+ny[:,:,None]*nk[:,k,None,:]
        skew=U.swapaxes(1,2)@dA@v
        skew=(skew-skew.swapaxes(1,2))/(sv[:,:,None]+sv[:,None,:])
        derivatives.append(U@skew@vt)
    return dict(R=R,dR=np.stack(derivatives,axis=1),smallest_singular=float(sv[:,-1].min()),
                maximum_orthogonality_error=float(np.max(abs(R@R.swapaxes(1,2)-np.eye(3)))))


@measured('R940_weak_rotated_differential_curl_curvature_and_two_jet_coefficients')
def rotated_data(x,R,dR):
    n,dn,density=normal_pair(x);g=x[:,1:3]@x[:,1:3].swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(g))
    T=x[:,1:3]@R.swapaxes(1,2)
    dT=np.einsum('nkij,nlj->nkli',dR,x[:,1:3])
    f=(dT[:,0,1]-dT[:,1,0])/density[:,None]
    frame=L@T;N=np.cross(frame[:,0],frame[:,1])
    alpha=np.stack((-np.sum(f*frame[:,1],axis=1),np.sum(f*frame[:,0],axis=1)),axis=1)
    nu=np.sum(f*N,axis=1)
    second=x[:,3:]@R.swapaxes(1,2)+np.stack((dT[:,0,0],.5*(dT[:,0,1]+dT[:,1,0]),dT[:,1,1]),axis=1)
    beta=np.sum(second*N[:,None,:],axis=2)[:,[0,1,1,2]].reshape(-1,2,2)
    k=np.max(abs(np.linalg.eigvalsh(L@beta@L.swapaxes(1,2))),axis=1)
    return dict(T=T,second=second,L=L,alpha=alpha,nu=nu,density=density,rotation_curvature=k)


def targets(data,six,coef):
    B=six@coef;v=B[:,0]
    tangents=data['T']*v[:,None,None]
    H=data['second']*v[:,None,None]
    H+=.5*(B[:,[1,1,2],None]*data['T'][:,[0,1,1]]+B[:,[1,2,2],None]*data['T'][:,[0,0,1]])
    return tangents,H


def accuracy(q,c,M):
    d=float(c@M@c)
    if d<=0.:raise ValueError('nonpositive scalar mass')
    return float(c@q@c/d)


@measured('R940_least_closure_scalar_multiplier_and_simultaneous_three_Gram_and_curvature_linear_rows')
def factors(data,field,weights,tau,eta):
    B=field[:,0]
    if B.ndim!=2 or np.min(B)<-1.e-11 or np.max(abs(B.sum(axis=1)-1.))>1.e-9:
        raise ValueError('nonnegative constant-summing scalar fields required')
    weights=np.asarray(weights,float)
    if np.min(weights)<0. or np.sum(weights)<=0.:raise ValueError('positive area quadrature required')
    w=weights/np.sum(weights)
    C=data['L']@field[:,1:3]-data['alpha'][:,:,None]*B[:,None,:]
    Q=np.einsum('n,nij,nik->jk',w,C,C)+B.T@((w*data['nu']**2)[:,None]*B)
    M=B.T@(w[:,None]*B);ones=np.ones(B.shape[1])
    s,U=eigh(M);keep=s>max(1.e-15,2.e-13*s[-1])
    if not np.any(keep):raise ArithmeticError('unresolved scalar mass')
    basis=U[:,keep]/np.sqrt(s[keep]);e,V=eigh(basis.T@Q@basis);eig=basis@V[:,0]
    if eig@(M@ones)<0.:eig=-eig
    # The same coefficients weight globally nonnegative Bernstein functions on the entire sphere.
    positive=eig+max(0.,.025-float(eig.min()))*ones;positive/=np.sqrt(positive@M@positive)
    independent=[('unit',ones),('positive_ground',positive)]
    lower=np.maximum(np.sqrt(1.-eta),tau*data['rotation_curvature']);upper=np.sqrt(1.+eta)
    scale=max(1.,np.linalg.norm(Q,ord=2))
    # A common nonnegative slack makes the convex pilot available even if some genuine points demand lower>upper.
    initial=np.r_[ones,max(0.,float(lower.max()-1.),float(1.-upper))]
    mat=np.column_stack((B,np.ones(len(B))))
    upper_mat=np.column_stack((B,-np.ones(len(B))))
    def value(z):
        c=z[:-1]
        return float(c@Q@c/scale+8.*z[-1]**2+.01*(c-ones)@M@(c-ones))
    def derivative(z):
        return np.r_[2.*Q@z[:-1]/scale+.02*M@(z[:-1]-ones),16.*z[-1]]
    res=minimize(value,initial,jac=derivative,method='SLSQP',
                 constraints=(LinearConstraint(mat,lower,np.inf),LinearConstraint(upper_mat,-np.inf,upper)),
                 bounds=Bounds(np.r_[np.full(B.shape[1],.025),0.],np.r_[np.full(B.shape[1],8.),np.inf]),
                 options=dict(maxiter=110,ftol=2.e-11))
    if np.isfinite(res.x).all() and np.min(res.x[:-1])>0.:
        independent.append(('soft_curvature_and_Gram',res.x[:-1]))
    summary=dict(used_mass_rank=int(keep.sum()),mass_dimension=B.shape[1],smallest_retained_mass=float(min(s[keep])),
                 first_Ritz=float(e[0]),next_Ritz=(float(e[1]) if len(e)>1 else None),
                 ground_coefficient_minimum_before_positivity=float(eig.min()),root_finding_success=bool(res.success),
                 realized_supplementary_slack=float(res.x[-1]) if np.isfinite(res.x[-1]) else None,
                 requested_eta=float(eta),maximum_required_scale=float(lower.max()),
                 rotation_curvature_product_at_unit_scale=float(tau*np.max(data['rotation_curvature'])),offers=[])
    for name,c in independent:
        lam=B@c
        summary['offers'].append(dict(model=name,quadrature_curl_per_mass=accuracy(Q,c,M),range=[float(lam.min()),float(lam.max())],
              curvature_scale_shortage=float(max(0.,(tau*data['rotation_curvature']-lam).max())),
              maximum_measured_conformal_error=float(np.max(abs(lam**2-1.))),coefficients=c))
    return independent,summary
