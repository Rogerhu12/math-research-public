"""Continue the measured scale-four state with a free upper rigid pose and four independent time profiles."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import PoseMesh,time_basis,rotation_differential
from r938_registered_short_paths_between_both_physical_hard_caps import Paths
from r938_joint_time_pose_and_space_rows_on_the_same_initial_metric import step

def main():
    p=argparse.ArgumentParser();p.add_argument('request',type=Path);p.add_argument('parent',type=Path)
    p.add_argument('output',type=Path);arg=p.parse_args();cfg=json.loads(arg.request.read_bytes())
    pin=cfg['parent'];blob=arg.parent.read_bytes()
    assert len(blob)==pin['bytes'] and hashlib.sha256(blob).hexdigest()==pin['sha256']
    with zipfile.ZipFile(arg.parent) as z:
        names=[n for n in z.namelist() if n.split('/')[-1]=='state.json'];assert len(names)==1
        source=json.loads(z.read(names[0]))
    qold=np.asarray(source['q'],dtype='<f8').reshape(source['q_shape'])
    assert hashlib.sha256(qold.tobytes()).hexdigest()==pin['q_sha256']==source['q_sha256']
    assert source['identity']==pin['identity'] and source['metric_frozen'] and source['status']=='completed'
    assert source['working_steps']==3 and source['complete_finite_steps']==0 and source['chosen_hard_scale']==4
    if qold.shape!=(2,99,3) or not np.isfinite(qold).all():raise ValueError('parent coefficients differ')
    configure(source['chosen_hard_scale']);out=arg.output;out.mkdir(exist_ok=True,parents=True)
    stamp=dict(metric_and_path_setup=0,whole_working_grids=0,whole_independent_grids=0,joint_spatial_step=0,final_read=0)
    def timed(k,f):
        start=time.perf_counter_ns()
        try:return f()
        finally:stamp[k]+=time.perf_counter_ns()-start
    q=np.zeros((4,qold.shape[1]+2,3));q[:2,:-2]=qold
    wt=cfg['working_times'];it=cfg['independent_times'];tau=cfg['absolute_trial_radius']
    parent_info={k:source[k] for k in ('q_sha256','total_exclusive_ns','chosen_hard_scale','working_steps','complete_finite_steps')}
    history=[];current=[];ind=[];work=whole=trials=0;metadata={}
    def save(status):
        data=dict(identity=cfg['identity'],parent=parent_info,chosen_hard_scale=4,status=status,q=q.ravel().tolist(),
                q_shape=list(q.shape),q_sha256=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),
                working_steps=work,complete_finite_steps=whole,complete_trials=trials,metadata=metadata,
                last=current,independent=ind,history=history,exclusive_ns=stamp,total_exclusive_ns=sum(stamp.values()),
                continuous_whole_certificate=False)
        tmp=out/'state.tmp';tmp.write_text(json.dumps(data,allow_nan=False)+'\n');os.replace(tmp,out/'state.json');return data
    def score(rows):
        vals=[r['merit']+8*max(0.,r['ports']['length_excess'],*r['ports']['worst_opposite_center_overlaps']) for r in rows]
        return [float(max(vals)),float(np.mean(vals))]
    def observe(grids,z,ts,paths):
        data=[]
        for t in ts:
            h=paths.read(t,z,hard_tau)[1]
            for g in grids:
                r=g.sample(z,t,tau)[0];data.append(dict(r,ports=h))
        return data
    def trial(d,a,record):
        nonlocal q,current,ind,work,whole,trials
        trials+=1;ev=dict(fraction=a);record.append(ev);z=q+a*d
        try:
            rows=timed('whole_working_grids',lambda:observe(grids,z,wt,coarse));old=score(current);m=score(rows)
            ev['working']=m
            if not(m[0]<old[0]-1.e-7 and m[1]<old[1]):return False
            chk=timed('whole_independent_grids',lambda:observe([fine],z,it,dense));old=score(ind);n=score(chk);ev['independent']=n
            if n[0]>old[0]*1.012 or n[1]>old[1]*1.012:return False
        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as e:
            ev['unusable']=repr(e);return False
        rr=rows+chk;ok=all(r['max_normalized_component']<=1.e-6 and r['curvature_ratio']<=1. and
            r['ordered_ball_ratio']<=1. and not r['distinct_coincidences'] for r in rr)
        ok=ok and all(r['macro_ratio']>=.3 for r in rr if r['t']==1.)
        q=z;current=rows;ind=chk;work+=1;whole+=int(ok);ev.update(working_step=True,finite_all=ok)
        return True
    try:
        grids=timed('metric_and_path_setup',lambda:[PoseMesh(**g) for g in cfg['working_meshes']])
        fine=timed('metric_and_path_setup',lambda:PoseMesh(**cfg['independent_mesh']))
        coarse=timed('metric_and_path_setup',lambda:Paths(7,24));dense=timed('metric_and_path_setup',lambda:Paths(13,48))
        initial_D=max(g.initial_D for g in [*grids,fine]);hard_tau=.1*initial_D
        metadata.update(fixed_reference=source['reference'],initial_diameter_lower=initial_D,
            path_tau=hard_tau,comparison_radius=tau,original_independent=source['independent'],
            finite_path_quadrature_only=True,hard_cross_pairs_recomputed=True,old_controls_embedded_without_change=True)
        current=timed('whole_working_grids',lambda:observe(grids,q,wt,coarse))
        ind=timed('whole_independent_grids',lambda:observe([fine],q,it,dense))
        save('received parent and measured new times, new end motion, and hard paths')
        # Survey small relative upper-cap poses. Reuse the retained parent coefficients and move only the cap and its cutoff.
        for j,pose in enumerate(cfg['first_pose_trials']):
            direction=np.zeros_like(q);direction[0,-2:]=pose
            packet=dict(kind='actual upper-cap pose',index=j,trials=[]);history.append(packet)
            trial(direction,1.,packet['trials']);save('measured upper-cap motion '+str(j))
        for k in range(cfg['steps']):
            dz,diag=timed('joint_spatial_step',lambda:step(grids,q,wt,tau,cfg['regularizer'],cfg['trust'],
                                                        cfg['active_count'],coarse,hard_tau))
            packet=dict(kind='joint time, pose, and spatial step',index=k,linear_system=diag,trials=[]);history.append(packet)
            for a in cfg['line_search']:
                if trial(dz,a,packet['trials']):break
            save('measured complete spatial and pose trial '+str(k))
        def poses():
            ans=[]
            for t in sorted(set(wt+it)):
                x=np.tensordot(time_basis(t),q[:,-2:],axes=1);Q,_=rotation_differential(x[0])
                ans.append(dict(t=t,rotation=Q.tolist(),translation=x[1].tolist()))
            return ans
        metadata['upper_poses']=timed('final_read',poses);val=save('completed')
        print('R938_UPPER_POSE_FINAL',json.dumps({k:val[k] for k in ['identity','parent','q_sha256','q_shape',
            'working_steps','complete_finite_steps','complete_trials','exclusive_ns','total_exclusive_ns']}))
        print('R938_UPPER_POSE_OBSERVATIONS',json.dumps(ind))
    except Exception as e:
        save('stopped with retained controls');(out/'failure.json').write_text(json.dumps(dict(error=repr(e)))+'\n');raise

if __name__=='__main__':main()
