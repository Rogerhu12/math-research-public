"""Finite full Cartesian negative-curvature directions of the frozen weighted three-Gram loss."""
import warnings
import numpy as np
from scipy.linalg import eigh
from scipy import sparse as sp
from scipy.sparse.linalg import LinearOperator,lobpcg,splu
from r935_whole_core_sparse_cartesian_spline_differential import scaled


def form(direct,physical,settings):
    n=3*direct[0].basis.size
    H=sp.csr_matrix((n,n));g=np.zeros(n);R=sp.eye(n,format='csr')
    weights=[];bend=sp.csr_matrix((n//3,n//3))
    for d in direct:
        C=d.grid.B@d.grid.B.swapaxes(1,2)
        residual=C-np.eye(2)
        w=(settings['weight_floor']+np.linalg.norm(residual,axis=(1,2)))**settings['peak_power']
        w/=len(direct)*w.sum();weights.append(w)
        wr=np.tile(w,3);g+=d.jac.T@(wr*d.rows(C))
        Q=d.jac.T@scaled(d.jac,wr)
        Dy,Dp=d.units
        mixed=Dy.T@scaled(Dp,w*residual[:,0,1])
        scalar=Dy.T@scaled(Dy,w*residual[:,0,0])+Dp.T@scaled(Dp,w*residual[:,1,1])+mixed+mixed.T
        H+=Q+2*sp.block_diag([scalar]*3,format='csr')
        bending=d.physical_bending()
        bend+=bending.T@bending/(len(direct)*len(w))
    R+=settings['bending']**2*sp.block_diag([bend]*3,format='csr')
    P,allowed=physical;active=P[allowed<settings['physical_band']]
    if active.shape[0]:
        R+=settings['physical_weight']**2*(active.T@active)/active.shape[0]
    return (H+H.T)/2,g,(R+R.T)/2,weights


def polynomial(direct,co,weights):
    result=np.zeros(5)
    def dot(x,y,w):return np.einsum('n,nij,nij->',w,x,y)
    for d,w in zip(direct,weights,strict=True):
        B=d.grid.B;P=np.stack([a@co for a in d.units],axis=1)
        r=B@B.swapaxes(1,2)-np.eye(2)
        t=B@P.swapaxes(1,2);t=t+t.swapaxes(1,2)
        u=P@P.swapaxes(1,2)
        result+=np.array([dot(r,r,w)/2,dot(r,t,w),dot(t,t,w)/2+dot(r,u,w),
                          dot(t,u,w),dot(u,u,w)/2])
    return result


def stationary_points(c):
    der=np.polynomial.polynomial.polyder(c)
    if not np.any(der):return [-1.,0.,1.]
    roots=np.polynomial.polynomial.polyroots(der)
    return sorted({-1.,0.,1.,*[float(r.real) for r in roots if abs(r.imag)<1.e-9 and -1<r.real<1]})


def principal_seeds(direct,cfg):
    """Sample compact oscillations into the actual clamped spline controls; use their true finite derivatives later."""
    basis=direct[0].basis
    ids=np.argmax(np.abs(basis.radial.c),axis=0)
    knots=basis.radial.t
    radial=(knots[ids+1]+knots[ids+2]+knots[ids+3])/3
    u,p=np.meshgrid(radial,(2*np.pi/basis.count)*np.arange(basis.count),indexing='ij')
    u,p=u.ravel(),p.ravel()
    candidates=[];details=[]
    for j in direct:
        C=j.grid.B@j.grid.B.swapaxes(1,2);lam,e=np.linalg.eigh(C)
        for idx in np.argsort(lam[:,0])[:cfg['wave_sites']*60]:
            if lam[idx,0]>=1.:break
            y0=float(j.grid.y[idx]);p0=float(j.grid.p[idx])
            if not .035<y0<.965:continue
            if any(abs(y0-r['y'])<cfg['wave_width_y']*.6 and
                   abs(np.remainder(p0-r['p']+np.pi,2*np.pi)-np.pi)<cfg['wave_width_p']*.6 for r in details):continue
            a=j.grid.L[idx]@e[idx,:,0]
            delta_y=u-y0;delta_p=np.remainder(p-p0+np.pi,2*np.pi)-np.pi
            wy,wp=cfg['wave_width_y'],cfg['wave_width_p']
            gate=np.maximum(0.,1-(delta_y/wy)**2)**3*np.maximum(0.,1-(delta_p/wp)**2)**3
            if np.max(gate)<.05:continue
            wave=(a[0]*delta_y+a[1]*delta_p)/max(1e-12,np.hypot(a[0]*wy,a[1]*wp))
            normal=j.n[idx]
            for k in cfg['wave_frequencies']:
                for phase in (0.,np.pi/2):
                    height=gate*np.cos(k*wave+phase)
                    candidates.append((normal[:,None]*height[None,:]).ravel())
            details.append(dict(grid=j.grid.observer.id,y=y0,p=p0,short_eigenvalue=float(lam[idx,0]),
                          normal=normal.tolist(),material_covector=a.tolist()))
            if len(details)>=cfg['wave_sites']:break
        if len(details)>=cfg['wave_sites']:break
    return candidates,details


def seed_eigenvectors(H,R,initial,constraint,covector,count):
    if constraint is not None:
        initial=initial-constraint@(covector[None,:]@initial)
    mass=initial.T@(R@initial)
    eig,V=np.linalg.eigh((mass+mass.T)/2)
    keep=eig>max(1.e-17,eig.max()*1e-12)
    if not np.any(keep):raise ArithmeticError('all initial displacement columns vanish')
    B=initial@(V[:,keep]/np.sqrt(eig[keep])[None,:])
    K=B.T@(H@B);values,vec=eigh((K+K.T)/2)
    return values[:count],B@vec[:,:count]


def buckle(direct,physical,cfg):
    H,gradient,R,w=form(direct,physical,cfg)
    n=H.shape[0]
    lu=splu(R.tocsc())
    inverse=LinearOperator((n,n),matvec=lu.solve,matmat=lu.solve,dtype=float)
    normg=float(np.linalg.norm(gradient))
    constraint=lu.solve(gradient[:,None]) if normg>1.e-12 else None
    covector=None
    if constraint is not None:
        length=np.sqrt(float(constraint[:,0]@gradient))
        constraint/=length;covector=gradient/length
    count=min(cfg['eigenvectors'],max(1,(n-2)//6))
    seed=np.random.default_rng(cfg['seed']).normal(size=(n,count))
    seeds,patches=principal_seeds(direct,cfg)
    initial=np.column_stack([lu.solve(seed),*seeds])
    val0,X=seed_eigenvectors(H,R,initial,constraint,covector,count)
    directions=[('clamped compact and smooth subspace',i,X[:,i]) for i in range(X.shape[1])]
    messages=[]
    try:
        with warnings.catch_warnings(record=True) as emitted:
            warnings.simplefilter('always')
            val,vec=lobpcg(H,X,B=R,M=inverse,Y=constraint,largest=False,
                             maxiter=cfg['iterations'],tol=cfg['solver_tolerance'])
        messages=[str(m.message) for m in emitted]
        if not np.isfinite(val).all() or not np.isfinite(vec).all():raise ArithmeticError('nonfinite displacement spectrum')
        directions.extend(('full-space generalized eigensolver',i,vec[:,i]) for i in range(vec.shape[1]))
    except (ValueError,RuntimeError,ArithmeticError,np.linalg.LinAlgError) as ex:
        messages.append(str(ex))
    history=[];candidates=[]
    for branch,i,v in directions:
        Hv=H@v;Rv=R@v
        ratio=float((v@Hv)/(v@Rv))
        row=dict(branch=branch,value=ratio,residual=float(np.linalg.norm(Hv-ratio*Rv-
                 (covector*(constraint[:,0]@(Hv-ratio*Rv)) if constraint is not None else 0.))/max(1.,np.linalg.norm(Hv))),
                 weighted_gradient_dot=float(gradient@v))
        history.append(row)
        if ratio>=-cfg['negative_threshold']:continue
        c=v.reshape(3,-1).T.copy()
        c*=cfg['norm_budget']/np.max(np.linalg.norm(c,axis=1))
        flat=c.T.ravel();coeff=polynomial(direct,c,w)
        err=max(abs(gradient@flat-coeff[1]),abs(flat@(H@flat)-2*coeff[2]))
        if not np.isfinite(coeff).all() or err>cfg['identity_tolerance']*(1.+np.linalg.norm(coeff)):
            raise ArithmeticError('full Gram Hessian and finite quartic disagree')
        pts=stationary_points(coeff);values=np.polynomial.polynomial.polyval(pts,coeff)
        row.update(quartic=coeff.tolist(),scales=pts,losses=values.tolist(),derivative_identity_error=float(err))
        for sign in (-1,1):
            side=[j for j,t in enumerate(pts) if sign*t>0 and values[j]<coeff[0]]
            if not side:continue
            j=min(side,key=lambda k:values[k])
            q=pts[j]*c
            val_direct=sum(.5*np.einsum('n,nij,nij->',ww,C,C) for d,ww in zip(direct,w,strict=True)
                           for C in [d.gram(q)-np.eye(2)])
            if abs(val_direct-values[j])>cfg['identity_tolerance']*(1+abs(val_direct)):
                raise ArithmeticError('full finite three-Gram quartic replay mismatch')
            candidates.append((q,dict(method='negative second variation on the true finite Cartesian shell',
                  branch=branch,eigenvalue=ratio,scale=pts[j],initial_loss=coeff[0],actual_weighted_loss=val_direct,
                  eigenvector=i,side=sign,full_shape_columns=n)))
    candidates.sort(key=lambda obj:obj[1]['actual_weighted_loss'])
    return candidates[:cfg['offers']],dict(spectrum=history,columns=n,
           solver_messages=messages,actual_compressed_sites=patches,localized_spectrum=val0.tolist(),full_basis_second_variation=True,
           all_negative_modes_found=False,frozen_weights_per_current_entity=True)
