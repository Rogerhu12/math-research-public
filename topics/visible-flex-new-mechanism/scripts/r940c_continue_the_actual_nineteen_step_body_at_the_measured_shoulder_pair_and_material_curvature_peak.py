"""Repair the measured C19 shoulder and compare the whole moving body at fixed material."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import Repair,atoms,site
from r940c_recover_the_two_diameter_witness_labels_of_the_previous_dense_physical_sphere import old_chord
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import observe,solve
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def small(r):
    d={k:v for k,v in r.items() if k not in ('alignment','phases')};ps=r['phases']
    d['curvature_location']=max(ps,key=lambda p:p['curvature'])['curvature_site']
    d['metric_location']=max(ps,key=lambda p:p['eta'])['metric_site']
    if r['ball'] is not None:
        d['max_pair']=max((dict(phase=p['j'],**z) for p in ps for z in p['pairs']),key=lambda z:z['defect'])
    return d


def improvement(old,new):
    vals=[new[k] for k in ('eta','curvature','ball','ratio')]
    if not np.isfinite(vals).all():return False
    if new['eta']>old['eta']+.002 or new['curvature']>max(1.,old['curvature']+.0001):return False
    if new['ball']>max(3e-8,old['ball']*1.002+1e-11) or new['ratio']<old['ratio']-.0015:return False
    return objective(new)<objective(old)-3e-6


def objective(r):
    return r['eta']+2.5*max(0.,r['curvature']-.996)+15*max(0.,r['ball'])+1.3*max(0.,.301-r['ratio'])


@measured('C19_analytic_coefficient_FD_of_all_spatial_jets_including_both_material_endpoints')
def check(d,q):
    v=.015*np.sin(np.arange(len(q))*.713+.11);out=0.;h=.00002
    for j in (0,d.angles//4,d.angles//2):
        ix=np.unique(np.r_[d.hot,np.linspace(0,d.n-1,30,dtype=int)]);z=d.columns(ix,j)@v
        p=d.value(d.parts(q+h*v),ix,j,False);m=d.value(d.parts(q-h*v),ix,j,False)
        out=max(out,float(np.max(abs((p-m)/(2*h)-z)/np.maximum(.01,abs(z)))))
    return out


def main(ori,child,screw,disk,last,returned,out):
    out.mkdir(parents=True,exist_ok=True);arr={};st=dict(complete=False,material=ID,space_parent=19,source=46507589884,
        updates=[],rounds=[],continuous_reach_verified=False,strict_delta_E_verified=False,all_time_metric_verified=False)
    def save():
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values());st['science']=SCIENCE
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'state.tmp.npz';np.savez_compressed(f,**arr);f.replace(out/'shoulder-spacetime.npz')
    try:
        old=json.loads(next(last.rglob('summary.json')).read_text());r=json.loads(next(returned.rglob('summary.json')).read_text())
        if r['parent_run']!=46493814983 or r['updates'] or not r['complete'] or old['updates'] or old['material']!=ID:
            raise ValueError('time-dependent zero-update parent and actual spatial C19 body are both required')
        st['parent_decisions']=[dict(reason=v.get('stop'),signed=v.get('signed'),alignment_check=v.get('alignment_derivative'),
                                      previews=len(v.get('previews',[])),full_trials=len(v.get('replays',[]))) for v in r['rounds']]
        w,_,_,_,_=current(ori,child,screw,disk,Meridian());D0,pair,stored=old_chord(w,old)
        st['diameter_recovery']=dict(previous=stored,recovered=D0,labels=pair)
        history=r['held_out'];p=history['worst_ordered_pair'];contact=(p['source_label'],p['target_label'],int(p['sign']))
        centres=[history['worst_physical_curvature'],contact[0],contact[1],old['held_out']['eta_site'],old['held_out']['curvature_site']]
        for z in sorted(r['held_out_phases'],key=lambda a:-a['eta'])[:4]:centres.append(z['metric_point'])
        centres=list(dict.fromkeys(tuple(z) for z in centres))
        near=[]
        for k,t,p0 in centres:
            if k in ('upper','lower','tube'):
                near.extend([[k,t+s,p0+a] for s,a in ((-.003,0),(.003,0),(0,-.025),(0,.025)) if
                             (0<t+s<(6.5 if k=='tube' else 1))])
        hot=list(dict.fromkeys(tuple(z) for z in [*centres,*near,*pair]))
        data=source(w,49,64,.413,hot);origin=np.array([0.,0.,1.24])
        spec=measured('C19_select_independent_curvature_directions_on_the_actual_material_rings')(atoms)(*data,centres)
        def grid(data,k):
            d=Repair(data,k,spec,origin);d.hot=np.array([site(d.names,d.material,z) for z in hot])
            d.oldpair=[site(d.names,d.material,z) for z in pair];d.old_d=stored;d.spec=spec
            found=np.linalg.norm(d.Y[d.oldpair[0],0]-d.Y[d.oldpair[1],0])
            d.located=abs(D0-stored)<1e-9 and abs(found-D0)<1e-9
            d.contact=[(site(d.names,d.material,contact[0]),site(d.names,d.material,contact[1]),contact[2])]
            return d
        a=grid(data,64);b=grid(source(w,74,120,.785,hot),120);work=[a,b];steps=[8,24]
        q=np.zeros(a.count);st['specifications']=spec;st['material_sites']=hot;st['origin']=origin
        arr['coefficients']=q;save()
        before=[observe(d,q,t,True) for d,t in zip(work,steps,strict=True)]
        st['before']=[small(v) for v in before];save()
        for it in range(3):
            err=max(check(d,q) for d in work);trace=dict(fd=err,proposals=[],full=[]);st['rounds'].append(trace)
            if not np.isfinite(err) or err>8e-6:trace['stop']='unresolved physical field derivative';break
            proposals=solve(work,q,before);best=None
            for direction,meta in proposals:
                scan=[]
                for h in (1.,.5,.20,.06,.018):
                    v=q+h*direction
                    try:g=observe(a,v,8,False)
                    except (np.linalg.LinAlgError,ArithmeticError,ValueError) as e:
                        trace['proposals'].append(dict(parameters=meta,h=h,error=str(e)));continue
                    g=small(g);trace['proposals'].append(dict(parameters=meta,h=h,result=g))
                    if g['eta']<=before[0]['eta']+.003 and g['curvature']<=max(1.,before[0]['curvature']+.0002):
                        scan.append((g['eta']+2.5*max(0.,g['curvature']-.996),h,v))
                for _,h,v in sorted(scan,key=lambda x:x[0])[:2]:
                    trial=[observe(d,v,t,True) for d,t in zip(work,steps,strict=True)]
                    trace['full'].append(dict(parameters=meta,h=h,results=[small(z) for z in trial]))
                    if all(improvement(o,n) for o,n in zip(before,trial,strict=True)):
                        cost=max(objective(g) for g in trial)
                        if best is None or cost<best[0]:best=(cost,meta,h,v,trial)
                    save()
            if best is None:trace['stop']='no finite minimax trial improved the two full geometric comparisons';break
            _,meta,h,q,before=best;arr['coefficients']=q
            st['updates'].append(dict(spatial=True,map=False,parameters=meta,h=h,observed=[small(v) for v in before]));save()
        held=grid(source(w,86,136,.387,hot),136)
        st['held_out']=small(observe(held,q,17,True));st['final']=[small(v) for v in before];st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','parent_decisions','diameter_recovery','updates','held_out','exclusive_scientific_ns')},default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('initial','thirteen','screw','disk','last','returned','output'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.initial,a.thirteen,a.screw,a.disk,a.last,a.returned,a.output)
