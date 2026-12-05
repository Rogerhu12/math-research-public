"""Inspect retained native IPM partial vectors without a new solver call."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy import sparse

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    tick=time.perf_counter_ns();book=dict(status='begin',solved_full_models=0,new_solver_calls=0,
        new_physical_evaluations=0,reassembled_models=0,rows=[])
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row))
        (out/'summary.json').write_text(json.dumps(book,allow_nan=False)+'\n')
        print('RETAINED_PARTIAL_IPM_CHECK',tag,json.dumps(row,allow_nan=False),flush=True)
    try:
        for frame,stage in cfg['models']:
            name=f'model-{frame}-{stage}';A=sparse.load_npz(args.input/(name+'-matrix.npz'))
            with np.load(args.input/(name+'-data.npz')) as d:
                b=d['rhs'];c=d['objective'];lo=d['lower'];hi=d['upper'];reference=str(d['reference'])
            for variant in ('presolve','original'):
                member=name+'-subset-0-native-ipm-no-crossover-'+variant+'.npz'
                with np.load(args.input/member) as z:
                    ids=z['rows'];x=z['primal'];small=z['inequality_marginals']
                    lower=z['lower_marginals'];upper=z['upper_marginals']
                    if str(z['reference'])!=reference:raise ArithmeticError('Reference changed')
                if len(x)!=len(c) or len(small)!=len(ids) or len(lower)!=len(c) or len(upper)!=len(c):
                    emit('partial',dict(frame=frame,stage=stage,variant=variant,complete_vectors=False));continue
                mu=np.zeros(A.shape[0]);mu[ids]=small
                full=A@x-b;station=c-A.T@mu-lower-upper
                finite_lo=np.isfinite(lo);finite_hi=np.isfinite(hi)
                unsupported=max(float(np.max(abs(lower[~finite_lo]),initial=0.)),
                                float(np.max(abs(upper[~finite_hi]),initial=0.)))
                dual=float(b@mu+lo[finite_lo]@lower[finite_lo]+hi[finite_hi]@upper[finite_hi])
                objective=float(c@x);gap=objective-dual
                bound=max(float(np.max(lo-x,initial=0.)),float(np.max(x-hi,initial=0.)))
                comp=max(float(np.max(abs(mu*full),initial=0.)),
                    float(np.max(abs(lower[finite_lo]*(x[finite_lo]-lo[finite_lo])),initial=0.)),
                    float(np.max(abs(upper[finite_hi]*(hi[finite_hi]-x[finite_hi])),initial=0.)))
                sign=max(float(np.max(mu,initial=0.)),float(np.max(-lower,initial=0.)),
                         float(np.max(upper,initial=0.)))
                gate=max(float(np.max(full[ids])),bound,sign,unsupported,float(np.max(abs(station))),
                         comp,abs(gap))
                allgate=max(gate,float(np.max(full)))
                row=dict(frame=frame,stage=stage,variant=variant,complete_vectors=True,
                    primal_objective=objective,dual_objective=dual,signed_gap=gap,
                    subset_rows=len(ids),full_rows=A.shape[0],
                    maximum_subset_residual=float(np.max(full[ids])),maximum_full_residual=float(np.max(full)),
                    violating_full_rows=int(np.sum(full>2e-8)),maximum_bound_violation=bound,
                    maximum_stationarity=float(np.max(abs(station))),maximum_complementarity=comp,
                    maximum_dual_sign_error=sign,maximum_unsupported_bound_dual=unsupported,
                    fixed_subset_gate=gate,fixed_full_gate=allgate,
                    subset_gate_passes=gate<=2e-8,full_gate_passes=allgate<=2e-8,
                    solver_status_remains='Unknown; this is an independent finite residual check only')
                np.savez_compressed(out/(name+'-'+variant+'-full-independent-residuals.npz'),
                    reference=reference,primal=x,original_selected_rows=ids,full_residual=full,
                    full_inequality_dual=mu,lower_marginals=lower,upper_marginals=upper,
                    stationarity=station,parent_member=member)
                emit('partial',row)
        book['status']='complete'
        files=[dict(name=q.name,bytes=q.stat().st_size,sha256=hashlib.sha256(q.read_bytes()).hexdigest())
            for q in sorted(out.glob('*.npz'))]
        emit('complete',dict(scientific_wall_ns=time.perf_counter_ns()-tick,new_solver_calls=0,
            new_physical_evaluations=0,reassembled_models=0,files=files))
    except BaseException as exc:
        book['status']='partial';emit('failure',dict(error=repr(exc),scientific_wall_ns=time.perf_counter_ns()-tick));raise

if __name__=='__main__':main()
