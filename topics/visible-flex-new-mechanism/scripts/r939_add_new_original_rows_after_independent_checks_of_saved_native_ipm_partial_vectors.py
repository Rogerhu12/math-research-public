"""Continue from independently checked saved IPM partial vectors.

Native Unknown stays visible. A reduced iterate may generate new rows only
after the fixed 2e-8 primal/dual residual gate passes. A full result additionally
checks every original row. This supplies numerical finite-model data only.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import OptimizeResult
import r939_resume_only_saved_unresolved_spectral_row_sets_with_native_ipm_and_no_crossover as native
import r939_solve_retained_full_material_linear_models_by_checked_row_exchange_without_reassembling_any_physical_derivative as parent

def native_ipm(A,b,c,bounds,presolve,time_limit):
    result,stats=native.native_ipm(A,b,c,bounds,False,time_limit)
    stats['native_optimal_status']=bool(result.success)
    if result.x is None:return result,stats
    x=result.x
    mu=getattr(result.ineqlin,'marginals',None)
    lower=getattr(result.lower,'marginals',None);upper=getattr(result.upper,'marginals',None)
    if mu is None or lower is None or upper is None:return result,stats
    if len(mu)!=len(b) or len(lower)!=len(c) or len(upper)!=len(c):return result,stats
    lo=np.array([-np.inf if a is None else a for a,b in bounds])
    hi=np.array([np.inf if b is None else b for a,b in bounds])
    lf=np.isfinite(lo);hf=np.isfinite(hi)
    residual=A@x-b;station=c-A.T@mu-lower-upper
    dual=float(b@mu+lo[lf]@lower[lf]+hi[hf]@upper[hf])
    primal=float(c@x);gap=primal-dual
    comp=max(float(np.max(abs(mu*residual),initial=0.)),
        float(np.max(abs(lower[lf]*(x[lf]-lo[lf])),initial=0.)),
        float(np.max(abs(upper[hf]*(hi[hf]-x[hf])),initial=0.)))
    gate=max(float(np.max(residual)),float(np.max(lo-x,initial=0.)),float(np.max(x-hi,initial=0.)),
        float(np.max(mu,initial=0.)),float(np.max(-lower,initial=0.)),float(np.max(upper,initial=0.)),
        float(np.max(abs(lower[~lf]),initial=0.)),float(np.max(abs(upper[~hf]),initial=0.)),
        float(np.max(abs(station))),comp,abs(gap))
    stats.update(independent_subset_gate=gate,independent_subset_gate_tolerance=2e-8,
        primal_objective=primal,dual_objective=dual,signed_gap=gap,
        maximum_independent_stationarity=float(np.max(abs(station))),maximum_independent_complementarity=comp)
    result.success=gate<=2e-8;result.status=0 if result.success else 1
    result.message=('Independent finite primal-dual checks passed; native status '+stats['native_message']) if result.success else 'Independent finite primal-dual checks failed'
    result.fun=primal
    result.ineqlin.residual=-residual
    result.lower.residual=x-lo;result.upper.residual=hi-x
    return result,stats

def resumed_solver(folder,models,options):
    counter=[0]
    def solve(A,b,c,bounds,blocks,initial_per_block=0,add_per_block=48,iterations=24,
              feasibility=2e-8,capture=None,emit=lambda *args:None):
        index=counter[0];counter[0]+=1;frame,stage=models[index]
        with np.load(folder/f'model-{frame}-{stage}-original-full-independent-residuals.npz') as z:
            initial=np.asarray(z['original_selected_rows'],dtype=np.int64)
        if len(np.unique(initial))!=len(initial) or initial.min()<0 or initial.max()>=A.shape[0]:
            raise ArithmeticError('Invalid retained original row identifiers')
        chosen=set(initial.tolist());n,block_count=blocks;history=[];start=time.perf_counter_ns()
        seedname=f'model-{frame}-{stage}-original-full-independent-residuals.npz'
        with np.load(folder/seedname) as z:
            if not np.array_equal(z['original_selected_rows'],initial):raise ArithmeticError('Saved seed row set changed')
            seed_x=z['primal'];seed_mu=z['full_inequality_dual'];seed_lo=z['lower_marginals']
            seed_hi=z['upper_marginals'];seed_residual=z['full_residual']
        if seed_residual.shape!=(A.shape[0],):raise ArithmeticError('Saved complete residual has another matrix size')
        for step in range(iterations):
            ids=np.asarray(sorted(chosen),dtype=np.int64);sub=A[ids];attempts=[]
            if step==0:
                result=OptimizeResult(x=seed_x,success=True,status=0,
                    message='Restored independently checked subset partial; native status remains Unknown',
                    fun=float(c@seed_x),nit=0,
                    ineqlin=OptimizeResult(marginals=seed_mu[ids]),
                    lower=OptimizeResult(marginals=seed_lo),upper=OptimizeResult(marginals=seed_hi))
                attempts=[dict(step=step,method='restored-independent-partial',rows=len(ids),success=True,
                    status=0,message=result.message,iterations=0,new_solver_call=False,native_status='Unknown',
                    independent_subset_gate=options['seed_gates'][str(frame)+'-'+str(stage)])]
            else:
                result,stats=native_ipm(sub,b[ids],c,bounds,False,options['time_limit'])
                method='native-ipm-no-presolve-independent-check'
                stats.update(step=step,method=method,rows=len(ids),success=bool(result.success),
                    status=int(result.status),message=result.message,iterations=result.nit,new_solver_call=True)
                attempts.append(stats)
                if capture is not None:capture(step,method,ids,result)
            if not result.success:
                row=dict(step=step,rows=len(ids),attempts=attempts,full_feasible=False)
                history.append(row);emit('exchange',row);break
            residual=seed_residual if step==0 else A@result.x-b;worst=float(np.max(residual))
            bad=np.flatnonzero(residual>feasibility)
            row=dict(step=step,rows=len(ids),attempts=attempts,objective=float(c@result.x),
                maximum_full_residual=worst,full_violating_rows=len(bad),full_feasible=not len(bad),
                resumed_original_row_count=len(initial))
            history.append(row);emit('exchange',row)
            if not len(bad):
                mu=np.zeros(A.shape[0]);mu[ids]=result.ineqlin.marginals
                whole=OptimizeResult(x=result.x,success=True,status=0,
                    message='Independent finite primal-dual residual gates and every original row pass; native statuses retained separately',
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

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes())
    parent.solve_checked=resumed_solver(args.input,cfg['models'],cfg['native_ipm'])
    parent.main()
