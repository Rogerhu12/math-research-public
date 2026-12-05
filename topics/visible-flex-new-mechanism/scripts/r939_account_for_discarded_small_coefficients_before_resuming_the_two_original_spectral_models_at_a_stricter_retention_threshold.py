"""Resume only the last unresolved row sets using pinned native HiGHS IPM.

Crossover is disabled. Original full matrices, objectives and physical jets are
never rebuilt. Bound duals are read from column reduced costs without assuming
a basic solution. Every successful reduced solve is checked against all rows.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import OptimizeResult
import scipy.optimize._highspy._core as highscore
import r939_solve_retained_full_material_linear_models_by_checked_row_exchange_without_reassembling_any_physical_derivative as parent

def native_ipm(A,b,c,bounds,presolve,time_limit):
    tick=time.perf_counter_ns();A=sparse.csc_matrix(A)
    lo=np.array([-np.inf if v[0] is None else v[0] for v in bounds])
    hi=np.array([np.inf if v[1] is None else v[1] for v in bounds])
    solver=highscore._Highs();lp=highscore.HighsLp()
    lp.num_col_=A.shape[1];lp.num_row_=A.shape[0]
    lp.col_cost_=c;lp.col_lower_=np.where(np.isfinite(lo),lo,-highscore.kHighsInf)
    lp.col_upper_=np.where(np.isfinite(hi),hi,highscore.kHighsInf)
    lp.row_lower_=np.full(len(b),-highscore.kHighsInf);lp.row_upper_=b
    lp.a_matrix_.num_col_=A.shape[1];lp.a_matrix_.num_row_=A.shape[0]
    lp.a_matrix_.format_=highscore.MatrixFormat.kColwise
    lp.a_matrix_.start_=A.indptr;lp.a_matrix_.index_=A.indices;lp.a_matrix_.value_=A.data
    options=highscore.HighsOptions()
    intended=dict(solver='ipm',run_crossover='off',presolve='on' if presolve else 'off',
        time_limit=float(time_limit),ipm_iteration_limit=300,simplex_iteration_limit=3000,
        primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9,
        ipm_optimality_tolerance=1e-10,small_matrix_value=1e-12,output_flag=False,threads=1)
    for key,value in intended.items():setattr(options,key,value)
    code=solver.passOptions(options)
    if code==highscore.HighsStatus.kError:raise ArithmeticError('Native HiGHS rejected explicit options')
    applied=solver.getOptions() if hasattr(solver,'getOptions') else options
    checked={key:getattr(applied,key) for key in intended}
    if checked!=intended:raise ArithmeticError('Native solver options differ from requested values')
    code=solver.passModel(lp)
    if code==highscore.HighsStatus.kError:raise ArithmeticError('Native HiGHS rejected retained model')
    run_code=solver.run();status=solver.getModelStatus();info=solver.getInfo()
    stats=dict(native_status=str(status),native_message=solver.modelStatusToString(status),
        run_status=str(run_code),applied_options=checked,
        ipm_iterations=int(info.ipm_iteration_count),simplex_iterations=int(info.simplex_iteration_count),
        crossover_iterations=int(info.crossover_iteration_count),wall_ns=time.perf_counter_ns()-tick)
    if hasattr(solver,'version'):stats['highs_version']=solver.version()
    success=(status==highscore.HighsModelStatus.kOptimal and run_code!=highscore.HighsStatus.kError)
    empty=OptimizeResult(marginals=None)
    result=OptimizeResult(success=False,status=1,message=stats['native_message'],x=None,
        ineqlin=empty,lower=empty,upper=empty,nit=stats['ipm_iterations']+stats['simplex_iterations'])
    stats['native_optimal_status']=success
    if not success:
        # Preserve any native partial vectors without changing native status.
        raw=solver.getSolution()
        xx=np.asarray(raw.col_value,dtype=float);mm=np.asarray(raw.row_dual,dtype=float)
        dd=np.asarray(raw.col_dual,dtype=float)
        if len(xx)==len(c) and np.all(np.isfinite(xx)):result.x=xx
        if len(mm)==len(b) and np.all(np.isfinite(mm)):
            result.ineqlin=OptimizeResult(marginals=mm)
        if len(dd)==len(c) and np.all(np.isfinite(dd)):
            result.lower=OptimizeResult(marginals=np.maximum(dd,0.))
            result.upper=OptimizeResult(marginals=np.minimum(dd,0.))
        stats['partial_primal_retained']=result.x is not None
        if result.x is None or getattr(result.ineqlin,'marginals',None) is None or getattr(result.lower,'marginals',None) is None:
            return result,stats
    sol=solver.getSolution()
    x=np.asarray(sol.col_value,dtype=float);mu=np.asarray(sol.row_dual,dtype=float)
    reduced=np.asarray(sol.col_dual,dtype=float)
    if not(np.all(np.isfinite(x)) and np.all(np.isfinite(mu)) and np.all(np.isfinite(reduced))):
        raise ArithmeticError('Nonfinite native primal or dual')
    lower=np.maximum(reduced,0.);upper=np.minimum(reduced,0.)
    unsupported=max(float(np.max(abs(lower[~np.isfinite(lo)]),initial=0.)),
                    float(np.max(abs(upper[~np.isfinite(hi)]),initial=0.)))
    lower[~np.isfinite(lo)]=0.;upper[~np.isfinite(hi)]=0.
    r=A@x-b;station=c-A.T@mu-lower-upper
    lower_slack=x-lo;upper_slack=hi-x
    complement=max(float(np.max(abs(lower[np.isfinite(lo)]*lower_slack[np.isfinite(lo)]),initial=0.)),
                   float(np.max(abs(upper[np.isfinite(hi)]*upper_slack[np.isfinite(hi)]),initial=0.)),
                   float(np.max(abs(mu*r),initial=0.)))
    bound_violation=max(float(np.max(lo-x,initial=0.)),float(np.max(x-hi,initial=0.)))
    finite_lo=np.isfinite(lo);finite_hi=np.isfinite(hi)
    dual=float(b@mu+lo[finite_lo]@lower[finite_lo]+hi[finite_hi]@upper[finite_hi])
    gap=float(c@x)-dual
    stats.update(independent_signed_primal_dual_gap=gap,independent_subset_tolerance=2e-8)
    stats.update(maximum_reduced_inequality_residual=float(np.max(r)),
        maximum_bound_violation=bound_violation,maximum_inequality_dual_sign_error=float(np.max(mu,initial=0.)),
        maximum_stationarity_error=float(np.max(abs(station))),maximum_complementarity=complement,
        maximum_unsupported_bound_dual=unsupported)
    # Without a basis, reduced-cost signs define valid bound multipliers.
    # No optimality claim is retained if their independently checked signs,
    # stationarity, primal feasibility, or complementarity are inconsistent.
    gate=max(stats['maximum_reduced_inequality_residual'],bound_violation,
        stats['maximum_inequality_dual_sign_error'],stats['maximum_stationarity_error'],
        complement,unsupported,abs(gap))
    stats['independent_subset_gate']=gate
    if gate>2e-8:
        result.message='Native optimal status failed independent primal/dual checks'
        result.x=x
        result.ineqlin=OptimizeResult(marginals=mu,residual=-r)
        result.lower=OptimizeResult(marginals=lower,residual=lower_slack)
        result.upper=OptimizeResult(marginals=upper,residual=upper_slack)
        stats['independent_native_gate_failed']=True
        return result,stats
    return OptimizeResult(success=True,status=0,message='Independent finite primal-dual checks pass; native '+stats['native_message'],x=x,fun=float(c@x),
        ineqlin=OptimizeResult(marginals=mu,residual=-r),
        lower=OptimizeResult(marginals=lower,residual=lower_slack),
        upper=OptimizeResult(marginals=upper,residual=upper_slack),
        nit=stats['ipm_iterations']+stats['simplex_iterations'],crossover_nit=stats['crossover_iterations']),stats

def resumed_solver(folder,models,options):
    counter=[0]
    def solve(A,b,c,bounds,blocks,initial_per_block=0,add_per_block=48,iterations=24,
              feasibility=2e-8,capture=None,emit=lambda *args:None):
        index=counter[0];counter[0]+=1;frame,stage=models[index]
        with np.load(folder/f'model-{frame}-{stage}-final-selected-rows.npz') as z:
            initial=np.asarray(z['rows'],dtype=np.int64)
        if len(np.unique(initial))!=len(initial) or initial.min()<0 or initial.max()>=A.shape[0]:
            raise ArithmeticError('Invalid retained original row identifiers')
        chosen=set(initial.tolist());n,block_count=blocks;history=[];start=time.perf_counter_ns()
        for step in range(iterations):
            ids=np.asarray(sorted(chosen),dtype=np.int64);sub=A[ids];attempts=[]
            for presolve in (False,):
                result,stats=native_ipm(sub,b[ids],c,bounds,presolve,options['time_limit'])
                method='native-ipm-no-crossover-'+('presolve' if presolve else 'original')
                stats.update(step=step,method=method,rows=len(ids),success=bool(result.success),
                    status=int(result.status),message=result.message,iterations=result.nit)
                attempts.append(stats)
                if capture is not None:capture(step,method,ids,result)
                if result.success:break
            if not result.success:
                row=dict(step=step,rows=len(ids),attempts=attempts,full_feasible=False)
                history.append(row);emit('exchange',row);break
            residual=A@result.x-b;worst=float(np.max(residual))
            bad=np.flatnonzero(residual>feasibility)
            row=dict(step=step,rows=len(ids),attempts=attempts,objective=float(c@result.x),
                maximum_full_residual=worst,full_violating_rows=len(bad),full_feasible=not len(bad),
                resumed_original_row_count=len(initial))
            history.append(row);emit('exchange',row)
            if not len(bad):
                mu=np.zeros(A.shape[0]);mu[ids]=result.ineqlin.marginals
                whole=OptimizeResult(x=result.x,success=True,status=0,
                    message='Independent primal-dual gates and all original inequalities pass; native status separately retained',
                    fun=result.fun,nit=sum(a['iterations'] for h in history for a in h['attempts']),
                    ineqlin=OptimizeResult(marginals=mu,residual=-residual),
                    lower=result.lower,upper=result.upper)
                return whole,dict(success=True,selected_rows=ids,history=history,
                    full_rows=A.shape[0],full_columns=A.shape[1],full_nonzeros=A.nnz,
                    wall_ns=time.perf_counter_ns()-start,feasibility_tolerance=feasibility,
                    maximum_full_residual=worst,resumed_original_row_count=len(initial),
                    no_old_successful_solve_repeated=True)
            addition=set()
            for j in range(block_count):
                candidates=bad[(bad>=j*n)&(bad<(j+1)*n)]
                picked=candidates[np.argsort(-residual[candidates],kind='stable')[:add_per_block]]
                addition.update(picked.tolist())
            addition.update(bad[np.argsort(-residual[bad],kind='stable')[:256]].tolist())
            new=addition-chosen
            if not new:
                emit('no_new_violated_rows',dict(step=step,maximum_full_residual=worst));break
            chosen.update(new)
        empty=OptimizeResult(marginals=None)
        fail=OptimizeResult(x=None,success=False,status=1,message='Native continuation left full rows unresolved',
            ineqlin=empty,lower=empty,upper=empty)
        return fail,dict(success=False,selected_rows=np.asarray(sorted(chosen),dtype=np.int64),history=history,
            full_rows=A.shape[0],full_columns=A.shape[1],full_nonzeros=A.nnz,
            wall_ns=time.perf_counter_ns()-start,resumed_original_row_count=len(initial))
    return solve


def coefficient_preflight(folder,out,cfg):
    tick=time.perf_counter_ns();rows=[];passed=True
    for frame,stage in cfg['models']:
        name=f'model-{frame}-{stage}'
        A=sparse.load_npz(folder/(name+'-matrix.npz'))
        with np.load(folder/(name+'-data.npz')) as z:c=z['objective']
        member=cfg['partial_members'][str(frame)+'-'+str(stage)]
        with np.load(folder/member) as z:
            ids=z['rows'];mu=z['inequality_marginals'];lower=z['lower_marginals'];upper=z['upper_marginals']
        sub=A[ids].tocsr();station=c-sub.T@mu-lower-upper
        tiny=sub.copy();tiny.data[np.abs(tiny.data)>1e-9]=0.;tiny.eliminate_zeros()
        correction=tiny.T@mu;after=station+correction
        row=dict(frame=frame,stage=stage,original_selected_rows=len(ids),
            dropped_nonzeros_at_1e_9=tiny.nnz,stationarity_before=float(np.max(abs(station))),
            dropped_coefficient_correction=float(np.max(abs(correction))),
            stationarity_after_accounting_for_dropped_coefficients=float(np.max(abs(after))),
            attribution_gate=float(np.max(abs(after)))<=2e-9)
        passed=passed and row['attribution_gate']
        np.savez_compressed(out/(name+'-small-coefficient-stationarity-attribution.npz'),
            stationarity=station,dropped_coefficient_correction=correction,
            residual_after_accounting_for_dropped_coefficients=after,
            parent_partial=member,original_selected_rows=ids)
        rows.append(row);print('RETAINED_SMALL_COEFFICIENT_ATTRIBUTION '+json.dumps(row),flush=True)
    report=dict(rows=rows,all_attribution_gates_passed=passed,wall_ns=time.perf_counter_ns()-tick,
        new_solver_calls=0,new_physical_evaluations=0,new_derivative_assemblies=0)
    (out/'small-coefficient-attribution.json').write_text(json.dumps(report)+'\n')
    return passed


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes())
    args.out.mkdir(exist_ok=True)
    if not coefficient_preflight(args.input,args.out,cfg):
        raise ArithmeticError('Saved data do not attribute the failure to discarded small coefficients; no new solve attempted')
    parent.solve_checked=resumed_solver(args.input,cfg['models'],cfg['native_ipm'])
    parent.main()
