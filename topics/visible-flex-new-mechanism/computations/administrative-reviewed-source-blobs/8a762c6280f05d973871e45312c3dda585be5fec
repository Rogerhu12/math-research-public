"""Repair actual signed tangent obstructions on positive open regions of the original B11 material."""
import argparse
from copy import copy
from fractions import Fraction as Q
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import QhullError
from r940b_restore_the_true_variable_pole_positions_before_freeing_both_spatial_endpoints import restore
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_change_both_entire_spatial_endpoints_on_the_frozen_registered_B11_material import source_and_material,actual_field,score
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import TwoEnds
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,reading
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify)


from r940b_exact_seven_radial_tangents_on_the_flat_upper_annulus_of_the_two_returned_endpoint_bodies import (
    patterns,choose,probe,certify)
from r940b_rigorous_radii_for_disjoint_upper_disk_replacements_on_the_actual_wide_endpoint_body import (
    prepare,account,outside)
from r940b_open_rigid_material_disks_and_their_complete_spatial_transition_jets_on_the_B11_motion import (
    frame,rotation,cart_centres,ring_labels,native_xy,material_xy,patch)

ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError,QhullError)


def regions(Z,g,ids,D,reg):
    if not len(ids):return dict(count=0)
    E,K,_,_,_=spectra(Z[ids],g.h[ids]);T=Z[ids,1:3];I=T@T.swapaxes(1,2)
    k=int(np.argmax(np.max(abs(K),axis=1)))
    v=dict(count=len(ids),principal_signed_ranges=[[float(K[:,j].min()),float(K[:,j].max())] for j in (0,1)],
           largest_principal_times_radius=float(.1*D*abs(K).max()),curvature_label=label(g,int(ids[k])))
    if reg:
        p=int(np.argmax(np.max(abs(E),axis=1)))
        v.update(relative_gram_operator=float(abs(E).max()),worst_material=label(g,int(ids[p])),
                 raw_gram_component_supremum=np.max(abs(I-g.h[ids]),axis=0))
    return v


def main(paths,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};timer={}
    st=dict(complete=False,qualified=False,source_run=46739532659,branches=[],
            all_time_metric_verified=False,entire_reach_verified=False)
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-timer['start']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        tmp=out/'tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(out/'fitted-rigid-disk-frames.npz')
        tmp=out/'tmp.json';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
    @measured('B1_actual_witness_disk_positions_their_collars_and_remaining_exact_obstructions_on_the_original_material')
    def solve():
        timer.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,donors,tags,pairs,packets,_,_=restore(paths[:-2])
        loc,prev=read_report(paths[-2],'two-full-rational-physical-endpoint-positions.npz')
        parent_arrays=load_arrays(loc);witness=json.loads((paths[-1]/'summary.json').read_bytes())
        if (not prev['complete'] or prev['new_spatial_acceptances'] or prev['parent_run']!=46727691711 or
            prev['frozen_metric']!=old['fixed_metric'] or prev['exclusive_scientific_ns']!=3237758771524 or
            not witness['complete'] or witness['source_run']!=46739532659 or witness['fixed_metric']!=prev['frozen_metric'] or
            witness['parent_scientific_ns']!=prev['exclusive_scientific_ns'] or len(witness['rows'])!=4):
            raise ValueError('different two endpoint bodies, rational witnesses or original fixed metric')
        spec=prev['rational_field'];model=TwoEnds(spec['centres'],spec['squared_radii'])
        cases=[prev[k] for k in ('best_observed_new_endpoint_body','independent_physical_image_proposal')]
        tags=set(map(key,tags))|set(map(key,prev['old_material_labels']))
        pairs={(key(a),key(b),int(s)) for a,b,s in list(pairs)+prev['old_normal_contacts']}
        for b in prev['branches']:
            for field in b['complete_fields']:
                for grid in field['per_grid']:
                    tags.update(map(key,grid['diameter_labels']))
                    for obs in grid['material']+grid['physical']:
                        tags.update((key(obs['metric_label']),key(obs['curvature_label'])))
                        for v in obs['all_eight_ordered_and_signed_contact_extrema']:
                            a,c=key(v['source']),key(v['target']);tags.update((a,c))
                            if a!=c:pairs.add((a,c,int(v['sign'])))
        candidate=patterns()
        rules=prev['grid_rules']+[[113,157,.237]]
        times=prev['registered_and_physical_times']+[sorted({0.,.143,.337,.573,.773,.911,1.})]
        st.update(frozen_metric=prev['frozen_metric'],received_endpoint_fee_ns=prev['exclusive_scientific_ns'],
            received_upper_annulus_proof_fee_ns=witness['exclusive_scientific_ns'],grid_rules=rules,
            registered_and_physical_times=times,original_frozen_metric_source=prev['fixed_reference_source'])
        for branch,(_,tag,parent) in enumerate(cases):
            bi,oldfield=next((i,v) for i,b in enumerate(prev['branches']) for v in b['complete_fields'] if v['tag']==tag and 'union' in v)
            rec=oldfield['entire_endpoint_certificate'];src=donors[bi][2];P=parent_arrays[tag]
            cuts=sorted((v for v in witness['rows'] if v['body']==tag),key=lambda v:v['time'])
            if [v['time'] for v in cuts]!=[0.,1.]:raise ValueError('each physical source needs both actual endpoint returns')
            labs=sorted({tuple(Q(x) for x in a) for v in cuts if v['witness']
                         for a in v['witness']['labels']})
            fallback=not labs
            if fallback:labs=candidate[::max(1,len(candidate)//7)][:7]
            core,rad,bounds=prepare(labs,spec,rec);radii=[rad,rad/2]
            ctr=cart_centres(core);ring,tp,expl=ring_labels(core,radii)
            bothpairs=sorted(pairs|tp);extra=sorted(tags|ring)
            grids=[Labels(shell,f,rules[0],extra,bothpairs,[],980)]
            extra=sorted(set(extra)|{key(label(grids[0],i)) for i in range(grids[0].n)})
            for r,cap in zip(rules[1:],(1560,None,2300),strict=True):
                grids.append(Labels(shell,f,r,extra,bothpairs,[],cap))
            def get(g,t,reg):
                if t in (0.,1.):
                    S=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True);Y=g.Y
                else:Y,S=source_and_material(src,g,t,reg)
                return actual_field(model,Y,S,t,P),S
            low=grids[0];idx=np.array([low.index[x] for x in core],int)
            endpoint_frames=[frame(get(low,t,True)[0][idx],core) for t in (0.,1.)]
            frames=np.stack([v[0] for v in endpoint_frames])
            frames[1]*=np.where((frames[0]*frames[1]).sum(axis=1)<0,-1.,1.)[:,None]
            ft='b'+str(branch)+'_quaternion_ends';arrays[ft]=frames
            log=dict(parent=tag,parent_previous_rules=parent,source_lineage=bi,stored_endpoint_quaternions=ft,
                certified_parent_quadrature_witnesses=cuts,predeclared_fallback_centers=fallback,
                rational_source_sites=[[str(x) for x in c] for c in labs],binary_native_centers=core,
                received_endpoint_tangent_singular_values=[v[1] for v in endpoint_frames],
                collar_stencils=expl,material_identification='original B11 upper disk xy; proper frame from two endpoint polars',
                original_clearance_lower=str(bounds['clearance_lower']),
                exact_original_witness_to_binary_center_upper=str(bounds['exact_witness_to_binary_center_upper']),
                cases=[])
            st['branches'].append(log)
            for rad0 in [Q(0),*radii]:
                cert=account(bounds,rad0)
                if rad0 and Q(rec['material_over_whole_D_lower'])>Q(3,10) and Q(rec['image_over_whole_D_lower'])>0:
                    if not cert['material_threshold'] or not cert['strict_image']:raise ArithmeticError('lost wide endpoint guarantee')
                test=dict(radius=str(rad0),continuous_endpoint_certificate=cert,observations=[],remaining_endpoint_rays=[],
                    number_of_disjoint_exact_open_disks=len(core) if rad0 else 0,
                    total_original_material_area_lower=str(3*len(core)*rad0**2/4))
                log['cases'].append(test)
                if rad0:
                    safe=outside(candidate,labs,rad0,bounds['exact_witness_to_binary_center_upper'])
                    for t,k in ((0.,0),(1.,3)):
                        if len(safe)<7:continue
                        pool=safe;disjoint=[]
                        # Removing every used source material ray gives independent necessary support intersections.
                        for _ in range(4):
                            if len(pool)<7:break
                            choices=(choose(probe(model.centres,model.widths,P[k],pool)) if len(pool)>=38
                                     else [tuple(np.linspace(0,len(pool)-1,7,dtype=int))])
                            cut=certify(choices,pool,spec,P[k])
                            if cut['witness'] is None or not cut['rules_out_tolerance']:break
                            used={tuple(Q(v) for v in a) for a in cut['witness']['labels']}
                            if len(used)!=7:raise ArithmeticError('reused ray inside a seven-direction certificate')
                            disjoint.append(cut);pool=[a for a in pool if a not in used]
                        test['remaining_endpoint_rays'].append(dict(time=t,number_of_untouched_rays=len(safe),
                            pairwise_disjoint_certificates=disjoint,minimum_distinct_rays_requiring_further_change=len(disjoint),
                            radial_material_Gram_error_lower=str(max((Q(c['radial_material_Gram_error_lower'])
                                                                   for c in disjoint),default=Q(0)))))
            save()
            for g,ts in zip(grids,times,strict=True):
                indices=np.array([g.index[x] for x in core],int);reg_xy=native_xy(g)
                reports=[];views=[];Ds=[]
                for test in log['cases']:
                    ds=float(np.nextafter(float(Q(test['continuous_endpoint_certificate']['initial_diameter_upper'])),np.inf))
                    Ds.append(ds);views.append(copy(g));reports.append(dict(registered=[],physical=[],native_regions=[],errors=[]))
                for t in ts:
                    Yreg,Sreg=get(g,t,True);anchors=Yreg[indices,0];R=rotation(frames,t)
                    for reg in ((True,False) if src.mp and t else (True,)):
                        Y,S=(Yreg,Sreg) if reg else get(g,t,False);xy=reg_xy if reg else material_xy(S)
                        for j,(test,r0) in enumerate(zip(log['cases'],[Q(0),*radii],strict=True)):
                            run=reports[j]
                            try:
                                if r0:Z,co,cl=patch(Y,xy,ctr,anchors,R,r0)
                                else:Z=Y;co=cl=np.empty(0,int)
                                if reg and t==0.:
                                    sampled,ij=diameter(Z[:,0]);views[j].Y=Z;views[j].large_pairs=[ij]
                                    run.update(initial_sampled_diameter=sampled,diameter_labels=[label(g,x) for x in ij])
                                if r0:
                                    run['native_regions'].append(dict(time=t,registered=reg,
                                      cores=regions(Z,g,co,Ds[j],reg),collars=regions(Z,g,cl,Ds[j],reg),
                                      maximum_observed_position_change=float(np.linalg.norm(Z[:,0]-Y[:,0],axis=1).max())))
                                obs=reading(views[j],Z,Ds[j],t)
                                run['physical'].append(obs)
                                if reg:run['registered'].append(obs)
                            except ERRORS as exc:run['errors'].append(dict(time=t,registered=reg,reason=repr(exc)))
                for j,(test,run) in enumerate(zip(log['cases'],reports,strict=True)):
                    run['registered']=compact(run['registered'],Ds[j])['phases'] if run['registered'] else []
                    run['physical']=compact(run['physical'],Ds[j])['phases'] if run['physical'] else []
                    test['observations'].append(run)
                save()
            for test in log['cases']:
                obs=test['observations'];cert=test['continuous_endpoint_certificate']
                if any(r['errors'] for r in obs):continue
                rr=[row for r in obs for row in r['registered']];geo=[row for r in obs for row in r['physical']]
                D=float(np.nextafter(float(Q(cert['initial_diameter_upper'])),np.inf))
                test['union']=dict(gram=max(r['eta'] for r in rr),curvature=max(r['curvature'] for r in geo),
                    ball_over_D_squared=max(r['ball'] for r in geo)/D**2,
                    material=float(Q(cert['material_over_whole_D_lower'])),image=float(Q(cert['image_over_whole_D_lower'])))
                test['merit']=score(test['union'])
            base=log['cases'][0].get('union')
            for case in log['cases'][1:]:
                v=case.get('union')
                case['joint_improvement_on_same_four_observers']=bool(base and v and v['gram']<base['gram'] and
                    v['curvature']<=base['curvature'] and v['ball_over_D_squared']<=max(0.,base['ball_over_D_squared']) and
                    (base['material']<.3 or v['material']>=.3) and (base['image']<=0 or v['image']>0))
            save()
        st['complete']=True
    try:solve()
    except BaseException as exc:st['error']=repr(exc);raise
    finally:
        save();print('R940B1_ACTUAL_RIGID_DISKS_AND_REMAINING_MATERIAL_RAYS',json.dumps(dict(
            complete=st['complete'],error=st.get('error'),outcomes=[dict(parent=b['parent'],cases=[dict(radius=c['radius'],
            lower=[v['radial_material_Gram_error_lower'] for v in c['remaining_endpoint_rays']],union=c.get('union'),
            joint=c.get('joint_improvement_on_same_four_observers')) for c in b['cases']]) for b in st['branches']],
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('paths',nargs=14,type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.paths,a.out)
