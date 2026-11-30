"""Continue both actual 10-node arrays on the same fixed reference while releasing the outer lower rim."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure,EXT,layout
from r938_intrinsic_upper_material_phase_and_time_interpolation import instantaneous,time_interpolant
from r938_both_hard_endpoint_frames_after_intrinsic_upper_rotation import PhasePaths
from r938_true_generator_frames_and_two_short_rigid_sectors_at_the_lower_rim import DirectorMesh
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import measure
from r938_joint_pose_and_space_fit_with_the_curved_disk_and_both_ball_orders import solve

def sha(q):return hashlib.sha256(np.ascontiguousarray(q,dtype='<f8').tobytes()).hexdigest()
def expand(a,n):
    out=np.zeros(a.shape[:-2]+(n,3));out[...,:a.shape[-2]-2,:]=a[...,:-2,:];out[...,-2:,:]=a[...,-2:,:]
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('archive',type=Path);ap.add_argument('out',type=Path)
    arg=ap.parse_args();cfg=json.loads(arg.request.read_bytes());pin=cfg['parent'];out=arg.out;out.mkdir(parents=True,exist_ok=True)
    raw=arg.archive.read_bytes();assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256']
    with zipfile.ZipFile(arg.archive) as z:
        (name,)=[k for k in z.namelist() if k.split('/')[-1]=='state.json'];par=json.loads(z.read(name))
    old=np.array(par['retained_q'],dtype='<f8').reshape(par['retained_q_shape'])
    oldc=np.array(par['q'],dtype='<f8').reshape(par['q_shape']);oldtimes=np.asarray(par['time_nodes'])
    assert par['status']=='completed' and par['identity']==pin['identity'] and sha(old)==pin['base_sha256']==par['base_sha256']
    assert sha(oldc)==pin['q_sha256']==par['q_sha256'] and par['chosen']==[1,0,0,'quarter']
    assert old.shape==(4,137,3) and oldc.shape==(10,137,3) and par['chosen_hard_scale']==4
    configure(4);fee={n:0 for n in ['field_setup','working','independent','directions','holdout']}
    def paid(k,fn):
        ts=time.perf_counter_ns()
        try:return fn()
        finally:fee[k]+=time.perf_counter_ns()-ts
    work=paid('field_setup',lambda:[DirectorMesh(**x) for x in cfg['working_meshes']])
    alt=paid('field_setup',lambda:DirectorMesh(**cfg['independent_mesh'],refine=True))
    untouched=paid('field_setup',lambda:DirectorMesh(**cfg['untouched_mesh']))
    path=paid('field_setup',lambda:PhasePaths(10,40))
    tau=cfg['absolute_trial_radius'];hard=.1*max(g.initial_D for g in work+[alt,untouched])
    n=work[0].nvar+2;times=np.sort(np.r_[oldtimes,(oldtimes[:-1]+oldtimes[1:])/2])
    q=expand(old,n);controls=paid('field_setup',lambda:expand(time_interpolant(oldtimes,oldc)(times),n))
    order=list(dict.fromkeys(int(np.argmin(abs(times-t))) for t in cfg['priority_times']+list(times[::-1])))
    hist=[];summaries={};term=[];mid=[];steps=trials=0;cursor=0;phase=float(par['chosen'][1])
    def observe(meshes,t,d,depth):
        z=instantaneous(q,t,d);path.phases[t]=phase*t;po=path.read(t,z,hard)[1];results=[]
        for mesh in meshes:
            mesh.phases[t]=phase*t;r,pack=mesh.sample(z,t,tau);Y=pack[0]
            disk,_,_=measure(mesh,z,t,tau,depth=depth);j=int(np.argmin(abs(mesh.p)))
            ia=int(np.argmin(abs(mesh.s-EXT)))*mesh.na+j;ib=int(np.argmin(abs(mesh.s-layout()[2])))*mesh.na+j
            delta=Y[ia,0]-Y[ib,0];chord=float(np.linalg.norm(delta))
            L=dict(material=[mesh.label(ia),mesh.label(ib)],chord=chord,upper_z=float(Y[ia,0,2]),lower_return_z=float(Y[ib,0,2]),
                   excess_above_proved_allowance=chord-1.488)
            results.append(dict(r,port=po,outer_rim=L,disk=disk))
        return results
    def score(results):
        a=[]
        for r in results:
            penetration=max(k['physical_penetration'] for k in r['disk'].values())
            a.append(r['merit']+12*max(0.,penetration)/tau+
                     14*max(0.,r['outer_rim']['excess_above_proved_allowance'],r['port']['length_excess'],
                              *r['port']['worst_opposite_center_overlaps']))
        return np.array([max(a),np.mean(a)])
    def passes(r):
        return (r['max_gram_operator']<=1.e-6 and r['max_normalized_component']<=1.e-6 and r['curvature_ratio']<=1.
                and r['ordered_ball_ratio']<=1. and not r['distinct_coincidences'] and
                all(x['physical_penetration']<=1.e-12 for x in r['disk'].values()) and
                r['outer_rim']['excess_above_proved_allowance']<=0 and r['port']['length_excess']<=0 and
                max(r['port']['worst_opposite_center_overlaps'])<=0 and (r['t']!=1. or r['macro_ratio']>=.3))
    def save(status):
        seen=[r for w,i in summaries.values() for r in w+i]+term+mid
        state=dict(identity=cfg['identity'],status=status,parent=pin,original_pose=par['chosen'],chosen_hard_scale=4,
            retained_q=q.flatten().tolist(),retained_q_shape=list(q.shape),base_sha256=sha(q),time_nodes=times.tolist(),
            q=controls.flatten().tolist(),q_shape=list(controls.shape),q_sha256=sha(controls),phase=phase,cursor=cursor,
            order=order,working_steps=steps,complete_trials=trials,history=hist,assessed_nodes=summaries,
            untouched=term,independent_interpolation=mid,scientific_ns=fee,total_exclusive_ns=sum(fee.values()),
            complete_finite_comparison=bool(len(summaries)==len(times) and term and mid and all(passes(r) for r in seen)),
            all_float_curve_distance_lower_comparisons_clear=bool(seen and all(k['upper_comparison']<=0 for r in seen for k in r['disk'].values())),
            continuous_whole_certificate=False)
        p=out/'partial.tmp';p.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(p,out/'state.json');return state
    try:
        save('restored both actual parent arrays')
        for k in order:
            if sum(fee.values())>cfg['fitting_budget_seconds']*1.e9:break
            t=float(times[k]);v=controls[k].copy()
            w=paid('working',lambda:observe(work,t,v,1));ind=paid('independent',lambda:observe([alt],t,v,1))
            h=dict(t=t,original_work=score(w).tolist(),original_independent=score(ind).tolist(),attempts=[]);hist.append(h)
            if t:
                for mode in cfg['modes']:
                    z=instantaneous(q,t,v)
                    direction,diagnosis=paid('directions',lambda:solve(work,z,t,tau,mode,cfg['trust']))
                    h.setdefault('directions',[]).append(diagnosis)
                    for fraction in cfg['line_search']:
                        trial=v+fraction*direction;trials+=1
                        record=dict(fraction=fraction);h['attempts'].append(record)
                        try:
                            nw=paid('working',lambda:observe(work,t,trial,1))
                            a,b=score(w),score(nw);record['working']=b.tolist()
                            if np.any(b>a*1.025+1.e-9):continue
                            ni=paid('independent',lambda:observe([alt],t,trial,1))
                            c,e=score(ind),score(ni);record['independent']=e.tolist()
                            if np.any(e>c*1.025+1.e-9):continue
                            change=np.sum((b-a)/np.maximum(1.,a))+np.sum((e-c)/np.maximum(1.,c))
                            if change>=-1.e-6:continue
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                            record['failure']=repr(err);continue
                        v,w,ind=trial,nw,ni;steps+=1;record['retained_node']=True;break
            controls[k]=v;summaries[str(k)]=(w,ind);cursor+=1;save('updated time node '+str(k))
        spline=paid('field_setup',lambda:time_interpolant(times,controls))
        for t in cfg['untouched_times']:
            term.extend(paid('holdout',lambda:observe([untouched],t,spline(t),2)))
        for t in (times[:-1]+times[1:])/2:
            mid.extend(paid('holdout',lambda:observe([alt],t,spline(t),2)))
        state=save('completed' if cursor==len(order) else 'fitting budget with retained cursor')
        print('R938_SHORT_RIGID_FINAL',json.dumps({k:state[k] for k in ('identity','status','base_sha256','q_sha256','q_shape',
            'cursor','working_steps','complete_trials','complete_finite_comparison','scientific_ns','total_exclusive_ns')}))
        print('R938_SHORT_RIGID_UNTOUCHED',json.dumps(term))
        print('R938_SHORT_RIGID_MIDPOINTS',json.dumps([dict(t=r['t'],gram=r['max_gram_operator'],curvature=r['curvature_ratio'],
             ball=r['ordered_ball_ratio'],disk=max(x['physical_penetration'] for x in r['disk'].values())) for r in mid]))
    except Exception as err:
        save('exception with retained physical controls');(out/'failure.json').write_text(json.dumps({'error':repr(err)})+'\n');raise
if __name__=='__main__':main()
