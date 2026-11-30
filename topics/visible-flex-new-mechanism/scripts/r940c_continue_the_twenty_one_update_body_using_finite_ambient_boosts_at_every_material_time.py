"""Continue the returned C21 body with whole-sphere, smooth, finite Lorentz boosts."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import Repair,site
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import rows,observe
from r940c_continue_the_actual_nineteen_step_body_at_the_measured_shoulder_pair_and_material_curvature_peak import small,check
from r940c_timelike_lifts_and_global_spatial_boosts_of_the_true_material_sphere import Body,centres_from_parent
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def key(row):
    return (str(row[0]),float(row[1]),float(row[2]))


@measured('C21_exact_parent_diameter_material_indices_and_all_new_active_neighborhoods')
def sites_and_chords(w,parent):
    held=parent['held_out']
    # The two indices belong to the exact older 136-angle rule, before adding any new ring.
    Y,g,names,material=source(w,86,136,.387,parent['material_sites'])
    pair=[key([names[i],*material[i]]) for i in held['dp']]
    previous=[key(z) for z in parent['diameter_recovery']['labels']]
    contacts=[];centres=[]
    for r in [held,*parent['final'],*parent['before']]:
        centres.extend([key(r['curvature_location']),key(r['metric_location'])]);p=r['max_pair']
        contacts.append((key(p['source']),key(p['target']),int(p['sign'])))
        centres.extend([key(p['source']),key(p['target'])])
    centres=list(dict.fromkeys(centres))
    nearby=[]
    for piece,t,p in centres:
        end=6.5 if piece=='tube' else 1.
        if piece in ('tube','upper','lower'):
            nearby.extend((piece,t+s,p+a) for s,a in ((.002,0.),(-.002,0.),(0.,.016),(0.,-.016),
                 (.006,.035),(-.006,-.035)) if 0<t+s<end)
    hot=list(dict.fromkeys([*centres,*nearby,*pair,*previous]))
    return centres,hot,pair,previous,list(dict.fromkeys(contacts))


@measured('C21_solve_finite_global_boost_trust_directions_with_both_phase_material_derivatives')
def proposals(work,obs):
    blocks=[rows(d,np.zeros(d.count),r) for d,r in zip(work,obs,strict=True)]
    A,h,k=[np.concatenate([b[i] for b in blocks]) for i in range(3)]
    n=A.shape[1];matrix=np.column_stack((A,-np.eye(4)[k]));out=[]
    for trust,weights in ((.001,(1,8,5,1)),(.008,(3,9,5,2)),(.035,(1,5,4,7)),(.12,(1,3,3,16))):
        ans=linprog(np.r_[np.zeros(n),weights],A_ub=matrix,b_ub=h,bounds=[(-trust,trust)]*n+[(0,None)]*4,method='highs')
        if ans.success:
            out.append((ans.x[:n],dict(trust=trust,weights=weights,slacks=ans.x[n:],objective=ans.fun)))
    return out


def score(r):
    return r['eta']+2*max(0.,r['curvature']-.997)+18*max(0.,r['ball'])+1.85*max(0.,.3-r['ratio'])


def accepts(o,r):
    if not np.isfinite([r[k] for k in ('eta','curvature','ball','lower','ratio','D')]).all():return False
    return (r['eta']<=o['eta']+.001 and r['curvature']<=max(.999,o['curvature']+.00006)
       and r['ball']<=max(2e-10,o['ball']+max(2e-9,.0015*abs(o['ball'])))
       and r['ratio']>=o['ratio']-.0006 and score(r)<score(o)-2e-6)


def main(ori,child,screw,disk,returned,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(complete=False,fixed_material=ID,parent=46512837023,retained_spatial_updates=21,
        updates=[],rounds=[],continuous_reach_verified=False,strict_delta_E_verified=False,
        continuous_D_verified=False,all_time_metric_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'state.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'boosts.npz')
    try:
        par=json.loads(next(returned.rglob('summary.json')).read_text())
        if not par['complete'] or par['material']!=ID or len(par['updates'])!=2 or par['space_parent']!=19:
            raise ValueError('the two actual shoulder updates on the nineteen-update material body are required')
        with np.load(next(returned.rglob('shoulder-spacetime.npz')),allow_pickle=False) as f:q0=f['coefficients']
        w,_,_,_,_=current(ori,child,screw,disk,Meridian())
        centrekeys,hot,pair,older,contacts=sites_and_chords(w,par);st['old_and_new_diameter_labels']=[older,pair]
        base=[]
        for n,k,phase in ((49,64,.413),(74,120,.785),(86,136,.387)):
            base.append(Repair(source(w,n,k,phase,hot),k,par['specifications'],par['origin']))
        centres,ell,origin=centres_from_parent(base[0],q0,centrekeys,pair)
        st['centre_keys']=centrekeys;st['material_peaks']=hot;st['ordered_pairs']=contacts
        arrays.update(centres=centres,ell=ell,origin=origin,previous_shoulder=q0)
        def make(old):
            d=Body(old,q0,centres,ell,origin);d.hot=np.array([site(d.names,d.material,z) for z in hot])
            d.oldpair=[site(d.names,d.material,z) for z in pair]
            d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),v) for i,j,v in contacts]
            d.located=True
            chord=np.linalg.norm(np.diff(d.current(np.array(d.oldpair),0)[:,0],axis=0))
            if abs(chord-par['held_out']['D'])>1.e-8:raise ValueError('the previous largest physical diameter chord changed on recovery')
            d.old_d=chord
            return d
        work=[make(o) for o in base];steps=[8,24,17];zero=np.zeros(work[0].count);layers=[]
        before=[observe(d,zero,r,True) for d,r in zip(work,steps,strict=True)]
        st['parent_at_new_rules']=[small(b) for b in before];save()
        for it in range(3):
            signed=max(check(d,zero) for d in work);trace=dict(signed_all_six=signed,offers=[],full=[]);st['rounds'].append(trace)
            if not np.isfinite(signed) or signed>1.5e-5:trace['stop']='unresolved physical boost derivative';break
            best=None
            for direction,meta in proposals(work[1:],before[1:]):
                if not np.isfinite(direction).all():continue
                scan=[]
                for gain in (1.5,1.,.4,.12,.035,.009):
                    trial=gain*direction
                    preview=small(observe(work[0],trial,8,False));trace['offers'].append(dict(parameters=meta,gain=gain,result=preview))
                    if preview['eta']<=before[0]['eta']+.002 and preview['curvature']<=max(.999,before[0]['curvature']+.0003):
                        scan.append((preview['eta']+2*max(0.,preview['curvature']-.997),gain,trial))
                chosen=sorted(scan,key=lambda v:v[0])[:2]
                if scan and scan[-1][1] not in {z[1] for z in chosen}:chosen.append(scan[-1])
                for _,gain,tr in chosen:
                    obs=[observe(d,tr,r,True) for d,r in zip(work,steps,strict=True)]
                    trace['full'].append(dict(parameters=meta,gain=gain,observations=[small(o) for o in obs]))
                    passed=all(accepts(b,o) for b,o in zip(before,obs,strict=True))
                    cost=max(score(o)-score(b) for b,o in zip(before,obs,strict=True))
                    if passed and (best is None or cost<best[0]):best=(cost,meta,gain,tr.copy(),obs)
                    save()
            if best is None:trace['stop']='no full spatial boost trial improved all three material rules';break
            _,meta,gain,tr,before=best;layers.append(tr.copy())
            for d in work:
                d.append(tr);d.old_d=float(np.linalg.norm(np.diff(d.current(np.array(d.oldpair),0)[:,0],axis=0)))
            arrays['layers']=np.stack(layers);st['updates'].append(dict(space=True,map=False,gain=gain,parameters=meta,observations=[small(o) for o in before]));save()
        ind=make(Repair(source(w,95,152,.619,hot),152,par['specifications'],par['origin']))
        for v in layers:ind.append(v)
        ind.old_d=float(np.linalg.norm(np.diff(ind.current(np.array(ind.oldpair),0)[:,0],axis=0)))
        st['held_out']=small(observe(ind,zero,19,True));st['final']=[small(o) for o in before];st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent','retained_spatial_updates','old_and_new_diameter_labels',
                     'parent_at_new_rules','updates','held_out','exclusive_scientific_ns')},default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('initial','thirteen','screw','disk','returned','output'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.initial,a.thirteen,a.screw,a.disk,a.returned,a.output)
