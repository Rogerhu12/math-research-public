"""Use a returned B0 trajectory to fit an integrable material gradient and the three-dimensional positions of its rotating sections."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import receive,carried,section_reader
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,merit,compact,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)
from r940b_three_noncommuting_spatial_rates_and_the_exact_primitive_of_the_closed_ring_frame import ThreeAxis,section_axes
from r940b_common_gradient_cones_for_one_full_material_bend_coordinate import cone_offer
from r940b_physical_axis_and_rate_steps_for_three_rotating_sections import fit_rates
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import fit_two
from r940b_physical_curvature_and_contact_jet_updates_with_free_terminal_tangents import offers


def main(donor,energy,joint,large,beam,out):
    out.mkdir(parents=True,exist_ok=True);coords={};timer={}
    st=dict(complete=False,source_run=46596933758,new_physical=0,new_material=0,qualified=False,
            continuous_Gram_verified=False,continuous_reach_verified=False,designs=[],full_physical_trials=[])
    @checkpoint_io
    def save():
        frame=STACK[-1] if STACK else None
        open_ns=max(0,perf_counter_ns()-timer['begin']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+open_ns;st['science']=SCIENCE
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        tmp=out/'body.tmp.npz';np.savez_compressed(tmp,**coords);tmp.replace(out/'common-three-rate-bending-fields.npz')
    @measured('R940B0_global_noncommuting_physical_section_and_integrable_material_coordinate_recovery')
    def compute():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,bb,parent,other=receive(donor,energy,joint,large,beam)
        tags,pairs=carried(bb);pair=[key(v) for v in bb['two_material_points']]
        tags.update(pair);tags.update(parent.src.labels);w=lb['native_large_swing_witnesses']
        for record in w:tags.update(key(v) for v in record['source_material'])
        # Both old and new extremal physical pairs survive independently of each grid offset.
        gs=[Labels(shell,f,rule,sorted(tags),sorted(pairs),w,budget) for rule,budget in
            (((43,61,.251),950),((60,89,.613),1550),((86,124,.342),None))]
        for g in gs:g.large_pairs=[tuple(g.index[v] for v in pair)]
        g,check,held=gs;ia,ib=g.large_pairs[0]
        hull=[(u,ConvexHull(u.Y[:,0]).vertices) for u in gs]
        hull_labels=[label(u,int(i)) for u,ii in hull for i in ii]
        Dnew,pair_index=diameter(np.vstack([u.Y[ii,0] for u,ii in hull]))
        st['new_rule_diameter_witness']=dict(D=Dnew,labels=[hull_labels[i] for i in pair_index])
        D=max(bb['sampled_D'],float(Dnew));st['sampled_D']=D
        clocks=((.18,.39,.58,.79,1.),(.11,.28,.48,.68,.88,1.),tuple(np.linspace(0.,1.,17)))
        p=g.sphere[[ia,ib],0].copy();a=g.Y[[ia,ib],0].copy();x=parent(g,1.)[[ia,ib],0].copy()
        xg=np.stack((a,x));d0=float(np.linalg.norm(a[1]-a[0]));d=float(np.linalg.norm(x[1]-x[0]))
        goal=min(float(bb['restored_actual_large_chord']),d0-.602*D)
        st.update(previous_science_ns=bb['exclusive_scientific_ns'],previous_selected=bb.get('accepted'),
            previous_exploratory=bb.get('measured_large_recovery'),previous_conditional_D=bb['conditional_initial_full_diameter'],
            labels_in_every_rule=sorted(tags),ordered_contacts=sorted(pairs),two_material_points=pair,
            sampled_initial_chord=d0,returned_terminal_chord=d,requested_endpoint_length_for_large_trial=goal)
        def view(u,ts,loc):
            return [reading(u,loc(u,float(t)),D,float(t)) for t in ts]
        st['previous_design_rows_from_received_report']=[dict(index=z['index'],unresolved=z.get('unresolved'),
            finite=z.get('observations',{}).get('union')) for z in bb['designs']]
        base=[view(u,t,parent) for u,t in zip(gs,clocks,strict=True)]
        st['actual_parent']=[compact(r,D) for r in base];save()
        def pose(u,t,op,co):
            return op.apply(parent(u,t),u.sphere,t,co) if op is not None else parent(u,t)
        rows=base[0]
        peak=[g.index[key(v[k])] for v in rows for k in ('metric_label','curvature_label')]
        contact=[g.index[key(v[k])] for r in rows for v in r['all_eight_ordered_and_signed_contact_extrema'] for k in ('source','target')]
        ids=np.unique(np.r_[np.linspace(0,g.n-1,285,dtype=int),peak,contact,[ia,ib]]).astype(int)
        S=g.sphere[ids];h=g.h[ids];ph=[(t,parent(g,t)[ids]) for t in clocks[0]]
        axes,section=section_axes(section_reader(shell,f,parent,parent.src.labels),p,x)
        st['measured_polygon_area_vectors']=section;save()
        choices=[(-1,None,None,base[0],combined(base[0],D))]
        for i,(ax,rates) in enumerate(axes):
            # The contracted chord is inferred from labelled endpoints. Smaller
            # turns on the same physical path remain available to the metric solve.
            for j,mix in enumerate((1.,.55,.16)):
                index=3*i+j;rec=dict(index=index,range_fraction=mix);st['designs'].append(rec)
                try:
                    target=d+mix*(goal-d);op=ThreeAxis(p,xg,pair,target,.06+.015*(i%2),4,ax,rates)
                    count=op.material_field(S)[1].shape[-1]
                    tests=[('zero',np.zeros(count))]
                    histories=[]
                    for policy in ('nearest','reflected'):
                        c,trace=op.fit(S,ph,h,D,np.zeros(count),policy,2);tests.append((policy,c))
                        histories.append(dict(policy=policy,slope_fit=trace))
                        q,cr=cone_offer(op,S,ph,h,D,c,.875,policy=='reflected')
                        histories[-1]['common_cone']=cr
                        if q is not None:tests.append((policy+'_common_cone',q))
                    small=[]
                    for name,c in tests:
                        yy=[op.apply(y,S,t,c) for t,y in ph]
                        from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
                        r=[spectra(y,h)[:2] for y in yy]
                        metric=max(float(np.max(abs(e))) for e,k in r)
                        cur=max(float(.1*D*np.max(abs(k))) for e,k in r)
                        small.append((metric+3*max(0.,cur-1.),name,c,metric,cur))
                    _,name,co,_,_=min(small,key=lambda v:v[0])
                    new=view(g,clocks[0],lambda u,t:pose(u,t,op,co));tot=combined(new,D)
                    rec.update(description=op.description(),histories=histories,
                               actual_screen=[(v[1],v[3],v[4]) for v in small],chosen_start=name,
                               co=co,train=compact(new,D));choices.append((index,op,co,new,tot))
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as err:rec['unresolved']=str(err)
                save()
        def zero_or_new(u,t,index,op,co):
            return other(u,t) if index==-2 else pose(u,t,op,co)
        bent=[q for q in choices if q[0]>=0]
        if bent:
            close=min(bent,key=lambda q:merit(q[-1],D))
            far_bent=[q for q in bent if q[-1]['material_lower_over_sampled_D']>=.3]
            outer=min(far_bent,key=lambda q:merit(q[-1],D)) if far_bent else max(bent,key=lambda q:q[-1]['material_lower_over_sampled_D'])
            locidx={int(i):k for k,i in enumerate(ids)}
            sourced=set(g.carry)
            for row in rows:
                for ww in row['all_eight_ordered_and_signed_contact_extrema']:
                    sourced.add((g.index[key(ww['source'])],g.index[key(ww['target'])],int(ww['sign'])))
            contacts=np.asarray([(locidx[a],locidx[b],sg) for a,b,sg in sorted(sourced) if a in locidx and b in locidx and a!=b],int).reshape(-1,3)
            for num,op,co,_,_ in {z[0]:z for z in (close,outer)}.values():
                idx=100+num;rec=dict(index=idx,initial_index=num);st['designs'].append(rec)
                try:
                    revised,history=fit_rates(op,co,p,xg,ph,S,h,D,contacts,g.orientation[ids])
                    q,hh=revised.fit(S,ph,h,D,co,'nearest',1)
                    new=view(g,clocks[0],lambda u,t:pose(u,t,revised,q));total=combined(new,D)
                    rec.update(description=revised.description(),co=q,train=compact(new,D),physical_rate_steps=history,
                               integrable_coordinate_recovery=hh,selected_original_signed_pairs=len(contacts))
                    choices.append((idx,revised,q,new,total))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    rec['unresolved']=str(err)
                save()
            varied=[q for q in choices if q[0]>=0]
            bmin=min(varied,key=lambda q:merit(q[-1],D));wide=[q for q in varied if q[-1]['material_lower_over_sampled_D']>=.3]
            bwide=min(wide,key=lambda q:merit(q[-1],D)) if wide else max(varied,key=lambda q:q[-1]['material_lower_over_sampled_D'])
            for num,op,co,_,_ in {v[0]:v for v in (bmin,bwide)}.values():
                for side in (0,1):
                    idx=300+2*num+side;rec=dict(index=idx,first_frame_index=num);st['designs'].append(rec)
                    try:
                        axis=op.e+.28*op.axes[1] if not side else op.axes[2]+.55*op.e
                        pitch=(.13 if not side else -.19)*D
                        two,q,info=fit_two(op,co,x,ph,S,h,D,contacts,g.orientation[ids],axis,pitch)
                        new=view(g,clocks[0],lambda u,t:pose(u,t,two,q));total=combined(new,D)
                        rec.update(description=two.description(),co=q,train=compact(new,D),joint_material_and_spatial_response=info)
                        choices.append((idx,two,q,new,total))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:rec['unresolved']=str(err)
                    save()
        if other is not None:
            qr=view(g,clocks[0],other);choices.append((-2,None,None,qr,combined(qr,D)))
        far=[z for z in choices if z[-1]['material_lower_over_sampled_D']>=.3]
        best=min(choices,key=lambda v:merit(v[-1],D));large_choice=min(far,key=lambda v:merit(v[-1],D)) if far else max(choices,key=lambda v:v[-1]['material_lower_over_sampled_D'])
        finalists={q[0]:q for q in (choices[0],best,large_choice)}
        two=[q for q in choices if q[0]>=300]
        if two:
            better=min(two,key=lambda q:merit(q[-1],D));finalists[better[0]]=better
        st['separate_spatial_direction_candidates']=sorted(finalists)
        outcomes=[]
        for index,op,co,train,_ in finalists.values():
            def fixed(u,t):return zero_or_new(u,t,index,op,co)
            valid=base[1] if index==-1 else view(check,clocks[1],fixed)
            updates=[];hist=dict(index=index,iterations=[]);st['full_physical_trials'].append(hist)
            def loc(u,t):
                y=fixed(u,t)
                for step,gain in updates:y=y+gain*step.value(u,t)
                return y
            for it in range(2):
                ref=merit(combined(train+valid,D),D)
                # A wholly free restoration and a separately locked endpoint variant are both evaluated.
                fields,meta=offers(g,[(t,loc(g,t)) for t in clocks[0]],train,D,p)
                rr=dict(model=meta,trial=[]);hist['iterations'].append(rr)
                selected=None
                for num,(field,info) in enumerate(fields):
                    for gain in (.19,.55,1.):
                        prop=lambda u,t:loc(u,t)+gain*field.value(u,t)
                        q=view(g,clocks[0],prop);r=combined(q,D);tr=dict(field=num,gain=gain,training=r);rr['trial'].append(tr)
                        if merit(r,D)>ref+.015:continue
                        v=view(check,clocks[1],prop);z=combined(q+v,D);tr['both']=z;score=merit(z,D)
                        if score<ref-1.e-9 and (selected is None or score<selected[0]):selected=(score,field,gain,info,q,v)
                if selected is None:save();break
                _,field,gain,info,train,valid=selected;updates.append((field,gain));tag=f'{index}_{it}'
                for name,arr in [('sites',field.sites),('times',field.times),('coeff',field.coeff),('anchors',field.locks)]:
                    coords[name+'_'+tag]=arr
                rr['chosen']=dict(info,gain=gain);save()
            fine=base[2] if index==-1 and not updates else view(held,clocks[2],loc)
            total=combined(train+valid+fine,D)
            hist.update(updates=len(updates),fine=compact(fine,D),full=total)
            outcomes.append((index,len(updates),total));save()
        baseline=combined(sum(base,[]),D)
        options=[q for q in outcomes if q[2]['curvature']<=max(1.,baseline['curvature'])+1e-8
                 and q[2]['ball']<=max(3e-8,baseline['ball'])+1e-10 and merit(q[2],D)<merit(baseline,D)-1e-9]
        if options:
            index,n,z=min(options,key=lambda q:merit(q[2],D))
            st.update(new_physical=1,accepted=dict(index=index,intermediate_spatial_updates=n,full=z))
        big=[q for q in outcomes if q[2]['material_lower_over_sampled_D']>=.3]
        if big:st['exploratory_large_result']=min(big,key=lambda q:merit(q[2],D))
        st.update(complete=True,initial_physical_trajectory=baseline,sampled_clocks=clocks)
    try:compute()
    except Exception as err:st['error']=type(err).__name__+': '+str(err);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('complete','error','new_physical','accepted','exploratory_large_result',
            'initial_physical_trajectory','previous_design_rows_from_received_report','exclusive_scientific_ns')},separators=(',',':'),default=listify),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('donor','energy','joint','large','beam','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();main(a.donor,a.energy,a.joint,a.large,a.beam,a.out)
