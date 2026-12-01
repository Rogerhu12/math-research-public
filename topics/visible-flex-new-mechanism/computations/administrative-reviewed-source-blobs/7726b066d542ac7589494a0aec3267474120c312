"""Continue the actual two physical legs with local positions at returned curvature/Gram/contact sites."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.linalg import solve
from r940b_continue_the_returned_wide_projective_shape_and_change_both_complete_spatial_legs import (
    ProjectiveWorld,OPT,native,selected_branch,physical_labels,augmented_chart,extend,restored,measure,merit)
from r940b_restore_reference_tangent_and_curvature_in_spatial_neighborhoods_of_both_projective_legs import (
    anchors,make_patches,PatchedShell,PatchedEnd)
from r940b_refine_the_complete_initial_diameter_of_the_two_moving_projective_ends import signed_diameter_certificate


def all_labels(original,ph,prior):
    labels={tuple(x) for x in original};times=set(ph)
    def add(n,leg):
        labels.add(tuple(np.asarray(n)*([-1,-1,1] if leg else [1,1,1])))
    grids=list(prior['baseline_finite'])
    for row in prior['trials']:
        if 'finite' in row:
            grids.extend(row['finite'])
    for g in grids:
        for n in g['initial_diameter_labels']:add(n,0)
        for n in g['terminal_diameter_labels']:add(n,1)
        for item in g['phases']:
            t=item['angle'];side=item['leg'];times.add(t)
            add(item['curvature_label'],side)
            for n in item['ball_pair'][1:]:add(n,side)
            for k in item['worst_grams']:add(k['label'],side)
    return np.asarray(sorted(labels)),np.array(sorted(times))


def run(folder,config,output):
    started=perf_counter_ns();admin=0
    state=dict(status='opening',new_physical_steps=0,total_selections_across_widths=0,amplitude_certified=False,
               all_time_and_whole_material_qualified=False,trials=[])
    arrays={}
    def io(fn):
        nonlocal admin
        stamp=perf_counter_ns()
        try:return fn()
        finally:admin+=perf_counter_ns()-stamp
    def save():
        state['exclusive_science_ns']=perf_counter_ns()-started-admin
        def write():
            output.mkdir(parents=True,exist_ok=True)
            tmp=output/'actual.tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(output/'actual.npz')
            tmp=output/'summary.tmp';tmp.write_text(json.dumps(state,default=native,allow_nan=False)+'\n');tmp.replace(output/'summary.json')
        io(write)
    def log(*args):io(lambda:print(*args,flush=True))
    try:
        cfg,orig,source,word,prior=io(lambda:[json.loads(p.read_text()) for p in
            (config,folder/'original.json',folder/'source.json',folder/'word.json',folder/'legs.json')])
        co,legs=io(lambda:[dict(np.load(folder/f,allow_pickle=False)) for f in ('word.npz','legs.npz')])
        world=ProjectiveWorld(orig)
        if (world.digest!=cfg['same_reference_material'] or prior['metric']!=world.digest or word['frozen_metric']!=world.digest or
            prior['physical_updates']!=0 or prior['status']!='completed' or prior['new_exclusive_ns']!=cfg['legs_cost_ns'] or
            prior['prior_word_fee_ns']!=cfg['word_cost_ns'] or source['exclusive_science_ns']!=cfg['source_cost_ns'] or
            prior['source_branch']!=cfg['source_selected_record'] or prior['donor_branch']!=cfg['donor_branch']):
            raise ValueError('the received material, completed positions, or separate scientific receipts differ')
        _,old=selected_branch(source,cfg['source_selected_record']);_,donor=selected_branch(source,cfg['donor_branch'])
        tags,ph=all_labels(*physical_labels(old,donor,word),prior)
        sites=[anchors(prior,k) for k in (0,1)]
        grids=[world.chart(r) for r in cfg['rules']]+[augmented_chart(world,tags)]
        world,grids=extend(world,grids)
        bases,(home,alts),ix=restored(world,grids,old,donor,word,co)
        oldq=legs['actual']
        if ix!=prior['returned_word_field'] or oldq.shape!=(bases[0][0][0].size,) or np.any(oldq):
            raise ValueError('unexpected physical base in the actual two-leg file')
        actual_D=Fraction(prior['baseline_diameter_upper'])
        patches=[make_patches(s,sites[k],oldq,float(actual_D/10)) for k,s in enumerate(bases[-1][0])]
        width=3*max(map(len,patches));oldwidth=bases[0][0][0].local
        if not width:raise ValueError('saved full-volume return contained no physical site')
        use=dict(OPT,active=7,rounds=12,refinements=cfg['refinements'])
        state.update(metric=world.digest,parent_run=cfg['legs_run'],parent_sha256=cfg['legs']['sha256'],
            parent_science_ns=prior['new_exclusive_ns'],old_source_ns=source['exclusive_science_ns'],
            old_word_ns=word['new_exclusive_ns'],sites=patches,registered_saved_material_count=len(tags),
            retained_all_times=ph,rejected_parent_proposals=[{k:v for k,v in r.items()
                if k in ('mode','proposed_gain','retains_completed_bounds','complete_preference','error')} for r in prior['trials']])
        lower=float(Fraction(prior['actual_certified_start_ratio']))
        inherited_image=bool(prior.get('actual_image_witness',prior['initial_first_velocity_image_witness']))
        train=np.unique(np.r_[np.pi*np.array((.17,.43,.71,1.)),[v['angle'] for l in sites for v in l]])
        # Most severe physical load on each original leg, plus four independent regular times, enters the model.
        if len(train)>12:
            ranked=[max(l,key=lambda v:abs(v['measured']))['angle'] for l in sites if l]
            train=np.unique(np.r_[train[np.linspace(0,len(train)-1,9,dtype=int)],ranked,np.pi])
        alltime=np.unique(np.r_[ph,np.pi*np.array((.029,.107,.337,.547,.883,.982))])
        held_order=(*range(len(grids)-1),len(grids)-1)
        base_record=None;winners=[]
        for radius in cfg['support_widths']:
            groups=[([PatchedShell(s,patches[k],radius,width) for k,s in enumerate(pair)],turn) for pair,turn in bases]
            q=np.zeros(groups[0][0][0].size)
            def physical(c,clocks,indices,D=None):
                return [measure(groups[i][0],groups[i][1],clocks,c,use,False,D) for i in indices]
            def true(c,unchanged=False):
                ends=[PatchedEnd(home,alts,c,k,patches[k],radius,oldwidth) for k in (0,1)]
                cert=signed_diameter_certificate(groups[2][0],ends,c,use,actual_D if unchanged else None)
                D=Fraction(cert['diameter_upper']);ratio=Fraction(cert['material_lower_over_true_initial_diameter'])
                reads=physical(c,alltime,held_order,D)
                return cert,ratio,reads,merit(reads,float(ratio))
            if base_record is None:
                base_record=true(q,True)
                state.update(baseline=dict(cert=base_record[0],finite=base_record[2],score=base_record[3]),
                    previous_directed_material_ratio=lower,baseline_refinement_is_not_a_physical_step=True)
                save();log('ACTUAL_PROJECTIVE_REFERENCE_PATCH_START',len(tags),oldwidth,width,base_record[3],base_record[0]['material_lower_over_true_initial_diameter'])
            cert,ratio,reads,best=base_record
            lineage_steps=0;keep_image=inherited_image
            for iteration in range(2):
                H=rhs=None
                for i,ts in ((0,train),(len(groups)-1,train[::2])):
                    pair,turn=groups[i]
                    _,g,r=measure(pair,turn,ts,q,use,True)
                    H=g if H is None else H+g;rhs=r if rhs is None else rhs+r
                shape=(2,2,oldwidth+width);mask=np.zeros(shape,bool);mask[:,:,oldwidth:]=True
                directions=[]
                for title,ids in [('local',np.flatnonzero(mask.ravel())),('all',np.arange(len(q)))]:
                    row=H[np.ix_(ids,ids)];scale=np.maximum(.025,np.sqrt(np.maximum(0.,np.diag(row))))
                    v=solve(row/scale[:,None]/scale[None,:]+.065**2*np.eye(len(ids)),rhs[ids]/scale,assume_a='pos')/scale
                    step=np.zeros_like(q);step[ids]=v;step*=min(1.,.72/max(np.max(abs(step)),1.e-14))
                    directions.append((title,step))
                patch=np.zeros(shape)
                for k,ss in enumerate(patches):
                    for j,s in enumerate(ss):
                        # A direct finite tangent/Hessian correction, measured on the actual donor; independently movable endpoints.
                        patch[k,0,oldwidth+3*j:oldwidth+3*j+2]=.65
                        if s['anchor']['kind']=='ball':patch[k,0,oldwidth+3*j+2]=.055
                directions.append(('physical_reference_and_ordered_contacts',patch.ravel()))
                if iteration==0:
                    for k,v in legs.items():
                        if k.startswith('trial') and v.shape==oldq.shape:
                            step=patch.copy();step[:,:,:oldwidth]=v.reshape(2,2,oldwidth)
                            directions.append(('stored_unaccepted_'+k+'_with_actual_local_positions',step.ravel()))
                trial_choices=[]
                for title,d in directions:
                    choices=[]
                    for gain in (1.,.40,.13,.035):
                        c=q+gain*d
                        try:
                            check=physical(c,train,(0,));r=min(g['finite_material_lower']/g['D'] for g in check)
                            score=merit(check,r)
                            choices.append((score,gain,c))
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            state['trials'].append(dict(radius=radius,iteration=iteration,method=title,gain=gain,error=repr(exc)))
                    if choices:
                        score,gain,c=min(choices,key=lambda x:x[0]);trial_choices.append((score,title,gain,c))
                taken=False
                for score,title,gain,c in sorted(trial_choices,key=lambda x:x[0])[:3]:
                    row=dict(radius=radius,iteration=iteration,method=title,gain=gain,finite_screen=score)
                    state['trials'].append(row)
                    try:
                        new,amp,rd,loss=true(c)
                        v=c.reshape(shape)
                        image=Fraction(new['unlabelled_gap'])>0 or (inherited_image and np.all(v[:,1,8:]==0.))
                        okay=(not keep_image or image) and (ratio<Fraction(3,10) or amp>=Fraction(3,10))
                        okay=okay and min(z['distinct'] for z in rd)>1.e-11
                        okay=okay and (max(z['curvature'] for z in reads)>1. or max(z['curvature'] for z in rd)<=1.)
                        okay=okay and (min(z['ball'] for z in reads)<0. or min(z['ball'] for z in rd)>=0.)
                        row.update(finite=rd,certified_endpoints=new,score=loss,admissible=bool(okay),image_witness=bool(image))
                        key='radius%d_trial%d'%(round(radius*100),len(state['trials']));arrays[key]=c
                        if okay and loss<best:
                            q=c.copy();best=loss;ratio=amp;reads=rd;cert=new;taken=True
                            lineage_steps+=1;keep_image=bool(image)
                            winners.append((best,radius,q.copy(),new,rd,image,lineage_steps));row['selected']=True
                            state['total_selections_across_widths']+=1
                            log('LOCAL_PHYSICAL_PROJECTIVE_STEP',radius,title,gain,best,new['material_lower_over_true_initial_diameter'])
                            save();break
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:row['error']=repr(exc)
                    save()
                if not taken:break
        if winners:
            best,radius,q,cert,reads,image,steps=min(winners,key=lambda x:x[0])
            arrays['actual']=q;state.update(best=best,active_width=radius,new_physical_steps=steps,actual=cert,actual_finite=reads,image_witness=bool(image))
        else:
            arrays['actual']=np.zeros(4*(oldwidth+width))
            state.update(best=base_record[3],active_width=cfg['support_widths'][0],actual=base_record[0],
                         actual_finite=base_record[2],image_witness=inherited_image)
        state['amplitude_certified']=Fraction(state['actual']['material_lower_over_true_initial_diameter'])>=Fraction(3,10)
        state['status']='completed';save();log('PROJECTIVE_TRUE_DIAMETER_AND_SPATIAL_PATCHES',state['new_physical_steps'],
            state['actual']['material_lower_over_true_initial_diameter'],state['best'],state['exclusive_science_ns'])
    except BaseException as exc:
        state.update(status='partial',error=repr(exc));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--folder',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    run(a.folder,a.config,a.output)
