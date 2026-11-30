"""Upper-shoulder recovery and joint whole-cap spatial updates on the retained six-step C body."""
from pathlib import Path
import argparse,json
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID,target
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import material_rule,quality
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple,prepare_fields
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import pocket137
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import (
    SurfaceSpace,fit,end,Shoulder,restore_C_last)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('C_read_new_complete_fixed_metric_labels_and_the_original_bad_shoulder_pair')
def groups():
    a=[material_rule(n,k,s) for n,k,s in ((33,49,.22),(46,83,.31),(59,151,.61),(61,157,.26))]
    y,p=pocket137();a.append([('tube',y,p,target('tube',y,p))])
    v,b=np.meshgrid(np.unique(np.r_[np.linspace(0,1,81),.35,.45]),2*np.pi*np.arange(83)/83,indexing='ij')
    v,b=v.ravel(),b.ravel();a.append([(k,v,b,target(k,v,b)) for k in ('upper','lower')]);return a


def run_space(w,rows,g,grids,state,metadata,save):
    for it,(nr,np_) in enumerate(((16,14),(21,18),(25,22))):
        edge=end();cuts=np.unique(np.r_[np.linspace(0,edge,nr),.21,.51,.83,1.6,2.98,7.84])
        space=SurfaceSpace(cuts,np_)
        fields,report=fit(w,space,[grids[0],grids[1],grids[-1]],g);d=prepare_fields(w,fields,grids)
        rec=dict(targets=report,trials=[]);state['rounds'].append(rec);save();candidates=[]
        old=quality(rows,g);buf=0. if g['finite_pass'] else .01
        for i,u in enumerate(np.eye(len(fields))):
            for step in (1.,.64,.39,.21,.105,.049,.022,-.095):
                co=step*u;rr=d.rows(co);err=max(r['eta'] for r in rr);k=.1*g['D0']*max(r['max_principal'] for r in rr)
                trial=dict(field=i,step=step,eta=err,curvature_using_old_D=k);rec['trials'].append(trial)
                if err<=old['eta']+buf and k<=max(1.,g['curvature_ratio'])+.008:
                    candidates.append((max(0.,k-1)+.40*err,co,rr,trial))
        accept=[]
        for _,co,rr,trial in sorted(candidates,key=lambda x:x[0])[:11]:
            ww=Applied(w,fields,co);gg=observe(ww,rr,69);zz=quality(rr,gg);trial['geometry']=gg
            if g['finite_pass']:eligible=gg['finite_pass'] and zz['eta']<old['eta']-3e-5
            else:eligible=(gg['held_fraction']>=.3 and gg['partner_margin']>=0 and gg['grip_pass'] and
                    (gg['finite_pass'] or zz['geometry_norm']+.40*zz['eta']<old['geometry_norm']+.40*old['eta']-.00012))
            if eligible:accept.append((not gg['finite_pass'],zz['geometry_norm']+.40*zz['eta'],ww,co,rr,gg,trial))
            if accept and not accept[-1][0]:break
        if not accept:rec['exit']='no actual global spatial update cleared all selected requirements';save();break
        _,_,w,co,rows,g,tr=min(accept,key=lambda x:x[:2]);j=str(it)
        metadata['Cglobal_breaks_'+j]=cuts;metadata['Cglobal_count_'+j]=np_
        metadata['Cglobal_shape_'+j]=sum(c*f.co for c,f in zip(co,fields,strict=True))
        state['accepted'].append(dict(kind='full-upper-open-interface-and-whole-sleeve-Cartesian',spatial=True,
            new_material_map=False,field=tr['field'],gain=tr['step'],actual=quality(rows,g)));save()
    return w,rows,g


def main(src,donor,out):
    w,old,arrays=restore_C_last(src,donor);out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,material=ID,parent_run=46433694003,previous_inverse_radius=old['accepted'],
        accepted=[],rounds=[],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'partial';p.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        p.replace(out/'summary.json');np.savez_compressed(out/'r940c-repaired-upper-and-distributed-spatial-state.npz',**arrays)
    try:
        grids=groups();rows=simple(w,grids);g=observe(w,rows,69);z=quality(rows,g)
        if abs(rows[2]['eta']-old['held_out']['eta'])>4e-8:raise ValueError('retained C holdout failed to replay')
        state['initial']=dict(rows=rows,geometry=g);state['upper_trials']=[];save()
        spans=(.45,.85,1.35,2.,2.9,4.2,5.8)
        fields=[Shoulder(w,v) for v in spans];d=prepare_fields(w,fields,grids);options=[]
        for i,u in enumerate(np.eye(len(spans))):
            for gain in (1.,.8,.58,.35,.16):
                co=gain*u;rr=d.rows(co);eta=max(r['eta'] for r in rr);k=g['tau']*max(r['max_principal'] for r in rr)
                item=dict(width=spans[i],gain=gain,eta=eta,ratio_using_old_D=k);state['upper_trials'].append(item)
                if eta<=z['eta']+.024:options.append((max(0.,k-.995)+.12*eta,co,rr,item))
        choices=[]
        for _,co,rr,tr in sorted(options,key=lambda x:x[0])[:15]:
            ww=Applied(w,fields,co);gg=observe(ww,rr,69);v=quality(rr,gg);tr['physical']=gg
            if gg['grip_pass'] and gg['held_fraction']>.3 and gg['partner_margin']>=0 and (
                    gg['finite_pass'] or v['geometry_norm']+.2*v['eta']<z['geometry_norm']+.2*z['eta']-.002):
                choices.append((not gg['finite_pass'],v['geometry_norm']+.2*v['eta'],ww,rr,gg,tr))
        if choices:
            _,_,w,rows,g,tr=min(choices,key=lambda x:x[:2])
            arrays['mixed_shoulder_width']=tr['width'];arrays['mixed_shoulder_gain']=tr['gain']
            state['accepted'].append(dict(kind='true-reference-upper-shoulder-with-wide-physical-join',
                spatial=True,new_material_map=False,width=tr['width'],gain=tr['gain'],actual=quality(rows,g)));save()
        w,rows,g=run_space(w,rows,g,grids,state,arrays,save)
        h=simple(w,[material_rule(67,173,.58)]);last=observe(w,rows+h,81)
        state.update(complete=True,final=rows,held_out=h[0],held_out_geometry=last)
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
            final=state.get('final'),held_out=state.get('held_out'),geometry=state.get('held_out_geometry'),
            exclusive_scientific_ns=state['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('donor',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.source,a.donor,a.out)
