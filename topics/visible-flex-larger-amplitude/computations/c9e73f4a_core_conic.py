"""Coupled sparse tangent step for archived native first-Gram witnesses and geometric walls."""
import numpy as np
from scipy import sparse
import clarabel


def tensor_norm(v):
    return .5*(abs(v[0]+v[2])+np.hypot(v[0]-v[2],2*v[1]))


def pencil_rows(J,r,sites):
    # In the source orthonormal frame the two affine pencils epsilon*Id ± R
    # are positive semidefinite iff the following two three-dimensional cones hold.
    A,B,C=[a[sites] for a in J]
    e,f,g=r[:,sites]
    mid,delta=.5*(A+C),.5*(A-C)
    rows=[];rhs=[];n=len(sites)
    row_order=np.arange(3*n).reshape(3,n).T.ravel()
    for sign in (-1,1):
        a=sparse.vstack((sign*mid,delta,B),format='csr')[row_order]
        eps=np.zeros(3*n);eps[::3]=1.
        rows.append(-sparse.hstack((a,eps[:,None]),format='csc'))
        rhs.append(np.column_stack((sign*(e+g)/2,(e-g)/2,f)).ravel())
    return sparse.vstack(rows,format='csc'),np.concatenate(rhs)


def assemble(bank,c):
    # Preserve independently varied shape and material coordinates. No normal
    # equation or least-squares gauge response restricts this conic subproblem.
    rs=[];js=[[] for _ in range(3)]
    for b,ix in bank.bank:
        r,_,J,S=b.evaluate(c,True,True);rs.append(r[:,ix])
        for j in range(3):
            a=sparse.csr_matrix(S[j][ix])
            js[j].append(sparse.hstack((a,sparse.csr_matrix((a.shape[0],1)),J[j][ix]),format='csr'))
    return np.concatenate(rs,axis=1),[sparse.vstack(a,format='csr') for a in js]


def program(r,J,guard,shape_trust,chart_limit=.007,iterations=20,frozen_from=None,profile_walls=None):
    m=guard.n
    bounds=np.r_[shape_trust,.008*guard.D,np.full(J[0].shape[1]-m-1,.05)]
    du=np.max([abs(j).max(axis=0).toarray().ravel() for j in J],axis=0)
    # Scale the cone variables independently by observable Gram and physical
    # curvature sensitivities. All accepted shapes must still be evaluated fully.
    bounds[m+1:]=np.minimum(bounds[m+1:],chart_limit/np.maximum(.04,du[m+1:]))
    if frozen_from is not None:bounds[m+1+frozen_from:]=0.
    bs=guard.sensitivity()
    bounds[:m]=np.minimum(bounds[:m],.9/np.maximum(bs*guard.D,1e-9))
    JS=[j.multiply(bounds).tocsr() for j in J];n=len(bounds)
    def worst(z):
        # Several peak rows in each ordered block plus the current global maxima.
        blocks=np.array_split(np.arange(len(z)),min(60,len(z)))
        return np.unique(np.r_[np.argsort(z)[-75:],*[b[np.argsort(z[b])[-2:]] for b in blocks]])
    active=worst(tensor_norm(r));x=np.zeros(n)
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1
    err=max(2e-12,min(2e-8,.0003*tensor_norm(r).max()))
    settings.max_iter=110;settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=err
    P=sparse.diags(np.r_[np.full(n,8e-8),0.],format='csc')
    diag=sparse.eye(n,format='csr')
    box=sparse.hstack((sparse.vstack((diag,-diag)),sparse.csr_matrix((2*n,1))),format='csc')
    # Full signed rotational-curvature inequalities in all design variables.
    extra=sparse.csc_matrix((0,n+1));er=np.empty(0)
    if profile_walls is not None:
        col,Pma,er=profile_walls
        if col+Pma.shape[1]!=n:raise ValueError('profile wall columns do not match both metric fields')
        Pma=Pma.multiply(bounds[col:]).tocsr()
        norm=np.maximum(abs(Pma).max(axis=1).toarray().ravel(),1e-8)
        extra=sparse.hstack((sparse.csr_matrix((len(er),col)),Pma.multiply((1/norm)[:,None]),sparse.csr_matrix((len(er),1))),format='csc')
        er=er/norm
    # guard receives a dummy zero metric: it generates genuine geometrical
    # matrix, diameter, finite normal-chord and material-witness constraints only.
    guard.separate(np.r_[np.zeros(m+1),np.ones(13)])
    history=[]
    for iteration in range(iterations):
        metric,br=pencil_rows(JS,r,active)
        rows=np.array(guard.rows)[:,:m+1]
        keep=np.any(rows!=0,axis=1)|((np.asarray(guard.rhs)<0)&np.all(np.asarray(guard.rows)[:,m+1:]==0,axis=1))
        wall=sparse.csr_matrix(rows[keep]*bounds[None,:m+1])
        hh=np.asarray(guard.rhs)[keep];norm=np.maximum(abs(wall).max(axis=1).toarray().ravel(),1e-8)
        wall=sparse.hstack((wall.multiply((1/norm)[:,None]),sparse.csr_matrix((len(hh),n-m))),format='csc')
        eq=sparse.vstack((metric,box,wall,extra),format='csc');rhs=np.r_[br,np.ones(2*n),hh/norm,er]
        cones=[clarabel.SecondOrderConeT(3) for _ in range(2*len(active))]
        cones.append(clarabel.NonnegativeConeT(2*n+len(hh)+len(er)))
        ans=clarabel.DefaultSolver(P,np.r_[np.zeros(n),1.],eq,rhs,cones,settings).solve()
        if str(ans.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(ans.status),history=history)
        x=np.array(ans.x[:-1]);physical=x*bounds;pred=r+np.array([j@x for j in JS])
        peak=tensor_norm(pred);add=worst(peak);add=add[peak[add]>ans.x[-1]+12*err]
        wall_add=guard.separate(np.r_[physical[:m+1],np.ones(13)])
        history.append(dict(cuts=len(active),new_geometric_rows=wall_add,predicted_max=float(peak.max()),active_epigraph=ans.x[-1]))
        fresh=np.setdiff1d(add,active)
        if not len(fresh) and not wall_add:break
        active=np.union1d(active,fresh)
    return physical,dict(status=str(ans.status),history=history)
