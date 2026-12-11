"""One balanced canonical area law shared by all measured phases of one physical torus."""
from types import SimpleNamespace
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from balanced_area_transport_on_the_torus import atoms,Transport


def quantile_means(d,n):
    x,w=atoms(d);ix=np.argsort(x);x=x[ix];w=w[ix];w=w/w.sum()
    aw=np.r_[0.,np.cumsum(w)];aw[-1]=1.
    integrals=np.r_[0.,np.cumsum(w*x)]
    grid=np.linspace(0.,1.,n+1);ii=np.searchsorted(aw,grid,side='right')-1;ii=np.clip(ii,0,len(x)-1)
    F=integrals[ii]+(grid-aw[ii])*x[ii]
    return n*np.diff(F)


def center(samples,reference,order=192):
    q=np.asarray([quantile_means(d,order) for d in samples])
    count,n=q.shape;nv=n+count*n+1
    ri=[];ci=[];vv=[];rhs=[]
    def row(cols,vals,upper):
        ri.extend([len(rhs)]*len(cols));ci.extend(cols);vv.extend(vals);rhs.append(float(upper))
    for j in range(n-1):row([j,j+1],[1.,-1.],0.)
    for t,z in enumerate(q):
        ii=n+t*n+np.arange(n)
        for j in range(n):
            row([j,ii[j]],[1.,-1.],z[j]);row([j,ii[j]],[-1.,-1.],-z[j])
        row(list(ii)+[nv-1],[1/n]*n+[-1.],0.)
    A=coo_matrix((vv,(ri,ci)),shape=(len(rhs),nv)).tocsr()
    ae=coo_matrix(([1/n]*n,([0]*n,np.arange(n))),shape=(1,nv)).tocsr()
    result=linprog(np.r_[np.zeros(nv-1),1.],A_ub=A,b_ub=rhs,A_eq=ae,b_eq=[.5],
                   bounds=[(0.,1.)]*n+[(0.,None)]*(nv-n),method='highs')
    if not result.success:raise ArithmeticError(('common balanced law',result.message))
    # Sorting preserves the mean and cannot increase distances to any ordered source.
    z=np.sort(result.x[:n]);z=.5+(1.-2e-10)*(z-z.mean())
    if z.min()<=0 or z.max()>=1 or abs(z.mean()-.5)>5e-15:raise ArithmeticError('invalid balanced probability')
    c=SimpleNamespace(p=reference.p,u=np.sqrt(2*z),v=np.sqrt(2*(1-z)))
    distances=[Transport(d,c).value for d in samples]
    hi=float(max(distances));lo=float(result.fun)
    if lo-hi>2e-7 or hi-lo>.5/n+2e-7:raise ArithmeticError(('inconsistent conditional quantile bracket',lo,hi))
    return c,dict(order=n,projected_radius=lo,attained_radius=hi,distances=distances,quantiles=z.tolist(),
                  largest_original_projection=float(max(abs(row.mean()-.5) for row in q)))
