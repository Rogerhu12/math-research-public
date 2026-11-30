"""Advance the two returned physical B11 paths using full-sphere material and spatial coordinates."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter
from r940b_round_material_boosts_and_latitude_twists_with_actual_displaced_two_jets import Actual,material
from r940b_whole_sphere_trace_free_material_and_joint_spatial_columns_on_the_returned_mean_paths import Coupled,replay,axes
from r940b_center_the_true_whole_sphere_areas_and_fit_a_degree_one_material_rotation import Canonical
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


@measured('B11_current_physical_metric_and_curvature_extrema_in_the_conformal_material_solve')
def peak_ids(g,branches):
    ids=[]
    for br in branches:
        for r in br['final']:
            for src in (r.get('metric_peak'),r.get('curvature_peak'),(r.get('time_envelope_peak') or {}).get('material')):
                if src is None:continue
                k,t,p=src;d=abs(g.material[:,0]-t)+abs(np.angle(np.exp(1j*(g.material[:,1]-p))))
                ids.append(np.argmin(np.where(g.names==k,d,np.inf)))
    return np.array(ids,dtype=int)


def flat(r):return {k:v for k,v in r.items() if k!='phases'}


def main(donor,returned,partial,out):
    out.mkdir(parents=True,exist_ok=True);arr={}
    st=dict(parent=46525836522,fixed_metric=ID,branches=[],complete=False,all_time_same_metric=False,continuous_reach_verified=False,
            material_threshold_verified=False,strict_delta_E=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        q=out/'summary.tmp';q.write_text(json.dumps(st,separators=(',',':'),default=listify,allow_nan=False)+'\n');q.replace(out/'summary.json')
        q=out/'motion.tmp.npz';np.savez_compressed(q,**arr);q.replace(out/'full-material-motion.npz')
    try:
        previous=json.loads(next(partial.rglob('summary.json')).read_text())
        if previous['complete'] or previous['parent']!=46525836522 or previous['error']!='ValueError: lost the true physical meridian inverse':
            raise ValueError('wrong original partial material evaluation')
        st['retained_partial']=dict(run=46528749066,exclusive_scientific_ns=previous['exclusive_scientific_ns'],earlier=previous.get('retained_partial'))
        p=next(returned.rglob('mean-curvature-paths.npz'));old=json.loads(p.with_name('summary.json').read_text())
        if not old['complete'] or old['parent']!=46522027566 or old['fixed_metric']!=ID or len(old['branches'])!=2:
            raise ValueError('wrong closed mean-curvature parent or incomplete physical curves')
        with np.load(p,allow_pickle=False) as d:f={k:d[k] for k in d.files}
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):arr[k]=f[k]
        w,_=actual(donor);sp=Fields();atlas=Actual(w,sp,f)
        gs=[Samples(w,sp,n,k,a) for n,k,a in ((59,104,.681),(69,136,.391),(83,160,.537),(87,176,.245))]
        D=max(old['D'],phase_zero_diameter(gs[-1]));contacts=carried(gs[0],old['original_material_partners'])
        sets=[Atlas(g,f,np.arange(g.n)) for g in gs]
        points=[material(g.names,g.material) for g in gs]
        ids=np.unique(np.r_[np.linspace(0,gs[0].n-1,740,dtype=int),f['fit_indices'][::6],peak_ids(gs[0],old['branches']),
                         [b for _,i,j,_ in contacts for b in (i,j)]])
        fit=Atlas(gs[0],f,ids);problem=Coupled(fit,ids,f,sp);canonical=Canonical(w,sp,f)
        # Exact real seams and the true two-axis Cartesian pole derivatives must agree
        # in the zero-map limit of the same physical evaluator used for every new trial.
        if abs(D-previous['sampled_D'])>1e-11:raise ArithmeticError('changed physical source diameter')
        delta=np.asarray(previous['material_jet_identity'])
        st.update(old_D=old['D'],sampled_D=D,material_jet_identity=delta,original_material_partners=old['original_material_partners'],
                  material_axes=axes(),meridian_bands=atlas.bands)
        if not np.all(np.isfinite(delta)) or max(delta[:3])>4e-5 or max(delta[3:])>1e-3:
            raise ValueError('the same reference label did not recover its physical Cartesian derivatives')
        save()
        for no,b in enumerate(old['branches']):
            key=('accepted_' if b['new_spatial'] else 'origin_')+str(no);original=f[key];arr['origin_'+str(no)]=original
            zero=np.zeros((len(original),len(axes()),6));br=dict(index=no,parent_array=key,mean_field_spatial=b['new_spatial'],
                   new_spatial=0,new_material_maps=0,proposals=[],full=[]);st['branches'].append(br)
            retained=next((r for r in previous['branches'] if r['index']==no),{})
            if retained.get('parent_rules'):
                baseline=retained['parent_rules']
            else:
                baseline=[replay(atlas,aa,pp,original,zero,contacts if j==0 else (),D,9,True) for j,(aa,pp) in
                          enumerate(zip(sets[:3],points[:3],strict=True))]
            br['parent_rules']=[flat(v) for v in baseline];save()
            first=((1.,.2,.05,True),(1.,.85,.06,True),(1.,.4,.06,False),(1.5,.75,.13,False),(2.5,.8,.18,False),(5.,.9,.23,False))
            second=((0.,0,1.),(.09,2,1.),(.34,2,1.),(.18,0,1.60))
            def build(i):
                if i<6:
                    amp,trace,trust,pure=first[i];nn,rr=problem.solve(original,amp,trace,trust,pure)
                    return nn,rr,pure,dict(physical_amplification=amp,trace_weight=trace,trust=trust,pure_material=pure)
                angle,ax,amp=second[i-6];nn=original*amp;pure=amp==1.
                rr,info=canonical.register(problem,nn,angle,np.eye(3)[ax],.24)
                return nn,rr,pure,dict(physical_amplification=amp,pure_material=pure,canonical=info)
            done={x['index']:x for x in retained.get('proposals',[])};pool=[];cache={}
            for i in range(10):
                r=done.get(i)
                if r is None or 'meridian inverse' in r.get('error',''):
                    try:
                        nn,rr,pure,info=build(i);cache[i]=(nn,rr,pure)
                        zz=replay(atlas,fit,problem.P,nn,rr,(),D,5,False)
                        r=dict(index=i,observed=flat(zz),**info)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exp:r=dict(index=i,error=str(exp))
                else:r=r|dict(retained_from_run=46528749066)
                br['proposals'].append(r)
                if 'observed' in r:pool.append((i,r['observed']))
                save()
            choices=[]
            for ceiling in (.015,.045,.13,.4):
                allowed=[v for v in pool if v[1]['eta']<=ceiling and v[1]['curvature']<1.04]
                if allowed:choices.append(max(allowed,key=lambda v:v[1]['lower'])[0])
            if pool:choices.insert(0,min(pool,key=lambda v:v[1]['eta'])[0])
            best=None
            for i in list(dict.fromkeys(choices))[:3]:
                if i in cache:nodes,rates,pure=cache[i]
                else:nodes,rates,pure,_=build(i)
                arr[f'proposal_{no}_{i}_nodes']=nodes;arr[f'proposal_{no}_{i}_rates']=rates;save()
                values=[];valid=True
                for j,(aa,pp) in enumerate(zip(sets[:3],points[:3],strict=True)):
                    try:s=replay(atlas,aa,pp,nodes,rates,contacts if j==0 else (),D,9,True)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        values.append(dict(grid=j,error=type(exc).__name__+': '+str(exc)));valid=False;break
                    values.append(s)
                    o=baseline[j]
                    valid=valid and s['curvature']<=1. and s['ball']<=3.e-8 and (
                        (s['eta']<o['eta']*.97 and s['lower']>=o['lower']*.98) or
                        (s['eta']<=o['eta']*1.05 and s['lower']>o['lower']*1.08))
                    if not valid:break
                br['full'].append(dict(index=i,rules=[flat(v) for v in values],all_three=valid))
                if valid:
                    cost=max(v['eta']/max(.001,o['eta'])-.35*v['lower']/max(.001,o['lower']) for v,o in zip(values,baseline,strict=True))
                    if best is None or cost<best[0]:best=(cost,i,nodes,rates,pure,values)
                save()
            if best is not None:
                _,i,nodes,rates,pure,values=best;br.update(selected=i,new_spatial=int(not pure),new_material_maps=1)
                arr['selected_nodes_'+str(no)]=nodes;arr['selected_maps_'+str(no)]=rates
            else:nodes,rates,values=original,zero,baseline
            br['final']=[flat(v) for v in values]
            held=replay(atlas,sets[-1],points[-1],nodes,rates,(),D,13,True)
            br['held_out']=held;save()
        st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),identity=st.get('material_jet_identity'),
            branches=[{k:v for k,v in b.items() if k in ('index','parent_array','new_spatial','new_material_maps','final','selected')}|
                      {'held_out':flat(b['held_out']) if 'held_out' in b else None} for b in st['branches']],
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for x in ('donor','source','partial','out'):p.add_argument(x,type=Path)
    a=p.parse_args();main(a.donor,a.source,a.partial,a.out)
