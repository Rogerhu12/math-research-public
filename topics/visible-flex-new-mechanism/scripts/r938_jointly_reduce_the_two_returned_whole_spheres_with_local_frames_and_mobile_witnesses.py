"""Continue the real twenty-step shape and its independent widened-turn transfer on two full spheres."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure
from r938_widening_only_the_moving_turn_on_the_same_scale_four_reference import criterion
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend
from r938_both_real_warm_generations_and_released_quarter_positions_with_local_two_jets import Localized,observations
from r938_complete_fixed_metric_frame_and_second_form_fit_on_the_cartesian_sphere import direction as frame_direction
from r938_joint_cartesian_derivatives_for_the_actual_disk_bend_and_return import step

def digest(b):
    return hashlib.sha256(b).hexdigest()

def receive(path,spec):
    if path.stat().st_size!=spec['bytes'] or digest(path.read_bytes())!=spec['sha256']:
        raise ValueError('official donor archive mismatch')
    with zipfile.ZipFile(path) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('ambiguous saved physical state')
        donor=json.loads(archive.read(names[0]))
    q=np.asarray(donor['node_coefficients'],dtype=np.float64)
    if (donor['identity']!=spec['identity'] or donor['working_retained']!=20 or donor['trials']!=25
        or digest(q.tobytes())!=spec['coefficient_sha256'] or donor['coefficient_sha256']!=spec['coefficient_sha256']
        or donor['total_exclusive_ns']!=31563349686):
        raise ValueError('saved shape, cost, or source identity mismatch')
    return donor

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('request',type=Path);ap.add_argument('kind',choices=['old','wide'])
    ap.add_argument('donor',type=Path);ap.add_argument('recent',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    source=receive(a.donor,cfg['parent']);spec=cfg['recent'][a.kind]
    if a.recent.stat().st_size!=spec['bytes'] or digest(a.recent.read_bytes())!=spec['sha256']:raise ValueError('second official archive mismatch')
    with zipfile.ZipFile(a.recent) as z:
        names=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('second actual state unavailable')
        last=json.loads(z.read(names[0]))
    if last['identity']!=spec['identity'] or last['total_exclusive_ns']!=spec['paid_ns'] or digest(np.asarray(last['node_coefficients'],dtype=np.float64).tobytes())!=spec['q']:raise ValueError('second descriptor or true control mismatch')
    fees={};q=None;history=[];selected=[];held=[];transfers=[];exact={}
    accepted=trials=cursor=0;ts=np.asarray(cfg['time_nodes']);tau=cfg['radius']
    def pay(name,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[name]=fees.get(name,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity']+'-'+a.kind,status=status,
            original_g='same scale-four reference at every label and time',
            seed=a.kind,parent=cfg['parent'],parent_paid_ns=source['total_exclusive_ns'],recent=spec,
            time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else digest(q.tobytes()),reference_comparisons=exact,
            transfers=transfers,history=history,working_retained=accepted,trials=trials,cursor=cursor,
            selected=selected,independent=held,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    try:
        pay('reference_setup',lambda:configure(4.))
        exact=last['reference_comparisons']
        print('R938_RETAINED_QUARTER_DATA',json.dumps(exact),flush=True)
        centers,sites=pay('actual_peak_selection',lambda:observations(last))
        meshes=pay('reference_and_full_bases',lambda:[Localized(**data,donor=source,recent=last,kind=a.kind,
            centers=centers,sites=sites,independent=(j==3)) for j,data in enumerate(cfg['meshes'])])
        q=np.zeros((len(ts),meshes[0].nvar,3))
        transfers.append(dict(hot_material_patches=centers,previous_extrema=sites,independent_new_sites=meshes[-1].added,
            old_exclusive_ns=last['total_exclusive_ns'],fresh_count=3*meshes[0].nvar))
        def measure(m,t,c,parity=False):
            t=float(t);pay('full_turned_position_and_jet_columns',lambda:m.select(t))
            r,p=pay('all_gram_curvatures_diameters_and_ordered_balls',lambda:m.sample(Q(blend(ts,c,t)),1.,tau))
            r=dict(r)
            if parity:
                info=pay('both_material_registration_parities',lambda:m.parity(p))
                r['binary_material_lower_millionths']=info['binary_lower_millionths'];r['both_parities']=info
            return r
        def small(r):
            return {k:v for k,v in r.items() if k!='both_parities'}
        def diagnostics(phase):
            nonlocal selected,held
            selected=[measure(meshes[1],t,q,bool(t==1)) for t in ts]
            held=[measure(meshes[3],t,q,bool(t==1)) for t in cfg['independent_times']]
            print('R938_LOCAL_FRAME_CHECK',json.dumps(dict(kind=a.kind,phase=phase,accepted=accepted,cursor=cursor,
                work=small(selected[-1]),independent=small(held[-1]),
                peak_metric=max((r['operator'],r['time']) for r in selected+held),
                peak_curvature=max((r['curvature'][0],r['time']) for r in selected+held),
                peak_ball=max((r['balls'][0],r['time']) for r in selected+held),
                total_ns=sum(fees.values()))),flush=True)
            save('two training meshes, a distinct trial-validation mesh and an independent audit')
        diagnostics('true donor transfer at initial incremental coefficients')
        misses=np.zeros(len(ts),dtype=int)
        start=time.monotonic()
        for sweep in range(cfg['sweeps']):
            order=list(range(1,len(ts)))[::-1]
            if sweep%2:order=order[1::2]+order[::2]
            for n in order:
                if time.monotonic()-start>cfg['solver_wall_seconds']:break
                t=ts[n];phases=sorted(set((float(t),float((t+ts[n-1])/2),
                    float((t+ts[n+1])/2) if n+1<len(ts) else float(t))))
                def observation(c):return [measure(m,p,c) for m in meshes[:2] for p in phases]
                before=observation(q);validation=measure(meshes[2],t,q);A=np.array([r['merit'] for r in before])
                entry=dict(sweep=sweep,node=n,t=float(t),initial=A.tolist(),attempts=[])
                history.append(entry)
                for m in meshes[:2]:pay('full_turned_position_and_jet_columns',lambda:m.select(t))
                trust=cfg['trust'][int(misses[n])%len(cfg['trust'])]
                reg=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    if (sweep+n)%2==0:
                        d,meta=pay('true_bounded_gauss_local_global_system',lambda:frame_direction(
                            meshes[:2],q[n],tau,trust,reg,cfg['hessian_lengths'][sweep%len(cfg['hessian_lengths'])],sweep+n))
                    else:
                        direction,meta=pay('genuine_spatial_joint_system',lambda:step(meshes[:2],Q(q[n]),[1.],tau,reg,trust,cfg['hot_count']))
                        d=direction[0]
                    entry['direction']=meta
                    changed=False
                    for f in cfg['fractions']:
                        trial=q.copy();trial[n]+=f*d;trials+=1
                        try:
                            after=observation(trial);B=np.array([r['merit'] for r in after])
                            good=(B.mean()<A.mean()-1.e-7 and B.max()<=1.012*A.max()+1.e-7
                                  and not any(r['coincidences'] for r in after))
                            check=None
                            if good:
                                check=measure(meshes[2],t,trial)
                                good=(check['merit']<=validation['merit']*1.016+1e-8 and not check['coincidences']
                                      and check['curvature'][0]<=max(1.04,1.042*validation['curvature'][0])
                                      and check['balls'][0]<=max(1.04,1.035*validation['balls'][0])
                                      and (t!=1. or check['preserved_tip_z']< -1.03))
                            entry['attempts'].append(dict(f=f,mean=float(B.mean()),worst=float(B.max()),
                                check=None if check is None else [check['merit'],check['curvature'][0],check['balls'][0]],retained=bool(good)))
                            if good:
                                q=trial;accepted+=1;changed=True;entry['retained_center']=small(after[len(phases)+phases.index(t)]);break
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            entry['attempts'].append(dict(f=f,error=repr(exc)))
                    misses[n]=0 if changed else misses[n]+1
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    entry['unavailable_direction']=repr(exc);misses[n]+=1
                cursor+=1
                if cursor%3==0:save('genuine multi-sweep state')
            if sweep%3==2:diagnostics('sweep '+str(sweep+1))
            if time.monotonic()-start>cfg['solver_wall_seconds']:break
        diagnostics('final');out=save('completed genuine spatial continuation')
        print('R938_LOCAL_FRAME_FINAL',json.dumps({k:out[k] for k in ('identity','status','coefficient_sha256',
            'cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('exception retaining current incremental controls and actual costs')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise
if __name__=='__main__':main()
