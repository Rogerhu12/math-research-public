"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
from r938_the_local_gauss_frames_and_global_shoulder_fit_on_the_translating_sphere import gauss_direction
from r938_active_cartesian_curvature_cones_with_moving_material_and_image_witnesses import cone_direction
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
        or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['working_retained']!=118 or donor['spatial_section_amplitude']!=0.
        or donor['material_clock_strength']!=.5):raise ValueError('unexpected original control array or material clock')
    amplitude=None;centers=[];newcenters=[];peaks=[]
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0;strength=None;seeds=[]
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius']
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity'],parent=cp,peak_centers=peaks,original_centers=centers,new_centers=newcenters,spatial_section_amplitude=amplitude,material_clock_strength=strength,seed_observations=seeds,status=status,
            weak_or_scale_four_donor=False,material='fixed rounded cubed-sphere radial graph, sigma=2^-30',
            initial_turn_total_angle=float(np.pi),initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='joint Cartesian field from the actual monotone signed axial primitive, spherical radial material and degree-40 velocity',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        centers=donor['original_centers'];newcenters=donor['new_centers']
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
        hot,peaks=pay('read_real_extrema_and_add_nearby_material_labels',select_sites)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            FourMobile(size,hot,centers,newcenters,peaks,cfg['independent_times'] if i==2 else cfg['times'],independent=(i==2))
            for i,size in enumerate(cfg['grids'])])
        q=np.zeros((len(ts),meshes[0].nvar,3))
        parent_n=meshes[0].n118
        if prev.shape!=(len(ts),parent_n,3):raise ValueError('incompatible complete 118-change control array')
        q[:,:parent_n]=prev
        strength=donor['material_clock_strength']
        for mesh in meshes:
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.initial_difference,
                mobile_material_pair=[mesh.label(i) for i in mesh.ids[:2]],two_mobile_image_labels=[mesh.label(i) for i in mesh.ids[2:]]))
        def observe(mesh,t,c,parity=False):
            t=float(t)
            pay('complete_meridian_root_and_six_spatial_traces',lambda:mesh.select(t))
            row,packet=pay('both_gram_eigenvalues_curvatures_diameter_all_ordered_balls',
                            lambda:mesh.sample(Q(blend(ts,c,t)),1.,tau))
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
            summary=dict(tag=tag,accepted=accepted,cursor=cursor,working=small(chosen[-1]),independent=small(held[-1]),
                    peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                    peak_ball=peak(lambda r:r['balls'][0]),exclusive_ns=sum(fees.values()))
            checks.append(summary)
            print('R938_FOUR_MOBILE_CURVATURE_CHECK',json.dumps(summary),flush=True);save(tag)
        amplitude=donor['spatial_section_amplitude']
        for m in meshes:m.choose(strength);m.choose_section(amplitude)
        report('actual 118-change parent on the two solver nets and the new independent labels')
        started=time.monotonic()
        for sweep in range(cfg['sweeps']):
            order=list(range(1,len(ts)))[::-1]
            if sweep%2:order=order[1::2]+order[::2]
            for node in order:
                if time.monotonic()-started>cfg['wall_seconds']:break
                t=float(ts[node]);phases=sorted(set((t,(t+ts[node-1])/2,(t+ts[min(node+1,len(ts)-1)])/2)))
                def read(c):return [observe(m,p,c) for m in meshes[:2] for p in phases]
                before=read(q);A=np.array([r['merit'] for r in before])
                focus=phases[int(np.argmax(A.reshape(2,-1).max(axis=0)))] if sweep%2 else t
                weightrow=np.zeros(len(ts));weightrow[node]=1.
                influence=float(blend(ts,weightrow,focus))
                if influence<.05:focus=t;influence=1.
                for m in meshes[:2]:pay('complete_meridian_root_and_six_spatial_traces',lambda:m.select(focus))
                entry=dict(sweep=sweep,node=node,time=t,focused_time=focus,initial=A.tolist(),attempts=[])
                history.append(entry)
                trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    point=Q(blend(ts,q,focus))
                    if (sweep+node)%3==0:
                        dz,meta=pay('bounded_principal_pairs_and_global_covariant_jet_direction',
                            lambda:gauss_direction(meshes[:2],point,tau,lam,trust*influence,cfg['hot'],sweep))
                    else:
                        dz,meta=pay('finite_principal_curvature_cones_metric_chords_and_ordered_ball_cuts',
                            lambda:cone_direction(meshes[:2],point,tau,trust*influence,cfg['hot'],sweep,cfg['cone_width']))
                    entry['linear_direction']=meta
                    for f in cfg['fractions']:
                        trial=q.copy();trial[node]+=f*dz[0]/influence
                        # Keep the four genuine amplitude and diameter labels while moving all intervening material in XYZ.
                        n=np.linalg.norm(trial[node],axis=1)
                        trial[node]/=np.maximum(1.,n/np.maximum(cfg['coefficient_radius'],np.linalg.norm(q[node],axis=1)))[:,None]
                        trials+=1
                        try:
                            after=read(trial);B=np.array([r['merit'] for r in after])
                            keep=(B.mean()<A.mean()-1.e-8 and B.max()<=1.01*A.max()+1.e-9
                                  and not any(r['coincidences'] for r in after)
                                  and all(r['time']<.99999999 or (r['genuine_material_pair_lower']>=.1802 and r['D']>=.603) for r in after))
                            entry['attempts'].append(dict(f=f,mean=float(B.mean()),worst=float(B.max()),retained=bool(keep)))
                            if keep:q=trial;accepted+=1;break
                        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                            entry['attempts'].append(dict(f=f,error=repr(exc)))
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:entry['direction_error']=repr(exc)
                cursor+=1
                if cursor%3==0:save('actual nodewise physical changes')
            if sweep%3==2:report('sweep '+str(sweep+1))
            if time.monotonic()-started>cfg['wall_seconds']:break
        report('final')
        out=save('whole strip fitting horizon finished')
        print('R938_FOUR_MOBILE_CURVATURE_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
