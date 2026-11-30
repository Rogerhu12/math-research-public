"""Fit a complete sphere with its own weakly turned initial metric and unrestricted spatial section changes."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure
from r938_released_cartesian_sections_of_the_graded_sphere_and_the_official_weak_shape import GradedSphere
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend
from r938_joint_cartesian_and_horizontal_layer_directions_on_a_graded_turn import step

def digest(b):
    return hashlib.sha256(b).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('request',type=Path);ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    parent=cfg['parent'];source=a.donor.read_bytes()
    if len(source)!=parent['bytes'] or digest(source)!=parent['sha256']:raise ValueError('invalid actual weak archive')
    with zipfile.ZipFile(a.donor) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('ambiguous original weak return')
        donor=json.loads(archive.read(names[0]))
    old=np.asarray(donor['node_coefficients'],dtype=np.float64)
    if (donor['identity']!=parent['identity'] or donor['coefficient_sha256']!=parent['coefficient_sha256']
        or digest(old.tobytes())!=parent['coefficient_sha256'] or donor['total_exclusive_ns']!=parent['exclusive_ns']):
        raise ValueError('genuine weak reference state or cost mismatch')
    chosen_mode=None;transfers=[];fees={};q=None;history=[];selected=[];held=[];grids=[]
    accepted=trials=cursor=0;ts=np.asarray(cfg['time_nodes']);tau=cfg['radius']
    def pay(name,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[name]=fees.get(name,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity'],status=status,
            fixed_metric='weak reference g_epsilon=(1+h epsilon alpha_prime)^2 du^2 + dy^2 + dh^2 on the original unbent material',
            parent=parent,selected_layer_family=chosen_mode,transfer_observations=transfers,
            time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else digest(q.tobytes()),reference_grids=grids,
            history=history,working_retained=accepted,trials=trials,cursor=cursor,
            selected=selected,independent=held,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    try:
        pay('reference_setup',lambda:configure(4.))
        def active():
            rows=donor['selected']+donor['independent'];sites=[]
            for r in rows:
                sites.extend((r['curvature'][1],r['gram_peak'][0],r['minimum'][0],r['balls'][1],r['balls'][2]))
            return sites
        hot=pay('original_label_selection',active)
        meshes=pay('reference_and_true_section_shapes',lambda:[GradedSphere(**data,hot=hot,
            donor=(donor['time_nodes'],old),independent=(j==2)) for j,data in enumerate(cfg['meshes'])])
        q=np.zeros((len(ts),meshes[0].nvar,3))
        for m in meshes:
            grids.append(dict(labels=len(m.s),spatial_columns=3*m.nvar,finite_diameter=m.D0,
                              witness_labels=[m.label(i) for i in m.w]))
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
            held=[measure(meshes[2],t,q,bool(t==1)) for t in cfg['independent_times']]
            print('R938_GRADED_CHECK',json.dumps(dict(phase=phase,accepted=accepted,cursor=cursor,
                work=small(selected[-1]),independent=small(held[-1]),
                peak_metric=max((r['operator'],r['time']) for r in selected+held),
                peak_curvature=max((r['curvature'][0],r['time']) for r in selected+held),
                peak_ball=max((r['balls'][0],r['time']) for r in selected+held),
                total_ns=sum(fees.values()))),flush=True)
            save('two training observations and independent audit available')
        # Each choice is a full physical world on the identical initial data.
        def set_mode(mode):
            for m in meshes:
                m.mode=mode;m.phase=None;m.cache=None
        seeds=[]
        for mode in cfg['layer_families']:
            set_mode(mode)
            for f in cfg['donor_factors']:
                candidate=q.copy();candidate[1:,-3:]=np.eye(3)*f
                try:
                    obs=[measure(m,t,candidate) for m in meshes[:2] for t in (.6,.86,1.)]
                    merit=float(np.mean([r['merit'] for r in obs]))
                    valid=np.isfinite(merit) and not any(r['coincidences'] for r in obs)
                    transfers.append(dict(f=f,mode=mode,score=merit,observations=obs,admissible=bool(valid)))
                    if valid:seeds.append((merit,mode,f,candidate))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    transfers.append(dict(f=f,mode=mode,error=repr(exc)))
        if not seeds:raise ValueError('no finite transfer on the actual candidate grids')
        _,chosen_mode,factor,q=min(seeds,key=lambda v:v[0])
        set_mode(chosen_mode)
        print('R938_GRADED_TRANSFER',chosen_mode,factor,flush=True)
        diagnostics('selected physical transfer and complete layer family')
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
                before=observation(q);A=np.array([r['merit'] for r in before])
                entry=dict(sweep=sweep,node=n,t=float(t),initial=A.tolist(),attempts=[])
                history.append(entry)
                for m in meshes[:2]:pay('full_turned_position_and_jet_columns',lambda:m.select(t))
                trust=cfg['trust'][int(misses[n])%len(cfg['trust'])]
                reg=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    direction,meta=pay('genuine_spatial_joint_system',
                        lambda:step(meshes[:2],Q(q[n]),[1.],tau,reg,trust,cfg['hot_count']))
                    entry['direction']=meta
                    changed=False
                    for f in cfg['fractions']:
                        trial=q.copy();trial[n]+=f*direction[0];trials+=1
                        try:
                            after=observation(trial);B=np.array([r['merit'] for r in after])
                            good=(B.mean()<A.mean()-1.e-7 and B.max()<=1.012*A.max()+1.e-7
                                  and not any(r['coincidences'] for r in after))
                            entry['attempts'].append(dict(f=f,mean=float(B.mean()),worst=float(B.max()),retained=bool(good)))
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
        diagnostics('final');out=save('completed graded weak-reference spatial run')
        print('R938_GRADED_FINAL',json.dumps({k:out[k] for k in ('identity','status','coefficient_sha256',
            'cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('exception retaining current incremental controls and actual costs')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise
if __name__=='__main__':main()
