"""Improve the fixed C metric, material displacement and original curvature contacts using complete time-dependent spatial fields."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source,supports,Grid,SpatialModel
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import read
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import pose
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def observe(g,q,k,hot=False,geom=True):
    r=read(g,q,False,k,geometry=geom,alignment=geom,peak_data=hot)
    r['target']=ID
    return r


def small(r):
    a={k:v for k,v in r.items() if k not in ('phases','alignment')}
    a['worst_metric_phase']=max(r['phases'],key=lambda s:s['eta'])['turn']
    a['worst_physical_curvature']=max(r['phases'],key=lambda s:s['curvature_ratio'])['curvature_point']
    if 'alignment' in r:
        a['finite_label_upper_maximum_over_phases']=max((z.get('finite_rigid_upper',0.) for z in r['phases']))
        a['worst_ordered_pair']=max((dict(turn=z['turn'],**o) for z in r['phases'] for o in z['ordered_pairs']),key=lambda q:q['defect'])
    return a


def hot_data(parent,prior):
    rr=[*prior['initial']['rows'],*prior['final'],prior['held_out'],*parent['final'],parent['held_out']]
    use={}
    for k in ('curvature_site','eta_site'):
        sortby='max_principal' if k=='curvature_site' else 'eta'
        for r in sorted(rr,key=lambda z:-z[sortby])[:10]:
            nm,t,p=r[k];use[nm,float(t),float(p)]=None
    return list(use)


@measured('R940C19_verify_both_orthogonal_components_and_both_end_derivatives_against_actual_displaced_points')
def displacement_check(model):
    obs=model.obs;a=obs['alignment'];d=model.d;j=a['step']
    delta=.001*np.sin(.351*np.arange(model.ncol)+.51)
    jac=np.asarray(model.Am@delta).ravel();q=delta.reshape(3,-1).T
    h=2.e-5;vals=[];f=np.array(obs['diameter_pair'])
    for s in (-h,h):
        co=model.co+s*q;parts=d.parts(co);z0=d.value(parts,f,0,False)[:,0];D=np.linalg.norm(z0[1]-z0[0])
        row=[]
        for t in a['components']:
            ids=t['indices'];o=a['source_rows'][ids];end=a['sample_rows'][ids]
            X=d.value(parts,o,0,False)[:,0];Y=d.value(parts,end,j,False)[:,0]
            v=pose(X,Y,t['weights'],int(t['parity']))[0]
            row.append(np.sqrt(max(0.,v))/D)
        vals.append(np.asarray(row))
    return dict(physical_both_components=np.max(abs((vals[1]-vals[0])/(2*h)-jac)),
                analytic=jac,finite=(vals[1]-vals[0])/(2*h))


def value(q):return q['eta']+1.8*max(0.,q['curvature_ratio']-.992)+2.2*max(0.,.301-q['material_ratio'])+7*max(0.,q['ball_defect'])


def progress(a,b):
    if not np.isfinite([b[k] for k in ('eta','curvature_ratio','ball_defect','material_ratio')]).all():return False
    if b['ball_defect']>max(3e-8,a['ball_defect']+1e-9):return False
    if b['curvature_ratio']>max(1.,a['curvature_ratio']+.00005):return False
    if a['material_ratio']>=.3 and b['material_ratio']<.3:return False
    return b['eta']<=a['eta']+.008 and value(b)<value(a)-1.e-5


@measured('R940C19_joint_physical_all_phase_metric_and_signed_curvature_spatial_systems')
def directions(model):
    ret=[]
    for k,args in enumerate(((2,2.,.45,.006,.001),(4,5.,1.3,.015,.0013),
        (6,1.2,4.,.008,.001),(4,3.8,7.,.01,.002),(8,12.,.7,.012,.001))):
        u,info=model.directions(*args)
        ret.append((u,info))
    return ret


def main(ori,child,screw,disk,last,out):
    out.mkdir(parents=True,exist_ok=True);st=dict(complete=False,parent_run=46493814983,material=ID,updates=[],
        continuum_metric_verified=False,continuum_reach_verified=False,strict_delta_E_verified=False)
    arrays={}
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'summary.part';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'coefficients.part.npz';np.savez_compressed(p,**arrays);p.replace(out/'whole-phase-C19-cartesian-fields.npz')
    try:
        p=next(last.rglob('r940c-complete-cartesian-disk-and-material-eliminated-spatial-field.npz'))
        old=json.loads(p.with_name('summary.json').read_text())
        if not old['complete'] or old['updates'] or old['parent']['space']!=19 or old['material']!=ID:raise ValueError('unexpected C19 physical parent')
        w,_,pr,_,_=current(ori,child,screw,disk,Meridian());hot=hot_data(pr,old)
        st['preserved_source_peak_labels']=hot
        tr=source(w,24,40,.321,hot);bank=measured('C19_physical_support_centres_and_curvature_directions')(supports)(tr[0],tr[2],tr[3],tr[1])
        gs=[Grid(tr,40,bank),Grid(source(w,47,80,.543,hot),80,bank)]
        arrays.update(centres=bank[0],radii=bank[1],tangent_directions=bank[2],origin=bank[3])
        q=np.zeros((3*gs[0].count,3))
        work=observe(gs[0],q,8,True);test=observe(gs[1],q,16)
        st['initial']=dict(work=small(work),independent=small(test),old=old['held_out'],legacy_aligned=old['geometry']['material_ratio'])
        st['rounds']=[];save()
        for i in range(3):
            m=SpatialModel(gs[0],q,False,work);s=m.signed();a=displacement_check(m);rec=dict(signed=s,alignment_derivative=a,previews=[],replays=[])
            st['rounds'].append(rec)
            if not np.isfinite(list(s.values())).all() or max(s.values())>.001 or not np.isfinite(a['physical_both_components']) or a['physical_both_components']>2.e-4:
                rec['stop']='signed physical derivatives unresolved';save();break
            dt=directions(m);rec['models']=[k for _,k in dt];offers=[]
            for j,(u,_) in enumerate(dt):
                order=[]
                for h in (.003,.010,.035,.09,.24,.55,1.):
                    try:vv=observe(gs[0],q+h*u,8,geom=False)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:rec['previews'].append(dict(system=j,h=h,error=str(exc)));continue
                    vv=small(vv);rec['previews'].append(dict(system=j,h=h,observed=vv))
                    if vv['eta']<=work['eta']+.012 and vv['curvature_ratio']<=max(1.005,work['curvature_ratio']+.006):
                        order.append((vv['eta']+2*max(0.,vv['curvature_ratio']-.992),h))
                for _,h in sorted(order)[:3]:offers.append((j,h,q+h*u))
            win=None
            for j,h,trial in offers:
                row=dict(system=j,gain=h);rec['replays'].append(row)
                try:
                    v=observe(gs[0],trial,8,True);row['work']=small(v)
                    if not progress(work,v):continue
                    b=observe(gs[1],trial,16);row['direct']=small(b)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:row['error']=str(exc);continue
                if progress(test,b) and (win is None or value(b)<win[0]):win=(value(b),j,h,trial,v,b)
            if win is None:rec['stop']='no candidate improved the material-aligned physical comparisons on both rules';save();break
            _,j,h,q,work,test=win
            arrays['coefficients']=q;st['updates'].append(dict(spatial=True,pure_map=False,common_changes_F0=True,system=j,gain=h,actual=small(test)));save()
        final=Grid(source(w,74,120,.785,hot),120,bank);held=observe(final,q,24)
        st['held_out']=small(held);st['held_out_phases']=held['phases'];st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','updates','held_out','exclusive_scientific_ns')},
                               default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('initial','thirteen','screw','disk','last','output'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.initial,a.thirteen,a.screw,a.disk,a.last,a.output)
