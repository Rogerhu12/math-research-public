"""Select one physical reference, freeze its entire metric, and take actual time-dependent full-shell steps."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure,layout,profile,RAD,MAXANGLE,WALLRAD,MUMIN,pi
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import Mesh
from r938_joint_cartesian_derivatives_for_the_actual_disk_bend_and_return import step

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('output',type=Path)
    args=ap.parse_args();cfg=json.loads(args.request.read_bytes());out=args.output;out.mkdir(parents=True,exist_ok=True)
    stamp=dict(reference_geometry=0,complete_working_fields=0,independent_fields=0,spatial_rows_and_solve=0)
    hist=[];starts=[];work=whole=trials=0;q=None;current=[];ind=[];scale=None;info={};selected=False
    def timed(key,fun):
        a=time.perf_counter_ns()
        try:return fun()
        finally:stamp[key]+=time.perf_counter_ns()-a
    def save(status):
        dat=dict(identity=cfg['identity'],status=status,chosen_hard_scale=scale,metric_frozen=selected,
              working_steps=work,complete_finite_steps=whole,complete_trials=trials,initial_references=starts,
              history=hist,last=current,independent=ind,reference=info,exclusive_ns=stamp,total_exclusive_ns=sum(stamp.values()),
              continuous_whole_certificate=False)
        if q is not None:dat.update(q=q.ravel().tolist(),q_shape=list(q.shape),q_sha256=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest())
        path=out/'state.json';temp=out/'state.tmp';temp.write_text(json.dumps(dat,allow_nan=False)+'\n');os.replace(temp,path)
        return dat
    def observed(grids,z,ts):return [g.sample(z,t,cfg['absolute_trial_radius'])[0] for g in grids for t in ts]
    def key(rows):return np.array([max(v['merit'] for v in rows),np.mean([v['merit'] for v in rows])])
    def score_ref(v):
        # Only a necessary finite test for the actual initial shell and its own diameter.
        return max(max(r['curvature_ratio'],r['ordered_ball_ratio'])*(.1*r['D0']/cfg['absolute_trial_radius'])
                   if not r['distinct_coincidences'] else 1.e6 for r in v)
    try:
        for trial_scale in cfg['candidate_reference_scales']:
            scale=trial_scale;configure(scale)
            grids=timed('reference_geometry',lambda:[Mesh(**s) for s in cfg['working_meshes']])
            fine=timed('reference_geometry',lambda:Mesh(**cfg['independent_mesh']))
            q=np.zeros((2,grids[0].nvar,3))
            initial=timed('reference_geometry',lambda:observed(grids+[fine],q,[0.]))
            score=score_ref(initial);starts.append(dict(scale=scale,comparison_to_own_measured_radius=score,initial=initial))
            save('measured a distinct prospective reference at its initial time')
            if score<=1 and all(max(r['curvature_ratio'],r['ordered_ball_ratio'])<=1.0 for r in initial):break
        else:
            # If only the conservative absolute .28 margin failed, use a reference
            # that passed the necessary finite .1*D0 observations. Preserve every alternative.
            options=[r for r in starts if r['comparison_to_own_measured_radius']<=1.]
            if not options:
                dat=save('all proposed fixed initial references fail an actual necessary finite normalized condition')
                print('R938_BENDING_REFERENCE_SCREEN',json.dumps(starts));return
            scale=min(options,key=lambda v:v['comparison_to_own_measured_radius'])['scale'];configure(scale)
            grids=timed('reference_geometry',lambda:[Mesh(**s) for s in cfg['working_meshes']])
            fine=timed('reference_geometry',lambda:Mesh(**cfg['independent_mesh']));q=np.zeros((2,grids[0].nvar,3))
        selected=True
        def field_info():
            output={}
            for ra,th,mu in [(WALLRAD,pi/2,1.)]+[(RAD,MAXANGLE,MUMIN+(1-MUMIN)*t) for t in cfg['independent_times']]:
                ell,h=profile(ra,th,mu);x=np.linspace(0,ell,641);dx=[a.derivative()(x) for a in h]
                output[str((ra,mu))]=float(np.max(abs(dx[0]**2+dx[1]**2-1)))
            return dict(material_end=layout()[-1],primitive_speed_square_residual=output,
                initial_complete_analytic_D_upper=2.8,analytic_seed_whole_held_distance_lower=.895,
                hard_width=1/200,uses_registered_yaw=False,columns=int(q.size))
        info=timed('reference_geometry',field_info)
        wt=cfg['working_times'];it=cfg['independent_times']
        current=timed('complete_working_fields',lambda:observed(grids,q,wt))
        ind=timed('independent_fields',lambda:observed([fine],q,it))
        save('froze the full selected initial metric and measured all starting times')
        for j in range(cfg['steps']):
            dz,diag=timed('spatial_rows_and_solve',lambda:step(grids,q,wt,cfg['absolute_trial_radius'],
                       cfg['regularizer'],cfg['trust'],cfg['active_count']))
            old=key(current);io=key(ind);item=dict(index=j,model=diag,working=old.tolist(),independent=io.tolist(),trials=[])
            hist.append(item)
            for a in cfg['line_search']:
                trials+=1;z=q+a*dz;ev=dict(fraction=a);item['trials'].append(ev)
                try:
                    v=timed('complete_working_fields',lambda:observed(grids,z,wt));wk=key(v);ev['working']=wk.tolist()
                    if not (wk[0]<old[0]-1.e-7 and wk[1]<old[1]):continue
                    f=timed('independent_fields',lambda:observed([fine],z,it));ik=key(f);ev['independent']=ik.tolist()
                    if ik[0]>io[0]*1.015 or ik[1]>io[1]*1.012:continue
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                    ev['exception']=repr(exc);continue
                allrows=v+f;passed=(all(r['max_normalized_component']<=1.e-6 and r['curvature_ratio']<=1. and
                    r['ordered_ball_ratio']<=1. and not r['distinct_coincidences'] for r in allrows)
                    and all(r['macro_ratio']>=.30 for r in allrows if r['t']==1.))
                q=z;current=v;ind=f;work+=1;whole+=int(passed);item['accepted_fraction']=a;item['finite_all']=passed
                break
            save('reevaluated whole marked sphere at fixed material labels '+str(j))
        dat=save('completed')
        print('R938_BENDING_REFERENCE_SCREEN',json.dumps([dict(scale=r['scale'],ratio=r['comparison_to_own_measured_radius']) for r in starts]))
        print('R938_BENDING_DISK_FINAL',json.dumps({k:dat[k] for k in ('chosen_hard_scale','working_steps','complete_finite_steps','complete_trials','q_sha256','q_shape','exclusive_ns','total_exclusive_ns','reference')}))
        print('R938_BENDING_INDEPENDENT',json.dumps(ind))
    except Exception as exc:
        save('failed with last retained measured state');(out/'failure.json').write_text(json.dumps(dict(error=repr(exc)))+'\n');raise

if __name__=='__main__':main()
