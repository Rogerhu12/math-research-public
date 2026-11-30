"""Fit the two-pole closed-sphere directions to the real multicentre-boost return at fixed C material."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import observe
from r940c_continue_the_actual_nineteen_step_body_at_the_measured_shoulder_pair_and_material_curvature_peak import small
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import (
    longitude_rule,old_grid,BipolarPath,Candidate)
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


@measured('C_restore_true_diameter_material_coordinates_and_new_152_angle_rolling_neighborhoods')
def inherit(st):
    rules=[(49,64,.413),(74,120,.785),(86,136,.387),(95,152,.619)]
    old=st['material_peaks'];hot=list(map(keys,old));contacts=[];pair=None;D=-1.
    reports=st['final']+[st['held_out']]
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


@measured('C_finite_large_and_small_radial_restart_same_label_two_component_screen')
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


def main(orig,child,screw,disk,shoulder,last,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};st=dict(complete=False,fixed_metric=ID,parent=46516958610,
        proposals=[],full=[],updates=[],all_time_metric_verified=False,continuous_reach_verified=False,
        continuous_material_verified=False,strict_delta_E_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'green.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'whole-sphere-green.npz')
    try:
        base=json.loads(next(shoulder.rglob('summary.json')).read_text());pa=next(last.rglob('boosts.npz'))
        eu=json.loads(pa.with_name('summary.json').read_text())
        if eu['parent']!=46512837023 or eu['fixed_material']!=ID or not eu['complete'] or not base['complete'] or len(base['updates'])!=2:
            raise ValueError('the completed physical boost state and its true nonzero twenty-one-update parent are required')
        with np.load(pa,allow_pickle=False) as f:previous={k:f[k] for k in f.files}
        if len(previous.get('layers',[]))!=len(eu['updates']):raise ValueError('missing accepted boost state')
        mer=Meridian();w,*_=current(orig,child,screw,disk,mer);hot,contact,pair,D=inherit(eu)
        st.update(physical_parent_count=21+len(eu['updates']),physical_diameter_labels=pair,original_diameter=D,material_sites=hot,ordered_pairs=contact)
        # The quadrature is constructed on the entire sphere, including both discs.
        k=64;A=16;degree=5;rr,*_=longitude_rule(mer,k)
        quad=old_grid(w,k,37,.211,rr,base,previous);problem=BipolarPath(quad,mer,k,A,degree);del quad
        def sample(n,k,a):
            parent=old_grid(w,k,n,a,hot,base,previous)
            d=Candidate(parent,mer,degree)
            d.oldpair=[site(d.names,d.material,p) for p in pair];d.hot=np.array([site(d.names,d.material,p) for p in hot])
            d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),s) for i,j,s in contact]
            found=np.linalg.norm(np.diff(parent.current(np.array(d.oldpair),0)[:,0],axis=0))
            if abs(found-D)>1e-8:raise ArithmeticError('actual earlier phase-zero physical chord is absent')
            d.located=True;d.old_d=float(found);return d
        rules=((49,64,.413,8),(74,120,.785,24),(86,136,.387,17),(95,152,.619,19))
        work=[sample(n,k,a) for n,k,a,_ in rules];steps=[r[-1] for r in rules];zero=np.zeros(1)
        before=[small(observe(d,zero,t,True)) for d,t in zip(work,steps,strict=True)]
        st['parent_on_augmented_grids']=before;st['basis_degree']=degree;st['phase_coefficients']=A;save();best=None
        for i,(gain,slope,reg) in enumerate(((1.,.97,.00003),(2.5,.94,.00003),(5.,.87,.00007))):
            try:profile,detail=problem.fit(gain,slope,reg)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                st['proposals'].append(dict(amplification=gain,slope=slope,error=str(e)));continue
            for key,arr in profile.items():arrays['profile_'+str(i)+'_'+key]=arr
            for d in work:d.set_profile(profile)
            row=dict(index=i,amplification=gain,slope=slope,regularization=reg,elliptic_phases=detail,previews=[]);st['proposals'].append(row);pool=[]
            for mix in (1.,.55,.22,.07,.018,.004,-.006,-.025):
                try:
                    r=preview(work[0],np.array([mix]));row['previews'].append(dict(mix=mix,observed=r))
                    if np.isfinite([r['eta'],r['curvature'],r['preview_material_length']]).all():pool.append((mix,r))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['previews'].append(dict(mix=mix,error=str(e)))
            chosen=[]
            for lim in ((1.11,.18),(1.,.30),(1.3,.70)):
                allow=[z for z in pool if z[1]['curvature']<=lim[0] and z[1]['eta']<=lim[1]]
                if allow:
                    for j in (min(allow,key=lambda z:z[1]['eta']+2*max(0,z[1]['curvature']-.996)),max(allow,key=lambda z:z[1]['preview_material_length'])):
                        if j[0] not in chosen:chosen.append(j[0])
            if pool and i==0:chosen=[1.]+[v for v in chosen if abs(v-1.)>1.e-12]
            for mix in chosen[:5]:
                try:obs=[small(observe(d,np.array([mix]),t,True)) for d,t in zip(work,steps,strict=True)]
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    st['full'].append(dict(index=i,mix=mix,error=str(e)));continue
                st['full'].append(dict(index=i,mix=mix,rules=obs,solid_moments=problem.moments(profile,mix)))
                if all(acceptable(o,r) for o,r in zip(before,obs,strict=True)):
                    val=max(merit(r)-merit(o) for o,r in zip(before,obs,strict=True))
                    if best is None or val<best[0]:best=(val,i,mix,profile,obs)
                save()
        if best:
            _,i,mix,profile,obs=best;st['updates']=[dict(spatial=True,material_map=False,index=i,mix=mix,observations=obs)]
        else:i=None;mix=0.;profile=None
        held=sample(104,168,.481)
        if profile is not None:held.set_profile(profile)
        st['held_out']=small(observe(held,np.array([mix]),21,True));st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent','physical_parent_count','original_diameter','physical_diameter_labels',
                  'updates','held_out','exclusive_scientific_ns')},default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('initial','thirteen','screw','disk','shoulder','latest','output'):p.add_argument(name,type=Path)
    a=p.parse_args();main(a.initial,a.thirteen,a.screw,a.disk,a.shoulder,a.latest,a.output)
