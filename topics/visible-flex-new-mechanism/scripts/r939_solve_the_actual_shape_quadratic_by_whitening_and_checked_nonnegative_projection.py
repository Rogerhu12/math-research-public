"""Whiten a strictly convex shape QP before any feasible-point search.
All acceptance tests are on the original H,g,C,b. A phase-I vector is never
used as a physical or quadratic starting point. Arrays belong in Actions artifacts.
"""
import json,time
import numpy as np
from scipy.linalg import cho_factor,cho_solve,solve_triangular
from scipy.optimize import linprog,minimize,nnls

def solve_many_curvature_qp(H,g,C,b,hard_rows,feasibility_tolerance=2e-7,
        stationarity_tolerance=2e-6,maximum_iterations=1200):
    started=time.perf_counter_ns()
    H=np.asarray(H,dtype=float);H=(H+H.T)/2
    g=np.asarray(g,dtype=float);C=np.asarray(C,dtype=float);b=np.asarray(b,dtype=float)
    n=len(g);m=len(b);hard_rows=int(hard_rows)
    if H.shape!=(n,n) or C.shape!=(m,n) or not 0<=hard_rows<=m:
        raise ValueError('Inconsistent original shape quadratic dimensions')
    if not all(np.all(np.isfinite(v)) for v in (H,g,C,b)):
        raise ValueError('Nonfinite original quadratic data')
    factor=cho_factor(H,lower=True,check_finite=True)
    x0=-cho_solve(factor,g)
    # y=L.T@(x-x0), so x=x0+L^{-T}y and the objective is const+|y|^2/2.
    T=solve_triangular(factor[0],C.T,lower=True,check_finite=False).T
    lengths=np.linalg.norm(T,axis=1)
    soft=np.arange(m)>=hard_rows
    zero=lengths<1e-15
    if np.any(zero[:hard_rows] & (b[:hard_rows]<-feasibility_tolerance)):
        raise ArithmeticError('A zero hard row has a negative original upper bound')
    lengths=np.maximum(lengths,1e-15)
    A=T/lengths[:,None];d=(b-C@x0)/lengths
    phaseA=np.column_stack((A,-soft.astype(float)/lengths))
    phase=linprog(np.r_[np.zeros(n),1.],A_ub=phaseA,b_ub=d,
        bounds=[(None,None)]*n+[(0,None)],method='highs',
        options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not phase.success:
        raise ArithmeticError('Whitened hard/soft phase-I did not return a solution: '+phase.message)
    rho=max(0.,float(phase.x[-1]))
    dual_phase=-np.asarray(phase.ineqlin.marginals)/lengths
    dual_value=-float(b@dual_phase)
    dual_gap=abs(rho-dual_value)/max(1.,abs(rho),abs(dual_value))
    dual_balance=float(np.linalg.norm(C.T@dual_phase))/max(1.,float(np.linalg.norm(C))*float(np.linalg.norm(dual_phase)))
    dual_negative=float(max(0.,-dual_phase.min())) if m else 0.
    dual_soft_excess=float(max(0.,np.sum(dual_phase[soft])-1.))
    if max(dual_gap,dual_balance,dual_negative,dual_soft_excess)>1e-6:
        raise ArithmeticError('Original-units LP dual conditions failed after whitening')
    relaxed=b+rho*soft
    bound=(relaxed-C@x0)/lengths
    phase_x=x0+solve_triangular(factor[0],phase.x[:n],lower=True,trans='T',check_finite=False)
    phase_violation=float(max(0.,np.max(C@phase_x-relaxed))) if m else 0.
    absolute=feasibility_tolerance*max(1.,float(np.max(abs(relaxed)))) if m else feasibility_tolerance
    hard_absolute=feasibility_tolerance*max(1.,float(np.max(abs(b[:hard_rows])))) if hard_rows else absolute
    phase_read=dict(hard_rows=hard_rows,total_rows=m,minimum_common_curvature_shortfall=rho,
        maximum_phase_inequality_violation=phase_violation,phase_iterations=int(phase.nit),
        phase_dual_multipliers=dual_phase.tolist(),phase_dual_value=dual_value,
        phase_duality_gap=dual_gap,phase_dual_balance_error=dual_balance,
        phase_dual_nonnegativity_error=dual_negative,phase_soft_dual_budget_excess=dual_soft_excess,
        phase_vector_is_never_used_to_initialize_the_quadratic_solver=True,
        phase_is_an_ordinary_floating_point_LP_not_a_directed_certificate=True)
    print('WHITENED_QP_PHASE_I',json.dumps(phase_read),flush=True)
    attempts=[]

    def original(y,lam):
        x=x0+solve_triangular(factor[0],y,lower=True,trans='T',check_finite=False)
        multipliers=np.maximum(0.,lam)/lengths
        gradient=H@x+g;dualgrad=C.T@multipliers
        residual=C@x-relaxed
        station=float(np.linalg.norm(gradient+dualgrad))/max(1.,float(np.linalg.norm(gradient)),float(np.linalg.norm(dualgrad)))
        comp=float(np.max(abs(multipliers*residual))) if m else 0.
        comp/=max(1.,abs(float(x@gradient)),abs(float(multipliers@relaxed)))
        violation=float(max(0.,residual.max())) if m else 0.
        hard_violation=float(max(0.,(C@x-b)[:hard_rows].max())) if hard_rows else 0.
        read=dict(maximum_inequality_violation=violation,maximum_hard_boundary_violation=hard_violation,
            stationarity_relative_error=station,complementarity_relative_error=comp,
            quadratic_value=float(.5*x@(H@x)+g@x),
            active_rows=np.flatnonzero(multipliers>0).tolist(),multipliers=multipliers.tolist(),
            linear_residual=(C@x).tolist(),original_requested_upper=b.tolist(),
            relaxed_requested_upper=relaxed.tolist())
        good=(np.all(np.isfinite(x)) and violation<=absolute and hard_violation<=hard_absolute
            and station<=stationarity_tolerance and comp<=stationarity_tolerance)
        return x,read,bool(good)

    def assess(y,initial_lam=None):
        # Recover numerical dual multipliers only from genuinely near-active original rows.
        x=x0+solve_triangular(factor[0],y,lower=True,trans='T',check_finite=False)
        slack=relaxed-C@x
        active=np.flatnonzero(slack<=max(10*absolute,1e-8))
        lam=np.zeros(m) if initial_lam is None else np.maximum(0.,np.asarray(initial_lam))
        if len(active):
            try:
                weights,_=nnls(A[active].T,-y,maxiter=max(2000,60*len(active)))
                proposed=np.zeros(m);proposed[active]=weights
                if initial_lam is None or np.linalg.norm(y+A.T@proposed)<np.linalg.norm(y+A.T@lam):
                    lam=proposed
            except RuntimeError:
                pass
        x,read,good=original(y,lam)
        selected=np.flatnonzero(lam>1e-10*max(1.,float(np.max(lam))))
        if len(selected):
            # SVD of A_P itself, not inversion of its squared-condition Schur matrix.
            U,s,Vh=np.linalg.svd(A[selected],full_matrices=False)
            keep=s>max(1e-13,1e-11*float(s[0]))
            z=U[:,keep].T@bound[selected]
            yy=Vh[keep].T@(z/s[keep])
            mu=-U[:,keep]@(z/(s[keep]*s[keep]))
            if np.min(mu)>=-1e-9:
                refined=np.zeros(m);refined[selected]=np.maximum(0.,mu)
                xx,rd,ok=original(yy,refined)
                if ok and (not good or rd['quadratic_value']<=read['quadratic_value']+1e-9):
                    rd['refined_active_equalities']=True
                    return xx,rd,True
        read['refined_active_equalities']=False
        return x,read,good

    # The safe initial point y=0 is the original unconstrained minimizer, independent
    # of the arbitrary unbounded phase-I variables.
    fit=minimize(lambda y:.5*float(y@y),np.zeros(n),jac=lambda y:y,
        method='SLSQP',constraints=[dict(type='ineq',fun=lambda y:bound-A@y,jac=lambda y:-A)],
        options=dict(maxiter=maximum_iterations,ftol=1e-13,disp=False))
    x,read,good=assess(np.asarray(fit.x))
    attempts.append(dict(method='whitened_primal_projection',success=bool(fit.success),
        message=str(fit.message),iterations=int(fit.nit),
        original_violation=read['maximum_inequality_violation'],
        original_stationarity=read['stationarity_relative_error']))
    if not good:
        # Dual: min_{lambda>=0} |A.T lambda|^2/2 + bound.lambda.
        # Its gradient is exactly the normalized primal slack.
        def df(lam):
            v=A.T@lam
            return .5*float(v@v)+float(bound@lam),A@v+bound
        fitdual=minimize(df,np.zeros(m),jac=True,method='L-BFGS-B',bounds=[(0,None)]*m,
            options=dict(maxiter=max(2000,4*maximum_iterations),ftol=1e-15,gtol=1e-11,maxls=50))
        lam=np.maximum(0.,np.asarray(fitdual.x));y=-A.T@lam
        x,read,good=assess(y,lam)
        attempts.append(dict(method='nonnegative_projection_dual',success=bool(fitdual.success),
            message=str(fitdual.message),iterations=int(fitdual.nit),
            original_violation=read['maximum_inequality_violation'],
            original_stationarity=read['stationarity_relative_error']))
        if not good:
            # Hildreth coordinate updates preserve y=-A.T lambda exactly up to
            # occasional reconstruction. They require no inverse of A A.T.
            diag=np.einsum('ij,ij->i',A,A)
            sweeps=0;repair_start=time.monotonic()
            for sweeps in range(1,20001):
                for i in range(m):
                    if diag[i]<=1e-28:continue
                    new=max(0.,lam[i]+float(A[i]@y-bound[i])/diag[i])
                    difference=new-lam[i]
                    if difference:
                        y-=difference*A[i];lam[i]=new
                if sweeps%50==0:
                    y=-A.T@lam;x,read,good=assess(y,lam)
                    if good or time.monotonic()-repair_start>45:break
            attempts.append(dict(method='nonnegative_dual_coordinate_repair',sweeps=sweeps,
                original_violation=read['maximum_inequality_violation'],
                original_stationarity=read['stationarity_relative_error']))
    read.update(phase_read)
    read.update(solver_success=good,solver_message='original KKT accepted' if good else 'original KKT rejected',
        solver_attempts=attempts,solver_iterations=sum(z.get('iterations',z.get('sweeps',0)) for z in attempts),
        whitened=True,elapsed_ns=time.perf_counter_ns()-started,
        constrained_linear_step_is_not_a_finite_shape_or_continuum_certificate=True)
    print('WHITENED_QP_KKT',json.dumps(read),flush=True)
    if not good:
        raise ArithmeticError('Whitened projection failed original-units feasibility or KKT: '+json.dumps(attempts))
    return x,read
