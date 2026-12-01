"""Apply a large periodic ambient chord change and 180 unconstrained spatial controls to the returned C body."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import (
    ID,receive_final,Received,Rule,old_native,old_witnesses,inspect_rule)
from r940c_measured_closed_ring_requests_for_a_periodic_bend_and_a_common_spatial_field import (
    pooled,settings,specification,reconstruct,training,reference_measure,preview)
from r940c_full_physical_two_jet_cuts_and_balanced_loads_on_both_material_endpoints import directions
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    listify,measured,SCIENCE,STACK,score,useful,keeps_earned)

TRAIN=(40,64,.321,8)
CHECK=(73,96,.427,12)
FINE=(113,160,.717,20)
HELD=(147,224,.563,28)


def same_initial(model,q):
    return q is None or not model.initial_free or not np.any(q[:20])


def assessed(readers,received,old,op,model,q):
    D,dp,x=pooled(readers,op,model,q,same_initial(model,q))
    oldrows=old_witnesses(received,op,model,q,D,old)
    reports=[inspect_rule(r,op,model,q,D,a) for r,a in zip(readers,x,strict=True)]
    return dict(union=reference_measure(reports,oldrows,D),pooled_diameter_labels=dp,
                original_peak_neighborhood_centres=oldrows,grid_rows=reports)


def qualified_sample(trial,parent):
    r=trial['union'];b=parent['union']
    return (useful(r,b) and keeps_earned(r,b)
            and all(keeps_earned(x,y) for x,y in zip(trial['grid_rows'],parent['grid_rows'],strict=True)))


def main(donor,out):
    out.mkdir(parents=True,exist_ok=True)
    st,arrays=receive_final(donor)
    state=dict(fixed_metric=ID,parent_run=46625469817,physical_parent_count=24+len(st['updates']),
               preceding_global_material_winding=st['chosen_material_winding'],
               original_eight_physical_rules=8,train_rule=TRAIN,validation_rules=[CHECK,FINE],independent_rule=HELD,
               complete=False,continuous_fixed_metric_verified=False,positive_unlabelled_rigid_gap_verified=False,
               continuous_reach_or_diameter_certified=False,whole_task_verified=False,models=[],previews=[],decisions=[],accepted=[],wide_actual=None,image_actual=None)
    saved={};timer={};dirty=False
    def checkpoint():
        nonlocal dirty
        t=perf_counter_ns();fr=STACK[-1] if STACK else None
        try:
            extra=max(0,t-timer['begin']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
            state.update(science=SCIENCE,new_exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
            if dirty:
                f=out/'changes.tmp.npz';np.savez_compressed(f,**saved);f.replace(out/'periodic-chord-and-xyz.npz');dirty=False
            f=out/'decision.tmp';f.write_text(json.dumps(state,allow_nan=False,default=listify,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        finally:
            if fr is not None:fr[0]+=perf_counter_ns()-t

    @measured('C_returned_periodic_bend_and_all_Cartesian_spatiotemporal_coefficients_through_real_geometry_and_material_choice')
    def run():
        nonlocal dirty
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        received=Received(st,arrays);old=old_native(received)
        readers=[Rule(received,TRAIN)]
        try:
            m0=readers[0];D,dp,x=pooled(readers,None,None,None,True)
            modes,skipped=settings(m0,D)
            state.update(actual_diameter_labels_from_parent=received.pair,original_diameter_lower=received.pooled,
                         entry_initial_diameter=D,large_bend_families_outside_positive_branch=skipped)
            choices={};previews=[];index=0
            try_errors=(ArithmeticError,np.linalg.LinAlgError,FloatingPointError,ValueError)
            for name,op,model in modes:
                spec=specification(op,model)
                rec,material,dc,sites=training(m0,op,model,D,old,old)
                offers,info=directions(rec,material,dc,D,.30,.055,True,model)
                state['models'].append(dict(name=name,field=spec,measured_model_sites=sites,rows=info))
                branches=[('unadjusted',np.zeros((60,3)))] if op is not None else []
                for tag,q in offers:
                    q=np.asarray(q,float)
                    if not np.isfinite(q).all() or np.linalg.norm(q)==0.:continue
                    if tag=='metric_and_two_curvatures':q=q*min(1.,.11/max(1.e-12,np.max(abs(q))))
                    for gain in (.125,.5,1.):branches.append((tag+'_'+str(gain),q*gain))
                for tag,q in branches:
                    i=index;index+=1
                    try:
                        dd,pair,_=pooled(readers,op,model,q,same_initial(model,q))
                        o=preview(rec,material,q,dd,model)
                        record=dict(index=i,mode=name,step=tag,measure=o,diameter_endpoints=pair)
                        if not np.isfinite([o[k] for k in ('eta','curvature','ball','ratio')]).all():
                            raise ArithmeticError('the new field has an unresolved physical reading')
                        choices[i]=(op,model,q);previews.append((i,o))
                        saved['spatial_'+str(i)]=q;dirty=True
                    except try_errors as err:record=dict(index=i,mode=name,step=tag,error=type(err).__name__+' '+str(err))
                    state['previews'].append(record)
                checkpoint()
            if not previews:raise ArithmeticError('no finite XYZ proposal survived its own native jet evaluation')
            # A geometric recovery, a material-amplitude proposal and the best true-Gram alternative can differ.
            ix=[i for i,_ in sorted(previews,key=lambda p:score(p[1]))[:3]]
            ix.append(min(previews,key=lambda p:(max(0.,p[1]['curvature']-1.)+4.*max(0.,p[1]['ball']),p[1]['eta']))[0])
            ix.append(max(previews,key=lambda p:(min(.3,p[1]['ratio']),-score(p[1])))[0])
            ix.append(max(previews,key=lambda p:(p[1]['image']['floating_Hausdorff_lower'],p[1]['image']['chord']-p[1]['image']['initial_diameter_upper'],-score(p[1])))[0])
            ix=list(dict.fromkeys(ix));state['shortlist']=ix;checkpoint()
            readers.extend((Rule(received,CHECK),Rule(received,FINE)))
            parent=assessed(readers,received,old,None,None,None);state['parent']=parent;checkpoint()
            provisional=[]
            for i in ix:
                op,model,q=choices[i]
                try:
                    z=assessed(readers,received,old,op,model,q);ok=qualified_sample(z,parent)
                    state['decisions'].append(dict(index=i,measurement=z,improves_while_preserving_measured_bounds=ok))
                    if ok:provisional.append((score(z['union']),i))
                except try_errors as err:state['decisions'].append(dict(index=i,error=type(err).__name__+' '+str(err)))
                checkpoint()
            measured={r['index']:r['measurement'] for r in state['decisions'] if 'measurement' in r}
            if measured:
                near=min(provisional)[1] if provisional else None
                large=max(measured,key=lambda i:(min(.3,measured[i]['union']['ratio']),-score(measured[i]['union'])))
                image=max(measured,key=lambda i:(measured[i]['union']['image_lower'],min(.3,measured[i]['union']['ratio']),-score(measured[i]['union'])))
                held=Rule(received,HELD);readers.append(held)
                def held_and_union(o,m,c,prev):
                    d0,pair,initial=pooled(readers,o,m,c,same_initial(m,c))
                    if d0!=prev['union']['D']:
                        return assessed(readers,received,old,o,m,c)
                    hz=inspect_rule(held,o,m,c,d0,initial[-1]);allrows=[*prev['grid_rows'],hz];cr=prev['original_peak_neighborhood_centres']
                    return dict(union=reference_measure(allrows,cr,d0),pooled_diameter_labels=pair,original_peak_neighborhood_centres=cr,grid_rows=allrows)
                p=held_and_union(None,None,None,parent);state['parent_with_independent_rule']=p;checkpoint()
                state['independent_alternatives']=[]
                for i in dict.fromkeys(j for j in (near,large,image) if j is not None):
                    op,model,q=choices[i]
                    z=held_and_union(op,model,q,measured[i]);ok=qualified_sample(z,p)
                    record=dict(index=i,measurement=z,passed_sampled_choice=ok,field=specification(op,model),spatial_array='spatial_'+str(i))
                    state['independent_alternatives'].append(record)
                    if i==near:
                        state['independent']=record
                        if ok:
                            state['accepted']=[dict(index=i,field=record['field'],spatial_array=record['spatial_array'],pure_material=False)]
                            saved['accepted']=q;dirty=True
                    if i==large:state['wide_actual']=record
                    if i==image:state['image_actual']=record
                    checkpoint()
            state['complete']=True
        finally:
            for reader in readers:reader.close()
    try:
        run()
    except Exception as err:state['error']=type(err).__name__+' '+str(err);raise
    finally:
        checkpoint()
        print(json.dumps(dict(complete=state['complete'],accepted=len(state['accepted']),screened=len(state['previews']),
             shortlisted=state.get('shortlist',[]),unions=[(r['index'],r['measurement']['union']) for r in state['decisions'] if 'measurement' in r],
             parent=state.get('parent',{}).get('union'),independent=state.get('independent',{}).get('measurement',{}).get('union'),
             wide=(state.get('wide_actual') or {}).get('measurement',{}).get('union'),
             image=(state.get('image_actual') or {}).get('measurement',{}).get('union'),new_exclusive_scientific_ns=state['new_exclusive_scientific_ns']),default=listify,allow_nan=False))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('donor',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.donor,a.out)
