"""Rigid-gauged first/second spatial fields on one actual closed B11 sphere."""
import numpy as np
from scipy.linalg import eigh, null_space, solve
from math import comb
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def scalar_columns(y,centres,width,origin,D):
    x=y[:,0];r=x[:,None]-centres[None];v=np.exp(-np.einsum('nkd,nkd->nk',r,r)/(2*width**2))
    result=[]
    for i in range(6):
        aff=(y[:,0]-origin)/D if i==0 else y[:,i]/D
        if i==0:gauss=v
        elif i<3:gauss=-v*np.einsum('nkd,nd->nk',r,y[:,i])/width**2
        else:
            a,b=((1,1),(1,2),(2,2))[i-3]
            da=np.einsum('nkd,nd->nk',r,y[:,a]);db=np.einsum('nkd,nd->nk',r,y[:,b])
            h=np.einsum('nkd,nd->nk',r,y[:,i])+np.einsum('nd,nd->n',y[:,a],y[:,b])[:,None]
            gauss=v*(da*db/width**4-h/width**2)
        result.append(np.column_stack((np.full(len(x),float(i==0)),aff,gauss)))
    return result


def inner(T,H):
    return T@H.swapaxes(1,2)


def pack(g):
    return np.stack((g[:,0,0],2**.5*g[:,0,1],g[:,1,1]),axis=1)


def mixed(A,B):
    g=inner(A,B);return g+g.swapaxes(1,2)


def bases(g,ix,centres,width,origin,D):
    y=g.Y[ix];a=scalar_columns(y,centres,width,origin,D)
    return [np.hstack((b[ix].toarray(),v)) for b,v in zip(g.B,a,strict=True)]


def sites(g,n):
    # Keep one copy of each pole in the probability measure, with equal mass on the retained labels.
    keep=np.flatnonzero(((g.material[:,0]!=0)|(~np.isin(g.names,['lower-flat','upper-disk'])))|
                       ((np.arange(g.n)%g.angles)==0))
    return np.unique(keep[np.linspace(0,len(keep)-1,min(n,len(keep)),dtype=int)])


def block(A,v):
    return np.hstack([A*v[:,j,None] for j in range(3)])


@measured('B11_stationary_full_sphere_gauge_and_physical_strain_and_bending_matrices')
def formulate(grid,D):
    ids=sites(grid,1200);Y=grid.Y[ids];X=Y[:,0];centre=X.mean(axis=0)
    p=[np.argmax(np.linalg.norm(X-centre,axis=1))]
    dist=np.linalg.norm(X-X[p[0]],axis=1)
    for _ in range(23):
        j=np.argmax(dist);p.append(j);dist=np.minimum(dist,np.linalg.norm(X-X[j],axis=1))
    centres=np.vstack([X[p],X[p]]);width=np.r_[np.full(len(p),.15*D),np.full(len(p),.34*D)]
    b=bases(grid,ids,centres,width,centre,D);n=len(X)
    ev,W=eigh(b[0].T@b[0]/n)
    use=ev>max(ev[-1]*1e-9,1e-13);M=W[:,use]/np.sqrt(ev[use])
    C=[B@M for B in b];m=M.shape[1];xx=X-centre
    constraint=[]
    for e in np.eye(3):
        constraint.append(block(C[0],np.broadcast_to(e,X.shape)).mean(axis=0))
        constraint.append(block(C[0],np.cross(e,xx)).mean(axis=0))
    Z=null_space(np.array(constraint),rcond=1.e-10)
    if Z.shape[1]!=3*m-6:raise ValueError('six physical rigid gauges must be independent')
    T=Y[:,1:3];g=inner(T,T);L=np.linalg.inv(np.linalg.cholesky(g));A=L@T
    DU=np.einsum('nij,njm->nim',L,np.stack(C[1:3],axis=1))
    J0=2*block(DU[:,0],A[:,0]);J1=2**.5*(block(DU[:,0],A[:,1])+block(DU[:,1],A[:,0]));J2=2*block(DU[:,1],A[:,1])
    J=np.stack((J0,J1,J2),axis=1).reshape(3*n,-1)@Z
    gamma=np.linalg.solve(g,np.einsum('nid,njd->nij',T,Y[:,3:])).swapaxes(1,2)
    cov=np.stack(C[3:],axis=1)-np.einsum('nai,nim->nam',gamma,np.stack(C[1:3],axis=1))
    B=cov[:,[0,1,1,2]].reshape(n,2,2,m)
    B=np.einsum('nai,nbj,nijm->nabm',L,L,B)
    H=np.stack((B[:,0,0],2**.5*B[:,0,1],B[:,1,1]),axis=1).reshape(3*n,m)
    bh=H.T@H/n
    H2=Z.T@np.kron(np.eye(3),bh)@Z
    return dict(ii=ids,D=D,centre=centre,centres=centres,width=width,M=M,Z=Z,J=J,
                J2=J.T@J/n,H2=H2,DU=DU,dimension=len(ev),retained=m,labels=n,
                centre_covariance=(xx.T@xx)/n)


@measured('B11_two_joint_spatial_coefficients_per_actual_rigid_free_bending_mode')
def modes(f):
    J=f['J'];n=f['labels'];Z=f['Z'];m=f['retained'];M=f['M'];out=[]
    def lift(v):return M@(Z@v).reshape(3,m).T
    for alpha in (.001,.015,.12):
        B=f['J2']+(alpha*f['D'])**2*f['H2'];e,W=eigh(B,subset_by_index=(0,3))
        for k in (0,1,2,3):
            v=W[:,k];Du=np.einsum('nam,md->nad',f['DU'],(Z@v).reshape(3,m).T)
            rhs=-pack(inner(Du,Du)).ravel()
            V=solve(B+2.e-7*np.eye(len(v)),J.T@rhs/n,assume_a='pos')
            out.append(dict(alpha=alpha,index=k,eigenvalue=float(e[k]),U=lift(v),V=lift(V),
                linear_rms=float(np.sqrt(np.mean((J@v)**2))),quadratic_residual_rms=float(np.sqrt(np.mean((J@V-rhs)**2)))))
    return out


@measured('B11_actual_closed_shape_fields_values_and_both_derivative_orders')
def fields(g,ids,f,co):
    b=bases(g,ids,f['centres'],f['width'],f['centre'],f['D'])
    return np.stack([x@co for x in b],axis=1)


def bernstein(A,end):
    return np.stack([sum(A[j]*(comb(k,j)/comb(4,j))*end**j for j in range(k+1)) for k in range(5)])


def quartic(y,u,v):
    T=y[:,1:3];L=np.linalg.inv(np.linalg.cholesky(inner(T,T)))
    T=L@T;U=L@u[:,1:3];V=L@v[:,1:3]
    return np.stack((np.zeros((len(y),2,2)),mixed(T,U),inner(U,U)+mixed(T,V),mixed(U,V),inner(V,V)))


def metric_time_bounds(a,end,cells=12):
    bounds=np.zeros(a.shape[1]);observed=np.zeros_like(bounds)
    for i in range(cells):
        t=i*end/cells;d=end/cells
        loc=np.stack([sum(comb(j,k)*a[j]*t**(j-k) for j in range(k,5)) for k in range(5)])
        b=bernstein(loc,d)
        bounds=np.maximum(bounds,np.max(abs(np.linalg.eigvalsh(b)),axis=(0,2)))
        observed=np.maximum(observed,np.max(abs(np.linalg.eigvalsh(b[[0,-1]])),axis=(0,2)))
    return bounds,observed
