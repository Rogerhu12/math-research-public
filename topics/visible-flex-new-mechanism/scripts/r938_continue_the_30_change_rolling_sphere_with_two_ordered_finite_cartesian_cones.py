"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import LocalRolling,sites,insert,attach
from r938_two_jet_neighborhood_and_full_space_corrections_on_the_retained_translating_time_field import coupled,spatial_at,minimax,window_times,WINDOWS
from r938_joint_three_dimensional_tangent_cones_at_the_actual_translating_shell_peaks import fit_cones
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('unexpected translating-turn archive')
    with zipfile.ZipFile(a.donor) as archive:
        members=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(members)!=1:raise ValueError('expected one retained state')
        donor=json.loads(archive.read(members[0]))
    prev=np.asarray(donor['node_coefficients'],dtype=float)
    if (donor['identity']!=cp['identity'] or hashlib.sha256(prev.tobytes()).hexdigest()!=cp['q']
        or donor['coefficient_sha256']!=cp['q'] or donor['time_nodes']!=cfg['times']
        or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['working_retained']!=cp['accepted'] or donor['spatial_section_amplitude']!=0.
        or donor['material_clock_strength']!=.5):raise ValueError('unexpected original control array or material clock')
    numerical_start=time.perf_counter_ns()
    administrative_ns=0
    active=[];amplitude=None;centers=[];newcenters=[];peaks=[]
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0;strength=None;seeds=[]
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius']
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def admin(fun):
        nonlocal administrative_ns
        tick=time.perf_counter_ns()
        try:return fun()
        finally:administrative_ns+=time.perf_counter_ns()-tick
    def account():
        key='remaining_in_memory_numerical_control'
        dt=time.perf_counter_ns()-numerical_start-administrative_ns
        fees[key]=max(0,dt-sum(v for k,v in fees.items() if k!=key))
    def save(status):
        account()
        return admin(lambda:checkpoint(status))
    def checkpoint(status):
        state=dict(identity=cfg['identity'],parent=cp,local_cartesian_centers=active,local_cartesian_radius=cfg['local_radius'],peak_centers=peaks,original_centers=centers,new_centers=newcenters,spatial_section_amplitude=amplitude,material_clock_strength=strength,seed_observations=seeds,status=status,
            weak_or_scale_four_donor=False,material='fixed rounded cubed-sphere radial graph, sigma=2^-30',
            initial_turn_total_angle=float(np.pi),initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='joint Cartesian field from the actual monotone signed axial primitive, spherical radial material and degree-40 velocity',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            temporal_basis='all seventeen original physical time fields and the identical spatial basis of the actual 30-change parent',additional_time_windows=WINDOWS,
            working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        centers=donor['original_centers'];newcenters=donor['new_centers']
        # The archived labels are printed before any new spatial evaluation.
        for category in ('selected','independent'):
            for row in donor[category]:
                admin(lambda:print('R938_PAID_TRANSLATING_CONTACT',category,row['time'],
                    json.dumps(dict(ball=row['balls'],coincidences=row['coincidences'])),flush=True))
        def select_sites():
            marked=set();windows=[]
            for row in donor['independent'][::-1]+donor['selected'][::-1]:
                for lab in (row['curvature'][1],row['true_transverse_geodesic_error'][2],
                        row['gram_peak'][0],row['minimum'][0],row['component'][0],
                        row['fixed_connection_tangent_hessian'][2],*row['balls'][1:3],*row['diameter']):
                    label=tuple(lab);marked.add(label)
                    if len(windows)<12 and all(label[:2]!=other[:2] or
                        np.hypot(label[2]-other[2],label[3]-other[3])>.06 for other in windows):windows.append(label)
                    for d,e in ((.006,0.),(-.006,0.),(0.,.006),(0.,-.006)):
                        if abs(label[2]+d)<1 and abs(label[3]+e)<1:
                            marked.add((label[0],label[1],float(label[2]+d),float(label[3]+e)))
            return marked,windows
        hot,current_windows=pay('read_real_extrema_and_add_nearby_material_labels',select_sites)
        peaks=donor['peak_centers']
        active=[tuple(v) for v in donor['local_cartesian_centers']]
        if len(active)!=cfg['local_centers'] or donor['local_cartesian_radius']!=cfg['local_radius']:raise ValueError('different archived material basis')
        hot.update(active)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            LocalRolling(size,hot,centers,newcenters,peaks,cfg['independent_times'] if i>=2 else cfg['times'],independent=(i>=2))
            for i,size in enumerate(cfg['grids'])])
        if [list(v) for v in WINDOWS]!=cfg['additional_time_windows'] or donor['additional_time_windows']!=cfg['additional_time_windows']:raise ValueError('time-window mismatch')
        pay('six_actual_cartesian_spatial_jets_per_returned_material_neighborhood',lambda:[insert(m,active,cfg['local_radius']) for m in meshes])
        if prev.shape!=(2*len(ts)-1+2*len(WINDOWS),meshes[0].nvar,3):raise ValueError('incompatible archived spatial or temporal basis')
        q=prev.copy()
        strength=donor['material_clock_strength']
        for mesh in meshes:
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.initial_difference,
                mobile_material_pair=[mesh.label(i) for i in mesh.ids[:2]],two_mobile_image_labels=[mesh.label(i) for i in mesh.ids[2:]]))
        def observe(mesh,t,c,parity=False):
            t=float(t)
            pay('complete_meridian_root_and_six_spatial_traces',lambda:mesh.select(t))
            row,packet=pay('both_gram_eigenvalues_curvatures_diameter_all_ordered_balls',
                            lambda:mesh.sample(Q(spatial_at(ts,c,t)),1.,tau))
            row=dict(row)
            if parity:
                val=pay('two_rigid_registration_parities',lambda:mesh.parity(packet))
                row['binary_material_lower_millionths']=val['binary_lower_millionths'];row['both_parities']=val
            return row
        def report(tag):
            nonlocal chosen,held
            chosen=[observe(meshes[1],t,q,t==1.) for t in ts]
            held=[observe(meshes[3],t,q,t==1.) for t in cfg['independent_times']]
            rows=chosen+held
            peak=lambda fun:max(((fun(r),r['time']) for r in rows),key=lambda x:x[0])
            account()
            summary=dict(tag=tag,accepted=accepted,cursor=cursor,working=small(chosen[-1]),independent=small(held[-1]),
                    peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                    peak_ball=peak(lambda r:r['balls'][0]),exclusive_ns=sum(fees.values()))
            checks.append(summary)
            admin(lambda:print('R938_TRANSLATING_JOINT_CONES_CHECK',json.dumps(summary),flush=True));save(tag)
        amplitude=donor['spatial_section_amplitude']
        for m in meshes:m.choose(strength);m.choose_section(amplitude)
        count=pay('physical_primitives_on_two_ordered_short_chord_integral_nodes',lambda:attach(meshes,centers,newcenters,peaks,strength,amplitude,active,cfg['local_radius']))
        grids.append(dict(union_quadrature_labels=count))
        report('restored the exact 30-change coefficients with all seventeen temporal fields and all archived spatial two-jets')
        started=time.monotonic()
        slots=list(range(1,len(ts)))
        for sweep in range(cfg['sweeps']):
            order=([5,4,3,6,2,1] if sweep%2==0 else [4,5,6,3,1,2])
            for cell in order:
                if time.monotonic()-started>cfg['wall_seconds']:break
                lo,hi=ts[cell-1:cell+1]
                receive=lambda p:float(lo+(hi-lo)*p)
                fit_times=sorted(set([receive(f) for f in (.2,.5,.8,1.)]+([float(lo)] if cell>1 else [])))
                fit_times=sorted(set(fit_times+[v for v in cfg['retained_worst_times'] if lo<=v<=hi]))
                # Joint old node increments also act on the two incident outer intervals.
                # Measure those halves on the same shell before accepting.
                outer=[]
                if cell>1:outer.append(float((lo+ts[cell-2])/2))
                if cell+1<len(ts):outer.append(float((hi+ts[cell+1])/2))
                additional=window_times(ts,cell)
                fit_times=sorted(set(fit_times+additional))
                actual_times=sorted(set(fit_times+outer))
                held_times=sorted(set([v for v in cfg['retained_worst_times'] if min(actual_times)<=v<=max(actual_times)]+
                    [c+f*w for c,w in WINDOWS if lo<=c<=hi for f in (-.68,-.18,.18,.68)]))
                def read(c):
                    return ([observe(m,t,c) for m in meshes[:2] for t in actual_times]+
                            [observe(meshes[2],t,c) for t in held_times])
                before=read(q);A=np.array([r['merit'] for r in before])
                def score(rr):
                    v=np.array([r['merit'] for r in rr])
                    maxima=np.array([max(r['operator'] for r in rr),max(r['curvature'][0] for r in rr),max(r['balls'][0] for r in rr)])
                    ratios=maxima/np.asarray(cfg['entering_sampled_maxima'])
                    return float(1.5*ratios.max()+.65*ratios.mean()+.22*np.max(v)+.18*np.mean(v))
                old_score=score(before)
                entry=dict(sweep=sweep,cell=cell,interval=[float(lo),float(hi)],actual_times=actual_times,
                    original_score=old_score,original_merits=A.tolist(),separate_validation_times=held_times,attempts=[])
                history.append(entry)
                try:
                    trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                    entry['directions']=[];selected=False
                    kinds=['joint finite tangent cones on three actual time neighborhoods','actual localized Cartesian two-jets','all unchanged time rows and full Cartesian space','coupled Gauss frame and Hessian']
                    if additional and sweep%3==2:kinds.insert(1,'four retained temporal fields at the two inherited peaks')
                    for kind in kinds:
                        try:
                            if kind.startswith('joint finite'):
                                target_times=sorted(set([receive(.5),float(hi)]+[x for x in (.781,.799,.625,.5775) if lo<=x<=hi]))
                                dz,meta=pay('physical_time_joint_projection_cones_and_four_frozen_curvature_cones',lambda:
                                    fit_cones([meshes[0],meshes[2]],ts,q,cell,target_times,tau,trust,sweep))
                            elif kind!='coupled Gauss frame and Hessian':
                                dz,meta=pay('linear_program_over_actual_time_and_spatial_controls_for_four_separate_extrema',
                                    lambda:minimax(meshes[:2],ts,q,cell,fit_times,tau,trust,cfg['hot'],cfg['spatial_width'],local=kind.startswith('four retained'),neighborhood=kind.startswith('actual localized')))
                            else:
                                dz,meta=pay('joint_time_cell_bounded_gauss_gram_and_contact_solve',lambda:
                                    coupled(meshes[:2],ts,q,cell,fit_times,tau,lam,trust,cfg['hot'],sweep,cfg['spatial_width']))
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            entry['directions'].append(dict(kind=kind,error=repr(exc)))
                            continue
                        entry['directions'].append(dict(kind=kind,measurements=meta))
                        for f in cfg['fractions']:
                            trial=q+f*dz
                            # Retained original columns keep their entering radius. A new time amplitude uses the same spatial scale.
                            sizes=np.linalg.norm(trial,axis=2)
                            caps=np.maximum(cfg['coefficient_radius'],np.linalg.norm(q,axis=2))
                            trial/=np.maximum(1.,sizes/caps)[:,:,None]
                            trials+=1
                            try:
                                after=read(trial);B=np.array([r['merit'] for r in after]);value=score(after)
                                keep=(value<old_score-1.e-8 and B.max()<1.02*A.max()+1.e-9
                                    and not any(r['coincidences'] for r in after) and all(
                                    r['time']<.99999999 or (r['material_binary_millionths']>=180000 and r['D']>=.603)
                                    for r in after))
                                entry['attempts'].append(dict(kind=kind,f=f,score=value,peak_metric=max(r['operator'] for r in after),
                                    peak_curvature=max(r['curvature'][0] for r in after),peak_ball=max(r['balls'][0] for r in after),
                                    mean=float(B.mean()),worst=float(B.max()),retained=bool(keep)))
                                if keep:q=trial;accepted+=1;selected=True;break
                            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                                entry['attempts'].append(dict(kind=kind,f=f,error=repr(exc)))
                        if selected:break
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:entry['direction_error']=repr(exc)
                cursor+=1;save('actual jointly moving neighboring times and their open time interval')
            if sweep%2==1:report('sweep '+str(sweep+1))
            if time.monotonic()-started>cfg['wall_seconds']:break
        report('final')
        out=save('whole strip fitting horizon finished')
        print('R938_TRANSLATING_JOINT_CONES_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
