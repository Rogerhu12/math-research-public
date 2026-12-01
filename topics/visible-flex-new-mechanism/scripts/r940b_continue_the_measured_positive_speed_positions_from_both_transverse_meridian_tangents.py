"""Continue the completed B1 positive-speed positions by jointly fitting both material tangents of a transverse spatial clock."""
import argparse, json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull

from r940b_restore_the_returned_capped_positive_meridian_states import read as restore
from r940b_material_cap_poses_and_one_periodic_meridian_completion import MeridianField, original, cap_controls
from r940b_integrate_positive_meridian_clocks_and_fit_one_material_position import Data
from r940b_fit_one_physical_sphere_to_both_transported_meridian_tangents import common_position
from r940b_measured_curvature_limits_on_an_affine_step_of_two_full_meridian_positions import limit as physical_step_limits
from r940b_continue_the_measured_cap_poses_using_annular_flux_and_one_corotated_spatial_field import total
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import fit
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels, LENGTH, key, label, reading, merit
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact, diameter, checkpoint_io, measured, SCIENCE, STACK, listify
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved, coverage


def main(donor,energy,twist,shear,pose,flux,positive,out):
    pose_archive=pose
    out.mkdir(parents=True,exist_ok=True)
    timer={}; arrays={}
    state=dict(source_run=46630614574,complete=False,new_spatial=0,new_material=0,qualified=False,
               continuous_three_Gram_verified=False,continuous_reach_verified=False,branches=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        pend=max(0,perf_counter_ns()-timer['start']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        state.update(science=SCIENCE,exclusive_scientific_ns=sum(x['exclusive_ns'] for x in SCIENCE.values())+pend)
        p=out/'sum.tmp';p.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'coef.tmp.npz';np.savez_compressed(p,**arrays);p.replace(out/'compatible-spatial-meridians.npz')
    @measured('R940B1_both_transported_tangents_and_the_returned_positive_speed_trajectory')
    def compute():
        timer.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,original_state,old,sources,tags,pairs=restore(donor,energy,twist,shear,pose_archive,flux,positive)
        rules=[(57,83,.419),(79,113,.337),(105,157,.463)]
        clocks=[tuple(sorted(set(old['phase_rules'][i])|{v})) for i,v in enumerate((.393,.655,.907))]
        def grids():
            return [Labels(shell,f,rule,tags,pairs,[],lim) for rule,lim in zip(rules,(920,1490,None),strict=True)]
        gg=grids();verts=[ConvexHull(g.Y[:,0]).vertices for g in gg]
        labels=[key(label(g,i)) for g,ii in zip(gg,verts,strict=True) for i in ii]
        dnow,ix=diameter(np.concatenate([g.Y[ii,0] for g,ii in zip(gg,verts,strict=True)]))
        dp=[labels[i] for i in ix];tags=sorted(set(tags)|set(dp));gg=grids();D=max(float(dnow),old['sampled_D'])
        for g in gg:
            g.cap_packets=[np.asarray([g.index[key(k)] for k in packet],int) for packet in original_state['cap_labels']]
            g.large_pairs=[tuple(g.index[key(k)] for k in pair) for pair in (dp,old['new_diameter_pair'])]
        state.update(fixed_metric=old['fixed_metric'],sampled_D=D,new_diameter_pair=dp,carried_labels=tags,
                     carried_contacts=pairs,rule=rules,phase_rules=clocks,previous_exclusive_ns=old['exclusive_scientific_ns'],
                     previous_selected=old.get('accepted'),previous_wide=old.get('wide_actual'),
                     current_physical_metric_is_frozen=True,initial_position_fixed=True,continuous_image_separation_verified=False)
        def material_labels(src,g,t,reg):
            return g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
        trial_cache={}
        def position(src,g,t,reg,e):
            cached_key=(id(src),id(g),float(t),bool(reg),id(e[1]),id(e[2]),id(e[4]),id(e[5])) if e is not None else None
            if cached_key in trial_cache:
                y,delta=trial_cache[cached_key]
                return y+e[3]*delta
            y,_=src.at(g,t,reg)
            if e is None or t==0.:
                return y
            model,pose,co,lam,fix,fixco=e
            S=material_labels(src,g,t,reg);out=np.empty_like(y)
            for h in range(0,len(y),160):
                sl=slice(h,h+160);s=S[sl]
                X=g.Y[sl] if reg or not src.mp else original(shell,s)
                target=model.at(X,model.fields(s),t,pose,co)
                if fix is not None:target=fix.apply(target,fix.fields(s),t,fixco)
                out[sl]=target-y[sl]
            if g is gg[0]:trial_cache[cached_key]=(y,out)
            return y+lam*out
        def scan(src,g,tt,e):
            def one(reg):
                rows=[]
                for t in tt:
                    X=position(src,g,t,reg,e)
                    row=reading(g,X,D,t)
                    if reg:
                        cert=packet_certificate(g.Y[:,0],X[:,0],g.cap_packets)
                        row['material_lower']=max(row['material_lower'],cert['absolute_lower'])
                    rows.append(row)
                return rows
            a=one(True)
            return a,one(False) if src.mp else a
        parent=[scan(sources[0][1],g,tt,None) for g,tt in zip(gg,clocks,strict=True)]
        base=total(sum([x[0] for x in parent],[]),sum([x[1] for x in parent],[]),D)
        state['actual_accepted_trajectory']=base;save()
        results=[]
        for bi,(parent_choice,src) in enumerate(sources):
            g=gg[0];caporig=np.asarray([g.Y[np.argmax(g.sphere[:,0,2]),0],g.Y[np.argmin(g.sphere[:,0,2]),0]])
            model=MeridianField(caporig,D,5,3,3)
            times=(.17,.37,.59,.82,1.)
            data=Data(shell,src,model,times,33,27,.41)
            branch=dict(parent=parent_choice,spatial_model=model.spec(),trials=[],fine=[]);state['branches'].append(branch)
            oldrows=parent[0] if bi==0 else scan(src,g,clocks[0],None)
            focus=set();contacts=set(g.carry);cent=[]
            for rows in oldrows:
                for row in rows:
                    for k in ('metric_label','curvature_label'):
                        idx=g.index[key(row[k])];focus.add(idx);p=g.sphere[idx,0]
                        if all(v@p<.984 for v in cent):cent.append(p.copy())
                    for contact in row['all_eight_ordered_and_signed_contact_extrema']:
                        a,b=g.index[key(contact['source'])],g.index[key(contact['target'])]
                        focus.update((a,b))
                        if a!=b:contacts.add((a,b,int(contact['sign'])))
            for group in g.cap_packets:focus.update(group[::max(1,len(group)//18)])
            ids=np.unique(np.r_[np.linspace(0,g.n-1,210,dtype=int),list(focus)]).astype(int)
            rev={int(k):j for j,k in enumerate(ids)}
            subset=np.array([(rev[a],rev[b],s) for a,b,s in sorted(contacts) if a in rev and b in rev],int).reshape(-1,3)
            fix=PoseBasis(cent[:12],caporig,D,4,.32,min(3.25,.43*(LENGTH-1.48)),True)
            branch['free_cartesian_model']=fix.spec()
            scores=[]
            for job,(change,allow_tangent) in enumerate(((False,False),(False,True),(True,True))):
                pose,cp=cap_controls(model,g,src,times,D,change)
                row=dict(index=job,cap_fit=cp,allow_tangent_rotation=allow_tangent,candidates=[])
                branch['trials'].append(row)
                try:
                    co,info=common_position(data,pose,.1*D,allow_tangent)
                except (ArithmeticError,np.linalg.LinAlgError) as err:
                    row['unresolved_local_clock']=str(err);save();continue
                row['meridians']=info;save()
                trial_cache.clear()
                name=f'b{bi}_s{job}';arrays[name+'_pose']=pose;arrays[name+'_co']=co
                e=(model,pose,co,1.,None,None);records=[]
                for t in clocks[0]:
                    for reg in ((True,False) if src.mp else (True,)):
                        S=material_labels(src,g,t,reg)[ids];Y=position(src,g,t,reg,e)[ids]
                        records.append((t,Y,S,g.h[ids],g.Y[ids,0],g.orientation[ids],subset,reg,fix.fields(S)))
                fc,history=fit(fix,records,D,np.zeros(fix.count))
                arrays[name+'_free']=fc;row['free_fit']=history
                for kind,F,q in [('meridian',None,None),('full_cartesian',fix,fc)]:
                    full=(model,pose,co,1.,F,q)
                    def jet_changes():
                        for t in clocks[0]:
                            if t==0.:continue
                            for reg in ((True,False) if src.mp else (True,)):
                                y,_=src.at(g,t,reg)
                                yield t,reg,y,position(src,g,t,reg,full)
                    safe,cutinfo=physical_step_limits(jet_changes(),D)
                    row.setdefault('physical_step_limits',{})[kind]=cutinfo
                    small=max(safe) if safe else .0003
                    gains=sorted(set([.25*small,small,min(1.,4.*small),.003,.024,.125,.50,1.]))
                    for gain in gains:
                        actual=(model,pose,co,gain,F,q)
                        a,b=scan(src,g,clocks[0],actual);z=total(a,b,D)
                        rec=dict(tag=name,kind=kind,gain=gain,union=z,material=compact(a,D),geometry=compact(b,D))
                        row['candidates'].append(rec);scores.append((actual,rec,a,b))
                save()
            trial_cache.clear()
            for j in (1,2):
                if not scores:break
                chosen=[min(scores,key=lambda x:merit(x[1]['union'],D))]
                wide=[x for x in scores if x[1]['union']['material_lower_over_sampled_D']>=.3]
                if wide:
                    w=min(wide,key=lambda x:merit(x[1]['union'],D))
                    if w is not chosen[0]:chosen.append(w)
                scores=[]
                for actual,rec,a,b in chosen:
                    an,bn=scan(src,gg[j],clocks[j],actual);a=a+an;b=b+bn;z=total(a,b,D)
                    newrec=dict(tag=rec['tag'],kind=rec['kind'],gain=rec['gain'],grid=j,union=z,
                                material=compact(an,D),geometry=compact(bn,D))
                    if j==2:
                        best=max(an,key=lambda x:x['material_lower']);g2=gg[j];t=best['time']
                        X=position(src,g2,t,True,actual)
                        ids2=np.unique(np.concatenate([np.linspace(0,g2.n-1,235,dtype=int),np.array(g2.large_pairs).ravel(),*g2.cap_packets]))
                        _,proof=coverage(g2.Y[ids2,0],X[ids2,0],D,.3,235)
                        newrec['rigid_components']=proof
                        if proof['double_cover']:z['material_lower_over_sampled_D']=max(.3,z['material_lower_over_sampled_D'])
                        results.append((bi,rec['tag'],rec['kind'],rec['gain'],z))
                    branch['fine'].append(newrec);scores.append((actual,newrec,a,b));save()
        feasible=[p for p in results if p[-1]['curvature']<=max(1.,base['curvature'])+1.e-8 and
                  p[-1]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(p[-1],D)<merit(base,D)-1.e-9]
        wide=[p for p in results if p[-1]['material_lower_over_sampled_D']>=.3]
        if feasible:state['accepted']=min(feasible,key=lambda x:merit(x[-1],D));state['new_spatial']=1
        if wide:state['wide_actual']=min(wide,key=lambda x:merit(x[-1],D))
        state.update(actual_results=results,complete=True)
    try:compute()
    except Exception as err:state['error']=type(err).__name__+': '+str(err);raise
    finally:
        save();print(json.dumps({k:state.get(k) for k in ('complete','error','new_spatial','accepted','wide_actual','actual_accepted_trajectory','actual_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','twist','shear','pose','flux','positive','out'):p.add_argument(k,type=Path)
    main(**vars(p.parse_args()))
