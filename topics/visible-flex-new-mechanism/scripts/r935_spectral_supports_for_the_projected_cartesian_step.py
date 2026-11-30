"""Moving spectral cuts for the actual normalized full-Cartesian Jacobian."""
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog


def spectral_step(mats,res,basis,grids,meta,lv):
    J,K,P=mats;cols=J.shape[1];blocks=[];start=0
    for g,w in zip(grids,meta['weights'],strict=True):
        n=len(w);C=g.B@g.B.swapaxes(1,2)
        for kind in (0,1):
            mat=J[start:start+3*n].multiply(np.repeat(1./w,3)[:,None]).tocsr()
            blocks.append((mat,C,kind))
            start+=3*n
    if start!=J.shape[0]:raise ValueError('complete two-chart spectral layout differs')
    cur=res[1]
    # The curvature residual is signed. Its forcing points toward both unit-normal bounds.
    pmat=[];prhs=[]
    if len(cur):
        signs=meta['curvature_signs']
        # Allow the buffered positive/negative principal-curvature increase explicitly
        # when the old value is already strictly within the requested cap.
        pmat.append(K.multiply(signs[:,None]))
        prhs.append(1.-np.abs(meta['curvature_products']))
    if len(res[2]):
        pmat.append(P);prhs.append(-res[2]+lv['physical_linear_allowance'])
    P0=sp.vstack(pmat,format='csr') if pmat else sp.csr_matrix((0,cols))
    h0=np.concatenate(prhs) if prhs else np.zeros(0)
    P1=sp.hstack((P0,sp.csr_matrix((len(h0),1)),-sp.csr_matrix(np.ones((len(h0),1)))),format='csr')
    A=[];b=[];steps=[];v=np.zeros(cols);limits=lv['spectral_trust'];goal=None
    peak=float('inf')
    for it in range(lv['spectral_cuts']+1):
        current=0.;extra=[]
        for n,(D,C,kind) in enumerate(blocks):
            q=(D@v).reshape(-1,3)
            lift=q[:,[0,1,1,2]].reshape(-1,2,2);lift[:,0,1]/=np.sqrt(2.);lift[:,1,0]/=np.sqrt(2.)
            eigen,U=np.linalg.eigh(C+lift);err=eigen-1.
            current=max(current,float(np.max(abs(err))))
            for j,sign in ((0,-1.),(1,1.)):
                s=sign*err[:,j]
                ii=np.argsort(-s)[:lv['spectral_rows_per_sign']]
                dirs=U[ii,:,j]
                W=sign*np.column_stack((dirs[:,0]**2,np.sqrt(2.)*dirs[:,0]*dirs[:,1],dirs[:,1]**2))
                rows=np.repeat(np.arange(len(ii)),3);col=(3*ii[:,None]+np.arange(3)).ravel()
                select=sp.coo_matrix((W.ravel(),(rows,col)),shape=(len(ii),D.shape[0])).tocsr()
                rr=select@D;rhs=-sign*(np.einsum('ni,nij,nj->n',dirs,C[ii],dirs)-1.)
                extra.append((rr,rhs))
        if np.isfinite(peak) and current<=peak+lv['spectral_linear_tolerance']:break
        if it==lv['spectral_cuts']:break
        for row,rhs in extra:
            m=row.shape[0]
            A.append(sp.hstack((row,-sp.csr_matrix(np.ones((m,1))),sp.csr_matrix((m,1))),format='csr'));b.append(rhs)
        cost=np.r_[np.zeros(cols),1.,lv['linear_physical_weight']]
        sol=linprog(cost,A_ub=sp.vstack([P1,*A],format='csr'),b_ub=np.concatenate((h0,*b)),
                    bounds=[(-limits,limits)]*cols+[(0.,None),(0.,None)],method='highs')
        if not sol.success:
            steps.append(dict(iteration=it,status=int(sol.status),message=sol.message));break
        v=sol.x[:cols];peak=float(sol.x[-2]);goal=v.copy()
        steps.append(dict(iteration=it,spectral_epigraph=peak,physical_slack=float(sol.x[-1]),
                          total_rows=int(len(h0)+sum(len(x) for x in b))))
    if goal is None:return None,steps
    co=goal.reshape(3,basis.size).T
    return co,dict(supports=steps,real_linear_peak=float(current),spectral_epigraph=peak,
                   root_componentwise_radius=limits)

def finite_material_polar_steps(surface,basis,grids,settings):
    """Finite clamped field in the current material coordinates, after the ring projection."""
    from r935_whole_core_sparse_cartesian_spline_differential import component_columns,scaled,Surface
    data=[];nvar=3*basis.size
    for g in grids:
        _,dy,dp,*_=basis.matrices(g.y,g.p)
        L=np.linalg.inv(g.L)
        E=scaled(dy,L[:,0,0])+scaled(dp,L[:,0,1])
        H=scaled(dy,L[:,1,0])+scaled(dp,L[:,1,1])
        eig,R=np.linalg.eigh(g.B@g.B.swapaxes(1,2))
        if not np.isfinite(eig).all() or eig[:,0].min()<=0.:
            return [],dict(status='sampled source tangent is singular')
        polar=((R*(1/np.sqrt(eig))[:,None,:])@R.swapaxes(1,2))@g.B
        data.append((g,E,H,polar))
    eta0=max(float(np.max(abs(np.linalg.eigvalsh(g.B@g.B.swapaxes(1,2))-1))) for g,*_ in data)
    anchor=min(settings['maximum_anchor'],eta0)
    a=np.sqrt(1.-anchor)
    def candidate(co,final=False):
        maxerr=0.;bound=0.;rows=[];rhs=[];check=0.
        for g,E,H,U in data:
            actual=g.B+np.stack((E@co,H@co),axis=1)
            C=actual@actual.swapaxes(1,2)
            eig_up,vec_up=np.linalg.eigh(C)
            sym=actual@U.swapaxes(1,2);sym=(sym+sym.swapaxes(1,2))/2
            eig_lo,vec_lo=np.linalg.eigh(sym)
            upper=eig_up[:,-1]-1
            lower=anchor+2*a*(a-eig_lo[:,0])
            bound=max(bound,float(max(upper.max(),lower.max())))
            maxerr=max(maxerr,float(np.max(abs(eig_up-1.))))
            if final:
                real=Surface(surface,basis,co).orbit(g.y,g.p,0.)['six'][:,1:3]
                check=max(check,float(np.max(abs(actual-np.linalg.solve(g.L,real)))))
                continue
            for value,vectors,base,rate in ((upper,vec_up[:,:,-1],actual,2.),(lower,vec_lo[:,:,0],U,-2*a)):
                ids=np.argsort(-value)[:settings['rows_per_sign']]
                v=vectors[ids];left=rate*np.einsum('ni,nic->nc',v,base[ids])
                row=component_columns((E[ids],H[ids]),(v[:,0,None]*left,v[:,1,None]*left))
                rows.append(row);rhs.append(row@co.T.ravel()-value[ids])
        return bound,maxerr,rows,rhs,check
    hist=[];cuts=[];target=[];co=np.zeros((basis.size,3));best=[]
    first,_,_,_,_=candidate(co)
    best_bound=first;best_eta=eta0;bound_co=None;metric_co=None
    eta_lp=None
    for it in range(settings['separations']+1):
        upper,eta,aa,bb,_=candidate(co)
        if upper<best_bound:best_bound=upper;bound_co=co.copy()
        if eta<best_eta:best_eta=eta;metric_co=co.copy()
        hist.append(dict(iteration=it,full_sufficient_bound=upper,full_affine_tangent_gram=eta,relaxed_optimum=eta_lp))
        if it==settings['separations'] or (eta_lp is not None and upper-eta_lp<=settings['tolerance']):break
        cuts+=aa;target+=bb
        C=sp.vstack(cuts,format='csr')
        lp=linprog(np.r_[np.zeros(nvar),1.],A_ub=sp.hstack((C,-np.ones((C.shape[0],1))),format='csr'),
                  b_ub=np.concatenate(target),bounds=[(-settings['component_bound'],settings['component_bound'])]*nvar+[(0.,None)],
                  method='highs')
        if not lp.success:
            hist.append(dict(status=lp.status,message=lp.message));break
        co=lp.x[:-1].reshape(3,basis.size).T
        eta_lp=float(lp.x[-1])
    out=[]
    for name,co in (('finite polar sufficient metric bound',bound_co),('finite exact full Gram',metric_co)):
        if co is None or any(np.array_equal(co,p[1]) for p in out):continue
        bound,eta,_,_,debit=candidate(co,True)
        if np.isfinite(debit) and debit<settings['replay_tolerance']:
            out.append((name,co,dict(envelope=bound,exact_metric=eta,cartesian_replay_difference=debit)))
    return out,dict(anchor=anchor,initial_metric=eta0,initial_sufficient_bound=first,
                    samples=sum(len(g.y) for g in grids),history=hist)
