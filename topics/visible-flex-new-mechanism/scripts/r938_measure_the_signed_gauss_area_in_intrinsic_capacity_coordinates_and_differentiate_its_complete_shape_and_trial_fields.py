"""Angular moments of signed Gauss area and their two exact spatial variations on an annulus."""
import numpy as np
from scipy.linalg import cho_solve

TAU=2*np.pi


def geometry(W,parameter_weights):
    """W is ordered X,X_x,X_u,X_xx,X_xu,X_uu at the same physical quadrature points."""
    _,T,U,TT,TU,UU=W
    tang=W[1:3].transpose(1,0,2)
    raw=np.cross(U,T);area=np.linalg.norm(raw,axis=1)
    if np.min(area)<=1e-12:raise ValueError('The Gaussian measure needs a regular immersion')
    N=raw/area[:,None]
    inverse=np.linalg.inv(tang@tang.transpose(0,2,1))
    frame=inverse@tang
    L,M,C=np.einsum('ni,kni->kn',N,W[3:])
    density=(L*C-M*M)/area
    normal_source=(C[:,None]*TT-2*M[:,None]*TU+L[:,None]*UU)/area[:,None]
    first=-np.einsum('nic,nc->ni',frame,normal_source)[:,:,None]*N[:,None,:]-density[:,None,None]*frame
    second=np.stack((C,-2*M,L),axis=1)[:,:,None]*N[:,None,:]/area[:,None,None]
    # tangent covariance times signed normal curvature gives the physical derivative of N.
    second_form=np.stack((L,M,M,C),axis=1).reshape(-1,2,2)
    dnormal=-second_form@frame
    w=np.asarray(parameter_weights)
    if w.shape!=area.shape or np.min(w)<=0:raise ValueError('One positive base-coordinate weight per station is required')
    return dict(area=area,normal=N,normal_derivative=dnormal,frame=frame,first=first,second=second,
                density=density,weights=w,gauss_weights=w*density)


def test(cap,angle,harmonic,profile):
    """Return cosine/sine pairs and derivatives in the two scalar trial arguments."""
    if harmonic<1 or profile not in (0,1,2):raise ValueError('Select a positive angular order and a radial test')
    if profile==0:
        p=np.ones_like(cap);dp=np.zeros_like(cap)
    elif profile==1:
        p=np.cos(np.pi*cap);dp=-np.pi*np.sin(np.pi*cap)
    else:
        p=np.sin(np.pi*cap);dp=np.pi*np.cos(np.pi*cap)
    f=np.column_stack((np.cos(harmonic*angle),np.sin(harmonic*angle)))
    df=harmonic*np.column_stack((-f[:,1],f[:,0]))
    return p[:,None]*f,dp[:,None]*f,p[:,None]*df


def moments(geo,cap,angle,modes=(1,2,3,4,5,6)):
    rows=[]
    for k in modes:
        for profile in (0,1,2):
            H,_,_=test(cap,angle,k,profile)
            value=geo['gauss_weights']@H/TAU
            rows.append(dict(mode=k,profile=profile,cosine_sine=value.tolist(),amplitude=float(np.linalg.norm(value))))
    return dict(signed_total=float(geo['gauss_weights'].sum()),absolute_total=float(abs(geo['gauss_weights']).sum()),moments=rows)


def fixed_weight_stresses(geo,h,dh):
    """Return the directly differentiated quadrature and the continuum integrated-by-parts physical stress."""
    w=geo['weights']/TAU
    direct=np.concatenate((geo['first'],geo['second']),axis=1)*(w*h)[:,None,None]
    # Signed area density is N . (N_u x N_x), with positive measure dx du.
    # Boundary terms vanish when the true normal is fixed on both rims.
    Nx,Nu=geo['normal_derivative'].transpose(1,0,2);N=geo['normal']
    covector=dh[:,0,None]*np.cross(Nu,N)-dh[:,1,None]*np.cross(Nx,N)
    weak=-np.einsum('nic,nc->ni',geo['frame'],covector)[:,:,None]*N[:,None,:]*w[:,None,None]
    return direct,weak


def metric_pair(sol,a,b):
    I,T=sol['inverse'],sol['tangent']
    av=np.einsum('nij,nj->ni',I,a);bv=np.einsum('nij,nj->ni',I,b)
    X=np.einsum('ni,nic->nc',av,T);Y=np.einsum('ni,nic->nc',bv,T)
    return (np.sum(av*b,axis=1)[:,None,None]*(I@T)-av[:,:,None]*Y[:,None]-bv[:,:,None]*X[:,None])*sol['measure'][:,None,None]


def trial_stresses(form,sol,geo,harmonic,profile):
    """Dense two-field Ritz adapter. Each component uses one Dirichlet and one free-angle adjoint.
    The fixed-weight geometry routine also applies directly to Q1 fields with a sparse adjoint solver.
    """
    g=geo['gauss_weights']/TAU
    h,hv,ha=test(sol['capacity_trial'],sol['angle'],harmonic,profile)
    free=form.full[:-1]
    zv=cho_solve(sol['stiffness_factor'],form.capacity_basis.T@(g[:,None]*hv))
    za=cho_solve(sol['degree_free'],form.degree_basis[:,free].T@(g[:,None]*ha))
    gv=np.stack([v[:,form.ii]@zv for v in form.G],axis=1)
    ga=np.stack([v[:,free]@za for v in form.G],axis=1)
    capgrad=sol['gradient_high'][:,:,0];anglegrad=sol['angle_grad']
    values=g@h
    for i in range(2):
        dh=hv[:,i,None]*capgrad+ha[:,i,None]*anglegrad
        direct,weak=fixed_weight_stresses(geo,h[:,i],dh)
        response=metric_pair(sol,capgrad,gv[:,:,i])+metric_pair(sol,anglegrad,ga[:,:,i])
        direct[:,:2]-=response;weak-=response
        yield float(values[i]),direct,weak
