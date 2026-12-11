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
        grad=(factor*r*(D@value)/norm if norm>1e-14 else np.zeros(D.shape[0]))-linear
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


class ConcaveArea:
    """A concave lower area with two squared loads for any number of fields."""
    def __init__(self,T,E):
        raw=np.cross(T[:,0],T[:,1]);self.j=np.linalg.norm(raw,axis=1)
        if np.any(self.j<=0):raise ArithmeticError('singular baseline tangent plane')
        N=raw/self.j[:,None]
        self.linear=np.einsum('ni,ani->na',N,np.cross(E[:,:,0],T[None,:,1])+np.cross(T[None,:,0],E[:,:,1]))
        L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        B=np.einsum('anik,njk->anji',L[None]@E,L@T)
        # The image of the old whitened tangent frame is the identity. The
        # anti-complex-linear part of a load has two real entries at each site.
        self.anti=np.stack((B[:,:,0,0]-B[:,:,1,1],B[:,:,1,0]+B[:,:,0,1]),axis=2).transpose(1,2,0)
        self.anti=self.anti*(.5*np.sqrt(self.j))[:,None,None]

    def value_grad(self,c):
        y=self.anti@c
        return self.j+self.linear@c-(y*y).sum(1),self.linear-2*np.einsum('ni,nia->na',y,self.anti)


class MarkedEnergyBound:
    """Convex finite upper bounds on the marked primal and dual energies."""
    def __init__(self,T,E,grid,Htarget):
        from affine_conformal_rows import Periods
        p=Periods(T.reshape(*grid,2,3))
        self.area=ConcaveArea(T,E)
        D=p.D.reshape(-1,2,2);R=np.array([[0.,-1.],[1.,0.]])
        potential=R.T@D
        C=np.linalg.cholesky(Htarget)
        # Q=R D R^T is divergence-free with mean I. The primal numerator is
        # T^T R^T D; the dual numerator is T^T Q. The overall dual minus sign
        # drops out of the squared norm.
        right=[potential@np.linalg.inv(C).T,potential@R.T@C]
        self.base=[np.swapaxes(T,-1,-2)@P for P in right]
        self.fields=[np.swapaxes(E,-1,-2)@P for P in right]

    def evaluate(self,c):
        area,grad=self.area.value_grad(c)
        ratio=area/self.area.j
        if ratio.min()<=1.e-8:
            ix=np.argsort(ratio)[:12]
            return [(-grad[i]/self.area.j[i],1.e-8-ratio[i],None) for i in ix],[],[]
        rows=[];matrices=[];derivatives=[]
        for base,dU in zip(self.base,self.fields):
            U=trial(base,dU,c)
            M=np.einsum('nic,nid,n->cd',U,U,1/area)/len(U)
            partial=np.einsum('anic,nid,n->acd',dU,U,1/area)
            dM=(partial+partial.swapaxes(-1,-2)-np.einsum('na,nic,nid,n->acd',grad,U,U,1/area**2))/len(U)
            matrices.append(M);derivatives.append(dM)
            v,Z=np.linalg.eigh(M)
            for k in (0,1):
                rows.append((np.einsum('i,aij,j->a',Z[:,k],dM,Z[:,k]),float(v[k]-1),1))
        return rows,matrices,derivatives

    def rows(self,c):
        return self.evaluate(c)[0]

    def check(self,T,E,grid,target,c):
        from affine_conformal_rows import Periods
        _,M,A=self.evaluate(c);direction=np.array([.71,-.63]);step=2.**-15
        if not M:return None
        B=self.evaluate(c+step*direction)[1];D=self.evaluate(c-step*direction)[1]
        if not B or not D:return None
        H=Periods(trial(T,E,c).reshape(*grid,2,3)).H
        C=np.linalg.cholesky(target);L=np.linalg.inv(C)
        true=[L@H@L.T,C.T@np.linalg.inv(H)@C]
        lower=min(float(np.linalg.eigvalsh(m-u)[0]) for m,u in zip(M,true))
        error=max(float(np.max(abs((b-d)/(2*step)-np.einsum('a,aij->ij',direction,a)))) for b,d,a in zip(B,D,A))
        return [lower,error]


class PolarAreaWindow:
    def __init__(self,T):
        left,_,right=np.linalg.svd(T,full_matrices=False)
        self.Q=right.swapaxes(-1,-2)@left.swapaxes(-1,-2)

    def lower_cuts(self,U,E,level):
        A=U@self.Q
        v,Z=np.linalg.eigh(.5*(A+A.swapaxes(-1,-2)))
        values=level-v[:,0];idx=np.argsort(values)[-12:]
        x=Z[idx,:,0];q=self.Q[idx]@x[...,None]
        grad=-np.einsum('ni,anij,nj->na',x,E[:,idx],q[:,:,0])
        return [(r,values[j],None) for j,r in zip(idx,grad)]


def area_spectrum_cuts(T,E,c,area,eps):
    U=trial(T,E,c)
    vals,V=np.linalg.eigh(U@U.swapaxes(-1,-2))
    v=V[:,:,1];z=np.einsum('ni,nij->nj',v,U)
    s=np.sqrt(np.maximum(0.,vals[:,1]))
    ds=np.einsum('ni,anij,nj->na',v,E,z)/np.maximum(1.e-14,s)[:,None]
    rows=[]
    bounds=[(s-np.sqrt(1.+eps),ds)]
    if isinstance(area,PolarAreaWindow):
        rows.extend(area.lower_cuts(U,E,np.sqrt(1.-eps)))
    else:
        mass,dm=area.value_grad(c)
        bounds.append((np.sqrt(1.-eps)*s-mass,np.sqrt(1.-eps)*ds-dm))
    for value,grad in bounds:
        for i in np.argsort(value)[-12:]:
            rows.append((grad[i],value[i],None))
    return rows


def register_at_time(T,E,F,W,Th,dTh,grid,H0,r,fun,max_changes,endpoint=None,finite_epsilon=None,polar=False,harmonic_weight=.08,physical_window=None):
    # All coefficients act on the whole surface. The optional terminal limit
    # bounds the sum of per-field displacement weights times |coefficient|.
    m=len(max_changes);center=np.zeros(m);tested=[]
    energy=MarkedEnergyBound(Th,dTh,grid,H0)
    area=(PolarAreaWindow(T) if polar else ConcaveArea(T,E)) if finite_epsilon is not None else None
    rows=[];rhs=[]
    for k in range(m):
        for sign in (-1.,1.):
            row=np.zeros(2*m+2);row[k]=sign;row[m+k]=-1.
            rows.append(row);rhs.append(0.)
    if endpoint is not None:
        norms,limit=endpoint
        row=np.zeros(2*m+2);row[m:2*m]=norms
        rows.append(row);rhs.append(limit)
    bounds=[(-x,x) for x in max_changes]+[(0.,x) for x in max_changes]+[(0.,2.),(0.,2.)]
    cost=np.r_[np.zeros(m),np.full(m,1e-5),1.,harmonic_weight]
    if area is not None:
        # The fixed spectral window already specifies both sides, leaving the
        # marked harmonic bounds and the small size tie-breaker as the objective.
        cost[-2]=0.;bounds[-2]=(0.,0.)
    for _ in range(10):
        try:
            if physical_window is not None:
                observed=physical_window.rows(center)
            elif area is None:
                observed=spectral_cuts(T,E,center)
            else:
                observed=area_spectrum_cuts(T,E,center,area,finite_epsilon)
            observed+=geometric_cuts(F,W,center,r,fun)+energy.rows(center)
        except (ArithmeticError,np.linalg.LinAlgError):
            break
        for grad,value,obj in observed:
            row=np.zeros(2*m+2);row[:m]=grad
            if obj is not None:row[2*m+obj]=-1.
            rows.append(row);rhs.append(grad@center-value)
        opt=linprog(cost,A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
        if not opt.success:break
        controls=opt.x[:m]
        tested.append([*controls,opt.x[-2],opt.x[-1]])
        if np.linalg.norm(controls-center)<1e-6:break
        center=controls
    return np.asarray(tested).reshape(-1,m+2)
