"""Exchange genuine finite bending/chord supports inside a checked quadratic solve.
Only the curvature blocks may have the explicitly reported normalized cone
shortfall. The returned full step must still be checked at its actual amplitude.
"""
import json
from pathlib import Path
import numpy as np
from r939_solve_many_actual_curvature_inequalities_with_hard_boundary_rows_and_a_checked_quadratic_step import solve_many_curvature_qp
from r939_separate_the_finite_covariant_bending_and_ordered_chord_constraints_for_an_affine_world_change import finite_supports

def solve_guarded_quadratic(H,g,C,b,hard_rows,blocks,maximum_rounds=8,
                            cone_tolerance=2e-7,qp_tolerance=2e-7,
                            stationarity_tolerance=2e-6,maximum_new_rows=32,out=None,prefix='finite'):
    """Variables of H,C and all blocks use the same coefficient units.
    Existing soft rows and curvature blocks use the same normalized cone units.
    A curvature block's rays are orthonormal for the frozen base first form.
    """
    H=np.asarray(H);g=np.asarray(g);C=np.asarray(C);b=np.asarray(b);n=len(g)
    padded=[]
    for A,D,L,dL,kind in blocks:
        A=np.asarray(A);D=np.asarray(D);L=np.asarray(L);dL=np.asarray(dL);nb=D.shape[-1]
        if nb>n or dL.shape!=(len(A),nb):raise ValueError('Finite block and quadratic variable dimensions differ')
        if nb<n:
            D=np.pad(D,((0,0),(0,0),(0,n-nb)));dL=np.pad(dL,((0,0),(0,n-nb)))
        padded.append((A,D,L,dL,kind))
    blocks=padded
    hardC=[C[:hard_rows]];hardb=[b[:hard_rows]]
    softC=[C[hard_rows:]];softb=[b[hard_rows:]]
    report=dict(rounds=[],shortfall_units='additive normalized finite curvature cone radius',
        original_hard_rows=int(hard_rows),old_quadratic_reference_tests_repeated=0,
        finite_site_numerical_angular_roots_only=True)
    def add(rows,rhs,kind):
        rows=np.asarray(rows).reshape(-1,n);rhs=np.asarray(rhs).ravel()
        if kind=='curvature':softC.append(rows);softb.append(rhs)
        else:hardC.append(rows);hardb.append(rhs)
    # Every stored base ray contributes its valid norm-support plane, also when inactive.
    for block_id,(A,D,L,dL,kind) in enumerate(blocks):
        norm=np.linalg.norm(A,axis=1);unit=A/np.maximum(norm[:,None],1e-100)
        add(np.einsum('ni,nij->nj',unit,D)-dL,L-np.einsum('ni,ni->n',unit,A),kind)
    path=None if out is None else Path(out)
    if path is not None:
        path.mkdir(exist_ok=True)
        arrays=dict(hessian=H,gradient=g,initial_constraints=C,initial_bounds=b,initial_hard_rows=hard_rows)
        for i,(A,D,L,dL,kind) in enumerate(blocks):
            for k,value in dict(base=A,columns=D,rhs=L,rhs_columns=dL,kind=np.array(kind)).items():arrays['block_'+str(i)+'_'+k]=value
        np.savez_compressed(path/(prefix+'-complete-finite-cone-input.npz'),**arrays)
    step=None
    for iteration in range(maximum_rounds):
        hc=np.vstack(hardC);hb=np.concatenate(hardb)
        sc=np.vstack(softC);sb=np.concatenate(softb)
        matrix=np.vstack((hc,sc));upper=np.r_[hb,sb]
        if path is not None:
            np.savez_compressed(path/(prefix+'-master-'+str(iteration)+'.npz'),
                hessian=H,gradient=g,constraints=matrix,upper=upper,hard_rows=len(hb))
        step,qp=solve_many_curvature_qp(H,g,matrix,upper,len(hb),qp_tolerance,stationarity_tolerance)
        rho=qp['minimum_common_curvature_shortfall']
        shifted=[(A,D,L+(rho if kind=='curvature' else 0.),dL,kind) for A,D,L,dL,kind in blocks]
        rows,rhs,gaps,groups=finite_supports(shifted,step,n,cone_tolerance,True,maximum_new_rows)
        worst=max(gaps.values(),default=0.)
        row=dict(iteration=iteration,master_hard_rows=len(hb),master_soft_rows=len(sb),
            normalized_cone_shortfall=rho,shifted_finite_cone_gaps=gaps,
            new_support_groups=[dict(block=x['block'],kind=x['kind'],indices=x['indices'].tolist()) for x in groups],
            qp=qp,closed=bool(worst<=cone_tolerance))
        report['rounds'].append(row)
        if path is not None:
            np.savez_compressed(path/(prefix+'-solution-'+str(iteration)+'.npz'),step=step,normalized_shortfall=rho)
            (path/(prefix+'-exchange.json')).write_text(json.dumps(report)+'\n')
        print('FINITE_CONE_QUADRATIC_EXCHANGE',json.dumps(dict(iteration=iteration,
            hard_rows=len(hb),soft_rows=len(sb),shortfall=rho,gaps=gaps,closed=row['closed'])),flush=True)
        if row['closed'] or iteration+1==maximum_rounds:break
        if not rows:raise ArithmeticError('A reported finite-cone violation supplied no support')
        for rc,rb,group in zip(rows,rhs,groups):
            # Curvature support rhs was separated at L+rho; remove that same
            # identity-form shift before the next independent phase-I solve.
            add(rc,rb-(rho if group['kind']=='curvature' else 0.),group['kind'])
    report['status']='shifted_finite_cones_satisfied' if report['rounds'][-1]['closed'] else 'exchange_budget_reached'
    report['actual_unshifted_cones_and_complete_geometry_still_required']=True
    return step,report

def first_new_nonlinear_reference_check(out=None):
    """One new disk constraint checks finite exchange; the old two linear examples are not rerun."""
    H=np.eye(2);target=np.array([1.,.4]);g=-target
    C=np.array([[-1.,0.]]);b=np.array([0.])
    A=np.array([[0.,.6,0.]])
    D=np.array([[[1.,0.],[0.,1.],[0.,0.]]])
    block=(A,D,np.array([1.]),np.zeros((1,2)),'reference_ball')
    x,report=solve_guarded_quadratic(H,g,C,b,1,[block],maximum_rounds=24,
        cone_tolerance=2e-9,qp_tolerance=2e-9,stationarity_tolerance=2e-7,
        maximum_new_rows=0,out=out,prefix='new-nonlinear-reference')
    expected=np.array([1/np.sqrt(2),1/np.sqrt(2)-.6])
    error=float(np.max(abs(x-expected)));violation=float(np.linalg.norm(A[0]+D[0]@x)-1)
    if error>2e-5 or violation>3e-9:raise ArithmeticError('The new finite cone reference failed')
    return dict(solution=x.tolist(),expected=expected.tolist(),maximum_solution_error=error,
        actual_cone_violation=violation,exchange=report)
