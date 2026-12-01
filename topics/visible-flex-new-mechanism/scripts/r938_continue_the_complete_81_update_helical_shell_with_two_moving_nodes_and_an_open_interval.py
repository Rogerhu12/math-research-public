"""Fit the complete helical sphere on the fixed first form of its own actual initial field."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from r938_all_real_helical_geodesic_latitudes_their_binormals_and_true_cross_section_columns import FrenetShell
from r938_coupled_interval_positions_and_frenet_updates_on_the_mobile_helical_surface import step,actual
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('unexpected helical archive')
    with zipfile.ZipFile(a.donor) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('expected one helical state')
        donor=json.loads(archive.read(names[0]))
    prev=np.asarray(donor['node_coefficients'],dtype=float)
    if (hashlib.sha256(prev.tobytes()).hexdigest()!=cp['q'] or donor['coefficient_sha256']!=cp['q']
        or donor['identity']!=cp['identity'] or donor['time_nodes']!=cfg['times']
        or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['working_retained']!=81):raise ValueError('unexpected helical state or first form')
    numerical_start=time.perf_counter_ns()
    administrative_ns=0
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius'];seed=donor['phase_seed'];seed_observations=[];angle_phases=tuple(donor['angle_phases'])
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def administrative(action):
        nonlocal administrative_ns
        tick=time.perf_counter_ns()
        try:return action()
        finally:administrative_ns+=time.perf_counter_ns()-tick
    def account_controls():
        name='remaining_in_memory_numerical_control'
        elapsed=time.perf_counter_ns()-numerical_start-administrative_ns
        fees[name]=max(0,elapsed-sum(v for k,v in fees.items() if k!=name))
    def save(status):
        account_controls()
        return administrative(lambda:checkpoint(status))
    def checkpoint(status):
        state=dict(identity=cfg['identity'],kind='full helical binormal evolution with two independently positioned caps',angle_phases=angle_phases,status=status,
            predecessor_scientific_donor=cp,material='fixed circular capsule and centered turn, sigma=2^-30',
            initial_torsion_to_curvature=12/5,phase_seed=seed,seed_observations=seed_observations,initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='six local degree-24 angular velocity polynomials and their common radial primitive; trigonometric orthonormal transverse frame',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            temporal_basis='degree-six Bezier cells with two shared old nodal values plus a mobile central Bezier coefficient',working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        def hotspots():
            seen=set()
            for r in donor['selected']+donor['independent']:
                for x in [r['gram_peak'][0],r['component'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],
                          *[z[1] for z in r['relative_axial_mixed_and_circular_rows']],
                          r['geodesic_tangential_acceleration'][2],*r['integrated_distinct_material_chords']['short_peak'][1:3]]:
                    key=tuple(x);seen.add(key)
                    for a,b in ((.009,0.),(-.009,0.),(0.,.009),(0.,-.009)):
                        if abs(key[2]+a)<1 and abs(key[3]+b)<1:seen.add((key[0],key[1],key[2]+a,key[3]+b))
            return seen
        hot=pay('read_genuine_labelled_extrema',hotspots)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            FrenetShell(size,'helix',hot,independent=(i==2)) for i,size in enumerate(cfg['grids'])])
        if prev.shape!=(len(ts),meshes[0].nvar,3):raise ValueError('unexpected complete 81-update controls')
        q=np.concatenate((prev,(prev[1:]+prev[:-1])/2.),axis=0)
        for mesh in meshes:
            mesh.phases=angle_phases;mesh.choose(seed)
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.reference_discrepancy,
                four_observed_labels=[mesh.label(i) for i in mesh.ids]))
        def observe(mesh,t,c,parity=False):
            t=float(t)
            pay('complete_meridian_root_and_six_spatial_traces',lambda:mesh.select(t))
            row,packet=pay('both_gram_eigenvalues_curvatures_diameter_all_ordered_balls',
                            lambda:mesh.sample(Q(actual(ts,c,t)),1.,tau))
            row=dict(row)
            if parity:
                val=pay('two_rigid_registration_parities',lambda:mesh.parity(packet))
                row['binary_material_lower_millionths']=val['binary_lower_millionths'];row['both_parities']=val
            return row
        def report(tag):
            nonlocal chosen,held
            chosen=[observe(meshes[1],t,q,t==1.) for t in ts]
            held=[observe(meshes[2],t,q,t==1.) for t in cfg['independent_times']]
            rows=chosen+held
            peak=lambda fun:max(((fun(r),r['time']) for r in rows),key=lambda x:x[0])
            account_controls()
            summary=dict(tag=tag,accepted=accepted,cursor=cursor,working=small(chosen[-1]),independent=small(held[-1]),
                    peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                    peak_ball=peak(lambda r:r['balls'][0]),exclusive_ns=sum(fees.values()))
            checks.append(summary)
            administrative(lambda:print('R938_HELICAL_BEZIER_CHECK',json.dumps(summary),flush=True));save(tag)
        report('81 retained changes with the identical helical field embedded in six larger time cells')
        def directional_check():
            mesh=meshes[0];mesh.select(1.);q0=Q(actual(ts,q,1.));_,pack=mesh.sample(q0,1.,tau)
            phi=mesh.contact_derivatives();d=np.linspace(-.83,.77,18)
            exact=np.einsum('nhjd,j->nhd',phi,d)
            h=1.e-5;plus=q0.copy();minus=q0.copy()
            plus[0,-6:]+=h*d.reshape(6,3);minus[0,-6:]-=h*d.reshape(6,3)
            high=mesh.sample(plus,1.,tau)[1][0]
            low=mesh.sample(minus,1.,tau)[1][0]
            return dict(h=h,six_maximum_difference=np.max(abs((high-low)/(2*h)-exact),axis=(0,2)).tolist())
        seed_observations.append(pay('actual_nonlinear_six_directional_comparison',directional_check))
        save('retained exact parent and its original nonlinear tangent test')
        started=time.monotonic()
        for sweep in range(cfg['sweeps']):
            order=([3,4,6,2,5,1] if sweep%2==0 else [6,3,4,1,5,2])
            for node in order:
                if time.monotonic()-started>cfg['wall_seconds']:break
                lo,hi=ts[node-1:node+1]
                phases=sorted(set(float(lo+(hi-lo)*v) for v in (.25,.5,.75,1.))
                              |({float(lo)} if node>1 else set())
                              |{v for v in cfg['hot_times'] if lo<=v<=hi})
                touched=list(range(max(0,node-2),min(len(ts)-1,node+1)))
                tests=set(phases)
                for cell in touched:
                    aa,bb=ts[cell:cell+2]
                    tests.update((float(aa),float(bb),float((aa+bb)/2)))
                    tests.update(v for v in cfg['independent_times'] if aa<=v<=bb)
                tests=sorted(tests)
                def read(c):return [observe(m,p,c) for m in meshes[:2] for p in tests]
                def cost(rows):
                    val=np.array([r['merit'] for r in rows])
                    return float(.42*val.max()+.43*val.mean()+.40*max(r['operator'] for r in rows)
                                 +.35*max(max(r['curvature'][0],r['balls'][0]) for r in rows))
                before=read(q);A=np.array([r['merit'] for r in before]);old=cost(before)
                entry=dict(sweep=sweep,cell=node,fitted_phases=phases,tested_phases=tests,original_score=old,attempts=[])
                history.append(entry)
                trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    dz,meta=pay('joint_time_frenet_gram_signed_spheres_and_two_mobile_caps',lambda:
                        step(meshes[:2],q,phases,tau,lam,trust,cfg['hot'],ts,node,sweep,cfg['time_spatial_width']))
                    entry['linear_direction']=meta
                    for f in cfg['fractions']:
                        trial=q+f*dz
                        norm=np.linalg.norm(trial[:,:-6],axis=2)
                        cap=np.maximum(cfg['absolute_control_norm'],np.linalg.norm(q[:,:-6],axis=2))
                        trial[:,:-6]/=np.maximum(1.,norm/cap)[:,:,None]
                        angles=trial[:,-6:].reshape(len(trial),3,6)
                        for j,name in enumerate(('first_angle_bound','second_angle_bound','spin_bound')):
                            angles[:,j]=np.clip(angles[:,j],-cfg[name],cfg[name])
                        trials+=1
                        try:
                            after=read(trial);B=np.array([r['merit'] for r in after])
                            value=cost(after)
                            keep=(value<old-1.e-8 and B.max()<=1.02*A.max()+1.e-9
                                  and not any(r['coincidences'] for r in after)
                                  and all(r['time']<1. or r['genuine_material_pair_lower']>=.2821 for r in after))
                            entry['attempts'].append(dict(f=f,score=value,peak_metric=max(r['operator'] for r in after),peak_ball=max(r['balls'][0] for r in after),mean=float(B.mean()),worst=float(B.max()),retained=bool(keep)))
                            if keep:q=trial;accepted+=1;break
                        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                            entry['attempts'].append(dict(f=f,error=repr(exc)))
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:entry['direction_error']=repr(exc)
                cursor+=1
                save('coupled full helical shape on the retained and intermediate physical times')
            if sweep%3==2:report('sweep '+str(sweep+1))
            if time.monotonic()-started>cfg['wall_seconds']:break
        report('final')
        out=save('whole helical sphere fitting horizon finished')
        print('R938_HELICAL_BEZIER_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
