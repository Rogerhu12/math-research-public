"""Period-normalized harmonic area moments on the physical FE annulus, including both spatial adjoints."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r937_massless_boundary_modes_and_actual_cartesian_shape_gradients import rule
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,SPAN


def sample(S,nr,na,offset,data=None):
    """Solve the two normalized variational problems on the CURRENT shape, or check both saved potentials."""
    r,p,ids,verts,phi0,area=rule(nr,na,offset)
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    points=np.einsum('bj,njd->nbd',bary,verts).reshape(-1,2)
    phi=np.repeat(phi0,3,axis=0);idx=np.repeat(ids,3,axis=0);val=np.tile(bary,(len(ids),1))
    w=np.repeat(area/3,3)
    T=np.concatenate([S.field(*points[i:i+128].T)[:,1:3] for i in range(0,len(points),128)])
    h=T@T.swapaxes(1,2);rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    if not np.isfinite(T).all() or np.min(rho)<=0:raise ArithmeticError('singular finite metric')
    inv=np.linalg.inv(h);A=rho[:,None,None]*inv
    k=np.einsum('nki,nij,nlj,n->nkl',phi,A,phi,w,optimize=True)
    n=len(r)*na
    K=coo_matrix((k.ravel(),(np.broadcast_to(idx[:,:,None],k.shape).ravel(),
                             np.broadcast_to(idx[:,None,:],k.shape).ravel())),shape=(n,n)).tocsc()
    domains=(np.arange(na,n-na),np.arange(1,n))
    solvers=[splu(K[d][:,d]).solve for d in domains]
    base=np.array([[1./SPAN,0.],[0.,1.]])
    local=-np.einsum('nki,nij,dj,n->nkd',phi,A,base,w,optimize=True)
    rhs=np.zeros((n,2));np.add.at(rhs,idx.ravel(),local.reshape(-1,2))
    if data is None:
        q=np.zeros((n,2))
        for a,(free,solve) in enumerate(zip(domains,solvers,strict=True)):q[free,a]=solve(rhs[free,a])
        source='two normalized harmonic trials solved on the current metric'
    else:
        if not np.array_equal(r,data['r']) or not np.array_equal(p,data['theta']):raise ValueError('incompatible saved mesh')
        wind=float(data['winding'][0])
        if wind<=0 or not np.isfinite(wind):raise ArithmeticError('nonpositive angular flux of the saved harmonic trial')
        q=np.stack((data['primal'][:,0],data['conjugate'][:,0]*(2*np.pi/wind)),axis=-1)
        q[:,1]-=q[0,1].copy()
        source='saved Dirichlet and conjugate trials on a physically verified current stiffness'
    errors=[]
    for a,free in enumerate(domains):
        error=float(np.linalg.norm(K[free]@q[:,a]-rhs[free,a])/max(1.,np.linalg.norm(rhs[free,a])))
        if not np.isfinite(error) or error>2.e-7:raise ArithmeticError('the normalized potential does not solve the current physical problem')
        errors.append(error)
    y=np.column_stack(((points[:,0]-LEFT)/SPAN,points[:,1]))+np.einsum('nk,nkd->nd',val,q[idx])
    Dy=base[None,:,:]+np.einsum('nki,nkd->ndi',phi,q[idx],optimize=True)
    energy=np.einsum('ndi,nij,ndj,n->d',Dy,A,Dy,w,optimize=True)
    return dict(points=points,idx=idx,values=val,phi=phi,weight=w,measure=w*rho,T=T,inv=inv,n=n,r=r,theta=p,
                u=y[:,0],angle=y[:,1],Dy=Dy,corrections=q,energy=energy,domains=domains,solvers=solvers,
                normalized_residual=errors,source=source)


def weights(name,u):
    # Global bounded Lipschitz profiles use no assumed maximum principle for the finite-element trial.
    if name=='one':return np.ones_like(u),np.zeros_like(u)
    if name=='first':return np.sin(2*np.pi*u),2*np.pi*np.cos(2*np.pi*u)
    if name=='second':return np.cos(2*np.pi*u),-2*np.pi*np.sin(2*np.pi*u)
    raise ValueError('unregistered radial profile')


def value_and_direction(S,w,n,name,need_direction=True):
    measure=w['measure'];m=measure/measure.sum();u=w['u'];f,df=weights(name,u)
    e=np.exp(1j*n*w['angle']);test=f*e
    I=m@test;value=.5*abs(I)**2
    record=dict(frequency=n,radial_profile=name,moment=[float(I.real),float(I.imag)],
                absolute_moment=float(abs(I)),squared_objective=float(value),
                normalized_dirichlet_and_angular_energies=w['energy'].tolist(),area=float(measure.sum()),
                stationary_residual=w['normalized_residual'],continuous_exclusion=False)
    if not need_direction:return record,None
    var=np.column_stack(((I.conjugate()*df*e).real,(I.conjugate()*(1j*n)*test).real))
    nodal=np.zeros((w['n'],2))
    local=(m[:,None]*var)[:,None,:]*w['values'][:,:,None]
    np.add.at(nodal,w['idx'].ravel(),local.reshape(-1,2))
    P=np.zeros_like(nodal)
    for j,(free,solve) in enumerate(zip(w['domains'],w['solvers'],strict=True)):P[free,j]=solve(nodal[free,j])
    dp=np.einsum('nki,nkd->ndi',w['phi'],P[w['idx']],optimize=True)
    inv=w['inv'];v=np.einsum('nij,naj->nai',inv,w['Dy']);a=np.einsum('nij,naj->nai',inv,dp)
    sym=np.einsum('nai,naj->nij',a,v);prod=np.einsum('nai,nai->n',dp,v)
    direct=(.5*m*((I.conjugate()*test).real-abs(I)**2))[:,None,None]*inv
    total=direct+.5*measure[:,None,None]*(sym+sym.swapaxes(1,2)-prod[:,None,None]*inv)
    g=np.zeros_like(S.q)
    for i in range(0,len(m),128):
        sl=slice(i,i+128);t,z=w['points'][sl].T;basis=np.stack((S.columns(t,z,1),S.columns(t,z,2)),axis=1)
        g+=2*np.einsum('nij,nia,njb->ab',total[sl],basis,w['T'][sl],optimize=True)
    return record,g.ravel()
