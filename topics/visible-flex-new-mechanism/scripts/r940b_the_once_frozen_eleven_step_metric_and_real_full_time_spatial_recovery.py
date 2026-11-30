"""Compare two distinct metric inputs starting from the actual B11 body; evolve the once-frozen source in time."""
import argparse,json
from pathlib import Path
import time
import numpy as np

from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import (
    actual,Fields,Samples,MATERIAL,ID)
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import latitude,read,merit,better
from r940b_true_phase_dependent_material_alignment_and_metric_spatial_directions import Model,solve
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import frozen
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('B11_reproduce_the_actual_held_out_physical_peak_of_the_saved_source_before_defining_g')
def identity(w,parent):
    old=parent['held_out'];k,t,p=old['eta_site'];v=np.array([t]);a=np.array([p])
    Y=w.six(k,v,a);T=Y[:,1:3]/np.sqrt(frozen(v,a,k))[:,:,None];eta=float(np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1.)))
    if abs(eta-old['eta'])>2e-8:raise ArithmeticError('physical B11 reconstruction does not reproduce its saved actual peak')
    return dict(patch=k,t=t,angle=p,observed=eta,source=old['eta'])


def concise(obs):
    return {k:v for k,v in obs.items() if k not in ('phases','alignment')}


def summarize(st):
    ret=dict(complete=st['complete'],error=st.get('error'),exclusive_scientific_ns=st['exclusive_scientific_ns'],branches={})
    for name,z in st.get('branches',{}).items():
        ret['branches'][name]=dict(updates=z['updates'],initial=concise(z['initial']) if 'initial' in z else None,
                                  last=concise(z['held_out']) if 'held_out' in z else None,stop=z.get('stop'))
    if 'latitude_diagnostic' in st:ret['largest_actual_F0_pair']=st['latitude_diagnostic']['largest_pair_generalized_eigenvalue']
    return ret


@measured('B11_direct_finite_spatial_fit_preview_against_all_three_Gram_entries_and_both_curvatures')
def previews(d,co,new,offers,current):
    rows=[];rank=[]
    for j,(delta,system,h) in enumerate(offers):
        try:s=read(d,co+delta,new,8,geometry=False,alignment=False)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:rows.append(dict(index=j,error=str(exc)));continue
        rows.append(dict(index=j,system=system,gain=h,maximum=s['eta'],curvature=s['curvature_ratio']))
        if s['eta']<=current['eta']+.006 and s['curvature_ratio']<=max(1.006,current['curvature_ratio']+.006):
            rank.append((s['eta']+.35*max(0.,s['curvature_ratio']-.99),j))
    order=[]
    for _,j in sorted(rank):
        if j not in order:order.append(j)
        if len(order)==5:break
    for sys in {t[1] for t in offers}:
        j=next((j for _,j in sorted(rank) if offers[j][1]==sys),None)
        if j is not None and j not in order:order.append(j)
    return rows,order


def main(src,out):
    out.mkdir(parents=True,exist_ok=True);arr={}
    st=dict(complete=False,source_run=46483652941,prior_material=MATERIAL,once_frozen_material=ID,branches={},
            continuous_metric_verified=False,continuous_reach_verified=False,rigid_quotient_lower_verified=False)
    started=time.monotonic()
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'summary.partial';p.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        q=out/'fields.partial.npz';np.savez_compressed(q,**arr);q.replace(out/'r940b-eleven-source-two-distinct-materials-and-spatial-time-fields.npz')
    try:
        w,h=actual(src);st['true_donor_replay']=identity(w,h);st['prior_physical_count']=11;st['prior_chart_count']=3
        st['prior_exclusive_scientific_ns']=h['exclusive_scientific_ns'];save()
        basis=Fields();train=Samples(w,basis,22,40,.367);check=Samples(w,basis,38,72,.541)
        st['latitude_diagnostic']=latitude(check);save()
        states={}
        for name,new in (('once_frozen_F0',True),('original_B',False)):
            co=np.zeros((basis.count*(3 if new else 1),3))
            tr=read(train,co,new,8,peak_data=True);val=read(check,co,new,12)
            st['branches'][name]=dict(input=ID if new else MATERIAL,initial=val,updates=[],rounds=[])
            states[name]=(new,co,tr,val);arr[name+'_coefficients']=co;save()
        for it in range(3):
            for name in ('once_frozen_F0','original_B'):
                r=st['branches'][name]
                if r.get('stop'):continue
                new,co,tr,val=states[name]
                if it and time.monotonic()-started>4140:r['stop']='retained before another full spatial solve';continue
                M=Model(train,co,new,tr);offers,diag=solve(M);rec=dict(model=diag);r['rounds'].append(rec);save()
                rec['previews'],order=previews(train,co,new,offers,tr);rec['trials']=[];winner=None;save()
                for j in order:
                    delta,sys,gain=offers[j];candidate=co+delta
                    try:
                        tr1=read(train,candidate,new,8,peak_data=True)
                        if not better(tr,tr1):continue
                        val1=read(check,candidate,new,12)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        rec['trials'].append(dict(index=j,error=str(exc)));continue
                    rec['trials'].append(dict(index=j,system=sys,gain=gain,work=concise(tr1),direct=concise(val1)))
                    if better(val,val1) and (winner is None or merit(val1)<winner[0]):
                        winner=(merit(val1),j,candidate,tr1,val1)
                if winner is None:r['stop']='no true spatial candidate passed both material-aligned phase and rolling comparisons';save();continue
                _,j,co,tr,val=winner;delta,sys,gain=offers[j];states[name]=(new,co,tr,val)
                arr[name+'_accepted_'+str(it)]=delta;arr[name+'_coefficients']=co
                r['updates'].append(dict(spatial=True,pure_map=False,phase_zero_fixed=new,system=sys,gain=gain,
                                         replay=concise(val)));save()
        final=Samples(w,basis,59,104,.681)
        for name,(new,co,tr,val) in states.items():
            r=st['branches'][name];r['final']=val;r['held_out']=read(final,co,new,26);save()
        st['held_out_angular_comparison']=latitude(final);st['complete']=True
    except Exception as ex:st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps(summarize(st),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();main(args.source,args.out)
