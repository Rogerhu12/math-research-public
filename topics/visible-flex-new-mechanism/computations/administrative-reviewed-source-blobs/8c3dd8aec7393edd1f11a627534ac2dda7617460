"""Solve the finite homogeneous spatial pose and Cartesian steps on the measured physical B0 two-clock return."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_two_measured_physical_pose_clocks_before_homogeneous_spatial_updates import restore
from r940b_full_homogeneous_quaternion_pose_controls_on_both_physical_clocks import combined as position
from r940b_solve_shared_material_loads_and_actual_curvature_on_homogeneous_pose_steps import directions,finite_step
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)

STATES=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords','fermi','normal','dq','both_clocks')
ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def main(paths,original_run,out):
    out.mkdir(parents=True,exist_ok=True);counters={};arrays={}
    st=dict(source_run=original_run,complete=False,qualified=False,new_physical=0,new_material=0,
            whole_reach_verified=False,continuous_same_metric_verified=False,unlabelled_gap_verified=False,
            pilot=[],optimization=[],actual_full_observations=[],independent=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        plus=max(0,perf_counter_ns()-counters['start']-fr[0]) if fr is not None and fr is counters.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+plus)
        z=out/'working.json';z.write_text(json.dumps(st,separators=(',',':'),allow_nan=False,default=listify)+'\n');z.replace(out/'summary.json')
        z=out/'working.npz';np.savez_compressed(z,**arrays);z.replace(out/'homogeneous-true-finite-steps-and-all-cartesian-controls.npz')
    @measured('B0_true_homogeneous_position_lines_Gram_two_principal_curvatures_and_both_rolling_contacts_on_a_returned_full_surface')
    def run():
        counters.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,(stable,wide),choices,tags,pairs=restore(paths)
        witness=lb['native_large_swing_witnesses'];orig=list(map(key,old['material_pair']));olddp=list(map(key,old['new_diameter_pair']))
        rules=((79,113,.329),(101,157,.577),(127,187,.793));budgets=(940,1390,None)
        tags=sorted(set(tags)|set(orig)|set(olddp))
        def make():
            return [Labels(shell,f,r,tags,pairs,witness,n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        names=[key(label(g,int(i))) for g,iv in zip(grids,ii,strict=True) for i in iv]
        size,ij=diameter(np.vstack([g.Y[iv,0] for g,iv in zip(grids,ii,strict=True)]))
        if size>=old['sampled_D']:D=float(size);dp=[names[int(i)] for i in ij]
        else:D=float(old['sampled_D']);dp=olddp
        # The old intrinsic position uses the old scale stored in ChangingBank. The new
        # physical corrections and all curvature and contact requests use the pooled current D.
        for choice in choices:choice.bank.D=D
        tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for x in grids:x.large_pairs=[tuple(x.index[i] for i in ps) for ps in (orig,olddp,dp)]
        times=[sorted(set(t)|set(ex)) for t,ex in zip(old['clocks'],((.401,.671),(.689,.841),(.611,.737,.826)),strict=True)]
        st.update(sampled_D=D,new_diameter_pair=dp,material_pair=orig,carried_labels=tags,carried_pairs=pairs,clocks=times,
            parent_new_physical=old['new_physical'],parent_new_material=old['new_material'],parent_ns=old['exclusive_scientific_ns'],
            actual_parent=old.get('accepted'),separate_wide_parent=old.get('independent_large'))
        st['prior_candidate_functions']=[dict(actual_seed=x.seed,kind=x.kind,local_centers=x.bank.count,
            full_cartesian_coefficients=3*x.model.count,free_pair_coefficients=x.bank.pose_columns) for x in choices]
        sampled=[dict(),dict()]
        def received(grid,t,side=0):
            if (grid,t) not in sampled[side]:
                b=(stable,wide)[side];sampled[side][grid,t]=b.at(grid,t)
            return sampled[side][grid,t]
        base=[[reading(grid,received(grid,t),D,t) for t in tt] for grid,tt in zip(grids,times,strict=True)]
        prev=combined(sum(base,[]),D);st.update(actual_selected=prev,selected_observations=[compact(r,D) for r in base]);save()
        focus=set(sum((list(v) for v in g.large_pairs),[]));hit={(i,j) for i,j,s in g.carry if i!=j}
        for row in base[0]:
            focus.update(g.index[key(row[k])] for k in ('curvature_label','metric_label'))
            for x in row['all_eight_ordered_and_signed_contact_extrema']:
                i,j=g.index[key(x['source'])],g.index[key(x['target'])]
                if i!=j:hit.add((i,j))
        hit|={(j,i) for i,j in hit}
        for i,j in hit:focus.update((i,j))
        ids=np.unique(np.r_[np.linspace(0,g.n-1,147,dtype=int),list(focus)]).astype(int)
        index={int(v):i for i,v in enumerate(ids)}
        pp=np.array([(index[i],index[j]) for i,j in sorted(hit)],int).reshape(-1,2)
        ts=sorted(set((0.,.18,.37,.53,.625,.643,.78,.9,1.))|{r['time'] for r in sorted(base[0],key=lambda v:-v['curvature'])[:3]})
        yw=received(g,1.,1)[ids];sph=g.sphere[ids]
        sample=Sample([received(g,t)[ids] for t in ts],ts,g.h[ids],D,pp,yw)
        st.update(local_material_labels=[label(g,int(i)) for i in ids],local_times=ts,local_pairs=pp,actual_terminal_supports=sample.force_reports)
        full=[];options=[]
        for i,donor in enumerate(choices):
            mod=donor.model;bank=donor.bank
            ys=[donor.source.at(g,t)[ids] for t in ts]
            W=bank.bank.field(sph);F=mod.field(sph);old_cart=donor.old_cart
            prime=np.zeros(bank.pose_columns+3*mod.count)
            try:
                offers,desc=directions(bank,mod,sph,g.Y[ids],g.h[ids],ys,ts,pp,sample.forces['wide'],yw[:,0],old_cart)
            except ERRORS as err:st['optimization'].append(dict(index=i,error=str(err)));continue
            record=dict(index=i,actual_seed=donor.seed,model=desc,lines=[])
            st['optimization'].append(record)
            j=min(range(len(ts)),key=lambda k:abs(ts[k]-.5))
            true,J=position(bank,mod,ys[j],W,F,ts[j],prime,old_cart,True)
            restored=donor.at(g,ts[j])[ids]
            record['returned_six_jet_representation_difference']=np.max(abs(restored-true),axis=(0,2))
            direction=np.sin(np.arange(len(prime))*.873+.23)
            step=1.3e-6
            vplus=position(bank,mod,ys[j],W,F,ts[j],prime+step*direction,old_cart)
            vminus=position(bank,mod,ys[j],W,F,ts[j],prime-step*direction,old_cart)
            dj=J@direction;fd=(vplus-vminus)/(2*step)
            record['mixed_clock_physical_derivative_check']=dict(time=ts[j],
                relative_discrepancy=np.max(abs(dj-fd),axis=(0,2))/(1.+np.max(abs(dj),axis=(0,2))))
            for tag,step in offers:
                try:
                    lines,gains,details=finite_step(bank,mod,sph,ys,ts,g.h[ids],pp,old_cart,step,desc)
                    lrec=dict(name=tag,**details)
                    tcheck=.413
                    original=position(bank,mod,ys[j],W,F,ts[j],prime+tcheck*step,old_cart)
                    recovered=lines[j].at(tcheck)
                    lrec['relative_line_error_by_native_jet']=np.max(abs(recovered-original),axis=(0,2))/(1.+np.max(abs(original),axis=(0,2)))
                    record['lines'].append(lrec)
                except ERRORS as err:record['lines'].append(dict(name=tag,error=str(err)));continue
                for k,gain in enumerate(gains):
                    name='branch'+str(i)+'_'+tag+'_'+str(k)
                    try:
                        z=sample.assess([line.at(gain) for line in lines])
                    except ERRORS as err:st['pilot'].append(dict(tag=name,error=str(err)));continue
                    st['pilot'].append(dict(tag=name,gain=gain,summary=z))
                    q0=gain*step;options.append((name,i,q0,sample.objective(z,3.),z['usable_absolute_load_ratio'],z['curvature'],z['eta']))
            save()
        if not options:st.update(complete=True,finite_results=[],reason='no finite joint rotation and spatial step');return
        opts=[min(options,key=lambda z:z[3]),min(options,key=lambda z:z[5]),min(options,key=lambda z:z[6]),max(options,key=lambda z:z[4])]
        for target in (.15,.28,.30):
            run=[z for z in options if z[4]>=target]
            if run:opts.append(min(run,key=lambda z:z[3]))
        def observe(grid,tt,choice,q0):
            model=choice.model;bank=choice.bank;W=bank.bank.field(grid.sphere);F=model.field(grid.sphere)
            out=[]
            for t in tt:
                initial=choice.source.at(grid,t)
                y=position(bank,model,initial,W,F,t,q0,choice.old_cart)
                out.append(reading(grid,y,D,t))
            return out
        for tag,i,q0,*_ in {p[0]:p for p in opts}.values():
            try:
                a=observe(g,times[0],choices[i],q0);b=observe(h,times[1],choices[i],q0);z=combined(a+b,D)
            except ERRORS as err:st['actual_full_observations'].append(dict(tag=tag,error=str(err)));continue
            st['actual_full_observations'].append(dict(tag=tag,branch=i,union=z,first=compact(a,D),second=compact(b,D)))
            arrays[tag]=q0;full.append((tag,i,q0,a+b,z));save()
        result=[]
        if full:
            picks=[min(full,key=lambda p:merit(p[4],D)),min(full,key=lambda p:p[4]['curvature']),
                max(full,key=lambda p:p[4]['material_lower_over_sampled_D'])]
            for tag,i,q0,b,z in {p[0]:p for p in picks}.values():
                try:a=observe(fine,times[2],choices[i],q0);z=combined(b+a,D)
                except ERRORS as err:st['independent'].append(dict(tag=tag,error=str(err)));continue
                st['independent'].append(dict(tag=tag,branch=i,union=z,held=compact(a,D)));result.append((tag,i,z));save()
        valid=[p for p in result if p[2]['curvature']<=max(1.,prev['curvature'])+1.e-8 and
              p[2]['ball']<=max(3.e-8,prev['ball'])+1.e-10 and merit(p[2],D)<merit(prev,D)]
        if valid:st.update(accepted=min(valid,key=lambda v:merit(v[2],D)),new_physical=1)
        big=[v for v in result if v[2]['material_lower_over_sampled_D']>=.3]
        if big:st['independent_large']=min(big,key=lambda v:merit(v[2],D))
        st.update(complete=True,finite_results=result)
    try:run()
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('source_run','complete','error','new_physical','new_material','actual_selected',
            'accepted','independent_large','finite_results','exclusive_scientific_ns')},separators=(',',':'),default=listify),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in STATES:p.add_argument(s,type=Path)
    p.add_argument('original_run',type=int);p.add_argument('out',type=Path);args=p.parse_args()
    main([getattr(args,k) for k in STATES],args.original_run,args.out)
