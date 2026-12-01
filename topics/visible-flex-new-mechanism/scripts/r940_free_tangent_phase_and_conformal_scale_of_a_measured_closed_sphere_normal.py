"""Recover the free tangent phase and positive scale of a measured normal by two scalar Poisson fits on the same material sphere."""
import numpy as np
from scipy.linalg import eigh,null_space
from r940_rotated_differentials_positive_scalar_integrating_factors_and_curvature_windows import normal_pair,rotated_data
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def hat(v):
    x,y,z=v.T
    A=np.zeros((len(v),3,3))
    A[:,0,1]=-z;A[:,0,2]=y;A[:,1,0]=z;A[:,1,2]=-x;A[:,2,0]=-y;A[:,2,1]=x
    return A


def about_normal(n,dn,theta,derivative):
    K=hat(n);nn=n[:,:,None]*n[:,None,:];I=np.eye(3)[None]
    c=np.cos(theta)[:,None,None];s=np.sin(theta)[:,None,None]
    R=c*I+(1.-c)*nn+s*K
    slope=-s*I+s*nn+c*K
    derivatives=[]
    for j in range(2):
        w=dn[:,j]
        derivatives.append(derivative[:,j,None,None]*slope+(1.-c)*(w[:,:,None]*n[:,None,:]+n[:,:,None]*w[:,None,:])+s*hat(w))
    return R,np.stack(derivatives,axis=1)


def rotate_gauge(R,dR,N,Nk,angle,grad):
    A,Ak=about_normal(N,Nk,angle,grad)
    return A@R,Ak@R[:,None]+A[:,None]@dR


@measured('R940_full_closed_sphere_exact_and_coexact_connection_potentials_and_one_global_constant_normal_phase')
def free_phase(x,y,R,dR,scalar,weights,orientation,tau):
    v=scalar[:,0];ones=np.ones(v.shape[1])
    w=np.asarray(weights,float);w=w/w.sum()
    sign=np.asarray(orientation,float)
    if not np.all(abs(sign)==1.) or np.max(abs(v.sum(axis=1)-1.))>1.e-9:
        raise ValueError('a consistent chart orientation and a constant-summing scalar basis are required')
    n0,dn,density=normal_pair(x);n0=n0*sign[:,None];dn=dn*sign[:,None,None]
    N=np.einsum('nij,nj->ni',R,n0)
    Nk=np.einsum('nkij,nj->nki',dR,n0)+dn@R.swapaxes(1,2)
    T=x[:,1:3];L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));L[:,1]*=sign[:,None]
    e=L@T;a=e[:,0];b=np.einsum('nij,nj->ni',R,e[:,1])
    zeta=-np.einsum('ni,nkij,nj->nk',b,dR,a)
    z=(L@zeta[:,:,None])[:,:,0]
    G=L@scalar[:,1:3]
    starG=np.stack((-G[:,1],G[:,0]),axis=1)
    # The discarded exact constant has a separately fixed quadrature mean in both potentials.
    complement=null_space(ones[None]);D=G@complement
    M=np.einsum('n,nik,nil->kl',w,D,D)
    sv,U=eigh(M);keep=sv>max(1.e-15,sv[-1]*2.e-13)
    if not np.any(keep):raise ArithmeticError('the free-phase quadrature has no resolved nonconstant field')
    mu=complement@U[:,keep]
    rhs=np.column_stack((np.einsum('n,nik,ni->k',w,G,z),-np.einsum('n,nik,ni->k',w,starG,z)))
    co=mu@((mu.T@rhs)/sv[keep,None]);co-=ones[:,None]*((w@v)@co)[None,:]
    psi,u=co.T;raw=v@u
    # Normalization is expressed in a constant-shifted form to avoid overflows.
    shift=float(raw.max());scaled=np.exp(raw-shift)
    if np.min(scaled)<=1.e-14:raise ArithmeticError('normal-derived conformal scale spans more than the resolved range')
    logmass=shift+.5*np.log(float(w@(scaled*scaled)));ell=np.exp(raw-logmass)
    uc=u-logmass*ones
    up=scalar[:,1:3]@u;pp=scalar[:,1:3]@psi
    updated=[];curls=[];normal=[];tensor=[]
    for c in (0.,.5*np.pi):
        rr,dd=rotate_gauge(R,dR,N,Nk,v@psi+c,pp)
        data=rotated_data(x,rr,dd)
        # The true native curl of ell*rr*dX includes the two nonzero derivatives of the finite scale.
        curl=(up[:,0,None]*data['T'][:,1]-up[:,1,None]*data['T'][:,0])/density[:,None]
        curl+=data['nu'][:,None]*np.cross((data['L']@data['T'])[:,0],(data['L']@data['T'])[:,1])
        # Recover the full tangent contribution to *d(rr*dX) from the previously measured alpha in the native chart orientation.
        orth=data['L']@data['T']
        curl+=data['alpha'][:,1,None]*orth[:,0]-data['alpha'][:,0,None]*orth[:,1]
        curl*=sign[:,None]*ell[:,None]
        cn=np.einsum('ni,ni->n',curl,N)
        curls.append(curl);normal.append(cn)
        P=ell[:,None,None]*data['T']
        H=ell[:,None,None]*(data['second']+.5*(up[:,[0,0,1],None]*data['T'][:,[0,1,1]]+
                                                 up[:,[0,1,1],None]*data['T'][:,[0,0,1]]))
        tensor.append((P,H));updated.append(rr)
    ch=np.stack(normal,axis=1);normal_matrix=ch.T@(w[:,None]*ch);ev,U=eigh(normal_matrix)
    c0,c1=U[:,0];pref=c0*tensor[0][0]+c1*tensor[1][0]
    if np.einsum('n,nij,nij->',w,L@pref,L@y[:,1:3])<0.:c0=-c0;c1=-c1
    goal=tuple(c0*a+c1*b for a,b in zip(tensor[0],tensor[1],strict=True))
    cn=c0*normal[0]+c1*normal[1];curl=c0*curls[0]+c1*curls[1]
    tang=curl-cn[:,None]*N
    gradient=L@Nk;normal_speed=np.linalg.svd(gradient,compute_uv=False)[:,0]
    # min/max of Bernstein coefficients cover the entire exact log-scale of this finite field.
    return goal,dict(scale_coefficients=uc,phase_coefficients=psi,constant_cosine_sine=[c0,c1],normal_matrix=normal_matrix,
        normal_eigenvalues=ev,resolved_gradient_rank=int(keep.sum()),positive_quadrature_scale_range=[float(ell.min()),float(ell.max())],
        full_log_scale_coefficient_range=[float(uc.min()),float(uc.max())],
        potential_residual=float(np.sqrt(np.einsum('n,ni,ni->',w,(G@psi-starG@u)-z,(G@psi-starG@u)-z))),
        full_curl_on_quadrature=float(np.sqrt(np.einsum('n,ni,ni->',w,curl,curl))),
        remaining_tangent_curl=float(np.sqrt(np.einsum('n,ni,ni->',w,tang,tang))),
        maximum_curvature_product_if_closed=float(tau*np.max(normal_speed/ell)),
        maximum_conformal_relative_error_if_closed=float(np.max(abs(ell*ell-1.))),whole_conformal_closure_verified=False)
