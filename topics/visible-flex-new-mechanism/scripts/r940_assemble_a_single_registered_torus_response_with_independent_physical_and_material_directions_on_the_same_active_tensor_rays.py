"""Linear response of physical shape, material labels and one target tensor in a single coordinate system."""
from unittest.mock import patch
import numpy as np
import clarabel
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_relabel_the_actual_gaussian_torus_through_globally_positive_material_shears_under_the_complete_time_pair_and_tensor_extrema as material

field=material.field
pair=material.pair
base=material.base

def physical_guards(model,ordinary,opposite):
    bank={}
    class Captured(Exception):
        pass
    def keep(c,*,A_ub,b_ub,bounds,**kwargs):
        bank.update(A=A_ub,b=b_ub,bounds=bounds)
        raise Captured
    with patch.object(field,"linprog",keep):
        try:
            model.solve(ordinary,opposite,{},0)
        except Captured:
            pass
    A=bank["A"].tocsr();b=bank["b"]
    rho=A.getcol(model.n-2).toarray().ravel()
    ids=np.flatnonzero(abs(rho)>1e-12)
    return A[ids],b[ids],rho[ids]>0,bank["bounds"]

def ray_parts(model,B,W,matids,i,p,u):
    w=W[i,p];T=w[1:3];v=u@T;vv=v@v
    mv=material.ray_load(w,u,B,p)
    columns=[];values=[]
    for k,a in field.knot_pair(model.t[i],model.knots):
        wt,y=field.jets(w[:1],model.centers[k],model.width)
        world=2*np.outer(wt[0]*(y[0]@v),v)/vv
        columns.extend((model.kcols[k],matids[k]))
        values.extend((a*world.ravel(),a*mv))
    return columns,values

def combined_response(model,chart,W,H,z,ordinary,opposite,baseline,table,nx,ny):
    nk=model.nk
    nc=2*len(chart.free)
    nm=nk*nc
    shift=model.n
    matids=np.arange(shift,shift+nm).reshape(nk,nc)
    ep=shift+nm;slack=ep+1;n=slack+1
    rows=field.Rows(n);B=chart.basis(z)
    white=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    gaps,low,high,rays,_=table
    for i,w in enumerate(W):
        T=w[:,1:3]
        lam,E=base.spectral(T@base.transpose(T),white)
        logs=np.log(lam)
        for side,sg in ((0,-1),(1,1)):
            sites=np.unique(np.r_[np.argsort(sg*logs[:,side])[-11:],base.top_sites(sg*logs[:,side],6,.045)]).astype(int)
            for p in sites:
                u=E[p,:,side]
                c,v=ray_parts(model,B,W,matids,i,p,u)
                hh=np.einsum("i,ijc,j->c",u,model.basis[p,0],u)
                rows.add(c+[model.hcols,[model.n-1]],[sg*x for x in v]+[-sg*hh,[-1]],-sg*logs[p,side])
    metric_rows=len(rows.bounds)
    sites=np.unique(np.r_[np.argsort(gaps)[-145:],base.top_sites(gaps,z,110,.028)]).astype(int)
    for p in sites:
        columns=[];values=[];u=rays[p]
        for i,sign in ((low[p],-.5),(high[p],.5)):
            cc,vv=ray_parts(model,B,W,matids,int(i),p,u)
            columns.extend(cc);values.extend(sign*x for x in vv)
        rows.add(columns+[[ep]],values+[[-1]],-gaps[p])
    A,b=rows.matrix()
    P,bp,moving,bounds=physical_guards(model,ordinary,opposite)
    new=sparse.hstack((P,sparse.csr_matrix((len(bp),nm+1)),sparse.csr_matrix(-moving[:,None].astype(float))),format="csr")
    AA=sparse.vstack((A,new),format="csr")
    rhs=np.r_[b,bp];reserve=max(0.,-float(np.min(bp[moving])))
    lo=np.r_[[a for a,b in bounds],np.full(nm,-.0035),0.,0.]
    hi=np.r_[[b for a,b in bounds],np.full(nm,.0035),float(gaps.max())+1e-8,reserve+2e-8]
    hi[model.n-1]=baseline+1e-8
    zero=np.zeros(n);zero[model.n-1]=baseline;zero[ep]=float(gaps.max());zero[slack]=reserve
    full=sparse.vstack((AA,sparse.eye(n),-sparse.eye(n)),format="csr")
    rhs_full=np.r_[rhs,hi,-lo]
    if np.max(full@zero-rhs_full)>2e-7:
        raise ArithmeticError("the simultaneous physical and material zero step failed")
    physical_n=model.n-2
    phys_penalty=pair.first.pressure.graph_penalty(model,.009)[:physical_n,:physical_n].tocsc()
    material_penalty=.55*material.quadrature_penalty(chart,nk,nx,ny)
    def active(ids,count):
        order=ids[np.argsort(rhs[ids])]
        pool=order[:min(len(order),350)]
        return pool[np.unique(np.r_[np.arange(min(6,len(pool))),np.linspace(0,len(pool)-1,min(count,len(pool))).astype(int)])]
    ids0=active(np.arange(metric_rows),52)
    ids1=active(np.arange(metric_rows,A.shape[0]),38)
    ids2=active(A.shape[0]+np.flatnonzero(moving),49)
    def basis(P,R):
        Y=splu(P.tocsc()).solve(R)
        gram=R.T@Y
        ev,U=np.linalg.eigh((gram+gram.T)/2)
        keep=ev>max(3e-11,4e-11*ev[-1])
        if not np.any(keep):raise ArithmeticError("empty gradient span")
        return Y@(U[:,keep]/np.sqrt(ev[keep]))
    phys=basis(phys_penalty,AA[np.r_[ids0,ids1,ids2],:physical_n].toarray().T)
    mat=basis(material_penalty,AA[np.r_[ids0,ids1],shift:ep].toarray().T)
    # Separate Riesz columns retain genuine cancellations between shape and registration.
    # The three epigraphs and the parent initial-vector radius stay unprojected.
    S=np.zeros((n,phys.shape[1]+mat.shape[1]+4))
    S[:physical_n,:phys.shape[1]]=phys
    S[shift:ep,phys.shape[1]:-4]=mat
    S[[model.n-2,model.n-1,ep,slack],-4:]=np.eye(4)
    obj=np.zeros(n);obj[[model.n-2,model.n-1,ep,slack]]=[.025,1.,1.15,22.]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.time_limit=200.;opts.max_iter=150
    norm=sparse.diags(np.r_[np.ones(S.shape[1]-4),1.,1e-8,1e-8,1e-8],format="csc")
    solution=clarabel.DefaultSolver(norm,S.T@obj,sparse.csc_matrix(full@S),rhs_full,[clarabel.NonnegativeConeT(len(rhs_full))],opts).solve()
    if solution.x is None:raise ArithmeticError(("no simultaneous response returned",str(solution.status)))
    x=S@np.asarray(solution.x);err=float(np.max(full@x-rhs_full))
    if not np.isfinite(err) or err>2e-6:raise ArithmeticError(("unusable simultaneous response",err))
    info=dict(status=str(solution.status),rows=AA.shape[0],physical_basis=phys.shape[1],material_basis=mat.shape[1],
        max_linear_violation=err,old_reserve_deficit=reserve,
        shared_pair_and_reserve=x[[model.n-1,ep,slack]].tolist())
    return x[:model.nw].reshape(model.nk,model.nj,3),x[model.hcols],x[shift:ep].reshape(nk,len(chart.free),2),info
