"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_released_upper_tail_fields_and_two_ended_material_geodesics import OpenUpper
from r938_shape_directions_for_the_two_upper_tails_and_the_complete_shell import step
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    oldcfg=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=oldcfg['bytes'] or hashlib.sha256(raw).hexdigest()!=oldcfg['sha256']:
        raise ValueError('wrong official direct strong archive')
    with zipfile.ZipFile(a.donor) as zz:
        names=[n for n in zz.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('missing unique direct sphere state')
        donor=json.loads(zz.read(names[0]))
    previous=np.asarray(donor['node_coefficients'],dtype=float)
    if (donor['identity']!=oldcfg['identity'] or donor['coefficient_sha256']!=oldcfg['coefficient_sha256']
        or hashlib.sha256(previous.tobytes()).hexdigest()!=oldcfg['coefficient_sha256']
        or donor['total_exclusive_ns']!=oldcfg['exclusive_ns'] or donor['working_retained']!=103
        or donor['time_nodes']!=cfg['times']):raise ValueError('wrong retained field, clock or original costs')
    seed=None;seed_rows=[]
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius']
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=cfg['identity'],parent=oldcfg,starting_pulse=seed,physical_seed_comparisons=seed_rows,status=status,
            weak_or_scale_four_donor=False,material='fixed rounded cubed-sphere radial graph, sigma=2^-30',
            initial_strength=.03,initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='degree-40 velocity and its piecewise polynomial primitive; endpoint-matched finite meridian speed',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        def previous_labels():
            out=set()
            for row in donor['selected']+donor['independent']:
                for pair in (row['minimum'][0],row['gram_peak'][0],row['curvature'][1],row['component'][0],*row['balls'][1:3]):
                    out.add(tuple(pair))
            return out
        hot=pay('reconstruct_real_previous_material_labels',previous_labels)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            OpenUpper(size,hot,independent=(i==2)) for i,size in enumerate(cfg['grids'])])
        n0=meshes[0].original_n
        if previous.shape!=(len(ts),n0,3):raise ValueError('old direct Cartesian table shape mismatch')
        q=np.zeros((len(ts),meshes[0].nvar,3));q[:,:n0]=previous
        for mesh in meshes:
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.reference_discrepancy,
                four_preserved_labels=[mesh.label(i) for i in mesh.ids]))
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
            print('R938_RELEASED_UPPER_CHECK',json.dumps(summary),flush=True);save(tag)
        # Components [0:n0] agree exactly with the earlier mask. Components [n0:] release its complement.
        def limited(z):
            norm=np.linalg.norm(z,axis=-1)
            return z/np.maximum(1.,norm/cfg['absolute_control_norm'])[...,None]
        candidates=[]
        for amount in cfg['upper_face_seed_amplitudes']:
            trial=q.copy()
            delta=pay("form_upper_tail_position_proposal",lambda:meshes[0].initial_pulse(amount))
            from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import S
            trial=limited(trial+S(ts)[:,None,None]*delta[None,:,:])
            rows=[observe(m,t,trial) for m in meshes[:2] for t in (.53,.86,1.)]
            merit=float(np.mean([r['merit'] for r in rows]))
            seed_rows.append(dict(amplitude=amount,score=merit,observations=rows))
            if np.isfinite(merit) and not any(r['coincidences'] for r in rows):candidates.append((merit,amount,trial))
            save('scored actual released upper and lower positions')
        if not candidates:raise ArithmeticError('no finite upper-tail transfer')
        _,seed,q=min(candidates,key=lambda x:x[0]);print('R938_RELEASED_UPPER_SEED',seed,flush=True)
        report('complete transferred and released measurements')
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
                    dz,meta=pay('whole_cartesian_metric_curvature_and_ball_direction',
                              lambda:step(meshes[:2],Q(blend(ts,q,focus)),[1.],tau,lam,trust*influence,cfg['hot']))
                    entry['linear_direction']=meta
                    for f in cfg['fractions']:
                        trial=q.copy();trial[node]+=f*dz[0]/influence
                        # Each position is in the convex hull of these control displacements and zero.
                        n=np.linalg.norm(trial[node],axis=1)
                        trial[node]/=np.maximum(1.,n/cfg['absolute_control_norm'])[:,None]
                        trials+=1
                        try:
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
        print('R938_RELEASED_UPPER_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
