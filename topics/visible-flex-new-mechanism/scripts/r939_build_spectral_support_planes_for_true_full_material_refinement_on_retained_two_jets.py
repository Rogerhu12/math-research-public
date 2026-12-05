"""Sparse Chebyshev material directions from an actual already composed two-jet.

This is a local model only. The caller must evaluate complete nonlinear Gram
matrices on both working grids, keep only actual improvement, and apply the
Layer's exact global coefficient certificate. No physical image is changed.
"""
import time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

PER=2*np.pi

def model(F,G,layer,x,u,trust=1.,stabilization=0.,capture=None,solve_options=None,solution_capture=None,solve_methods=None):
    """Return a new innermost layer in an existing actual material composition.

    F['T'][n,i,k] and F['acc'][n,i,j,k] are the derivatives in the
    current material variables. G is one fixed reference tensor at the same
    labels. layer.c is zero; the variables are its normalized coefficients,
    with first all x coefficients and then all u/(2*pi) coefficients.
    """
    if not 0<trust<=1:raise ValueError('Trust must lie in the certified unit coefficient box')
    if np.max(abs(layer.c))!=0:raise ValueError('Support model requires a fresh zero layer')
    B,Bx,Bu,*_=layer.tensor_basis(x,u)
    T=F['T'];A=F['acc'];I=T@T.transpose(0,2,1)
    Li=np.linalg.inv(np.linalg.cholesky(G));C=Li@I@Li.transpose(0,2,1)
    eigenvalues,V=np.linalg.eigh(C)
    # Both moving eigendirections and four fixed cross directions are used.
    # The latter do not turn this finite model into a semidefinite certificate.
    angles=np.arange(4)*np.pi/4
    fixed=np.broadcast_to(np.stack((np.cos(angles),np.sin(angles))),(len(x),2,4))
    rays=np.concatenate((V,fixed),axis=2)
    U=Li.transpose(0,2,1)@rays
    constraints=[];rhs=[];records=[]
    box=layer.box
    for j in range(U.shape[2]):
        v=U[:,:,j];tv=np.einsum('ni,nik->nk',v,T)
        values=np.einsum('ni,nij,nj->n',v,I,v)
        blocks=[]
        for a,scale in enumerate((1.,PER)):
            qa=2*scale*np.einsum('nk,ni,nik->n',tv,v,A[:,:,a,:])
            da=2*scale*np.einsum('nk,nk->n',tv,T[:,a,:])
            K=(sparse.diags(qa)@B+sparse.diags(da*v[:,0])@Bx+sparse.diags(da*v[:,1])@Bu)@sparse.diags(box[:,a])
            blocks.append(K.tocsr())
        D=sparse.hstack(blocks,format='csr')
        slack=sparse.csr_matrix(-np.ones((len(x),1)))
        constraints.extend((sparse.hstack((D,slack),format='csr'),sparse.hstack((-D,slack),format='csr')))
        rhs.extend((1.-values,values-1.))
        records.append(dict(minimum=float(values.min()),maximum=float(values.max())))
    # A homogeneous coefficient-box trust region is compatible with the global
    # derivative proof. Stabilization, when used, is an epigraph L-infinity
    # coefficient size, not a post-hoc clipping of an optimized map.
    A_ub=sparse.vstack(constraints,format='csr');b_ub=np.concatenate(rhs)
    m=layer.size
    objective=np.r_[np.zeros(2*m),1.]
    bounds=[(-float(trust),float(trust))]*(2*m)+[(0.,None)]
    if stabilization:
        A_ub=sparse.hstack((A_ub,sparse.csr_matrix((A_ub.shape[0],1))),format='csr')
        Uc=sparse.hstack((sparse.eye(2*m),sparse.csr_matrix((2*m,1)),-np.ones((2*m,1))),format='csr')
        Lc=sparse.hstack((-sparse.eye(2*m),sparse.csr_matrix((2*m,1)),-np.ones((2*m,1))),format='csr')
        A_ub=sparse.vstack((A_ub,Uc,Lc),format='csr');b_ub=np.r_[b_ub,np.zeros(4*m)]
        objective=np.r_[objective,float(stabilization)];bounds.append((0.,float(trust)))
    if capture is not None:capture(A_ub,b_ub,objective,bounds)
    methods=tuple(solve_methods) if solve_methods is not None else ('highs-ipm',)
    if not methods or any(s not in ('highs-ipm','highs-ds','highs') for s in methods):
        raise ValueError('Explicit supported HiGHS methods required')
    attempts=[];dual_report=None
    # A numerical failure may use a different algorithm on the very same
    # already assembled matrix. An infeasible problem is not rebuilt or retried.
    for index,method in enumerate(methods):
        tick=time.perf_counter_ns()
        result=linprog(objective,A_ub=A_ub,b_ub=b_ub,bounds=bounds,method=method,options=solve_options)
        attempt=dict(index=index,method=method,success=bool(result.success),status=int(result.status),
            message=str(result.message),wall_ns=time.perf_counter_ns()-tick,
            iterations=int(getattr(result,'nit',0) or 0))
        attempts.append(attempt)
        if solution_capture is not None:
            payload,dual_report=finite_model_stresses(F,G,layer,x,u,result,A_ub,b_ub,objective,bounds,U)
            dual_report.update(solver_method=method,solver_attempt=index)
            solution_capture(payload,dual_report)
        if result.success or result.status not in (1,4):break
    report=dict(success=bool(result.success),status=int(result.status),message=str(result.message),
        variables=len(bounds),rows=A_ub.shape[0],nonzeros=A_ub.nnz,trust=float(trust),
        current_true_peak=float(np.max(abs(eigenvalues-1))),support_ranges=records,
        solver_attempts=attempts,assembled_models=1)
    if dual_report is not None:report['finite_model_dual']=dual_report
    if not result.success:return None,report
    z=np.stack((result.x[:m],result.x[m:2*m]),axis=1)
    report.update(predicted_peak=float(result.x[2*m]),maximum_normalized_control=float(np.max(abs(z))),
        maximum_linear_constraint_violation=float(np.max(A_ub@result.x-b_ub)))
    return z,report

def evaluate_direction(F,layer,x,u,z):
    """Analytic derivative, for comparison to genuinely perturbed surfaces."""
    B,Bx,Bu,*_=layer.tensor_basis(x,u)
    c=z*layer.box*np.array([1.,PER]);v=B@c
    D=np.stack((Bx@c,Bu@c),axis=1)
    dT=np.einsum('ni,nrik->nrk',v,F['acc'])+D@F['T']
    return dT@F['T'].transpose(0,2,1)+F['T']@dT.transpose(0,2,1)

def finite_model_stresses(F,G,layer,x,u,result,A,b,c,bounds,rays):
    """Retain a finite support-model dual and its true metric covectors.

    These are loads of the current linearized finite model, not a certificate
    for the nonlinear surface problem or for continuous material points.
    For the reference covector, each contravariant ray is frozen and its
    Rayleigh quotient is normalized by the varying reference tensor.
    """
    def array(block,key):
        z=getattr(getattr(result,block,None),key,None)
        return np.asarray(z,dtype=float) if z is not None else np.empty(0)
    primal=np.asarray(result.x,float) if result.x is not None else np.empty(0)
    mu=array('ineqlin','marginals');ml=array('lower','marginals');mh=array('upper','marginals')
    lo=np.array([-np.inf if z[0] is None else z[0] for z in bounds])
    hi=np.array([np.inf if z[1] is None else z[1] for z in bounds])
    payload=dict(primal=primal,inequality_marginals=mu,lower_marginals=ml,upper_marginals=mh,
        lower_bounds=lo,upper_bounds=hi,work_x=x,work_u=u)
    report=dict(available=False,solver_success=bool(result.success),solver_status=int(result.status),
        claim='current finite linear support model only; no nonlinear or continuous certificate')
    if not(len(primal)==A.shape[1] and len(mu)==A.shape[0] and len(ml)==len(primal) and len(mh)==len(primal)):
        return payload,report
    n=len(x);m=layer.size
    if len(mu)<12*n:raise ArithmeticError('The six-ray inequality block is incomplete')
    lam=-mu[:12*n].reshape(6,2,n)
    weights=lam[:,0]-lam[:,1]
    I=F['T']@F['T'].transpose(0,2,1)
    values=np.einsum('naj,nab,nbj->nj',rays,I,rays)
    Q=np.einsum('jn,naj,nbj->nab',weights,rays,rays)
    Q0=-np.einsum('jn,nj,naj,nbj->nab',weights,values,rays,rays)
    normal=np.cross(F['T'][:,0],F['T'][:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    II=-np.einsum('nk,nijk->nij',normal,F['acc'])
    pressure=2*np.einsum('nij,nij->n',Q,II)
    # All physical information used here is already present in the two-jet.
    # Check the pressure's metric covector against the actual material model.
    B,Bx,Bu,*_=layer.tensor_basis(x,u)
    P=2*Q@F['T']
    gJ=np.einsum('nrk,nak->nra',P,F['T'])
    gq=np.einsum('nrk,nrak->na',P,F['acc'])
    grad=np.column_stack([B.T@gq[:,a]+Bx.T@gJ[:,0,a]+Bu.T@gJ[:,1,a] for a in (0,1)])
    grad*=np.array([1.,PER]);grad*=layer.box
    transported=np.r_[grad[:,0],grad[:,1]]
    from_model=A[:12*n,:2*m].T@(-mu[:12*n])
    stationarity=c-A.T@mu-ml-mh
    dual_value=float(b@mu)
    finite=np.isfinite(lo);dual_value+=float(lo[finite]@ml[finite])
    finite=np.isfinite(hi);dual_value+=float(hi[finite]@mh[finite])
    primal_value=float(c@primal)
    payload.update(ray_vectors=rays,ray_values=values,inequality_weights=lam,metric_covector=Q,
        reference_metric_covector=Q0,normal=normal,second_fundamental_form=II,normal_pressure=pressure,
        linear_slack=b-A@primal,material_control_gradient=transported,work_X=F['X'])
    report.update(available=True,primal_objective=primal_value,dual_objective=dual_value,
        signed_primal_dual_gap=primal_value-dual_value,
        maximum_kkt_stationarity=float(np.max(abs(stationarity))),
        maximum_inequality_violation=float(np.max(A@primal-b)),
        minimum_support_weight=float(lam.min()),
        maximum_material_covector_transport_error=float(np.max(abs(transported-from_model))),
        support_weight_sum=float(lam.sum()),maximum_absolute_normal_pressure=float(np.max(abs(pressure))),
        reference_covector='frozen contravariant Rayleigh directions normalized by the varied reference tensor')
    return payload,report
