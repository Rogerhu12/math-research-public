"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_covariant_cartesian_two_jets_from_the_actual_145_change_translating_sphere import WholeGauss
from r938_the_local_gauss_frames_and_global_shoulder_fit_on_the_translating_sphere import gauss_direction
from r938_joint_spatial_updates_from_transverse_geodesics_and_full_ordered_balls import step
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('older',type=Path);ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    def read_archive(path,pin):
        raw=path.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('unexpected ancestor ZIP')
        with zipfile.ZipFile(path) as archive:
            members=[n for n in archive.namelist() if Path(n).name=='state.json']
            if len(members)!=1:raise ValueError('one ancestor state required')
            return json.loads(archive.read(members[0]))
    older=read_archive(a.older,cfg['basis_ancestor'])
    ancestor=np.asarray(older['node_coefficients'],dtype=float)
    if hashlib.sha256(ancestor.tobytes()).hexdigest()!=cfg['basis_ancestor']['q']:raise ValueError('old basis donor mismatch')
    cp=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('unexpected translating-turn archive')
    with zipfile.ZipFile(a.donor) as archive:
        members=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(members)!=1:raise ValueError('expected one retained state')
        donor=json.loads(archive.read(members[0]))
    prev=np.asarray(donor['node_coefficients'],dtype=float)
    if (donor['identity']!=cp['identity'] or hashlib.sha256(prev.tobytes()).hexdigest()!=cp['q']
        or donor['coefficient_sha256']!=cp['q'] or donor['time_nodes']!=cfg['times']
        or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['working_retained']!=145 or donor['spatial_section_amplitude']!=0.
        or donor['material_clock_strength']!=.5):raise ValueError('unexpected original control array or material clock')
    amplitude=None;centers=[];newcenters=[]
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0;strength=None;seeds=[]
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius']
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity'],parent=cp,basis_ancestor=cfg['basis_ancestor'],original_centers=centers,new_centers=newcenters,spatial_section_amplitude=amplitude,material_clock_strength=strength,seed_observations=seeds,status=status,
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
        def original_defects(state,second=False):
            labels=set();centers=[]
            for r in state['independent'][::-1]+state['selected'][::-1]:
                leading=([r['true_transverse_geodesic_error'][2],r['curvature'][1]] if second else [])
                for x in leading+[r['gram_peak'][0],r['curvature'][1],r['minimum'][0],r['component'][0],*r['balls'][1:3]]:
                    label=tuple(x);labels.add(label)
                    if label not in centers and len(centers)<(8 if second else 12):centers.append(label)
            return labels,centers
        hot,centers=pay('extract_retained_gram_curvature_and_ball_locations',lambda:original_defects(older))
        newhot,newcenters=pay('current_actual_geodesic_peaks_and_partners',lambda:original_defects(donor,True))
        hot|=newhot
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            WholeGauss(size,hot,centers,newcenters,cfg['independent_times'] if i==2 else cfg['times'],independent=(i==2))
            for i,size in enumerate(cfg['grids'])])
        q=np.zeros((len(ts),meshes[0].nvar,3))
        parent_n=meshes[0].parent_n
        if prev.shape!=(len(ts),parent_n,3):raise ValueError('incompatible complete 145 control array')
        q[:,:parent_n-2]=prev[:,:-2]
        q[:,-2:]=prev[:,-2:]
        strength=donor['material_clock_strength']
        for mesh in meshes:
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.initial_difference,
                two_fixed_material_labels=[mesh.label(i) for i in mesh.ids[:2]],two_mobile_image_labels=[mesh.label(i) for i in mesh.ids[2:]]))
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
            print('R938_TRANSLATING_GAUSS_CHECK',json.dumps(summary),flush=True);save(tag)
        # Each constant strength is a diffeomorphism preserving the same two moving caps and the same whole image.
        def project_mobile_pair(trial,mesh,t,node,record=None):
            # Only the two new cardinal XYZ displacements enter this projection.
            mesh.select(float(t));b=mesh.b[:,0]
            xc=mesh.primitives[float(t)][:,0]
            i,j=mesh.ids[2:];d=xc[j]-xc[i]+(b[j]-b[i])@trial[node]
            length=np.linalg.norm(d)
            if length<=1.e-12:raise ArithmeticError('zero diameter pair')
            pair=(mesh.route_i==i)&(mesh.route_j==j)
            if not pair.any():raise ArithmeticError('selected intrinsic path missing')
            upper=min(.635,float(mesh.route_bound[pair].min())-.0006)
            lower=.604 if t>=.99999999 else 0.
            goal=np.clip(length,lower,upper);change=.5*(goal-length)*d/length
            # Literal two-by-two interpolation compensates any binary error in the cardinal values.
            trial[node,-2:]+=np.linalg.solve(b[[i,j],-2:],np.stack((-change,change)))
            if record is not None:record.append([float(t),float(length),float(goal),float(upper)])
        amplitude=donor['spatial_section_amplitude']
        for m in meshes:m.choose(strength);m.choose_section(amplitude)
        report('complete 145 parent on revised labelled grids before any new update')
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
                    if (sweep+node)%3:
                        dz,meta=pay('bounded_principal_pairs_and_global_covariant_jet_direction',
                            lambda:gauss_direction(meshes[:2],point,tau,lam,trust*influence,cfg['hot'],sweep))
                    else:
                        dz,meta=pay('whole_cartesian_metric_curvature_and_ball_direction',
                            lambda:step(meshes[:2],point,[1.],tau,lam,trust*influence,cfg['hot']))
                    entry['linear_direction']=meta
                    for f in cfg['fractions']:
                        trial=q.copy();trial[node]+=f*dz[0]/influence
                        # Keep the four genuine amplitude and diameter labels while moving all intervening material in XYZ.
                        n=np.linalg.norm(trial[node],axis=1)
                        trial[node]/=np.maximum(1.,n/np.maximum(cfg['coefficient_radius'],np.linalg.norm(q[node],axis=1)))[:,None]
                        trials+=1
                        try:
                            pay('actual_diameter_pair_release_and_intrinsic_path_projection',
                                lambda:project_mobile_pair(trial,meshes[0],float(ts[node]),node))
                            after=read(trial);B=np.array([r['merit'] for r in after])
                            keep=(B.mean()<A.mean()-1.e-8 and B.max()<=1.01*A.max()+1.e-9
                                  and not any(r['coincidences'] for r in after))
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
        print('R938_TRANSLATING_GAUSS_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
