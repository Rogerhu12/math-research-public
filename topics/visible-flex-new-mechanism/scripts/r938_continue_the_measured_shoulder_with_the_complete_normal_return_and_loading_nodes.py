"""Continue the measured 1644-field shoulder with a transported lower return, one upper phase and loading nodes."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure
from r938_intrinsic_upper_material_phase_and_time_interpolation import instantaneous,time_interpolant
from r938_complete_lower_return_transported_by_the_disk_normal import TransportMesh
from r938_both_hard_endpoint_frames_after_intrinsic_upper_rotation import PhasePaths
from r938_complete_planar_end_segment_and_both_orders_of_shoulder_contact import inspect
from r938_time_node_second_form_and_complete_planar_contact_directions import proposal

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('parent',type=Path);ap.add_argument('output',type=Path)
    arg=ap.parse_args();cfg=json.loads(arg.request.read_bytes());pin=cfg['parent'];blob=arg.parent.read_bytes()
    assert len(blob)==pin['bytes'] and hashlib.sha256(blob).hexdigest()==pin['sha256']
    with zipfile.ZipFile(arg.parent) as z:
        (sname,)=[n for n in z.namelist() if n.split('/')[-1]=='state.json'];parent=json.loads(z.read(sname))
    q0=np.asarray(parent['q'],dtype='<f8').reshape(parent['q_shape']);shape=q0.shape[1:]
    assert q0.shape==(4,137,3) and hashlib.sha256(q0.tobytes()).hexdigest()==pin['q_sha256']==parent['q_sha256']
    assert parent['chosen_hard_scale']==4 and parent['identity']==pin['identity'] and parent['status']=='completed'
    configure(4);out=arg.output;out.mkdir(parents=True,exist_ok=True);nodes=np.asarray(cfg['nodes']);tau=cfg['absolute_trial_radius']
    fee=dict(reference=0,working=0,comparison=0,shapes=0,terminal=0)
    def timed(k,f):
        start=time.perf_counter_ns()
        try:return f()
        finally:fee[k]+=time.perf_counter_ns()-start
    init=[];hist=[];on=[];separate=[];final=[];fined=[];D=np.zeros((len(nodes),)+shape);wsteps=trials=0;selected=None;q=q0.copy()
    parent_meta={k:parent[k] for k in ('q_sha256','total_exclusive_ns','working_steps','complete_finite_steps','identity')}
    def save(status):
        state=dict(identity=cfg['identity'],status=status,chosen_hard_scale=4,parent=parent_meta,
              retained_q=q.ravel().tolist(),retained_q_shape=list(q.shape),time_nodes=nodes.tolist(),
              q=D.ravel().tolist(),q_shape=list(D.shape),q_sha256=hashlib.sha256(D.astype('<f8').tobytes()).hexdigest(),
              base_sha256=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),chosen=selected,comparison_seeds=init,
              working_steps=wsteps,complete_trials=trials,history=hist,working=on,comparison=separate,
              untouched=final,interpolated_midpoints=fined,scientific_ns=fee,total_exclusive_ns=sum(fee.values()),
              continuous_whole_certificate=False,complete_finite_trajectory=False)
        if final and fined:
            rr=on+separate+final+fined
            state['complete_finite_trajectory']=all(passed(r) for r in rr) and all(r['macro_ratio']>=.3 for r in rr if r['t']==1.)
        path=out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,out/'state.json');return state
    def passed(r):
        return (r['max_gram_operator']<=1.e-6 and r['max_normalized_component']<=1.e-6 and r['curvature_ratio']<=1
             and r['ordered_ball_ratio']<=1 and not r['distinct_coincidences'] and r['panel']['worst_penetration']<=1.e-12
             and not r['panel']['coincidences'])
    def score(rr):
        e=[r['merit']+8*max(0.,r['port']['length_excess'],*r['port']['worst_opposite_center_overlaps'])
           +12*max(0.,r['panel']['worst_penetration'])/tau+1.5*np.log1p(max(0.,r['panel']['forward_ratio']-1.))
           for r in rr]
        return np.array([max(e),np.mean(e)])
    def observe(grids,path,base,delta,t,branch):
        gain,phase,_,_=branch;z=instantaneous(base,t,delta);path.phases[t]=phase*t
        check=path.read(t,z,hard_tau)[1]
        rr=[]
        for mesh in grids:
            mesh.gains[t]=gain;mesh.phases[t]=phase*t
            r=mesh.sample(z,t,tau)[0];panel=inspect(mesh,z,t,tau)[0]
            rr.append(dict(r,panel=panel,port=check))
        return rr
    def base_for(branch):
        gain,phase,factor,pose=branch;z=q0.copy();z[:,:-2]*=factor
        if pose=='quarter':
            z[:,-2:]=0.;z[0,-1,2]=-.25
        return z
    try:
        grids=timed('reference',lambda:[TransportMesh(**g) for g in cfg['working_meshes']])
        fine=timed('reference',lambda:TransportMesh(**cfg['independent_mesh'],refine=True))
        P=timed('reference',lambda:PhasePaths(7,24));F=timed('reference',lambda:PhasePaths(13,48))
        hard_tau=.1*max(g.initial_D for g in grids+[fine]);zero=np.zeros(shape)
        for branch in cfg['seeds']:
            test=base_for(branch);rw=[];rv=[]
            for t in cfg['screen_times']:
                rw.extend(timed('working',lambda:observe(grids,P,test,zero,t,branch)))
                rv.extend(timed('comparison',lambda:observe([fine],F,test,zero,t,branch)))
            v=score(rw+rv).tolist();gap=max(r['port']['length_excess'] for r in rw+rv)
            init.append(dict(branch=branch,score=v,peak_path=gap,terminal_working=rw[-1],terminal_comparison=rv[-1]))
        # The parent branch is retained separately. Start the new normal-coordinate world with an actually measured candidate.
        j=min(range(1,len(init)),key=lambda k:(max(0,init[k]['peak_path']),sum(init[k]['score'])))
        selected=init[j]['branch'];q=base_for(selected);save('selected new measured normal-return field')
        for it,t in enumerate(nodes):
            cur=np.zeros(shape);rw=timed('working',lambda:observe(grids,P,q,cur,t,selected))
            rv=timed('comparison',lambda:observe([fine],F,q,cur,t,selected))
            rec=dict(t=float(t),trials=[]);hist.append(rec)
            def accept(tryd,stage):
                nonlocal cur,rw,rv,trials
                trials+=1;ev=dict(stage=stage);rec['trials'].append(ev)
                try:
                    w=timed('working',lambda:observe(grids,P,q,tryd,t,selected));wo=score(w);so=score(rw)
                    ev['work']=wo.tolist()
                    if np.any(wo>so*1.035+1.e-8):return False
                    v=timed('comparison',lambda:observe([fine],F,q,tryd,t,selected));wi=score(v);si=score(rv)
                    ev['separate']=wi.tolist()
                    if np.any(wi>si*1.03+1.e-8):return False
                    if np.sum((wo-so)/np.maximum(1,so))+np.sum((wi-si)/np.maximum(1,si))>=-2.e-6:return False
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    ev['error']=repr(exc);return False
                cur=tryd;rw=w;rv=v;ev['node_improvement']=True;return True
            if t:
                if it>=2:accept(D[it-1],'preceding material time warm start')
                for k,mode in enumerate(cfg['node_modes']):
                    zz=instantaneous(q,t,cur)
                    d,report=timed('shapes',lambda:proposal(grids,zz,t,tau,cfg['trust'],mode))
                    rec.setdefault('directions',[]).append(report)
                    for frac in cfg['line_search']:
                        if accept(cur+frac*d,[k,frac]):
                            wsteps+=1;break
            D[it]=cur;on.extend(rw);separate.extend(rv);save('finished registered time node '+str(it))
        dense=timed('reference',lambda:TransportMesh(**cfg['untouched_mesh']))
        spl=timed('terminal',lambda:time_interpolant(nodes,D))
        for t in cfg['untouched_times']:
            final.extend(timed('terminal',lambda:observe([dense],F,q,spl(t),t,selected)))
        for t in (nodes[:-1]+nodes[1:])/2:
            fined.extend(timed('terminal',lambda:observe([fine],F,q,spl(t),t,selected)))
        state=save('completed')
        print('R938_NORMAL_TIME_FINAL',json.dumps({k:state[k] for k in ('identity','parent','chosen','q_sha256',
                 'q_shape','base_sha256','working_steps','complete_trials','complete_finite_trajectory','scientific_ns','total_exclusive_ns')}))
        print('R938_NORMAL_TIME_UNTOUCHED',json.dumps(final))
        print('R938_NORMAL_TIME_MIDPOINTS',json.dumps([dict(t=r['t'],metric=r['max_gram_operator'],bend=r['curvature_ratio'],
                   ordered=r['ordered_ball_ratio'],planar=r['panel']['worst_penetration']) for r in fined]))
    except Exception as exc:
        save('stopped with retained material time nodes and controls');(out/'failure.json').write_text(json.dumps(dict(error=repr(exc)))+'\n');raise
if __name__=='__main__':main()
