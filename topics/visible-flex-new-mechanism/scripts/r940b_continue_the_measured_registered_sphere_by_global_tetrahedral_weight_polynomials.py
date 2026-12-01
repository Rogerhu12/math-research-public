"""Extend the measured B0 material pose fields by globally smooth polynomial translations with the original fixed metric."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_returned_overlapping_material_chart_positions import read
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import assembly
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights,proposed
from r940b_finite_metric_and_ordered_contact_supports_for_polynomial_spatial_weights import cuts
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)


def main(donor,energy,joint,large,beam,two,quotient,latest,out):
    out.mkdir(parents=True,exist_ok=True);timer={};arr={}
    st=dict(source_run=46612705233,complete=False,qualified=False,new_physical=0,new_material=0,
            global_reach_verified=False,global_relative_metric_verified=False,all_times_material_amplitude_verified=False,branches=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-timer['begin']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        d=out/'tmp.json';d.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');d.replace(out/'summary.json')
        d=out/'tmp.npz';np.savez_compressed(d,**arr);d.replace(out/'material-weight-polynomial-positions.npz')
    @measured('B0_complete_spatial_jet_updates_in_tetrahedral_material_coordinates_with_finite_metric_and_rolling_supports')
    def run():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,branches,tags,pairs=read(donor,energy,joint,large,beam,two,quotient,latest)
        ends=[key(p) for p in old['material_pair']]
        rules=((58,79,.311),(77,113,.597),(104,151,.217));limits=(980,1510,None)
        make=lambda:[Labels(shell,f,r,tags,pairs,lb['native_large_swing_witnesses'],n) for r,n in zip(rules,limits,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        labels=[key(label(g,int(i))) for g,j in zip(grids,ii,strict=True) for i in j]
        d,ij=diameter(np.vstack([g.Y[j,0] for g,j in zip(grids,ii,strict=True)]));dp=[labels[int(i)] for i in ij]
        D=max(d,old['sampled_D']);tags=sorted(set(tags)|set(dp)|set(ends));grids=make();g,h,fine=grids
        for grid in grids:grid.large_pairs=[tuple(grid.index[key(i)] for i in pair) for pair in (ends,dp,old['diameter_current_labels'])]
        clocks=tuple(tuple(sorted(set(tt)|set(x))) for tt,x in zip(old['timing'],((.549,),(.367,.667),(.488,.768)),strict=True))
        st.update(parent_science_ns=old['exclusive_scientific_ns'],parent_selected=old.get('accepted'),parent_wide=old.get('large_exploratory'),
                  sampled_D=D,new_diameter_pair=dp,material_pair=ends,carried_labels=tags,carried_pairs=pairs,clocks=clocks)
        fields={}
        def view(body,p,times,model=None,q=None):
            if model is not None and (model,p) not in fields:fields[model,p]=model.field(p.sphere)
            F=fields[model,p] if model is not None else None
            return [reading(p,body.at(p,t) if model is None else model.apply(body.at(p,t),F,t,q),D,t) for t in times]
        base=[view(branches[0][1],p,tt) for p,tt in zip(grids,clocks,strict=True)]
        previous=combined(sum(base,[]),D);st['actual_selected']=previous;st['selected_observations']=[compact(v,D) for v in base];save()
        finalist=[]
        for bi,(name,body) in enumerate(branches):
            train=base[0] if not bi else view(body,g,clocks[0])
            prior=combined(train,D);src=dict(source=name,initial=prior,models=[],independent=[]);st['branches'].append(src);choices=[]
            ipair=g.large_pairs[0];ax,bx=ipair;x0=g.Y[[ax,bx],0];length=np.linalg.norm(x0[1]-x0[0])
            terminal=body.at(g,1.)[[ax,bx]];ld=np.linalg.norm(terminal[1,0]-terminal[0,0])
            signed='contract' if (ld<length and length>.62*D) or length>.70*D else 'expand'
            focus=set(ipair);ordered=set((a,b) for a,b,_ in g.carry)
            for v in train:
                focus.update(g.index[key(v[k])] for k in ('metric_label','curvature_label'))
                for w in v['all_eight_ordered_and_signed_contact_extrema']:
                    a,b=g.index[key(w['source'])],g.index[key(w['target'])]
                    if a!=b:ordered.add((a,b));focus.update((a,b))
            for a,b in ordered:focus.update((a,b))
            ids=np.unique(np.r_[np.linspace(0,g.n-1,min(260,g.n),dtype=int),list(focus)]).astype(int)
            idx={int(k):i for i,k in enumerate(ids)};pr=np.array([(idx[a],idx[b]) for a,b in ordered],dtype=int).reshape(-1,2)
            signal=np.array([.5 if i in focus else 0. for i in ids])
            triangle=np.array(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
            for j,(degree,k) in enumerate(((2,1.8),(4,2.7))):
                model=FullWeights(triangle,k,degree,3,D);F=model.field(g.sphere);endF=F[[ax,bx]]
                cov_records=[];support=[];active=[]
                signed_pairs=np.vstack([np.column_stack((pr,np.full(len(pr),k,dtype=int))) for k in (-1,1)])
                for t in clocks[0]:
                    X=body.at(g,t)[ids];S=F[ids]
                    cov_records.append((t,X,g.Y[ids],g.h[ids],S,signal));support.append((t,X,g.h[ids],S,pr))
                    active.append((t,X,g.sphere[ids],g.h[ids],g.Y[ids,0],g.orientation[ids],signed_pairs,True,S))
                desc=dict(model=model.spec(),trial_paths=[]);src['models'].append(desc)
                ladder=[('free',0.),(signed,.302)]
                if bi==0 and degree==4:ladder=[('free',0.),(signed,.06),(signed,.155),(signed,.302)]
                prior_load=None
                for mode,ratio in ladder:
                    q=np.zeros((model.count,3)) if prior_load is None or mode=='free' else prior_load.copy();path=dict(chord_mode=mode,requested_ratio=ratio,rounds=[]);desc['trial_paths'].append(path)
                    start,ed=model.end(endF,terminal,q,length,ratio,mode)
                    if start is None:path['unresolved']=ed;continue
                    q=start
                    for it in range(3):
                        try:
                            current=view(body,g,clocks[0],model,q);now=combined(current,D);score=merit(now,D)
                            opt,diag=proposed(model,cov_records,q,endF,terminal,length,mode,ratio)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                            path['unresolved_direction']=str(er);break
                        r=dict(projected=diag,initial=now,tested=[]);path['rounds'].append(r);best=None
                        eta=max(1.e-6,.87*now['eta'])
                        preview=[]
                        for scale in (1.,.35,.09):
                            p0=q+scale*(opt-q);p0,_=model.end(endF,terminal,p0,length,ratio,mode)
                            if p0 is None:continue
                            try:fit,doc=cuts(model,support,q,p0,endF,terminal,length,mode,ratio,eta)
                            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                                fit=None;doc=dict(error=str(er));r['tested'].append(dict(scale=scale,kind='finite_supports',**doc))
                            for kind,new_cut in (('unrestricted',p0),('finite_supports',fit)):
                                if new_cut is None:continue
                                try:brief=assembly(model,new_cut,active,D,False)
                                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                                    r['tested'].append(dict(scale=scale,kind=kind,error=str(er)));continue
                                yend=model.apply(terminal,endF,1.,new_cut)[:,0]
                                chord=.5*abs(np.linalg.norm(yend[1]-yend[0])-length)/D
                                amp=max(chord,brief['largest_both_component_finite_lower_ratio'])
                                val=brief['eta']+3.*max(0.,brief['maximum_tau_times_curvature']-1.)+60.*max(0.,brief['ball_defect_over_D2'])+2.*max(0.,.3-amp)
                                row=dict(scale=scale,kind=kind,active_sites=brief,active_chord=chord);r['tested'].append(row)
                                if kind=='finite_supports':row['supports']=doc
                                preview.append((val,new_cut,kind,scale,row))
                        chosen={}
                        for val,trial,knd,scl,row in sorted(preview,key=lambda v:v[0]):
                            if knd not in chosen:chosen[knd]=(trial,knd,scl,row)
                        for trial,knd,scl,row in chosen.values():
                            try:full=view(body,g,clocks[0],model,trial);z=combined(full,D)
                            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:row['full_error']=str(er);continue
                            row['full_union']=z;val=merit(z,D)
                            if val<score-1.e-10 and (best is None or val<best[0]):best=val,trial,knd,scl
                        if best is None:break
                        _,q,chosen,factor=best;r.update(chosen=chosen,gain=factor);save()
                    if mode!='free':prior_load=q.copy()
                    tag=f'{bi}_{j}_{mode}_{ratio}';arr[tag]=q
                    try:tr=view(body,g,clocks[0],model,q);va=view(body,h,clocks[1],model,q)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                        path['unresolved_measured_position']=str(er);save();continue
                    z=combined(tr+va,D);path.update(tag=tag,training=compact(tr,D),validation=compact(va,D),union=z)
                    choices.append((bi,j,tag,model,q,z,tr+va));save()
            if not choices:continue
            chosen=[min(choices,key=lambda y:merit(y[5],D))];wide=[v for v in choices if v[5]['material_lower_over_sampled_D']>=.3]
            if wide:chosen.append(min(wide,key=lambda y:merit(y[5],D)))
            for _,j,tag,model,q,z,raw in {v[2]:v for v in chosen}.values():
                try:fr=view(body,fine,clocks[2],model,q);z=combined(raw+fr,D)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                    src['independent'].append(dict(tag=tag,unresolved=str(er)));save();continue
                src['independent'].append(dict(tag=tag,full=z,held=compact(fr,D)));finalist.append((bi,j,tag,z,bi!=0 or bool(np.any(q))));save()
        ok=[x for x in finalist if x[4] and x[3]['curvature']<=max(1.,previous['curvature'])+1.e-8 and
            x[3]['ball']<=max(3.e-8,previous['ball'])+1.e-10 and merit(x[3],D)<merit(previous,D)-1.e-9]
        if ok:st.update(new_physical=1,accepted=min(ok,key=lambda s:merit(s[3],D))[:4])
        large_result=[x for x in finalist if x[3]['material_lower_over_sampled_D']>=.3]
        if large_result:st['independent_large']=min(large_result,key=lambda s:merit(s[3],D))[:4]
        st.update(complete=True,finite_results=[r[:4] for r in finalist])
    try:run()
    except Exception as er:st['error']=type(er).__name__+': '+str(er);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','source_run','new_physical','actual_selected','accepted',
            'independent_large','finite_results','exclusive_scientific_ns')},default=listify,separators=(',' ,':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','joint','large','beam','two','quotient','latest','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.energy,a.joint,a.large,a.beam,a.two,a.quotient,a.latest,a.out)
