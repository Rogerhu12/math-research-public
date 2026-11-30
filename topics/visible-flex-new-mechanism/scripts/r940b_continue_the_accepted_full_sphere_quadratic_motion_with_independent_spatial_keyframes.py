"""Continue the actual nonconstant B11 trajectory with spatially independent keyframes and interval refinement."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import sites
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,Model,observe,subdivide,carried
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


def short(r):return {k:v for k,v in r.items() if k!='phases'}


def valid_num(a):
    return np.isfinite([a['eta'],a['lower'],a['curvature'],a['phase_zero_eta']]).all() and a['phase_zero_eta']<1.e-11


def improves(new,old):
    if not valid_num(new):return False
    v,e=new['lower'],new['eta'];v0,e0=old['lower'],old['eta']
    return ((v>=.985*v0 and e<.994*e0) or (v>1.04*v0 and e<1.01*e0))


def merit(r,b):
    return r['eta']/max(b['eta'],1e-10)-.68*r['lower']/max(b['lower'],1.e-10)


@measured('B11_split_actual_quadratic_parent_without_changing_any_physical_frame')
def restore(old):
    path=next(old.rglob('quadratic-physical-fields.npz'))
    st=json.loads(path.with_name('summary.json').read_text())
    if st['fixed_metric']!=ID or st['source_run']!=46483652941 or st['spatial_accepts']!=1 or not st['complete']:
        raise ValueError('required the adopted nonconstant quadratic physical path')
    with np.load(path,allow_pickle=False) as ar: f={k:ar[k] for k in ar.files}
    extent=float(f['extent']);sign=int(f['sign'])
    if extent!=st['adopted']['extent'] or sign!=st['adopted']['sign']:raise ValueError('parent state identity')
    d1=extent*sign*f['U'];d2=extent**2*f['V']
    nodes,acc=subdivide(np.stack((np.zeros_like(d1),d1+d2)),d2[None])
    tr=next(t['result'] for t in st['finer_trials'] if t.get('mode')==st['adopted']['mode']
            and t.get('a')==extent and t.get('sign')==sign and 'result' in t)
    return f,nodes,acc,tr['actual_phases'][0]['carried_contacts'],st['exclusive_scientific_ns']


@measured('B11_real_keyframe_split_and_joint_spatial_directions_on_the_current_nodes')
def offers(m,nodes,acc):
    logs=[];out=[]
    for growth,bend in ((1.0,.0015),(1.12,.003),(1.6,.0025),(2.4,.007)):
        directions=[np.zeros_like(nodes[0])];diag=[]
        for q in nodes[1:]:
            z,r=m.direction(q,growth,bend);diag.append(r)
            if z is None or r['fd_error']>3e-4:break
            directions.append(z)
        logs.append(dict(growth=growth,bend=bend,directions=diag))
        if len(directions)!=len(nodes):continue
        dn=np.stack(directions)
        # Retain former accelerations, or jointly smooth the new nodal displacements while exactly fixing both ends.
        da=np.zeros_like(acc)
        for j in range(len(acc)):
            dd=[]
            if j:dd.append(dn[j+1]-2*dn[j]+dn[j-1])
            if j+2<len(nodes):dd.append(dn[j+2]-2*dn[j+1]+dn[j])
            if dd:da[j]=np.mean(dd,axis=0)/2
        for gain in (1.,.5,.2):
            for curvature in (0.,1.):
                out.append((dict(growth=growth,bend=bend,gain=gain,acceleration_fraction=curvature),
                            nodes+gain*dn,acc+curvature*gain*da))
    return logs,out


def main(donor,old,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(complete=False,fixed_metric=ID,parent_run=46506474077,source_surface_run=46483652941,
            clock='quintic smoothstep on each interval, zero first and second time derivatives at its ends',
            parent_space_accepts=1,new_space_accepts=0,new_map_accepts=0,rounds=[],
            continuous_metric_verified=False,continuous_spatial_reach_verified=False,continuous_D_bound=False,
            strict_image_noncongruence_verified=False,material_macro_verified=False)
    def save():
        st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values());st['science']=SCIENCE
        f=out/'summary.partial';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'state.partial.npz';np.savez_compressed(f,**arrays);f.replace(out/'keyframes.npz')
    try:
        f,nodes,acc,pairs,prior_ns=restore(old);st['prior_exclusive_ns']=prior_ns
        arrays.update({k:f[k] for k in ('ambient_centres','ambient_widths','coordinate_origin','scale')})
        arrays.update(nodes=nodes,quadratic=acc);save()
        world,_=actual(donor);fields=Fields();g=Samples(world,fields,59,104,.681)
        d=phase_zero_diameter(g)
        if d!=float(f['scale']):raise ValueError('actual phase zero and previous geometry scale differ')
        ids=sites(g,950)
        contacts=carried(g,pairs);ids=np.unique(np.r_[ids,[i for _,i,_,_ in contacts],[j for _,_,j,_ in contacts]])
        a=Atlas(g,f,ids);total=Atlas(g,f,np.arange(g.n));model=Model(a)
        st['sampled_D']=d;st['original_material_partners']=pairs
        for stage in range(2):
            if stage:
                nodes,acc=subdivide(nodes,acc)
                arrays.update(nodes=nodes,quadratic=acc)
            oldc=observe(a,nodes,acc,3,True)
            baseline=observe(total,nodes,acc,5,False,contacts)
            rec=dict(sections=len(acc),before=baseline,selection=[],full=[],accepted=None)
            st['rounds'].append(rec);save()
            rec['model_checks'],pool=offers(model,nodes,acc);rank=[]
            for arg,qn,qa in pool:
                try:r=observe(a,qn,qa,3,True)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    rec['selection'].append(dict(offer=arg,error=str(exc)));continue
                rec['selection'].append(dict(offer=arg,result=short(r)))
                if valid_num(r) and r['curvature']<1.02 and r['lower']>.82*oldc['lower']:
                    rank.append((merit(r,oldc),arg,qn,qa))
            save()
            best=None
            for _,arg,qn,qa in sorted(rank,key=lambda row:row[0])[:4]:
                try:r=observe(total,qn,qa,5,False,contacts)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    rec['full'].append(dict(offer=arg,error=str(exc)));continue
                rec['full'].append(dict(offer=arg,result=r))
                if r['curvature']<=1 and r['ball']<=3.e-8 and improves(r,baseline):
                    cost=merit(r,baseline)
                    if best is None or cost<best[0]:best=(cost,arg,qn,qa,r)
                save()
            if best:
                _,arg,nodes,acc,baseline=best;rec['accepted']=dict(offer=arg,result=short(baseline))
                st['new_space_accepts']+=1
            arrays.update(nodes=nodes,quadratic=acc);st['final_104']=short(baseline);save()
        check=Samples(world,fields,69,136,.391);extra=Atlas(check,f,np.arange(check.n))
        # Initial diameter controls every time. Retain the larger sampled diameter on this new grid.
        extra.D=max(phase_zero_diameter(check),d)
        st['separate_136_angle_D']=extra.D
        st['new_angle_read']=observe(extra,nodes,acc,6)
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:(short(st[k]) if k=='new_angle_read' and k in st else st.get(k))
               for k in ('complete','error','fixed_metric','parent_run','parent_space_accepts','new_space_accepts',
                         'final_104','separate_136_angle_D','new_angle_read','exclusive_scientific_ns')},
              default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('donor',type=Path);p.add_argument('previous',type=Path);p.add_argument('output',type=Path)
    x=p.parse_args();main(x.donor,x.previous,x.output)
