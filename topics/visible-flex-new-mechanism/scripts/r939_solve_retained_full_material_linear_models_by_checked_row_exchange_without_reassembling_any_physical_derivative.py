"""Solve a retained finite support LP by checked row exchange.

The full original matrix is never changed or reassembled. Every accepted
solution is checked against every original row; a reduced optimal dual is
extended by zero onto omitted rows. This is a numerical finite LP statement,
not a nonlinear material or continuous-surface certificate.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog,OptimizeResult

def solve_checked(A,b,c,bounds,blocks,initial_per_block=80,add_per_block=48,iterations=24,
                  feasibility=2e-8,capture=None,emit=lambda *args:None):
    n,block_count=blocks
    if n*block_count>A.shape[0]:raise ValueError('Invalid original constraint block sizes')
    chosen=set(range(n*block_count,A.shape[0]))
    for j in range(block_count):
        sl=slice(j*n,(j+1)*n)
        ids=np.argsort(b[sl],kind='stable')[:min(initial_per_block,n)]
        chosen.update((j*n+ids).tolist())
        chosen.update((j*n+np.linspace(0,n-1,min(17,n)).astype(int)).tolist())
    history=[];last=None;start=time.perf_counter_ns()
    for step in range(iterations):
        ids=np.array(sorted(chosen),dtype=np.int64);sub=A[ids];attempts=[]
        for method,limit in (('highs-ipm',3000),('highs-ds',40000)):
            tick=time.perf_counter_ns()
            result=linprog(c,A_ub=sub,b_ub=b[ids],bounds=bounds,method=method,
                options=dict(time_limit=20.,maxiter=limit,primal_feasibility_tolerance=1e-9,
                             dual_feasibility_tolerance=1e-9))
            stats=dict(step=step,method=method,rows=len(ids),success=bool(result.success),
                status=int(result.status),message=str(result.message),wall_ns=time.perf_counter_ns()-tick,
                iterations=int(getattr(result,'nit',0) or 0))
            attempts.append(stats)
            if capture is not None:capture(step,method,ids,result)
            if result.success or result.status not in (1,4):break
        last=result
        if not result.success:
            row=dict(step=step,rows=len(ids),attempts=attempts,full_feasible=False)
            history.append(row);emit('exchange',row);break
        residual=A@result.x-b;worst=float(residual.max())
        violation=np.flatnonzero(residual>feasibility)
        row=dict(step=step,rows=len(ids),attempts=attempts,objective=float(c@result.x),
            maximum_full_residual=worst,full_violating_rows=len(violation),full_feasible=len(violation)==0)
        history.append(row);emit('exchange',row)
        if not len(violation):
            mu=np.zeros(A.shape[0]);mu[ids]=result.ineqlin.marginals
            whole=OptimizeResult(x=result.x.copy(),success=True,status=0,
                message='Reduced optimal LP checked against every retained full row',
                fun=float(c@result.x),nit=sum(a['iterations'] for h in history for a in h['attempts']),
                ineqlin=OptimizeResult(marginals=mu,residual=-residual),
                lower=result.lower,upper=result.upper)
            return whole,dict(success=True,selected_rows=ids,history=history,
                full_rows=A.shape[0],full_columns=A.shape[1],full_nonzeros=A.nnz,
                wall_ns=time.perf_counter_ns()-start,feasibility_tolerance=feasibility,
                maximum_full_residual=worst)
        addition=set()
        for j in range(block_count):
            candidates=violation[(violation>=j*n)&(violation<(j+1)*n)]
            if len(candidates):
                picked=candidates[np.argsort(-residual[candidates],kind='stable')[:add_per_block]]
                addition.update(picked.tolist())
        picked=violation[np.argsort(-residual[violation],kind='stable')[:256]]
        addition.update(picked.tolist());new=addition-chosen
        if not new:
            emit('no_new_violated_rows',dict(step=step,maximum_full_residual=worst))
            break
        chosen.update(new)
    if last is None:raise ArithmeticError('No reduced LP was attempted')
    # Never package an unchecked subset solution as a successful full solution.
    fail=OptimizeResult(x=None,success=False,status=1,message='Checked row exchange left full constraints unresolved',
        ineqlin=OptimizeResult(marginals=None),lower=OptimizeResult(marginals=None),upper=OptimizeResult(marginals=None))
    return fail,dict(success=False,selected_rows=np.array(sorted(chosen),dtype=np.int64),history=history,
        full_rows=A.shape[0],full_columns=A.shape[1],full_nonzeros=A.nnz,wall_ns=time.perf_counter_ns()-start)

def main():
    import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
    import r939_build_spectral_support_planes_for_true_full_material_refinement_on_retained_two_jets as support
    parser=argparse.ArgumentParser()
    for k in ('config','input','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    tick=time.perf_counter_ns();book=dict(status='begin',rows=[],new_physical_evaluations=0,reassembled_models=0,
        new_material_layers=0,solved_full_models=0)
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row))
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        print('RETAINED_FULL_ROW_EXCHANGE',k,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        with np.load(args.input/'actual-fixed-initial-full-work-six-jet.npz') as a:
            G=a['G'];W0=a['W'];x=a['x'];u=a['u'];reference=str(a['reference'])
        if mat.digest((x,u,W0))!=reference:raise ArithmeticError('The actual initial reference changed')
        F0=mat.unpack(W0);N0=np.cross(F0['T'][:,0],F0['T'][:,1]);N0/=np.linalg.norm(N0,axis=1)[:,None]
        II0=-np.einsum('nk,nijk->nij',N0,F0['acc']);op=cfg['material']
        for frame,stage in cfg['models']:
            name=f'model-{frame}-{stage}';A=sparse.load_npz(args.input/(name+'-matrix.npz'))
            with np.load(args.input/(name+'-data.npz')) as a:
                b=a['rhs'];c=a['objective'];lo=a['lower'];hi=a['upper'];F=mat.unpack(a['base_W'])
                if not(np.array_equal(a['x'],x) and np.array_equal(a['u'],u) and str(a['reference'])==reference):
                    raise ArithmeticError('Stored finite model has another reference or coordinates')
            bounds=[(None if not np.isfinite(l) else float(l),None if not np.isfinite(h) else float(h)) for l,h in zip(lo,hi)]
            L=mat.Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
            if A.shape!=(12*len(x)+4*L.size,2*L.size+2):raise ArithmeticError('Unexpected retained full model structure')
            def capture(step,method,ids,result):
                def marg(k):
                    v=getattr(getattr(result,k,None),'marginals',None)
                    return np.asarray(v) if v is not None else np.empty(0)
                np.savez_compressed(out/(name+f'-subset-{step}-{method}.npz'),rows=ids,
                    primal=np.asarray(result.x) if result.x is not None else np.empty(0),
                    inequality_marginals=marg('ineqlin'),lower_marginals=marg('lower'),upper_marginals=marg('upper'),
                    success=result.success,status=result.status,parent_model=name,reference=reference)
            def report(k,row):emit(k,dict(frame=frame,stage=stage,**row))
            result,stats=solve_checked(A,b,c,bounds,(len(x),12),capture=capture,emit=report,**cfg['exchange'])
            selected=stats.pop('selected_rows')
            np.savez_compressed(out/(name+'-final-selected-rows.npz'),rows=selected,reference=reference)
            if result.success:
                Li=np.linalg.inv(np.linalg.cholesky(G));I=mat.tensor(F);_,V=np.linalg.eigh(Li@I@Li.transpose(0,2,1))
                angles=np.arange(4)*np.pi/4
                fixed=np.broadcast_to(np.stack((np.cos(angles),np.sin(angles))),(len(x),2,4))
                U=Li.transpose(0,2,1)@np.concatenate((V,fixed),axis=2)
                payload,dual=support.finite_model_stresses(F,G,L,x,u,result,A,b,c,bounds,U)
                if not dual['available']:raise ArithmeticError('Checked full LP lost its complete dual')
                p0=2*np.einsum('nij,nij->n',payload['reference_metric_covector'],II0)
                payload.update(reference=reference,reference_normal_pressure=p0,selected_rows=selected,
                    frame=frame,stage=stage,parent_model=name)
                np.savez_compressed(out/(name+'-checked-full-primal-dual-and-loads.npz'),**payload)
                dual['maximum_absolute_reference_normal_pressure']=float(np.max(abs(p0)))
                book['solved_full_models']+=1
                stats.update(dual=dual,maximum_normalized_control=float(np.max(abs(result.x[:2*L.size]))),
                    predicted_peak=float(result.x[2*L.size]))
            emit('full_result',dict(frame=frame,stage=stage,**stats))
        book['status']='complete'
        files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
            for p in sorted(out.glob('*.npz'))]
        emit('complete',dict(scientific_wall_ns=time.perf_counter_ns()-tick,solved_full_models=book['solved_full_models'],
            new_physical_evaluations=0,reassembled_models=0,new_material_layers=0,files=files))
    except BaseException as exc:
        book['status']='partial';emit('failure',dict(error=repr(exc),scientific_wall_ns=time.perf_counter_ns()-tick));raise

if __name__=='__main__':main()
