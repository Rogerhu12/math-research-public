"""Couple neighboring times on a broad return around the actual inclined upper cap."""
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
from r938_a_large_inclined_upper_pose_and_a_broad_return_with_a_compressed_angular_layer import LargePoseMesh
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import measure
from r938_real_sagittal_meridian_and_all_inclined_upper_disk_comparisons import hard_disks,directed_rows
from r938_registered_meridian_projections_and_the_real_upper_pose_selection import select_rigid
from r938_coupled_time_directions_with_the_registered_meridian_and_both_hard_disks import solve_times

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
    assert sha(oldc)==pin['q_sha256']==par['q_sha256'] and par['original_pose']==[1,0,0,'quarter']
    assert old.shape==(4,179,3) and oldc.shape==(19,179,3) and par['chosen_hard_scale']==4
    configure(4);fee={n:0 for n in ['field_setup','working','independent','directions','holdout']}
    def paid(k,fn):
        ts=time.perf_counter_ns()
        try:return fn()
        finally:fee[k]+=time.perf_counter_ns()-ts
    work=paid('field_setup',lambda:[LargePoseMesh(**x) for x in cfg['working_meshes']])
    alt=paid('field_setup',lambda:LargePoseMesh(**cfg['independent_mesh'],refine=True))
    untouched=paid('field_setup',lambda:LargePoseMesh(**cfg['untouched_mesh']))
    path=paid('field_setup',lambda:PhasePaths(10,40))
    tau=cfg['absolute_trial_radius'];hard=.1*max(g.initial_D for g in work+[alt,untouched])
    n=work[0].nvar+2;times=np.unique(np.r_[oldtimes,.94375,.98125]);ids=np.arange(1,len(times))[::-1]
    order=[sorted(ids[k:k+2].tolist()) for k in range(0,len(ids),2)]
    pose_choices=[];selection={'status':'not yet evaluated'}
    hist=[];seeds=[];nodes=[];term=[];mid=[];cursor=steps=trials=0
    q=expand(old,n);controls=paid('field_setup',lambda:expand(time_interpolant(oldtimes,oldc)(times),n))
    def observe(meshes,t,base,d,depth):
        z=instantaneous(base,t,d);path.phases[t]=0.;po=path.read(t,z,hard)[1];result=[]
        for mesh in meshes:
            mesh.phases[t]=0.;r,pack=mesh.sample(z,t,tau);Y=pack[0]
            disk,_,_=measure(mesh,z,t,tau,depth=depth);caps=hard_disks(mesh,t,pack,tau,depth)
            j=int(np.argmin(abs(mesh.p)))
            ia=int(np.argmin(abs(mesh.s-EXT)))*mesh.na+j;ib=int(np.argmin(abs(mesh.s-layout()[2])))*mesh.na+j
            chord=float(np.linalg.norm(Y[ia,0]-Y[ib,0]))
            rim=dict(material=[mesh.label(ia),mesh.label(ib)],chord=chord,upper_z=float(Y[ia,0,2]),
                     lower_return_z=float(Y[ib,0,2]),excess=chord-1.488)
            debit,_,_=directed_rows(mesh,t,Y,.26094)
            result.append(dict(r,port=po,rim=rim,disk=disk,hard_disks=caps,meridians=debit))
        return result
    def score(rr):
        def one(r):
            disk=max(x['physical_penetration'] for x in r['disk'].values())
            pair=max(x['penetration'] for x in r['hard_disks'].values())
            return (r['merit']+14*max(0.,disk,pair)/tau+14*max(0.,r['rim']['excess'],*[v['projection_deficit'] for v in r['meridians']],
                    r['port']['length_excess'],*r['port']['worst_opposite_center_overlaps']))
        vals=[one(r) for r in rr];return np.array([max(vals),np.mean(vals)])
    def passes(r):
        return (r['max_gram_operator']<=1.e-6 and r['max_normalized_component']<=1.e-6 and r['curvature_ratio']<=1
            and r['ordered_ball_ratio']<=1 and not r['distinct_coincidences']
            and all(x['physical_penetration']<=1.e-12 for x in r['disk'].values())
            and all(x['penetration']<=1.e-12 for x in r['hard_disks'].values())
            and r['rim']['excess']<=0 and r['port']['length_excess']<=0
            and max(r['port']['worst_opposite_center_overlaps'])<=0 and (r['t']!=1. or r['macro_ratio']>=.3))
    def group(g,base,ctrl,ts,depth):
        curve=time_interpolant(times,ctrl)
        return [r for t in ts for r in observe(g,float(t),base,curve(t),depth)]
    def save(status):
        seen=nodes+term+mid
        state=dict(identity=cfg['identity'],status=status,parent=pin,chosen_hard_scale=4,original_pose=par['original_pose'],
            retained_q=q.ravel().tolist(),retained_q_shape=list(q.shape),base_sha256=sha(q),time_nodes=times.tolist(),
            q=controls.ravel().tolist(),q_shape=list(controls.shape),q_sha256=sha(controls),seeds=seeds,
            phase=0.,pose_selection=selection,cursor=cursor,order=order,working_steps=steps,complete_trials=trials,history=hist,
            complete_nodes=nodes,untouched=term,independent_interpolation=mid,scientific_ns=fee,total_exclusive_ns=sum(fee.values()),
            complete_finite_comparison=bool(len(nodes)==(len(work)+1)*len(times) and term and len(mid)==len(times)-1 and all(passes(r) for r in seen)),
            continuous_whole_certificate=False)
        p=out/'partial.tmp';p.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(p,out/'state.json');return state
    try:
        save('restored both 19-node parent arrays')
        pose_choices,selection=paid('field_setup',lambda:select_rigid(work[0],tau))
        save('evaluated the two-meridian upper poses')
        if not pose_choices:raise ValueError('none of the charged rigid poses cleared both registered terminal comparisons')
        base0,ctrl0=q.copy(),controls.copy();best=None
        for pose,factor,lift in [(p,f,h) for p in pose_choices for f,h in cfg['warm_shapes']]:
            b=base0.copy();c=ctrl0.copy();b[:,:-2]*=factor;c[:,:-2]*=factor
            b[:,-2:]=0;c[:,-2:]=0;b[0,-2]=pose[:3];b[0,-1]=pose[3:]
            b[0,-9,2]+=lift;b[0,-7,2]+=lift
            one=paid('working',lambda:group(work,b,c,[.98125,1.],1))
            two=paid('independent',lambda:group([alt],b,c,[.98125,1.],1))
            merit=np.r_[score(one),score(two)];item=dict(pose=pose.tolist(),factor=factor,outer_lift=lift,metric=merit.tolist(),working=one,independent=two)
            seeds.append(item);criterion=float(np.sum(merit))
            if best is None or criterion<best[0]:best=(criterion,b,c,len(seeds)-1)
        _,q,controls,win=best;seeds[win]['retained']=True;save('selected broad upper inclination and return')
        for ii in order:
            if sum(fee.values())>=cfg['fitting_budget_seconds']*1.e9:break
            ts=list(times[ii]);ts.append((times[ii[0]-1]+times[ii[0]])/2)
            if len(ii)>1:ts.append((times[ii[0]]+times[ii[-1]])/2)
            ts=sorted(set(map(float,ts)))
            w=paid('working',lambda:group(work,q,controls,ts,1))
            ind=paid('independent',lambda:group([alt],q,controls,ts,1))
            h=dict(nodes=ii,times=ts,working=score(w).tolist(),independent=score(ind).tolist(),tries=[]);hist.append(h)
            for mode in cfg['modes']:
                delta,detail=paid('directions',lambda:solve_times(work,q,times,controls,ii,ts,tau,mode,cfg['trust']))
                h.setdefault('directions',[]).append(detail)
                for f in cfg['line_search']:
                    trials+=1;c=controls.copy();c[ii]+=f*delta;rec=dict(fraction=f);h['tries'].append(rec)
                    try:
                        w2=paid('working',lambda:group(work,q,c,ts,1));a,b=score(w),score(w2);rec['work']=b.tolist()
                        if np.any(b>a*1.025+1.e-8):continue
                        i2=paid('independent',lambda:group([alt],q,c,ts,1));d,e=score(ind),score(i2);rec['independent']=e.tolist()
                        if np.any(e>d*1.025+1.e-8):continue
                        if np.sum((b-a)/np.maximum(1.,a))+np.sum((e-d)/np.maximum(1.,d))>=-1.e-6:continue
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                        rec['failure']=repr(err);continue
                    controls,w,ind=c,w2,i2;steps+=1;rec['retained_block']=True;break
            cursor+=1;save('retained coupled time block '+str(cursor))
        for t in times:
            nodes+=paid('holdout',lambda:group(work+[alt],q,controls,[t],1))
        for t in cfg['untouched_times']:
            term+=paid('holdout',lambda:group([untouched],q,controls,[t],2))
        for t in (times[:-1]+times[1:])/2:
            mid+=paid('holdout',lambda:group([alt],q,controls,[t],2))
        state=save('completed' if cursor==len(order) else 'fitting budget with retained cursor')
        print('R938_INCLINED_FINAL',json.dumps({k:state[k] for k in ('identity','status','base_sha256','q_sha256','q_shape',
            'cursor','working_steps','complete_trials','complete_finite_comparison','scientific_ns','total_exclusive_ns')}))
        print('R938_INCLINED_UNTOUCHED',json.dumps(term))
        print('R938_INCLINED_MIDPOINTS',json.dumps([dict(t=r['t'],gram=r['max_gram_operator'],curvature=r['curvature_ratio'],
            ball=r['ordered_ball_ratio'],disk=max(x['physical_penetration'] for x in r['disk'].values())) for r in mid]))
    except Exception as err:
        save('exception with retained physical controls')
        (out/'failure.json').write_text(json.dumps({'error':repr(err)})+'\n');raise
if __name__=='__main__':main()
