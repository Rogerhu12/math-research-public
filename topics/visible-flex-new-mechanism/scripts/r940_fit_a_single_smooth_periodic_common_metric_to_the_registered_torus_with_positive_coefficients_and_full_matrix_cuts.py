"""A finite periodic common tensor reconstructed from all physical time samples.

A coefficient matrix at every control vertex represents a positive correction
to the pre-existing, fixed covariant tensor, expressed in its Cholesky frame.
All spatial basis weights used in the reconstruction are nonnegative and sum
to one. The old tensor itself is obtained by setting every coefficient to I.
"""
import numpy as np


from r940_compute_three_true_material_derivatives_of_the_composed_parallel_torus_and_check_its_three_scalar_residuals import spline_all

def design(z,ni,nj):
    return spline_all(z,ni,nj)[0]

def normalized_correction(labels,coefficients):
    ni,nj=coefficients.shape[:2]
    A=unpacked(design(labels,ni,nj)@packed(coefficients).reshape(-1,3))
    if np.linalg.eigvalsh(A)[:,0].min() <= 0:
        raise ArithmeticError("correction lost positive definiteness")
    return A

def combine_with_frozen_whitener(labels,coefficients,old_whitener):
    S=normalized_correction(labels,coefficients)
    # Lc^{-1} Lold^{-1} whitens Lold S Lold^T.
    return np.linalg.solve(np.linalg.cholesky(S),old_whitener)

def packed(M):
    return np.stack((M[...,0,0],M[...,0,1],M[...,1,1]),axis=-1)

def unpacked(a):
    return a[...,[0,1,1,2]].reshape((*a.shape[:-1],2,2))

def price(W):
    v=np.linalg.eigvalsh(W)
    worst=np.unravel_index(np.abs(np.log(v)).argmax(),v.shape)
    return dict(log=float(np.abs(np.log(v)).max()),relative=float(abs(v-1).max()),
                rms=float(np.mean(np.log(v)**2)**.5),worst=list(map(int,worst)))

def anchor_and_filter(raw,amount):
    if not (0 <= amount <= 1):
        raise ValueError("convex blend outside [0,1]")
    return (1-amount)*np.eye(2)+amount*raw

def frame_coefficients(z,old_whitener):
    # Only the old frame values on a complete rectangular lattice enter.
    # The returned coefficients define a new C4 fixed frame everywhere.
    u,iu=np.unique(z[:,0],return_inverse=True)
    v,iv=np.unique(z[:,1],return_inverse=True)
    nu,nv=len(u),len(v)
    if len(z)!=nu*nv or len(np.unique(iu*nv+iv))!=len(z):
        raise ValueError("reference lattice incomplete")
    for grid in (u,v):
        if np.max(abs(np.diff(np.r_[grid,grid[0]+1])*len(grid)-1))>2e-9:
            raise ValueError("reference lattice must be periodic uniform")
    parent=np.linalg.inv(old_whitener)
    # A symmetric square root also defines the same SPD reference. Taking the
    # Cholesky factor here removes any original choice of orthonormal gauge.
    L=np.linalg.cholesky(parent@parent.swapaxes(1,2))
    value=np.empty((nu,nv,3))
    value[iu,iv]=np.stack((np.log(L[:,0,0]),L[:,1,0]/L[:,0,0],np.log(L[:,1,1])),axis=-1)
    def symbol(n):
        f=2*np.pi*np.fft.fftfreq(n)
        return (66+52*np.cos(f)+2*np.cos(2*f))/120.
    factor=symbol(nu)[:,None]*symbol(nv)[None,:]
    coeff=np.fft.ifft2(np.fft.fft2(value,axes=(0,1))/factor[:,:,None],axes=(0,1)).real
    return coeff,np.array([u[0],v[0]])

def explicit_whitener(z,coef,offset):
    nu,nv=coef.shape[:2]
    c=design((z-offset)%1.,nu,nv)@coef.reshape(-1,3)
    L=np.zeros((len(z),2,2))
    L[:,0,0]=np.exp(c[:,0]);L[:,1,1]=np.exp(c[:,2]);L[:,1,0]=c[:,1]*L[:,0,0]
    return np.linalg.inv(L)
def support_rows(G,D,zids,vectors):
    from scipy import sparse
    v=np.asarray(vectors)
    zids=np.asarray(zids,dtype=int)
    v/=np.linalg.norm(v,axis=1)[:,None]
    rr=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=-1)
    sup=np.einsum('pi,tpij,pj->tp',v,G[:,zids],v,optimize=True)
    if np.min(sup)<=0:raise ArithmeticError("nonpositive directional metric")
    a=D[zids]
    blocks=[a.multiply(rr[:,i,None]) for i in range(3)]
    M=sparse.hstack(blocks,format='csr')
    k=len(zids)
    top=sparse.hstack((-M,sparse.csr_matrix((k,1))),format='csr')
    bot=sparse.hstack((M,sparse.csr_matrix(-sup.min(0)[:,None])),format='csr')
    return sparse.vstack((top,bot),format='csr'),np.r_[-sup.max(0),np.zeros(k)]

def fit_positive_common_tensor(z,G,ni,nj,rounds=24,exchange=96):
    from scipy import sparse
    from scipy.optimize import linprog
    D=design(z,ni,nj)
    n=ni*nj
    ids=np.tile(np.arange(len(z)),4)
    v=np.repeat([[1.,0.],[0.,1.],[1.,1.],[1.,-1.]],len(z),axis=0)
    A,b=support_rows(G,D,ids,v)
    batches=[(0,A.shape[0],ids.copy(),v.copy())]
    # A diagonally dominant SPD cone is imposed on every coefficient,
    # including at sites independent of the training layout.
    I=sparse.eye(n,format='csr')
    Z=sparse.csr_matrix((n,n))
    safety=sparse.vstack([sparse.hstack(x,format='csr') for x in
        ((-I,-I,Z),(-I,I,Z),(Z,-I,-I),(Z,I,-I))],format='csr')
    A=sparse.vstack((A,sparse.hstack((safety,sparse.csr_matrix((4*n,1))),format='csr')),format='csr')
    b=np.r_[b,np.full(4*n,-.05)]
    objective=np.r_[np.zeros(3*n),1.]
    best=None
    trace=[]
    for turn in range(rounds):
        lp=linprog(objective,A_ub=A,b_ub=b,bounds=[(None,None)]*(3*n)+[(1,None)],
                   method='highs',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        if not lp.success:raise ArithmeticError(lp.message)
        q=float(lp.x[-1])
        cp=lp.x[:-1].reshape(3,n).T
        C=unpacked(D@cp)
        low,lv=np.linalg.eigh(C[None]-G)
        high,hv=np.linalg.eigh(q*G-C[None])
        ev=np.minimum(low[...,0],high[...,0])
        evz=ev.min(axis=0);worst=float(-evz.min())
        coeff=(1+q)/(2*q)*unpacked(cp).reshape(ni,nj,2,2)
        Q=np.linalg.inv(np.linalg.cholesky((1+q)/(2*q)*C))
        exact=price(Q[None]@G@Q.swapaxes(1,2)[None])
        tr=dict(iteration=turn,q=q,relaxation_epsilon=(q-1)/(q+1),largest_negative=worst,
                measured=exact,rows=A.shape[0])
        if best is None or exact['relative']<best[0]:
            loads=[]
            for start,stop,where,dirs in batches:
                dual=lp.ineqlin.marginals[start:stop]
                if np.max(abs(dual))>1e-11:
                    loads.extend(direction_metadata(G,where,dirs,q,dual))
            best=(exact['relative'],coeff.copy(),loads)
        trace.append(tr)
        if worst<=2.e-8:break
        zids=np.flatnonzero(evz<-1.e-8)
        zids=zids[np.argsort(evz[zids])[:exchange]]
        tids=ev[:,zids].argmin(axis=0)
        v=np.where((low[tids,zids,0]<high[tids,zids,0])[:,None],
                   lv[tids,zids,:,0],hv[tids,zids,:,0])
        aa,bb=support_rows(G,D,zids,v)
        batches.append((A.shape[0],A.shape[0]+aa.shape[0],zids.copy(),v.copy()))
        A=sparse.vstack((A,aa),format='csr')
        b=np.r_[b,bb]
    return best[1],trace,best[2]

def matjet(A,B):
    op=lambda i,j:A[:,i]@B[:,j]
    return np.stack((op(0,0),op(1,0)+op(0,1),op(2,0)+op(0,2),
        op(3,0)+2*op(1,1)+op(0,3),op(4,0)+op(1,2)+op(2,1)+op(0,4),
        op(5,0)+2*op(2,2)+op(0,5)),axis=1)

def scalarjet(a,b):
    return matjet(a[:,:,None,None],b[:,:,None,None])[:,:,0,0]

def expjet(r):
    e=np.exp(r[:,0])
    return e[:,None]*np.stack((np.ones(len(e)),r[:,1],r[:,2],
        r[:,3]+r[:,1]**2,r[:,4]+r[:,1]*r[:,2],r[:,5]+r[:,2]**2),axis=1)

def curvature_and_area(z,coef,frame,offset):
    from r940_compute_three_true_material_derivatives_of_the_composed_parallel_torus_and_check_its_three_scalar_residuals import spline_all
    nu,nv=coef.shape[:2]
    C=unpacked(np.stack([D@packed(coef).reshape(-1,3) for D in spline_all(z,nu,nv)],axis=1))
    nu,nv=frame.shape[:2]
    r=np.stack([D@frame.reshape(-1,3) for D in spline_all((z-offset)%1,nu,nv)],axis=1)
    L=np.zeros((len(z),6,2,2));L[:,:,0,0]=expjet(r[:,:,0]);L[:,:,1,1]=expjet(r[:,:,2])
    L[:,:,1,0]=scalarjet(r[:,:,1],L[:,:,0,0])
    H=matjet(matjet(L,C),L.swapaxes(2,3));g,dg,inv=H[:,0],H[:,1:3],np.linalg.inv(H[:,0])
    G=np.empty((len(H),2,2,2))
    for i in range(2):
        for j in range(2):
            for k in range(2):
                G[:,i,j,k]=.5*(dg[:,j,i,k]+dg[:,k,i,j]-dg[:,i,j,k])
    c=lambda a,b:np.einsum('pi,pij,pj->p',a,inv,b,optimize=True)
    R=H[:,4,0,1]-.5*(H[:,5,0,0]+H[:,3,1,1])+c(G[:,:,0,1],G[:,:,0,1])-c(G[:,:,0,0],G[:,:,1,1])
    A=np.sqrt(np.linalg.det(g));return R/A**2,A

def check_exact_examples():
    from numpy.testing import assert_allclose
    u,v=np.meshgrid((np.arange(5)+.23)/5,(np.arange(5)+.41)/5,indexing='ij')
    z=np.stack((u.ravel(),v.ravel()),axis=1)
    G=np.broadcast_to(np.eye(2),(3,len(z),2,2)).copy()
    G[0]*=.8;G[2]*=1.2
    coeff,trace,_=fit_positive_common_tensor(z,G,3,3,rounds=5)
    assert_allclose(trace[-1]['q'],1.5,atol=1e-8,rtol=0)
    H=normalized_correction(z,coeff)
    assert_allclose(H,np.broadcast_to(np.eye(2),H.shape),atol=2e-7,rtol=0)
    L=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
    L[:,0,0]=np.exp(.21*np.cos(2*np.pi*z[:,0]))
    L[:,1,0]=.03*np.sin(2*np.pi*z[:,1]);L[:,1,1]=np.exp(.17*np.sin(2*np.pi*z[:,1]))
    ref,ofs=frame_coefficients(z,np.linalg.inv(L))
    assert_allclose(explicit_whitener(z,ref,ofs),np.linalg.inv(L),atol=4e-13,rtol=0)
    return dict(exact_q=float(trace[-1]['q']),realized=trace[-1]['measured'],
                largest_site_error=float(abs(H-np.eye(2)).max()))

def direction_metadata(G,zids,vectors,q,multipliers):
    # Given the paired lower and upper directional rows of support_rows.
    # HiGHS reports objective marginals with respect to RHS, so active
    # nonnegative Lagrange multipliers have the opposite sign.
    ids=np.asarray(zids,dtype=int)
    v=np.asarray(vectors).copy()
    v/=np.linalg.norm(v,axis=1)[:,None]
    s=np.einsum('pi,tpij,pj->tp',v,G[:,ids],v,optimize=True)
    hi=s.argmax(axis=0);lo=s.argmin(axis=0)
    lam=np.maximum(0.,-np.asarray(multipliers))
    weights=np.r_[lam[:len(ids)],-q*lam[len(ids):]]
    records=[]
    for k in np.flatnonzero(abs(weights)>1e-11):
        at=k%len(ids)
        records.append((int(hi[at] if k<len(ids) else lo[at]),int(ids[at]),
                        v[at].copy(),float(weights[k])))
    return records
