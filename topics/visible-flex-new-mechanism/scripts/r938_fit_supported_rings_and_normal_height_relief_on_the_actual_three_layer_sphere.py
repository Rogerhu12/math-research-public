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
from r938_supported_material_rings_and_positive_normal_height_changes_on_the_complete_sphere import SupportedSphere
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend
from r938_joint_cartesian_and_horizontal_layer_directions_on_a_graded_turn import step

def digest(b):
    return hashlib.sha256(b).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('request',type=Path);ap.add_argument('donor',type=Path);ap.add_argument('graded',type=Path);ap.add_argument('out',type=Path)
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
    graded_parent=cfg['graded_parent'];graded_blob=a.graded.read_bytes()
    if len(graded_blob)!=graded_parent['bytes'] or digest(graded_blob)!=graded_parent['sha256']:
        raise ValueError('wrong official three-layer donor')
    with zipfile.ZipFile(a.graded) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('missing unique official three-layer state')
        second=json.loads(archive.read(names[0]))
    moved=np.asarray(second['node_coefficients'],dtype=np.float64)
    if (second['identity']!=graded_parent['identity'] or second['coefficient_sha256']!=graded_parent['coefficient_sha256']
        or digest(moved.tobytes())!=graded_parent['coefficient_sha256'] or second['total_exclusive_ns']!=graded_parent['exclusive_ns']
        or second['parent']!=parent or not np.array_equal(second['time_nodes'],cfg['time_nodes'])):
        raise ValueError('graded field provenance, cost or actual time topology mismatch')
    chosen_mode=None;transfers=[];fees={};q=None;history=[];selected=[];held=[];grids=[]
    accepted=trials=cursor=0;ts=np.asarray(cfg['time_nodes']);tau=cfg['radius']
    def pay(name,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[name]=fees.get(name,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity'],status=status,
            fixed_metric='weak reference g_epsilon=(1+h epsilon alpha_prime)^2 du^2 + dy^2 + dh^2 on the original unbent material',
            parent=parent,graded_parent=graded_parent,selected_supported_seed=chosen_mode,transfer_observations=transfers,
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
            rows=donor['selected']+donor['independent']+second['selected']+second['independent'];sites=[]
            for r in rows:
                sites.extend((r['curvature'][1],r['gram_peak'][0],r['minimum'][0],r['balls'][1],r['balls'][2]))
            return sites
        hot=pay('original_label_selection',active)
        meshes=pay('reference_and_true_section_shapes',lambda:[SupportedSphere(**data,hot=hot+[(2.3513822311689014+u,4.308469924923145+v) for u,v in ((-.002,.006),(.002,-.006),(-.001,-.003),(.001,.003))],
            donor=(donor['time_nodes'],old),graded_donor=second,independent=(j==2)) for j,data in enumerate(cfg['meshes'])])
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
            print('R938_SUPPORTED_CHECK',json.dumps(dict(phase=phase,accepted=accepted,cursor=cursor,
                work=small(selected[-1]),independent=small(held[-1]),
                peak_metric=max((r['operator'],r['time']) for r in selected+held),
                peak_curvature=max((r['curvature'][0],r['time']) for r in selected+held),
                peak_ball=max((r['balls'][0],r['time']) for r in selected+held),
                total_ns=sum(fees.values()))),flush=True)
            save('two training observations and independent audit available')
        def geometry(mix,boost):
            for m in meshes:m.choose(mix,boost)
        seeds=[]
        for mix,boost,f in cfg['physical_seeds']:
            geometry(mix,boost)
            candidate=q.copy();candidate[:,:moved.shape[1]]=f*moved
            try:
                obs=[measure(m,t,candidate) for m in meshes[:2] for t in (.60,.895,1.)]
                merit=float(np.mean([r['merit'] for r in obs]))
                ok=bool(np.isfinite(merit) and not any(r['coincidences'] for r in obs))
                transfers.append(dict(mix=mix,height_boost=boost,old_controls=f,score=merit,observations=obs,admissible=ok))
                if ok:seeds.append((merit,mix,boost,f,candidate))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                transfers.append(dict(mix=mix,height_boost=boost,old_controls=f,error=repr(exc)))
        if not seeds:raise ValueError('none of the true supported-loop initializations has regular observed geometry')
        _,mix,boost,f,q=min(seeds,key=lambda v:v[0])
        chosen_mode=dict(mix=mix,height_boost=boost,old_controls=f);geometry(mix,boost)
        print('R938_SUPPORTED_TRANSFER',json.dumps(chosen_mode),flush=True)
        diagnostics('physical supported rings, height change and official warm transfer')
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
                # Alternate a node direction with the actual worst observed interpolated time.
                phase_cost=A.reshape(2,len(phases)).max(axis=0)
                focus=phases[int(np.argmax(phase_cost))] if sweep%2 else float(t)
                unit=np.zeros(len(ts));unit[n]=1.
                weight=float(blend(ts,unit,focus))
                if weight<.05:focus=float(t);weight=1.
                entry['direction_time']=focus
                entry['node_influence']=weight
                for m in meshes[:2]:pay('full_turned_position_and_jet_columns',lambda:m.select(focus))
                trust=cfg['trust'][int(misses[n])%len(cfg['trust'])]
                reg=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    direction,meta=pay('genuine_spatial_joint_system',
                        lambda:step(meshes[:2],Q(blend(ts,q,focus)),[1.],tau,reg,trust*weight,cfg['hot_count']))
                    entry['direction']=meta
                    changed=False
                    for f in cfg['fractions']:
                        trial=q.copy();trial[n]+=f*direction[0]/weight;trials+=1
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
        diagnostics('final');out=save('completed released normal-height and supported-ring solve')
        print('R938_SUPPORTED_FINAL',json.dumps({k:out[k] for k in ('identity','status','coefficient_sha256',
            'cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('exception retaining current incremental controls and actual costs')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise
if __name__=='__main__':main()
