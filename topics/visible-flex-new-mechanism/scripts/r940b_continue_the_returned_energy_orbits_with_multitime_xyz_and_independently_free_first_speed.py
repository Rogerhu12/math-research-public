"""Update the two actual energy-orbit returns using full XYZ data at three times and a free first velocity."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940b_simultaneous_cartesian_observations_at_several_true_times_on_one_measured_energy_orbit import JointPlanes
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import wave_fields,coupled_wave
from r940b_two_principal_curvatures_between_measured_times_on_the_carried_material_labels import curvature_intervals
from r940b_several_physical_times_under_fixed_Gauss_tangent_and_normal_curvature_requests import propose
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_free_first_geometric_speed_and_whole_body_physical_Dirichlet_scaling import first_velocity,TrueEnergy
from r940b_full_time_bounds_on_composed_multitime_rotations_and_the_actual_energy_scale import AllTimeRows,Orbit,contact_intervals
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    RULES as PREVIOUS,checkpoint_io,actual,Fields,Samples,ID,Atlas,sites,brief,SCIENCE,listify,measured,material_contacts,
    source,MomentProjection,locate,certify)
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import label
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration

RULES=PREVIOUS+((151,288,.263,33),)
NEW=(161,304,.587,35)


def initial_size(grids,floor):
    points=[];labels=[]
    for j,g in enumerate(grids):
        v=ConvexHull(g.Y[:,0]).vertices;points.append(g.Y[v,0]);labels.extend((j,label(g,i)) for i in v)
    D,(i,k)=diameter(np.vstack(points))
    return max(floor,D),dict(measured=D,sites=(labels[i],labels[k]),previous_lower=floor)


def initial_anchors(rows,path):
    a=rows.atlas;end=rows.read(path,1.)[:,0];x=a.Y[:,0]
    result=[];five,_=five_material_chord(x,end)
    if five is not None:result.append((a.ids[np.asarray(five['indices'],int)],np.asarray(five['weights']), 'five fixed initial labels'))
    # An independent literal two-point lower witness, allowing increasing or decreasing separation.
    span0=np.linalg.norm(x[:,None,:]-x[None,:,:],axis=-1);span1=np.linalg.norm(end[:,None,:]-end[None,:,:],axis=-1)
    i,j=np.unravel_index(np.argmax(abs(span1-span0)),span0.shape)
    if i!=j:result.append((a.ids[[i,j]],np.array([.5,-.5]),'signed pair on the returned material sphere'))
    return result


def retained(r,old):
    if not np.isfinite([r[k] for k in ('eta','point_eta','curvature','ball','lower')]).all():return False
    return r['curvature']<=max(1.,old['curvature'])+3.e-8 and r['ball']<=max(3.e-8,old['ball'])+2.e-10


def union(reports,D):
    return dict(eta=max(r['eta'] for r in reports),point_eta=max(r['point_eta'] for r in reports),
                curvature=max(r['curvature'] for r in reports),ball=max(r['ball'] for r in reports),
                lower_over_sampled_D=max(r['lower'] for r in reports)/D)


def diagnosis(a,body,D):
    peak=curv=lower=linear=quadratic=0.;shape_peaks=[]
    for t in (0.,.08,.19,.33,.5,.67,.84,1.):
        y=a.read(body,t);e,k,*_=spectra(y,a.atlas.h)
        if body.wave is not None:
            z=body.model.clock(t);dq=body.wave_gain*body.wave.at(body.wave.C,z)
            A=a.atlas.L@y[:,1:3];D1=a.atlas.L@a.atlas.delta(dq)[:,1:3];T=A-D1
            lin=T@D1.swapaxes(1,2)+D1@T.swapaxes(1,2)
            linear=max(linear,float(np.max(abs(np.linalg.eigvalsh(lin)))))
            quadratic=max(quadratic,float(np.linalg.eigvalsh(D1@D1.swapaxes(1,2))[:,-1].max()))
        curvatures=np.max(abs(k),axis=1);ix=int(np.argmax(curvatures));curv=max(curv,float(curvatures[ix])*.1*D)
        shape_peaks.append(int(a.atlas.ids[ix]));peak=max(peak,float(np.max(abs(e))))
        if t in (.33,.67,1.):
            lower=max(lower,float(registration(a.atlas.Y[:,0],y[:,0],8)['lower']))
    return dict(point_eta=peak,curvature=curv,lower=lower,physical_curvature_label_indices=shape_peaks,
                max_sampled_additive_linear_Gram=linear,
                max_sampled_additive_positive_quadratic_Gram=quadratic)


def main(donor,previous,out,branch_index=None):
    out.mkdir(parents=True,exist_ok=True);st=dict(parent='46561892234',complete=False,branches=[],fixed_metric=ID,
        continuous_relative_Gram_verified=False,reach_verified=False,material_amplitude_verified=False);arrays={}
    @checkpoint_io
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'joint.tmp.npz';np.savez_compressed(p,**arrays);p.replace(out/'joint-material-time-xyz-rotations.npz')
    try:
        p,prior=source(previous,'two-unitary-exact-position-arcs.npz')
        if int(prior['source_run'])!=46551835164 or prior['fixed_metric']!=ID:
            raise ValueError('wrong physical energy return')
        complete=[i for i,b in enumerate(prior['branches']) if b.get('index')==i and b.get('held_out') and b.get('final')]
        if not prior['complete']:
            if (int(st['parent'])!=46561892234 or prior.get('error')!='ArithmeticError: ill-conditioned measured exact-gradient space'
                or complete!=[0] or branch_index!=0 or prior['branches'][0]['new_spatial']!=0
                or len(prior['branches'][0]['full'])!=7 or prior['exclusive_scientific_ns']!=2886603261346):
                raise ValueError('partial input does not contain the returned complete first branch')
        selected_branches=complete if branch_index is None else [branch_index]
        if not selected_branches or any(i not in complete for i in selected_branches):
            raise ValueError('selected energy branch has no complete physical return')
        st.update(continued_branch_indices=selected_branches,source_whole_complete=bool(prior['complete']),
                  source_exclusive_nanoseconds_as_reported=prior['exclusive_scientific_ns'])
        with np.load(p,allow_pickle=False) as f:
            d={k:f[k] for k in f.files if k.startswith(('origin_','frame_','lift_','from0_','fromq_','accepted_')) or k in
                ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices')}
        arrays.update(d)
        @measured('B11_remaining_multitime_full_physical_selection_scaled_and_unscaled_free_first_and_flat_first')
        def compute():
            world,_=actual(donor);fields=Fields();gs=[Samples(world,fields,*r[:3]) for r in RULES];held=Samples(world,fields,*NEW[:3])
            D,info=initial_size([*gs,held],prior['sampled_D']);st.update(sampled_D=D,initial_D_witness=info)
            quad=MomentProjection(world,d)
            for i in selected_branches:
                old=prior['branches'][i]
                m=ReturnedModel(quad,d,i);E=TrueEnergy(m);parent=returned_path(m,d,i,old,E)
                record=dict(index=i,new_spatial=0,new_material=0,preview=[],physical=[],candidates=[]);st['branches'].append(record)
                contacts=[[(name,locate(g,a),locate(g,b),int(s)) for name,a,b,s in cc]
                          for g,cc in zip(gs[:-1],old['retained_ordered_contact_labels'],strict=True)]
                co,hot=material_contacts(gs[-1],old['held_out']);contacts.append(co)
                cp=old['held_out']['curvature_site'][1];ep=old['held_out']['point_metric_peak'][1];bp=old['held_out']['ball_site'][1]
                g=gs[-1];ic,im,bs,bt=[locate(g,h) for h in (cp,ep,bp['source'],bp['target'])]
                active=np.unique(np.r_[sites(g,470),hot,ic,im,bs,bt,[v for _,a,b,_ in co for v in (a,b)]]).astype(int)
                row=AllTimeRows(Atlas(g,d,active),m);null=JointPlanes([],[],[]);windows=[(0.,.35)]
                simple=Orbit(parent,[null],windows,0.,None,0.);anchors=initial_anchors(row,simple)
                record['parent_global_energy_sample']=old.get('measured_energy_relative_to_initial')
                protected=[(bs,(0,1,2)),(bt,(0,1,2))]
                joint,gaps=propose(m,row,simple,.985,[
                    ([(im,(1,2)),(ic,(1,2,3,4,5))],[]),
                    ([(im,(1,2)),(ic,(3,4,5))],protected)],anchors,D,(.36,.68,1.))
                record['finite_time_completions']=gaps
                # Independent of the multi-jet range, a whole-space dilation and free metric velocity remain available.
                offers=[([null],windows,0.,None,0.,E,dict(kind='whole-space energy scale only'))]
                velocities={}
                for normed in (False,True):
                    rr,stat=first_velocity(m,row.atlas,parent,normed);velocities[normed]=rr
                    record.setdefault('true_first_velocity_fits',[]).append(stat)
                    for j,r in enumerate(rr):
                        for x in (.25,1.):
                            offers.append(([null],windows,0.,r,x,E if normed else None,dict(kind='free initial physical velocity',fit=j)))
                for j,(ops,win,why) in enumerate(joint):
                    for gain in (.08,.35,1.):
                        offers.append((ops,win,gain,None,0.,None,dict(kind='multitime physical rotation',completion=j)))
                    offers.append((ops,win,.35,None,0.,E,dict(kind='multitime and all-coordinate scale',completion=j)))
                    if velocities[True]:
                        offers.append((ops,win,.35,velocities[True][0],.5,E,dict(kind='multitime plus free first and scale',completion=j)))
                lookup={int(k):j for j,k in enumerate(active)}
                wave_pairs=[(lookup[a],lookup[b],sign,gs[-1].orientation[a]) for _,a,b,sign in co if a in lookup and b in lookup]
                waves,wave_notes=wave_fields(m,row,simple,D,anchors,(.36,.68,1.),wave_pairs)
                joint_field,model_read=coupled_wave(m,row,simple,waves,D,wave_pairs,anchors,(.19,.36,.5,.68,.84,1.))
                if model_read is not None:wave_notes.append(model_read)
                if joint_field is not None:waves.append((joint_field,model_read))
                record['actual_fitted_nonorthogonal_fields']=wave_notes;wave_ids={}
                for k,(wave,_) in enumerate(waves):
                    for v in (.04,.18,.60,1.):
                        ix=len(offers);wave_ids[ix]=(wave,v)
                        offers.append(([null],windows,0.,None,0.,None,dict(kind='nonorthogonal finite-width full Cartesian field',fit=k,gain=v)))
                paths=[];short=[]
                for j,(ops,win,rate,first,initial_gain,en,why) in enumerate(offers):
                    h=Orbit(parent,ops,win,rate,first,initial_gain,en)
                    if j in wave_ids:h.wave,h.wave_gain=wave_ids[j]
                    paths.append(h)
                    obs=diagnosis(row,h,D);record['preview'].append(dict(index=j,design=why,scale=rate,first=initial_gain,
                        rotation_part_has_recomputed_energy_scale=en is not None,additive_cartesian_field=h.wave is not None,measure=obs))
                    short.append((j,obs))
                selected=[]
                wave_short=[v for v in short if v[0] in wave_ids]
                if wave_short:
                    selected.append(min(wave_short,key=lambda v:v[1]['point_eta']+3*max(0.,v[1]['curvature']-1.)-.8*v[1]['lower']/D)[0])
                for order in (lambda v:v[1]['point_eta'],lambda v:max(0.,v[1]['curvature']-1.)+v[1]['point_eta']-.6*v[1]['lower']/D,
                              lambda v:-v[1]['lower']/D+2*max(0.,v[1]['curvature']-1.)):
                    for j,_ in sorted(short,key=order)[:2]:
                        if j not in selected:selected.append(j)
                selected=selected[:5];read={j:[] for j in selected};before={};live=[]
                parent_preview=diagnosis(row,simple,D)
                curvature_ids={lookup[int(v)] for v in parent_preview['physical_curvature_label_indices']+[ic,im,bs,bt]}
                for j in selected:curvature_ids.update(lookup[k] for k in record['preview'][j]['measure']['physical_curvature_label_indices'])
                for a0,a1,_,_ in wave_pairs:curvature_ids.update((a0,a1))
                curvature_ids=sorted(curvature_ids)
                old_shape=curvature_intervals(row,simple,curvature_ids,D)
                record['inherited_principal_curvatures_between_time_nodes']=dict(parent=old_shape,candidates=[])
                old_contacts=contact_intervals(row,simple,wave_pairs,D)
                record['inherited_label_time_bounds']=dict(parent=old_contacts,candidates=[])
                for j in selected:
                    rr=contact_intervals(row,paths[j],wave_pairs,D)
                    old_peak=old_contacts['measured_max_defect'];peak=rr['measured_max_defect']
                    # Only a real sampled violation affects this guard. A loose upper bound remains an open interval.
                    acceptable=peak is None or peak<=max(3.e-8,old_peak)+2.e-10
                    record['inherited_label_time_bounds']['candidates'].append(dict(index=j,passed=acceptable,observation=rr))
                    sh=curvature_intervals(row,paths[j],curvature_ids,D)
                    shape_kept=(sh['measured_peak']<=max(1.,old_shape['measured_peak'])+3.e-8)
                    record['inherited_principal_curvatures_between_time_nodes']['candidates'].append(dict(index=j,passed=bool(shape_kept),observation=sh))
                    if acceptable and shape_kept:live.append(j)
                save()
                for k in (10,9,8,0,7,6,3,5,4,2,1):
                    if not live:break
                    tab=AllTimeRows(Atlas(gs[k],d,np.arange(gs[k].n)),m)
                    base=brief(tab.measure(simple,D,contacts[k],RULES[k][3],True,12));before[k]=base
                    nextlist=[]
                    for j in live:
                        obs=brief(tab.measure(paths[j],D,contacts[k],RULES[k][3],True,12));read[j].append((k,obs))
                        if retained(obs,base):nextlist.append(j)
                    live=nextlist;record['physical']=[dict(index=j,grids=list(rr)) for j,rr in read.items()];save()
                best=None
                if live:
                    before_union=union(before.values(),D)
                    for j in live:
                        new=union([q for k,q in read[j]],D)
                        def merit(r):
                            return (max(0.,r['eta']-1.e-6)+2*max(0.,r['curvature']-1.)
                                    +60*max(0.,r['ball'])/D**2+1.5*max(0.,.3-r['lower_over_sampled_D']))
                        improvement=merit(new)-merit(before_union)
                        record['candidates'].append(dict(index=j,union=new,change=improvement))
                        if improvement<-1.e-10 and (best is None or improvement<best[0]):best=improvement,j
                if best is None:
                    body=simple
                    record['final_at_the_new_pooled_D']=[(k,before[k]) for k in sorted(before)]
                    record['unrequested_at_new_pooled_D']=[k for k in range(len(gs)) if k not in before]
                    record['preserved_parent_measurements_at_original_sampled_D']=old['final']+[brief(old['held_out'])]
                else:
                    j=best[1];body=paths[j];record.update(new_spatial=1,selected=j,final=[x for k,x in sorted(read[j])])
                    record['joint_windows']=body.windows;record['joint_gain']=body.gain;record['free_first_gain']=body.first_gain
                    record['recomputed_whole_space_energy_scale']=body.energy is not None
                    record['inherited_whole_space_energy_scale']=parent.energy is not None
                    record['positive_scale_on_rotational_part']=(body.energy is not None or parent.energy is not None)
                    record['extra_cartesian_field_after_that_scale']=body.wave is not None
                    record['total_dirichlet_energy_claimed_constant']=False
                    for k,op in enumerate(body.ops):
                        arrays[f'accepted_joint_e_{i}_{k}']=op.e;arrays[f'accepted_joint_h_{i}_{k}']=op.h
                        arrays[f'accepted_joint_angles_{i}_{k}']=op.angles
                    if body.first is not None:arrays[f'accepted_first_generator_{i}']=body.first.matrix
                    if body.wave is not None:
                        arrays[f'accepted_actual_cartesian_wave_{i}']=body.wave.C
                        arrays[f'accepted_actual_cartesian_wave_times_{i}']=body.wave.knots
                        record['accepted_nonorthogonal_field_gain']=body.wave_gain
                record['observed_parent_after_D_update']=[(k,before[k]) for k in sorted(before)]
                record['marked_noncongruence']=certify(d,fields,m.nodes,body)
                record['full_defining_energy_at_23_times']=[E.replay(body,float(z)) for z in np.linspace(0,1,23)]
                record['max_sampled_absolute_relative_total_energy_change']=max(abs(item['relative_true_scaled_change_from_initial'])
                    for item in record['full_defining_energy_at_23_times'])
                record['additive_field_after_the_rotational_energy_scale']=body.wave is not None
                record['total_dirichlet_energy_claimed_constant']=False
                tab=AllTimeRows(Atlas(held,d,np.arange(held.n)),m);record['held_out']=tab.measure(body,D,(),NEW[3],True,16);save()
            st['complete']=True
        compute()
    except Exception as e:st['error']=str(e);raise
    finally:
        save();print(json.dumps(dict(parent=st['parent'],complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),
            branches=[dict(index=b['index'],new_spatial=b['new_spatial'],marked_noncongruence=b.get('marked_noncongruence'),
                           additive_field_after_scale=b.get('additive_field_after_the_rotational_energy_scale'),
                           max_sampled_absolute_relative_total_energy_change=b.get('max_sampled_absolute_relative_total_energy_change'),
                           held_out=brief(b.get('held_out',{}))) for b in st['branches']],
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in ('donor','previous','out'):p.add_argument(v,type=Path)
    p.add_argument('--branch-index',choices=(0,1),type=int)
    a=p.parse_args();main(a.donor,a.previous,a.out,a.branch_index)
