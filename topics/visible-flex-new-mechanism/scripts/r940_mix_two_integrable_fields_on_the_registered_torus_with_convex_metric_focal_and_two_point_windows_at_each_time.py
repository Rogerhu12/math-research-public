"""Mix two returned integrable torus fields in all three spatial directions on each true time slice."""
import numpy as np
from scipy.optimize import linprog



def trial(base,fields,weights):
    return base+np.einsum('a,a...->...',weights,fields)


def spectral_cuts(T,E,point):
    # The upper bound uses the exact quadratic. The lower bound uses its affine
    # tangent at the baseline; both inequalities remain convex in the two weights.
    U=trial(T,E,point)
    cross=np.einsum('nip,anjp->anij',T,E)
    deriv=cross+cross.swapaxes(-1,-2)
    upper=U@U.swapaxes(-1,-2)
    lower=trial(T@T.swapaxes(-1,-2),deriv,point)
    result=[]
    for k,sgn,A in ((1,1.,upper),(0,-1.,lower)):
        values,V=np.linalg.eigh(A)
        scores=sgn*(values[:,k]-1)
        idx=np.argsort(scores)[-12:]
        v=V[idx,:,k]
        if k==0:
            grad=-np.einsum('ni,anij,nj->na',v,deriv[:,idx],v)
        else:
            y=np.einsum('ni,nij->nj',v,U[idx])
            z=np.einsum('ni,anij->anj',v,E[:,idx])
            grad=2*np.einsum('nj,anj->na',y,z)
        result.extend((grad[i],scores[n],0) for i,n in enumerate(idx))
    return result


def selected_indices(F,fun):
    X=F[:,0];T=F[:,1:3];n=np.cross(T[:,0],T[:,1])
    lengths=np.linalg.norm(n,axis=1)
    if lengths.min()<1e-10:raise ArithmeticError('degenerate mixing trial')
    n/=lengths[:,None]
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    H=F[:,[3,4,4,5]].reshape(-1,2,2,3)
    k,V=np.linalg.eigh(L@np.einsum('nijc,nc->nij',H,n)@L.swapaxes(-1,-2))
    tang=[];pairs=[]
    ids=np.empty((len(n),2),dtype=np.int32);out=np.empty((len(n),2))
    fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(n),out,ids)
    for side,sign in enumerate((-1.,1.)):
        ii=np.argsort(sign*k[:,side])[-6:]
        direction=L[ii].swapaxes(-1,-2)@V[ii,:,side:side+1]
        tang.extend((int(i),v[:,0]) for i,v in zip(ii,direction))
        dd=X[ids[:,side]]-X
        ds=(dd*dd).sum(1)
        if np.min(ds)<=0:raise ArithmeticError('coincident trial stations')
        curv=abs(2*np.einsum('nd,nd->n',n,dd)/ds)
        ii=np.argsort(curv)[-8:]
        pairs.extend((int(i),int(ids[i,side])) for i in ii)
    return tang,pairs


def geometric_cuts(F,E,x,r,fun):
    # The original tangent projection is held fixed over the convex weight set.
    # Every exposed row is valid for both signs and all values of both weights.
    t,pairs=selected_indices(trial(F,E,x),fun)
    result=[]
    def cut(p,d,delta,scale,linear,factor):
        T=F[p,1:3];a=np.linalg.solve(T@T.T,T@d)
        y=d-T.T@a;D=delta-np.einsum('i,aid->ad',a,E[:,p,1:3])
        value=y+x@D;norm=np.linalg.norm(value)
        grad=(factor*r*(D@value)/norm if norm>1e-14 else np.zeros(2))-linear
        score=factor*r*norm-scale-x@linear
        result.append((grad/scale,score/scale,None))
    for p,v in t:
        q=np.asarray([v[0]*v[0],2*v[0]*v[1],v[1]*v[1]])
        d=q@F[p,3:6];delta=np.einsum('i,aid->ad',q,E[:,p,3:6])
        w=v@F[p,1:3];dw=np.einsum('i,aid->ad',v,E[:,p,1:3])
        cut(p,d,delta,w@w,2*dw@w,1.)
    for p,q in pairs:
        d=F[q,0]-F[p,0];delta=E[:,q,0]-E[:,p,0]
        cut(p,d,delta,d@d,2*delta@d,2.)
    return result


def register_at_time(T,E,F,W,Th,dTh,grid,H0,r,fun,max_changes,endpoint=None):
    # Variables are two weights and a nonnegative slack for each of the two
    # objectives. H rows guide the search; each accepted shape gets a fresh H solve.
    rows=[];rhs=[]
    center=np.zeros(2);tested=[]
    from affine_conformal_rows import Periods
    PH=Periods(Th.reshape(*grid,2,3))
    A=PH.inverse.reshape(-1,2,2);den=PH.density.reshape(-1)
    D=PH.D.reshape(-1,2,2);L=np.linalg.inv(np.linalg.cholesky(H0))
    value,v=np.linalg.eigh(L@PH.H@L.T)
    for j in range(2):
        z=D@(L.T@v[:,j]);a=(A@z[...,None])[...,0]
        S=den[:,None,None]*(.5*np.sum(z*a,axis=1)[:,None,None]*A-a[:,:,None]*a[:,None,:])
        der=2*np.einsum('nic,anic->a',S@Th,dTh)/len(Th)
        for sign in (-1.,1.):
            rows.append([*(sign*der),0.,-1.]);rhs.append(-sign*(value[j]-1))
    # Terminal displacement <= limit guarantees both motion signs and positive image motion.
    if endpoint is not None:
        norms,limit=endpoint
        for s in ((-1,-1),(-1,1),(1,-1),(1,1)):
            rows.append([*(norms*np.asarray(s)),0.,0.]);rhs.append(limit)
    for it in range(10):
        try:
            observed=spectral_cuts(T,E,center)+geometric_cuts(F,W,center,r,fun)
        except (ArithmeticError,np.linalg.LinAlgError):
            break
        for a,b,j in observed:
            row=[*a,0.,0.]
            if j is not None:row[2+j]=-1.
            rows.append(row);rhs.append(a@center-b)
        opt=linprog([0.,0.,1.,.08],A_ub=rows,b_ub=rhs,
             bounds=[(-x,x) for x in max_changes]+[(0.,2.),(0.,2.)],method='highs')
        if not opt.success:break
        nextpt=opt.x[:2]
        tested.append([*nextpt,opt.x[-2],opt.x[-1]])
        if np.linalg.norm(nextpt-center)<1e-6:break
        center=nextpt
    return np.asarray(tested).reshape(-1,4)
