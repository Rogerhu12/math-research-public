"""Fit endpoint-preserving curved motions between true physical fields of the helical sphere."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES,parameter,bracket,pair_field,interval_time,physical_time_for
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install,jet_step
from r938_proper_tangent_rotations_and_independent_refinement_of_the_complete_helical_keyframes import install_pose_fields
from r938_complete_spatial_jets_and_integrated_contacts_of_the_nonlinear_helical_time_edges import SegmentField
from r938_fit_the_true_twisted_helical_position_at_its_measured_contact_and_metric_extrema import stages,propose

def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()

def receive(path,pin):
    if path.stat().st_size!=pin['bytes']:raise ValueError('wrong archive size')
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('wrong archive SHA-256')
    with zipfile.ZipFile(path) as z:
        files=[k for k in z.namelist() if Path(k).name=='state.json']
        if len(files)!=1:raise ValueError('different full-state members')
        d=json.loads(z.read(files[0]))
    a=np.asarray(d['node_coefficients'],dtype='<f8')
    if (d['identity']!=pin['identity'] or digest(a)!=pin['q'] or d['coefficient_sha256']!=pin['q'] or
        d['working_retained']!=pin['accepted'] or d['total_exclusive_ns']!=pin['exclusive_ns']):
        raise ValueError('wrong saved field or original account')
    return d,a

def main():
    parser=argparse.ArgumentParser()
    for k in ('request','parent','nonlinear_end','out'):parser.add_argument(k,type=Path)
    args=parser.parse_args();cfg=json.loads(args.request.read_bytes());args.out.mkdir(exist_ok=True,parents=True)
    donor,previous=receive(args.parent,cfg['parent'])
    endpoint_state,original=receive(args.nonlinear_end,cfg['nonlinear_endpoint_parent'])
    times=np.asarray(donor['time_nodes'],dtype=float)
    if (donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent'] or
        list(REFERENCE_TIMES)!=endpoint_state['time_nodes'] or list(times)!=donor['physical_clock']['physical_knots'] or
        np.any(previous[0]) or np.any(previous[:,-6:]) or not np.all(np.diff(times)>0)):
        raise ValueError('the actual path or the original terminal field changed')
    cost={};stack=[];admin=0;start=time.perf_counter_ns()
    edits=trials=visits=0;reports=[];history=[];readouts=[];checks=[];edge_pose={}
    q=previous.copy();flow=np.zeros((len(times)-1,17));tau=cfg['radius']
    centers=[tuple(v) for v in donor['localized_cartesian_jet_centers']]
    def pay(k,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;cost[k]=cost.get(k,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def save(note):
        fees={**cost,'remaining_numerical_control':max(0,time.perf_counter_ns()-start-admin-sum(cost.values()))}
        out=dict(identity=cfg['identity'],parent=cfg['parent'],nonlinear_endpoint_parent=cfg['nonlinear_endpoint_parent'],
            time_nodes=times.tolist(),physical_clock=donor['physical_clock'],initial_metric=donor['initial_metric'],
            radius=tau,phase_seed=donor['phase_seed'],angle_phases=donor['angle_phases'],registered_pose=donor['registered_pose'],
            localized_cartesian_jet_centers=centers,jet_support_radius=donor['jet_support_radius'],node_coefficients=q.tolist(),
            coefficient_sha256=digest(q),nonlinear_time_controls=flow.tolist(),physical_edge_control_sha256=digest(flow),frozen_edge_frames=edge_pose,
            parent_node_mechanism='actual independently reposed Cartesian nodes including all seven global position generators',
            numerical_model='endpoint-preserving nonlinear position from two finite rotations, a transient spin and dilation, and the spatially differentiated material clock',
            status=note,history=history,current_observations=readouts,summaries=reports,restored_field_checks=checks,
            cursor=visits,working_retained=edits,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        def write():
            tmp=args.out/'state.tmp';tmp.write_text(json.dumps(out,allow_nan=False)+'\n');os.replace(tmp,args.out/'state.json')
        io(write);return out
    try:
        seed=tuple(donor['phase_seed']);angles=tuple(donor['angle_phases'])
        end=original[len(REFERENCE_TIMES)-1].copy();pose=donor['registered_pose']
        def setup():
            hot=set(centers)
            for r in donor['selected']+donor['independent']:
                hot.update(tuple(p) for p in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]))
            meshes=[CartesianPath(n,'helix',hot,independent=i==2) for i,n in enumerate(cfg['grids'])]
            for mesh in meshes:
                mesh.receive_endpoint(end,seed,angles,tau)
                mesh.set_path(end,np.array(pose['rotation']),np.array(pose['translation']),times)
                install(mesh,centers,donor['jet_support_radius']);install_pose_fields(mesh);mesh.select(0.)
                if mesh.nvar!=q.shape[1]:raise ValueError('actual node coefficient width differs')
            return meshes
        meshes=pay('restore_the_actual_nonlinear_endpoint_and_every_parent_cartesian_column',setup)
        shells=pay('true_six_slot_fields_and_both_orders_on_every_short_material_segment',lambda:[SegmentField(m,end,donor,q) for m in meshes])
        checks.extend(pay('independent_reconstruction_of_old_node_and_integrated_spatial_jets',lambda:[v.check() for v in shells]))
        def observe(shell,e,h):
            def go():
                mesh=shell.mesh
                geom=float(times[e] if h==0 else times[e+1] if h==1 else interval_time(times[e],times[e+1],h))
                if h in (0.,1.) or not np.any(flow[e]):
                    mesh.select(geom);v=pair_field(times,q,geom)
                    r,p=mesh.sample(np.stack((v,np.zeros_like(v))),1.,tau)
                else:
                    anchor=edge_pose[str(e)]
                    st,clock=stages(flow[e],np.asarray(anchor['pivot']),anchor['width'])
                    r,p=shell.evaluate(e,h,st,clock,tau)
                r=dict(r,edge=e,fraction=float(h),geometric_time=geom,physical_time=physical_time_for(times,geom))
                if geom==1.:r['both_parities']=mesh.parity(p)
                return r
            return pay('full_curved_position_and_its_two_spatial_derivatives_on_all_labels_and_contact_segments',go)
        def sample_region(edges,detail=False):
            out=[]
            for j,shell in enumerate(shells[1:]):
                fractions=(0.,.26,.5,.74,1.) if j==0 else (0.,.13,.39,.61,.87,1.)
                for e in edges:
                    for f in fractions:out.append(observe(shell,e,f))
            return out
        def score(rows):
            v=np.asarray([r['merit'] for r in rows])
            return .42*v.mean()+.38*v.max()+.45*max(r['operator'] for r in rows)+.47*max(max(r['balls'][0],r['curvature'][0]) for r in rows)
        def report(tag):
            records=[]
            for j,shell in enumerate(shells[1:]):
                obs=[observe(shell,k,0.) for k in range(len(flow))]+[observe(shell,len(flow)-1,1.)]
                fr=(.5,) if j==0 else (.27,.73)
                obs.extend(observe(shell,k,h) for k in range(len(flow)) for h in fr)
                for time0 in cfg['independent_times']:
                    e,h=bracket(times,float(time0));obs.append(observe(shell,e,h))
                records.extend(obs)
            readouts[:]=records
            def extreme(f):
                r=max(records,key=f);return [float(f(r)),r['geometric_time'],r['physical_time']]
            summary=dict(stage=tag,accepted=edits,cursor=visits,peak_metric=extreme(lambda r:r['operator']),peak_curvature=extreme(lambda r:r['curvature'][0]),
                peak_ball=extreme(lambda r:r['balls'][0]),worst_minimum=extreme(lambda r:-r['minimum'][1]))
            reports.append(summary);io(lambda:print('R938_NONLINEAR_TIME_CHECK',json.dumps(summary),flush=True));save(tag)
        def passes(rows,old,s0):
            return (score(rows)<s0-1.e-8 and max(r['merit'] for r in rows)<=1.008*max(r['merit'] for r in old)+1.e-9 and
                    not any(r['coincidences'] for r in rows) and all(r['geometric_time']!=1. or
                    r['registered_trial_lower_millionths']>=cfg['required_material_lower_millionths'] for r in rows))
        def update_nodes(value):
            for sh in shells:sh.set_controls(value)
        report('restored actual Cartesian keyframes with zero nonlinear edge parameters')
        scope_start=time.monotonic();round_id=0
        while round_id<cfg['nonlinear_sweeps'] and time.monotonic()-scope_start<cfg['wall_seconds']:
            combined=readouts
            # Include terminal and interior extrema as well as fresh separated edges.
            fns=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1],lambda r:r['merit'])
            edges=[]
            for rank in (0,4,11):
                for fn in fns:
                    for row in sorted(combined,key=fn,reverse=True)[rank:]:
                        e=row['edge']
                        if e not in edges:edges.append(e);break
                if len(edges)>=cfg['hot_edges']:break
            for e in edges[:cfg['hot_edges']]:
                if time.monotonic()-scope_start>=cfg['wall_seconds']:break
                rows=sample_region([e]);s0=score(rows)
                entry=dict(round=round_id,edge=e,interval=[times[e],times[e+1]],old_score=s0,attempts=[])
                history.append(entry);visits+=1;origin=flow[e].copy()
                def fit():
                    left,_=shells[1].fetch_node(e);right,_=shells[1].fetch_node(e+1)
                    if str(e) not in edge_pose:
                        p=.5*(left[:,0].mean(axis=0)+right[:,0].mean(axis=0))
                        width=max(.06,float(np.sqrt(np.mean(np.sum((np.r_[left[:,0],right[:,0]]-p)**2,axis=1)))))
                        edge_pose[str(e)]={'pivot':p.tolist(),'width':width}
                    g=edge_pose[str(e)]
                    return propose(shells[:2],e,rows,origin,tau,cfg['twist_trust'][round_id%len(cfg['twist_trust'])],(np.array(g['pivot']),g['width']))
                try:
                    candidate,_,_,meta=pay('nonlinear_spatial_spin_dilation_and_material_clock_direction',fit)
                    entry['nonlinear_direction']=meta
                    for f in cfg['fractions']:
                        trials+=1;flow[e]=origin+f*(candidate-origin)
                        out=sample_region([e]);val=score(out);keep=passes(out,rows,s0)
                        entry['attempts'].append(dict(type='nonlinear edge',fraction=f,score=val,retained=bool(keep)))
                        if keep:
                            edits+=1;break
                        flow[e]=origin.copy()
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    flow[e]=origin.copy();entry['nonlinear_error']=repr(exc)
                if round_id%2==0 or not any(v.get('retained') for v in entry['attempts']):
                    k=e+1 if e==0 or e+1==len(times)-1 or (round_id+e)%2 else e
                    neighbors=[p for p in (k-1,k) if 0<=p<len(flow)]
                    baseline=sample_region(neighbors);before=score(baseline);q0=q
                    try:
                        d,meta=pay('complete_real_cartesian_node_step_and_two_incident_nonlinear_arcs',
                            lambda:jet_step(meshes[:2],q,times,k,tau,cfg['trust'][round_id%len(cfg['trust'])],
                                cfg['regularization'][round_id%len(cfg['regularization'])],visits))
                        entry['node_direction']=meta
                        if d is not None:
                            for f in cfg['fractions']:
                                trials+=1
                                q=q0+f*d;update_nodes(q)
                                after=sample_region(neighbors);val=score(after);keep=passes(after,baseline,before)
                                entry['attempts'].append(dict(type='physical node',index=k,fraction=f,score=val,retained=bool(keep)))
                                if keep:
                                    edits+=1;break
                                q=q0;update_nodes(q)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        q=q0;update_nodes(q);entry['node_error']=repr(exc)
                save('evaluated a full nonlinear edge and its incident Cartesian node')
            round_id+=1;report('joint sweep '+str(round_id))
        report('final');d=save('finished')
        io(lambda:print('R938_NONLINEAR_TIME_FINAL',json.dumps({k:d[k] for k in ('identity','coefficient_sha256','physical_edge_control_sha256','cursor','working_retained','trials','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed with actual retained state: '+repr(exc));raise

if __name__=='__main__':main()
