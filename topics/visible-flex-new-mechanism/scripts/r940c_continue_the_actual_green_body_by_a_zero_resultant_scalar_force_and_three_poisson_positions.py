"""Integrate one scalar normal force into a complete physical sphere and test the real Green return."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import observe
from r940c_continue_the_actual_nineteen_step_body_at_the_measured_shoulder_pair_and_material_curvature_peak import small
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import old_grid
from r940c_one_normal_force_and_the_full_cartesian_poisson_potential import Force,refined_rule
from r940c_replay_the_bipolar_parent_and_integrate_each_actual_normal_force_time import GreenReturn,Position
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import L,UPPER
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def keys(a):return tuple([str(a[0]),float(a[1]),float(a[2])])


def material_at(n,k,offset,hot,index):
    rule=[('tube',np.linspace(0,L,n)),('upper',np.unique(np.r_[np.linspace(0,1,n//2+1),.35,.4375,.45,.575,.60])),
        ('lower',np.linspace(0,1,n//2+1)),('lower-flat',np.linspace(0,.32,9)),
        ('upper-flat',np.linspace(1.13,UPPER,15)),('upper-disk',np.r_[0.,.012,.08,.15,.205,.265,.305,.55,.9,1.13])]
    rr=[(p,t,2*np.pi*offset/k) for p,t in rule];rr.extend((p,[t],a) for p,t,a in hot)
    for x,y,r in ((.15,0.,.115),(0.,0.,.002),(.012,0.,.002),(0.,.012,.002)):
        for q in (-.5,.5):rr.append(('upper-disk',[np.hypot(x+q*r,y)],float(np.arctan2(y,x+q*r))))
    for p,t,a in rr:
        if index<len(t)*k:return keys((p,t[index//k],a+2*np.pi*(index%k)/k))
        index-=len(t)*k
    raise IndexError('physical diameter endpoint is outside the original rule')


@measured('C_restore_true_diameter_labels_and_all_returned_Green_curvature_and_rolling_neighborhoods')
def inherit(st):
    rules=[(49,64,.413),(74,120,.785),(86,136,.387),(95,152,.619),(104,168,.481)]
    old=st['material_sites'];hot=list(map(keys,old));contacts=[];pair=None;D=-1.
    reports=(st['updates'][-1]['observations'] if st['updates'] else st['parent_on_augmented_grids'])+[st['held_out']]
    for result,(n,k,a) in zip(reports,rules,strict=True):
        if result['angles']!=k:raise ValueError('changed physical rule')
        pt=[material_at(n,k,a,old,int(i)) for i in result['dp']];hot.extend(pt)
        if result['sampled_D']>D:pair=pt;D=result['sampled_D']
        P=result['max_pair'];j=(keys(P['source']),keys(P['target']),int(P['sign']));contacts.append(j)
        for block in [keys(result['curvature_location']),keys(result['metric_location']),j[0],j[1]]:
            hot.append(block);name,t,p=block
            if name in ('upper','lower','tube'):
                end=L if name=='tube' else 1.
                hot.extend((name,t+s,p+v) for s,v in ((-.002,0),(.002,0),(0,-.02),(0,.02)) if 0<t+s<end)
    contacts.extend((keys(i),keys(j),int(s)) for i,j,s in st['ordered_pairs'])
    return list(dict.fromkeys(hot)),list(dict.fromkeys(contacts)),pair,float(D)


@measured('C_normal_force_position_full_two_handed_actual_material_screen')
def preview(d,q):
    s=small(observe(d,q,8,False));ids=np.linspace(0,d.n-1,340,dtype=int)
    amp=0.
    for j in (d.angles//4,d.angles//2,3*d.angles//4):
        a=d.value(q[0],d.shift(ids,j),0,False)[:,0];b=d.value(q[0],ids,j,False)[:,0]
        amp=max(amp,registration(a,b,9)['lower'])
    s['preview_material_length']=amp
    return s


def merit(r):return r['eta']+1.8*max(0,r['curvature']-.996)+22*max(0,r['ball'])+2.*max(0,.30-r['ratio'])


def acceptable(o,r):
    return np.isfinite([r[k] for k in ('eta','curvature','ball','ratio')]).all() and ((
       r['eta']<o['eta']+.001 and r['curvature']<=max(1.,o['curvature']+.00004) and
       r['ball']<=max(2e-10,o['ball']+2e-9) and r['ratio']>=o['ratio']-.0006 and merit(r)<merit(o)-2e-6)
       or (r['eta']<=max(o['eta']*1.015,.001) and r['curvature']<=.999 and r['ball']<=2e-9 and r['ratio']>o['ratio']+.012))


def main(orig,child,screw,disk,shoulder,last,green,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(complete=False,fixed_metric=ID,parent=46524895684,proposals=[],full=[],updates=[],all_time_metric_verified=False,
            continuous_reach_verified=False,continuous_material_verified=False,strict_delta_E_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'force.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'normal-force-position.npz')
    try:
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(last.rglob('boosts.npz')),allow_pickle=False) as f:previous={k:f[k] for k in f.files}
        gp=next(green.rglob('whole-sphere-green.npz'));state=json.loads(gp.with_name('summary.json').read_text())
        if not state['complete'] or state['fixed_metric']!=ID or state['parent']!=46516958610:
            raise ValueError('the actual complete Green sphere parent is required')
        selection=state['updates'];retained=None;gain=0.
        if selection:
            if len(selection)!=1:raise ValueError('unexpected number of accepted donor profiles')
            choice=selection[0];i=choice['index'];gain=choice['mix']
            with np.load(gp,allow_pickle=False) as f:
                retained={k:f[f'profile_{i}_{k}'] for k in ('radius','u','v','boost','centre','rotation')}
        gdeg=state['basis_degree'];mer=Meridian();w,*_=current(orig,child,screw,disk,mer)
        hot,contacts,pair,D=inherit(state)
        st.update(physical_parent_count=state['physical_parent_count']+len(selection),previous_green_gain=gain,previous_green_choice=selection,
            physical_diameter_labels=pair,original_diameter=D,material_sites=hot,ordered_pairs=contacts)
        def body(n,k,a,sites):
            raw=old_grid(w,k,n,a,sites,base,previous)
            return GreenReturn(raw,mer,gdeg,retained,gain)
        A=16;k=64;degree=6;rings,*_=refined_rule(mer,k)
        samples=body(37,k,.211,rings);samples.old_d=D
        model=Force(samples,mer,k,A,degree);del samples
        def rule(n,k,a):
            parent=body(n,k,a,hot);d=Position(parent,mer,degree)
            d.oldpair=[site(d.names,d.material,pt) for pt in pair]
            d.hot=np.array([site(d.names,d.material,h) for h in hot])
            d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),s) for i,j,s in contacts]
            found=float(np.linalg.norm(np.diff(parent.current(np.array(d.oldpair),0)[:,0],axis=0)))
            if abs(found-D)>1e-8:raise ValueError('the selected Green position lost its saved diameter labels')
            d.located=True;d.old_d=found;return d
        rules=((49,64,.413,8),(74,120,.785,24),(86,136,.387,17),(95,152,.619,19),(104,168,.481,21))
        grids=[rule(n,k,a) for n,k,a,_ in rules];steps=[b[-1] for b in rules]
        before=[small(observe(d,np.zeros(1),s,True)) for d,s in zip(grids,steps,strict=True)]
        st.update(parent_on_augmented_grids=before,basis_degree=degree,time_count=A,local_gaussian_native_shoulder_centres_and_widths=[[.522,.02],[.6916744186046512,.053]]);save();best=None
        for i,(angle,kind,regularizer) in enumerate(((0.,0,.002),(.22,0,.004),(.60,1,.004),(1.0,0,.002))):
            try:profile,diagnostic=model.path(angle,kind,regularizer)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                st['proposals'].append(dict(index=i,error=str(e)));continue
            arrays[f'profile_{i}']=profile
            for d in grids:d.set_profile(profile)
            row=dict(index=i,amplitude=angle,normal_family=kind,field_reports=diagnostic,probes=[]);st['proposals'].append(row)
            pool=[]
            for amount in (1.,.50,.20,.08,.025,.007,.002,-.007,-.04):
                try:
                    r=preview(grids[0],np.array([amount]));row['probes'].append(dict(step=amount,values=r))
                    if np.isfinite([r['eta'],r['curvature'],r['preview_material_length']]).all():pool.append((amount,r))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['probes'].append(dict(step=amount,error=str(e)))
            choices=[]
            for cap,emax in ((1.12,.16),(1.01,.22),(1.28,.45)):
                rows=[b for b in pool if b[1]['curvature']<cap and b[1]['eta']<emax]
                if rows:
                    for x in (min(rows,key=lambda b:b[1]['eta']+2.*max(0.,b[1]['curvature']-.996)),max(rows,key=lambda b:b[1]['preview_material_length'])):
                        if x[0] not in choices:choices.append(x[0])
            if i==0 and pool:choices=[1.]+[x for x in choices if x!=1.]
            for amount in choices[:3]:
                try:values=[small(observe(d,np.array([amount]),s,True)) for d,s in zip(grids,steps,strict=True)]
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    st['full'].append(dict(index=i,step=amount,error=str(e)));continue
                st['full'].append(dict(index=i,step=amount,rules=values))
                if all(acceptable(o,r) for o,r in zip(before,values,strict=True)):
                    worst=max(merit(r)-merit(o) for o,r in zip(before,values,strict=True))
                    if best is None or worst<best[0]:best=(worst,i,amount,profile,values)
                save()
            save()
        if best is not None:
            _,i,amount,profile,values=best
            st['updates']=[dict(spatial=True,material=False,index=i,step=amount,observations=values)]
        else:amount=0.;profile=None
        held=rule(115,184,.537)
        if profile is not None:held.set_profile(profile)
        st['held_out']=small(observe(held,np.array([amount]),23,True));st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent','physical_parent_count','updates','held_out','exclusive_scientific_ns')},
                default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('initial','thirteen','screw','disk','shoulder','boost','green','output'):p.add_argument(name,type=Path)
    a=p.parse_args();main(a.initial,a.thirteen,a.screw,a.disk,a.shoulder,a.boost,a.green,a.output)
