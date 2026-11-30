"""Fit the actual turned-back sphere on the original metric with released upper, lower turn, and wall."""
import argparse,hashlib,json,os,time
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure,S
from r938_the_two_quarter_witnesses_and_initial_mild_curvature import checks
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import Sphere
from r938_joint_cartesian_derivatives_for_the_actual_disk_bend_and_return import step

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args()
    a.out.mkdir(exist_ok=True,parents=True);cfg=json.loads(a.request.read_bytes())
    fees={k:0 for k in ('reference','exact_initial_comparisons','centerlines','whole_fields','linear_system','rigid_parities')}
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]+=time.perf_counter_ns()-start
    configure(4.);threshold=cfg['radius'];ts=np.array(cfg['times']);q=None;history=[];selected=[];held=[];initial={};steps=trials=cursor=0
    def save(status):
        state=dict(identity=cfg['identity'],status=status,fixed_reference='original scale-four complete material',time_nodes=ts.tolist(),
            node_coefficients=None if q is None else q.tolist(),coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            exact_initial_comparisons=initial,history=history,working_retained=steps,trials=trials,cursor=cursor,selected=selected,
            independent=held,cost_ns=dict(fees),total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        p=a.out/'snapshot.tmp';p.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(p,a.out/'state.json');return state
    try:
        initial=pay('exact_initial_comparisons',checks);print('R938_U_REFERENCE',json.dumps(initial),flush=True)
        M=pay('reference',lambda:[Sphere(**m) for m in cfg['meshes']])
        q=np.zeros((len(ts),M[0].nvar,3));save('initialized independent turned-back physical motion')
        def control(C,t):
            j=np.searchsorted(ts,t,side='right')-1
            if j==len(ts)-1:return C[j]
            f=S((t-ts[j])/(ts[j+1]-ts[j]));return (1-f)*C[j]+f*C[j+1]
        def Q(x):return np.stack((x,np.zeros_like(x)))
        def read(m,t,x,parity=False):
            pay('centerlines',lambda:m.select(t))
            r,packet=pay('whole_fields',lambda:m.sample(Q(x),1.,threshold))
            row=dict(r)
            if parity:
                both=pay('rigid_parities',lambda:m.parity(packet))
                row['binary_material_lower_millionths']=both['binary_lower_millionths']
                row['both_parities']=both
            return row
        for n in cfg['node_order']:
            if sum(fees.values())>cfg['budget_seconds']*1.e9:break
            t=ts[n];times=sorted(set((t,(ts[n-1]+t)/2, (ts[n+1]+t)/2 if n+1<len(ts) else t)))
            def score(c):return [read(m,b,control(c,b)) for m in M[:2] for b in times]
            before=score(q);h=dict(t=float(t),before=before,attempts=[]);history.append(h)
            for m in M[:2]:pay('centerlines',lambda:m.select(t))
            try:
                # The old joint solver acts on one current spatial state (its instantaneous basis is [1,0]).
                dz,meta=pay('linear_system',lambda:step(M[:2],Q(q[n]),[1.],threshold,cfg['regularization'],cfg['trust'],32))
                h['direction']=meta
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                h['direction_error']=repr(exc);cursor+=1;save('unavailable finite direction on actual state');continue
            A=np.array([r['merit'] for r in before])
            for f in cfg['fractions']:
                trial=q.copy();trial[n]+=f*dz[0];trials+=1
                try:
                    after=score(trial);B=np.array([r['merit'] for r in after])
                    ok=(B.mean()<A.mean()-1.e-6 and B.max()<=1.025*A.max()+1.e-6 and
                        not any(r['coincidences'] for r in after))
                    h['attempts'].append(dict(fraction=f,retained=bool(ok),after=after))
                    if ok:q=trial;steps+=1;break
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:h['attempts'].append(dict(fraction=f,error=repr(exc)))
            cursor+=1;save('tested actual node and adjacent interval interiors on both grids')
        def small(r):
            return {k:v for k,v in r.items() if k!='both_parities'}
        for t in ts:
            selected.append(read(M[1],float(t),control(q,t),True));save('registered original material grid')
        for t in cfg['untouched_times']:
            held.append(read(M[2],float(t),control(q,t),True));save('registered independent physical labels and phases')
        state=save('completed' if cursor==len(cfg['node_order']) else 'budget with retained true state')
        print('R938_U_FINAL',json.dumps({k:state[k] for k in ('identity','status','working_retained','trials','cursor','cost_ns','total_exclusive_ns','coefficient_sha256','continuous_solution')}),flush=True)
        print('R938_U_TERMINAL',json.dumps(small(selected[-1])),flush=True)
        print('R938_U_INDEPENDENT',json.dumps([small(r) for r in held]),flush=True)
    except Exception as exc:
        save('exception with retained genuine operands and costs');(a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
