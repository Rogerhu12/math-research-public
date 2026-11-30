"""Use the earlier lower hinge and inclined true upper disk on the original complete scale-four reference."""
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
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import HingeMesh as LargePoseMesh
from r938_two_fixed_collar_radial_clocks_on_the_actual_scale_four_bending_sphere import Clock,co_state
from r938_fixed_material_inverse_observations_on_the_new_two_bend_disk import inverse_read,raw_at
from r938_joint_wide_shoulder_and_material_directions_between_the_two_new_hard_poses import solve
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import hard_disks
from r938_twelve_boundary_exits_with_the_two_actual_generating_speeds import read as exit_read
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import measure

def aid(a):return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()
def blend(ts,x,t):
    k=np.searchsorted(ts,t,side='right')-1
    if k>=len(ts)-1:return x[-1]
    f=(t-ts[k])/(ts[k+1]-ts[k]);u=f**3*(10+f*(-15+6*f))
    return (1-u)*x[k]+u*x[k+1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('archive',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());pin=cfg['parent'];out=a.out;out.mkdir(parents=True,exist_ok=True)
    archive=a.archive.read_bytes();assert len(archive)==pin['bytes'] and hashlib.sha256(archive).hexdigest()==pin['sha256']
    with zipfile.ZipFile(a.archive) as zz:
        name,=[p for p in zz.namelist() if p.split('/')[-1]=='state.json'];st=json.loads(zz.read(name))
    base=np.array(st['retained_q']).reshape(st['retained_q_shape']);old=np.array(st['q']).reshape(st['q_shape'])
    assert st['status']=='completed' and st['identity']==pin['identity'] and aid(base)==pin['base_sha256'] and aid(old)==pin['q_sha256']
    assert base.shape==(4,186,3) and old.shape==(21,186,3)
    oldts=np.asarray(st['time_nodes']);ts=np.unique(np.r_[oldts,cfg['added_times']]);mid=(ts[:-1]+ts[1:])/2
    curve=time_interpolant(oldts,old);clock=Clock();coeff=np.zeros((len(ts),)+clock.dim);q=np.zeros((len(ts),186,3))
    tau=cfg['sufficient_absolute_radius'];fees={k:0 for k in ('setup','hinge_seed','directions','working','independent','holdout')}
    def paid(k,fn):
        tick=time.perf_counter_ns()
        try:return fn()
        finally:fees[k]+=time.perf_counter_ns()-tick
    configure(4);work=paid('setup',lambda:[LargePoseMesh(**v) for v in cfg['working_meshes']])
    fine=paid('setup',lambda:LargePoseMesh(**cfg['independent_mesh'],refine=True))
    last=paid('setup',lambda:LargePoseMesh(**cfg['untouched_mesh']))
    seed_factor=0.; seeds=[]
    order=list(dict.fromkeys(int(np.argmin(abs(ts-t))) for t in cfg['priority_times']+list(ts[::-1]) if t>0))
    hist=[];fin=[];hold=[];refcheck=[];initial=[];cursor=steps=trials=0
    def current(t,shape,cm):
        # Every time, including the between-node holdouts, uses this identical rigid law.
        b=seed_factor*base.copy();d=seed_factor*curve(t)+blend(ts,shape,t)
        b[:,-2:]=0.;d[-2:]=0.
        b[0,-2]=[0.,.65,0.];b[0,-1]=[.10,0.,-.36]
        return instantaneous(b,t,d),blend(ts,cm,t)
    def read(meshes,t,shape,cm):
        Z,c=current(t,shape,cm);ret=[]
        for mesh in meshes:
            r,extra=co_state(mesh,Z,t,c,tau);pack=extra[0]
            cap=hard_disks(mesh,t,pack,tau,1);disk,_,_=measure(mesh,Z,t,tau,depth=1)
            for v in disk.values():
                lab=v['material'];v['raw_material']=lab
                if lab[0]!='pole':
                    rr=np.array([lab[0]]);pp=np.array([lab[1]])
                    v['material']=[float(clock.value(rr,pp,c)[0,0]),lab[1]]
            exitrow,_,_=exit_read(mesh,Z,t,pack,.1*mesh.initial_D)
            r.update(hard_disks=cap,disk=disk,all_meridian_exit_estimates=exitrow,relative_sample_radius=.1*mesh.initial_D,
                hard_pose='Ry(.65t) + (.10t,0,-.36t)',hinge=[-.40,.32,.78])
            ret.append(r)
        return ret
    def score(rr):
        metrics=[];hardmax=-1
        for r in rr:
            hp=max(v['penetration'] for v in r['hard_disks'].values());hardmax=max(hardmax,hp)
            dp=max(v['physical_penetration'] for v in r['disk'].values())
            xp=max(v['estimate'] for v in r['all_meridian_exit_estimates'])
            metrics.append(r['merit']+28*max(0.,hp)/tau+11*max(0.,dp)/tau+5*max(0.,xp))
        return np.array([max(metrics),np.mean(metrics),max(0.,hardmax)])
    def bundle(meshes,times,shape,cm):return [r for t in times for r in read(meshes,float(t),shape,cm)]
    def save(status):
        seen=fin+hold
        def passed(r):
            a=max(v['penetration'] for v in r['hard_disks'].values())
            b=max(v.get('penetration',v.get('physical_penetration')) for v in r['disk'].values())
            return (r['max_gram_operator']<=1.e-6 and r['max_normalized_component']<=1.e-6 and
              r['curvature_ratio']<=1 and r['ordered_ball_ratio']<=1 and not r['distinct_coincidences'] and max(a,b)<=0
              and (r['t']!=1 or r['macro_ratio']>=.3))
        data=dict(identity=cfg['identity'],status=status,parent=pin,base=base.tolist(),base_sha256=aid(base),
            prior_q=old.tolist(),prior_sha256=aid(old),prior_times=oldts.tolist(),time_nodes=ts.tolist(),
            physical_increment=q.tolist(),increment_sha256=aid(q),clock=coeff.tolist(),clock_sha256=aid(coeff),
            seed_factor=seed_factor,starting_shape_choices=seeds,old_parent_identity=st['identity'],
            hard_pose='Ry(.65t) + (.10t,0,-.36t)',held_region='lower u<-.40',initial=initial,history=hist,raw_replay=refcheck,final_working_material=fin,
            fixed_material_holdout=hold,order=order,cursor=cursor,working_steps=steps,complete_trials=trials,
            absolute_trial_radius=tau,sufficient_radius_math='D0 below 2.682 implies 0.2682 suffices',
            complete_finite_comparison=bool(len(fin)==len(ts)*3 and len(hold)==len(mid)+len(cfg['untouched_times']) and all(passed(r) for r in seen)),
            continuous_whole_certificate=False,scientific_ns=fees,total_exclusive_ns=sum(fees.values()))
        tmp=out/'state.tmp';tmp.write_text(json.dumps(data,allow_nan=False)+'\n');os.replace(tmp,out/'state.json');return data
    try:
        save('restored actual 21-node parent')
        for t in (0.,.505,1.):
            z,c=current(t,q,coeff);j=int(np.argmin(abs(work[0].p)));mesh=work[0];s=mesh.s[::5]
            def replay():
                _,pack=mesh.sample(z,t,tau);Y=pack[0].reshape(mesh.ns,mesh.na,6,3)
                pos=raw_at(s,np.array([mesh.p[j]]),t,z)[:,0]
                return float(np.max(abs(pos-Y[::5,j])))
            eps=paid('setup',replay);refcheck.append([t,eps])
            if eps>1.e-8:raise ValueError('independent raw position-six-jet evaluator disagrees with attained shell')
        for f in cfg['parent_shape_fractions']:
            seed_factor=f
            def seed_read():
                rr=[]
                for t in cfg['seed_times']:
                    z,c=current(t,q,coeff)
                    for mesh in (work[0],fine):
                        r,pack=mesh.sample(z,t,tau)
                        hard=hard_disks(mesh,t,pack,tau,1)
                        rr.append(dict(t=t,merit=r['merit'],metric=r['max_gram_operator'],
                            curvature=r['curvature_ratio'],ball=r['ordered_ball_ratio'],
                            macro=r['macro_ratio'],hard=max(h['penetration'] for h in hard.values())))
                return rr
            sr=paid('hinge_seed',seed_read)
            seeds.append(dict(fraction=f,observations=sr,score=max(r['merit'] for r in sr)+np.mean([r['merit'] for r in sr])))
            save('measured inherited shape on new physical hard disks')
        seed_factor=min(seeds,key=lambda x:x['score'])['fraction']
        save('selected full new world starting shape')
        initial=paid('independent',lambda:bundle([fine],[.4325,.505,.575,.98125,1.],q,coeff))
        for i in order:
            if sum(fees.values())>=cfg['fitting_budget_seconds']*1.e9:break
            t=float(ts[i]);check=[t,float(mid[i-1])]
            if i<len(ts)-1:check.append(float(mid[i]))
            w=paid('working',lambda:bundle(work,check,q,coeff));ind=paid('independent',lambda:bundle([fine],check,q,coeff))
            item=dict(t=t,check=check,before=score(w).tolist(),before_independent=score(ind).tolist(),attempts=[]);hist.append(item)
            z,c=current(t,q,coeff);dx,dc,meta=paid('directions',lambda:solve(work,z,t,c,tau,cfg['trust']))
            item['direction']=meta
            for f in cfg['line_search']:
                test=q.copy();test[i]+=f*dx;cc=coeff.copy();cc[i]+=f*dc
                trials+=1;trial=dict(fraction=f);item['attempts'].append(trial)
                try:
                    nw=paid('working',lambda:bundle(work,check,test,cc));sa,sb=score(w),score(nw);trial['work']=sb.tolist()
                    if np.any(sb[:2]>1.035*sa[:2]+1.e-8) or sb[2]>sa[2]+.006:continue
                    ni=paid('independent',lambda:bundle([fine],check,test,cc));sc,sd=score(ind),score(ni);trial['independent']=sd.tolist()
                    if np.any(sd[:2]>1.035*sc[:2]+1.e-8) or sd[2]>sc[2]+.006:continue
                    change=np.sum((sb-sa)/np.maximum([1.,1.,.15],sa))+np.sum((sd-sc)/np.maximum([1.,1.,.15],sc))
                    if change>=-1.e-6:continue
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                    trial['failure']=repr(ex);continue
                q,coeff=test,cc;steps+=1;trial['retained_joint_update']=True;break
            cursor+=1;save('updated joint material and Cartesian directions '+str(cursor))
        for t in ts:
            fin+=paid('holdout',lambda:read(work+[fine],float(t),q,coeff))
            save('recording full time-node grids')
        for mesh,times in ((fine,mid),(last,cfg['untouched_times'])):
            for t in times:
                z,c=current(t,q,coeff);hold.append(paid('holdout',lambda:inverse_read(mesh,z,float(t),c,tau)))
                save('recording independent inverse-material grids')
        state=save('completed' if cursor==len(order) else 'fitting budget with real cursor')
        print('R938_EARLY_HINGE_FINAL',json.dumps({k:state[k] for k in ('identity','status','base_sha256','prior_sha256',
            'increment_sha256','clock_sha256','cursor','working_steps','complete_trials','complete_finite_comparison','scientific_ns','total_exclusive_ns')}))
        print('R938_EARLY_HINGE_SEEDS',json.dumps(dict(fraction=seed_factor,observations=seeds)))
        print('R938_EARLY_HINGE_TERMINAL',json.dumps(hold[-1]))
        print('R938_EARLY_HINGE_HELD',json.dumps([dict(t=r['t'],metric=r['max_gram_operator'],curvature=r['curvature_ratio'],
            ball=r['ordered_ball_ratio'],pose=max(v['penetration'] for v in r['hard_disks'].values())) for r in hold]))
    except Exception as ex:
        save('exception with saved source and clocks');(out/'failure.json').write_text(repr(ex)+'\n');raise

if __name__=='__main__':main()
