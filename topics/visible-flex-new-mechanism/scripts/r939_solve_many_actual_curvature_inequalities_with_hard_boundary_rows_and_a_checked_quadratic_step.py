"""A checked convex quadratic step with many true curvature rows.
The first rows stay hard. A separate linear phase minimizes one common physical
curvature shortfall before the quadratic solve; that shortfall is reported,
never called a fulfilled curvature constraint. Actual finite shapes still need
all independent geometric gates.
"""
import json
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog,minimize,nnls

def solve_many_curvature_qp(H,g,C,b,hard_rows,feasibility_tolerance=2e-7,
                            stationarity_tolerance=2e-6,maximum_iterations=800):
    H=np.asarray(H,dtype=float);H=(H+H.T)/2
    g=np.asarray(g,dtype=float);C=np.asarray(C,dtype=float);b=np.asarray(b,dtype=float)
    n=len(g);m=len(b);hard_rows=int(hard_rows)
    if H.shape!=(n,n) or C.shape!=(m,n) or not 0<=hard_rows<=m:
        raise ValueError('Inconsistent true quadratic subproblem dimensions')
    factor=cho_factor(H,lower=True,check_finite=True)
    rownorm=np.maximum(np.linalg.norm(C,axis=1),1e-12)
    soft=np.arange(m)>=hard_rows
    phaseA=np.column_stack((C,-soft.astype(float)))/rownorm[:,None]
    phase=linprog(np.r_[np.zeros(n),1.],A_ub=phaseA,b_ub=b/rownorm,
        bounds=[(None,None)]*n+[(0,None)],method='highs',
        options=dict(primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8))
    if not phase.success:
        raise ArithmeticError('Hard boundary rows have no reported feasible phase-I step: '+phase.message)
    shortfall=max(0.,float(phase.x[-1]))
    relaxed=b+shortfall*soft
    dual=-np.asarray(phase.ineqlin.marginals)/rownorm
    dual_balance=C.T@dual
    dual_value=-float(b@dual)
    dual_gap=abs(shortfall-dual_value)/max(1.,abs(shortfall),abs(dual_value))
    dual_balance_error=float(np.linalg.norm(dual_balance))/max(1.,float(np.linalg.norm(C))*float(np.linalg.norm(dual)))
    dual_negative=float(max(0.,-dual.min())) if m else 0.
    dual_soft_excess=float(max(0.,np.sum(dual[soft])-1.))
    if max(dual_gap,dual_balance_error,dual_negative,dual_soft_excess)>1e-6:
        raise ArithmeticError('The numerical curvature-shortfall phase failed its LP dual check')
    phase_violation=float(np.max(C@phase.x[:n]-relaxed)) if m else 0.
    phase_read=dict(hard_rows=hard_rows,total_rows=m,minimum_common_curvature_shortfall=shortfall,
        maximum_phase_inequality_violation=phase_violation,phase_iterations=int(phase.nit),phase_dual_multipliers=dual.tolist(),
        phase_dual_value=dual_value,phase_duality_gap=dual_gap,phase_dual_balance_error=dual_balance_error,
        phase_dual_nonnegativity_error=dual_negative,phase_soft_dual_budget_excess=dual_soft_excess,
        phase_is_an_ordinary_floating_point_LP_not_a_directed_certificate=True)
    print('MULTIPEAK_QP_PHASE_I',json.dumps(phase_read),flush=True)
    A=C/rownorm[:,None];bound=relaxed/rownorm
    scale=max(1.,float(np.max(abs(np.diag(H)))),float(np.max(abs(g))))
    def fun(x):return (.5*float(x@(H@x))+float(g@x))/scale
    def jac(x):return (H@x+g)/scale
    fit=minimize(fun,phase.x[:n],jac=jac,method='SLSQP',
        constraints=[dict(type='ineq',fun=lambda x:bound-A@x,jac=lambda x:-A)],
        options=dict(maxiter=maximum_iterations,ftol=1e-12,disp=False))
    x=np.asarray(fit.x);slack=relaxed-C@x
    absolute_tolerance=feasibility_tolerance*max(1.,float(np.max(abs(relaxed))))
    hard_tolerance=feasibility_tolerance*max(1.,float(np.max(abs(b[:hard_rows])))) if hard_rows else absolute_tolerance
    if float(np.min(slack)) < -absolute_tolerance:
        raise ArithmeticError('The many-peak quadratic solve violates a true inequality: '+str(float(-slack.min())))
    active=np.flatnonzero(slack<=max(10*absolute_tolerance,1e-7))
    multipliers=np.zeros(m)
    if len(active):
        weights,_=nnls(C[active].T,-(H@x+g),maxiter=max(1000,30*len(active)))
        multipliers[active]=weights
    # Refine the positive active equality system when it supplies another feasible KKT point.
    selected=np.flatnonzero(multipliers>1e-9)
    refinement=False
    if len(selected):
        p0=-cho_solve(factor,g);V=cho_solve(factor,C[selected].T)
        schur=C[selected]@V
        mu=np.linalg.lstsq(schur,C[selected]@p0-relaxed[selected],rcond=1e-12)[0]
        candidate=p0-V@mu
        if (np.min(mu)>=-1e-9 and np.max(C@candidate-relaxed)<=absolute_tolerance
            and fun(candidate)<=fun(x)+1e-9):
            x=candidate;multipliers=np.zeros(m);multipliers[selected]=np.maximum(0.,mu);refinement=True
    gradient=H@x+g
    station=gradient+C.T@multipliers
    station_scale=max(1.,float(np.linalg.norm(gradient)),float(np.linalg.norm(C.T@multipliers)))
    relative_station=float(np.linalg.norm(station))/station_scale
    residual=C@x-relaxed;complementarity=float(np.max(abs(multipliers*residual))) if m else 0.
    comp_scale=max(1.,abs(float(x@gradient)),abs(float(multipliers@relaxed)))
    read=dict(**phase_read,solver_success=bool(fit.success),solver_message=str(fit.message),
        solver_iterations=int(fit.nit),active_rows=np.flatnonzero(multipliers>0).tolist(),
        multipliers=multipliers.tolist(),linear_residual=(C@x).tolist(),
        original_requested_upper=b.tolist(),relaxed_requested_upper=relaxed.tolist(),
        maximum_inequality_violation=float(max(0.,residual.max())),
        maximum_hard_boundary_violation=float(max(0.,(C@x-b)[:hard_rows].max())) if hard_rows else 0.,
        stationarity_relative_error=relative_station,complementarity_relative_error=complementarity/comp_scale,
        refined_active_equalities=refinement,quadratic_value=float(.5*x@(H@x)+g@x),
        constrained_linear_step_is_not_a_finite_shape_or_continuum_certificate=True)
    print('MULTIPEAK_QP_KKT',json.dumps(read),flush=True)
    if (relative_station>stationarity_tolerance or complementarity/comp_scale>stationarity_tolerance
        or read['maximum_inequality_violation']>absolute_tolerance
        or read['maximum_hard_boundary_violation']>hard_tolerance):
        raise ArithmeticError('The many-peak quadratic step failed its complete KKT check')
    return x,read

def known_solution_checks():
    cases=[
        dict(H=np.diag([2.,4.]),g=np.array([-2.,-4.]),
             C=np.array([[-1.,0.],[1.,0.],[0.,1.]]),b=np.array([-.2,.7,.4]),
             expected=np.array([.7,.4]),shortfall=0.),
        dict(H=np.diag([1.,2.]),g=np.array([-2.,-1.]),
             C=np.array([[-1.,-1.],[1.,0.],[0.,1.]]),b=np.array([-1.,.4,.4]),
             expected=np.array([.5,.5]),shortfall=.1)]
    rows=[]
    for index,c in enumerate(cases):
        x,r=solve_many_curvature_qp(c['H'],c['g'],c['C'],c['b'],1)
        error=float(np.max(abs(x-c['expected'])))
        shortfall_error=abs(r['minimum_common_curvature_shortfall']-c['shortfall'])
        if max(error,shortfall_error)>1e-8:raise ArithmeticError('A known convex reference problem failed')
        rows.append(dict(case=index,actual_solution=x.tolist(),maximum_solution_error=error,
            curvature_shortfall_error=shortfall_error,kkt=r))
    return rows
