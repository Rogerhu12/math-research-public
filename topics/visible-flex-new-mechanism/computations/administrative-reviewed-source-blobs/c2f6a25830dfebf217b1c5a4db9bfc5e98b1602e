"""Update the actual rotations, both translation clocks, and every complete Cartesian field of the measured B0 local-pose family."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_received_complete_local_pose_and_cartesian_surface_coefficients import restore
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import prepare,Bank
from r940b_change_every_local_pose_rotation_and_translation_in_one_global_dual_quaternion_sphere import ChangingBank,apply
from r940b_coupled_clock_and_cartesian_rotation_steps_of_the_returned_local_pose_sphere import steps
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_one_cartesian_trajectory_for_the_positive_scale_and_a_measured_spatial_rotation import quadrature
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)

STATES=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords','fermi','normal','dq')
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
        z=out/'working.npz';np.savez_compressed(z,**arrays);z.replace(out/'complete-rotations-translations-and-cartesian-trajectory.npz')
    @measured('B0_all_two_clock_rotations_translations_and_complete_cartesian_directions_on_the_measured_local_pose_return')
    def run():
        counters.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,(stable,wide),seeds,tags,pairs=restore(paths)
        witness=lb['native_large_swing_witnesses'];orig=list(map(key,old['material_pair']));olddp=list(map(key,old['new_diameter_pair']))
        rules=((73,107,.263),(97,149,.461),(123,181,.719));budgets=(920,1370,None)
        tags=sorted(set(tags)|set(orig)|set(olddp))
        def make():
            return [Labels(shell,f,r,tags,pairs,witness,n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        names=[key(label(g,int(i))) for g,iv in zip(grids,ii,strict=True) for i in iv]
        size,ij=diameter(np.vstack([g.Y[iv,0] for g,iv in zip(grids,ii,strict=True)]))
        if size>=old['sampled_D']:D=float(size);dp=[names[int(i)] for i in ij]
        else:D=float(old['sampled_D']);dp=olddp
        tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for x in grids:x.large_pairs=[tuple(x.index[i] for i in ps) for ps in (orig,olddp,dp)]
        times=[sorted(set(t)|set(ex)) for t,ex in zip(old['clocks'],((.393,.657),(.687,.887),(.647,.719,.788)),strict=True)]
        st.update(sampled_D=D,new_diameter_pair=dp,material_pair=orig,carried_labels=tags,carried_pairs=pairs,clocks=times,
            parent_new_physical=old['new_physical'],parent_new_material=old['new_material'],parent_ns=old['exclusive_scientific_ns'],
            actual_parent=old.get('accepted'),separate_wide_parent=old.get('independent_large'))
        axes=np.array(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
        model=FullWeights(axes,1.65,3,3,D);st['cartesian_model']=model.spec()
        sampled=[dict(),dict()]
        def received(grid,t,side=0):
            if (grid,t) not in sampled[side]:
                b=(stable,wide)[side];sampled[side][grid,t]=b.at(grid,t)
            return sampled[side][grid,t]
        base=[[reading(grid,received(grid,t),D,t) for t in tt] for grid,tt in zip(grids,times,strict=True)]
        prev=combined(sum(base,[]),D);st.update(actual_selected=prev,selected_observations=[compact(r,D) for r in base]);save()
        qlabs,wt=quadrature(3,23,.379);needed=sorted(set(qlabs)|{key(v) for w in witness for v in w['source_material']})
        quad=Labels(shell,f,(3,5,.37),needed,[],witness,1);iq=np.array([quad.index[p] for p in qlabs],int)
        area=wt*np.linalg.norm(np.cross(quad.Y[iq,1],quad.Y[iq,2]),axis=1)
        if min(area)<=0.:raise ValueError('nonpositive native quadrature mass')
        banks,pose_report=prepare(quad.sphere[iq],received(quad,1.)[iq,0],received(quad,1.,1)[iq,0],area)
        choices=[]
        for name,row,body in seeds:
            n=len(body.bank.axes);qold=body.coeff;initial=qold[:3*n]*body.model.D
            bank=ChangingBank(body.bank,D,initial);co=np.zeros(12*n+3*body.model.count)
            co[12*n:]=qold[3*n:]
            choices.append((name,row,body.source,body.model,bank,co))
        # An identity bank keeps all rotations and translations free even if no large
        # candidate was retained. The other two banks are fitted to the actually returned positions.
        for j in (0,4,8):
            b=banks[j];spec=b.spec()
            if j==0:spec.update(translation_gain=0.,rotation_gain=0.)
            bank=ChangingBank(Bank(**spec),D);co=np.zeros(12*bank.count+3*model.count)
            choices.append(('new_pose_'+str(j),None,stable,model,bank,co))
        st.update(native_quadrature_labels=len(iq),native_area=float(area.sum()),pose_fit=pose_report,
            branch_specs=[dict(kind=k,source_record=r,bank=b.bank.spec(),offset=b.offset,cartesian=mm.spec(),
                               normalized_global_D=mm.D,pose_translation_D=D,initial_coefficient='initial_'+str(i),
                               quaternion_real_part_lower=np.cos(.5*np.max(b.bank.angle)))
                          for i,(k,r,bo,mm,b,co) in enumerate(choices)])
        for i,choice in enumerate(choices):arrays['initial_'+str(i)]=choice[-1]
        save()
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
        for i,(kind,record,body,mod,bank,prime) in enumerate(choices):
            W=bank.bank.field(sph);F=mod.field(sph);ys=[body.at(g,t)[ids] for t in ts]
            try:
                offers,desc=steps(bank,mod,sph,g.Y[ids],g.h[ids],ys,ts,pp,sample.forces['wide'],yw[:,0],prime)
            except ERRORS as err:st['optimization'].append(dict(index=i,error=str(err)));continue
            st['optimization'].append(dict(index=i,description=desc))
            # Check the full mixed spatial and joint rotation differential on real return labels.
            # At the middle load the endpoint and interior profiles are both active.
            j=min(range(len(ts)),key=lambda k:abs(ts[k]-.5))
            st['optimization'][-1]['directional_discrepancy_time']=ts[j]
            try:
                Y0,J=apply(bank,mod,ys[j],W,F,ts[j],prime,True)
                norm=np.linalg.norm(prime);direction=np.sin(np.arange(len(prime))*.873+.23)
                step=3.e-6/(1.+norm);zp=apply(bank,mod,ys[j],W,F,ts[j],prime+step*direction)
                zm=apply(bank,mod,ys[j],W,F,ts[j],prime-step*direction)
                fd=(zp-zm)/(2*step);dj=J@direction
                st['optimization'][-1]['directional_discrepancy_by_native_jet']=(np.max(abs(fd-dj),axis=(0,2))/(1.+np.max(abs(dj),axis=(0,2))))
            except ERRORS as err:st['optimization'][-1]['derivative_read_error']=str(err)
            cases=[('initial',prime)] if kind.startswith('new_pose_') and kind!='new_pose_0' else []
            for tag,step in offers:
                for gain in (.03,.15,.45,1.):cases.append((tag+'_'+str(gain),prime+gain*step))
            for name,q0 in cases:
                tag='m'+str(i)+'_'+name
                try:z=sample.assess([apply(bank,mod,y,W,F,t,q0) for t,y in zip(ts,ys,strict=True)])
                except ERRORS as err:st['pilot'].append(dict(tag=tag,error=str(err)));continue
                st['pilot'].append(dict(tag=tag,summary=z))
                options.append((tag,i,q0,sample.objective(z,3.),z['usable_absolute_load_ratio'],z['curvature'],z['eta']))
            save()
        if not options:st.update(complete=True,finite_results=[],reason='no finite joint rotation and spatial step');return
        opts=[min(options,key=lambda z:z[3]),min(options,key=lambda z:z[5]),min(options,key=lambda z:z[6]),max(options,key=lambda z:z[4])]
        for target in (.15,.28,.30):
            run=[z for z in options if z[4]>=target]
            if run:opts.append(min(run,key=lambda z:z[3]))
        def observe(grid,tt,choice,q0):
            kind,record,body,mod,bank,prime=choice;W=bank.bank.field(grid.sphere);F=mod.field(grid.sphere)
            out=[]
            for t in tt:
                Y=body.at(grid,t);V=apply(bank,mod,Y,W,F,t,q0);out.append(reading(grid,V,D,t))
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
