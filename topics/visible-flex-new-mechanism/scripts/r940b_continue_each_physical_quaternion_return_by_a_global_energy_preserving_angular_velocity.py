"""Recover both true physical paths and move their global exact differentials by two noncommuting Cayley operations."""
import argparse,json
from functools import wraps
from time import perf_counter_ns
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK,measured


def checkpoint_io(fn):
    @wraps(fn)
    def call(*args,**kwargs):
        frame=STACK[-1] if STACK else None;start=perf_counter_ns()
        try:return fn(*args,**kwargs)
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-start
    return call

from pathlib import Path
import numpy as np
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import (
    actual,Fields,Samples,ID,Atlas,carried,sites,assess,brief,good,objective,phase_zero_diameter,SCIENCE,listify)
from r940b_continue_each_true_positive_frame_with_actual_material_pair_deformation import material_contacts


from r940b_continue_the_actual_two_green_rotations_with_quadratic_quaternion_fields_and_union_geometry import (
    RULES as Q_RULES,physical,joint_summary,trade)
from r940b_two_noncommuting_rotation_fields_from_desingularized_green_material_loads import MomentProjection
from r940b_energy_preserving_reduced_exact_form_rotations_on_the_returned_B11_positions import ExactPositions,Rotor,PlaneArc,anchor_arcs
from r940b_continue_the_returned_global_material_paths_with_the_full_closed_mean_coordinate_jacobian import locate
from r940b_directed_marked_tetrahedron_velocity_on_the_true_first_arc import certify
from r940b_joint_finite_cayley_velocities_under_three_gram_and_ordered_contact_residuals import fitted_directions
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy,ScaledMotion as Motion,AllTimeRows as SpatialRows,first_velocity

RULES=Q_RULES+((143,272,.813,31),)
def source(path,name):
    a=next(path.rglob(name));return a,json.loads(a.with_name('summary.json').read_text())


def main(donor,mean,positive,joint,rotation,green,previous,out,partial=None):
    out.mkdir(parents=True,exist_ok=True);store={}
    st=dict(source_run=46551835164,fixed_metric=ID,branches=[],complete=False,whole_reach_verified=False,
            continuous_material_metric_verified=False,material_amplitude_verified=False)
    @checkpoint_io
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        tmp=out/'state.tmp.npz';np.savez_compressed(tmp,**store);tmp.replace(out/'two-unitary-exact-position-arcs.npz')
    try:
        p,parent=source(previous,'homogeneous-quaternion-positions.npz')
        if not parent['complete'] or parent['parent']!=46546835910 or parent['fixed_metric']!=ID:raise ValueError('different quaternion return')
        _,old=source(mean,'mean-field-registered-shapes.npz')
        history=[source(source_path,name)[1] for source_path,name in (
            (positive,'physical-positive-frames.npz'),(joint,'endpoint-design-bodies.npz'),
            (rotation,'rotation-exact-part-bodies.npz'),(green,'finite-Green-rotation-bodies.npz'))]
        with np.load(p,allow_pickle=False) as a:
            d={k:a[k] for k in a.files if k.startswith(('origin_','frame_','accepted_')) or k in (
              'ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices')}
        common=('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices')
        for k in common:store[k]=d[k]
        earlier=None
        if partial is not None:
            qpath,earlier=source(partial,'two-unitary-exact-position-arcs.npz')
            if (earlier['complete'] or earlier['source_run']!=46551835164 or earlier['fixed_metric']!=ID
                or earlier['error']!='ArithmeticError: ill-conditioned measured exact-gradient space'
                or len(earlier['branches'])!=1 or earlier['branches'][0]['index']!=0
                or earlier['branches'][0]['new_spatial']!=0 or len(earlier['branches'][0]['full'])!=7
                or 'held_out' not in earlier['branches'][0] or earlier['exclusive_scientific_ns']!=2886603261346):
                raise ValueError('the stored result is not the completed first orbit and unfinished second factorization')
            with np.load(qpath,allow_pickle=False) as saved:
                for k in common:
                    if not np.array_equal(saved[k],d[k]):raise ValueError('the original physical fields differ: '+k)
                for i,rule in enumerate(parent['branches']):
                    original=d[f'accepted_{i}'] if rule['new_spatial'] else d[f'origin_{i}']
                    if not np.array_equal(saved[f'origin_{i}'],original) or not np.array_equal(saved[f'frame_{i}'],d[f'frame_{i}']):
                        raise ValueError('mismatched physical quaternion parent branch '+str(i))
                store.update({k:saved[k] for k in saved.files})
            st['branches']=list(earlier['branches'])
            st.update(inherited_completed_branch=0,continued_partial_run=46561892234,
                      earlier_exclusive_scientific_ns=earlier['exclusive_scientific_ns'])
            save()

        @measured('B11_remaining_finite_energy_preserving_time_orbits_and_selected_true_geometry')
        def solve():
            f=Fields();world,_=actual(donor);grids=[Samples(world,f,*r[:3]) for r in RULES];extra=Samples(world,f,151,288,.263)
            D=float(earlier['sampled_D']) if earlier is not None else max(parent['sampled_D'],phase_zero_diameter(extra))
            st.update(sampled_D=D,original_material_partners=parent['original_material_partners'])
            quadrature=MomentProjection(world,d);independent=MomentProjection(world,d,15,47)
            for i,prior in enumerate(parent['branches']):
                if earlier is not None and i==0:continue
                nodes=d[f'accepted_{i}'] if prior['new_spatial'] else d[f'origin_{i}'];frame=d[f'frame_{i}']
                if np.any(nodes[0]) or np.any(frame[0]):raise ValueError('changed material phase-zero state')
                store[f'origin_{i}']=nodes;store[f'frame_{i}']=frame
                m=ExactPositions(quadrature,nodes,frame);store[f'lift_{i}']=m.lift;store[f'from0_{i}']=m.from0;store[f'fromq_{i}']=m.fromq
                controls=m.controls();energy=TrueEnergy(m);zero_generator=Rotor(np.zeros((3*m.m,3*m.m)))
                zero=Motion(m,zero_generator,zero_generator,0.);b=dict(index=i,measured_scalar_dimension=m.m,whitening_error=m.mean_error,
                    candidates=[],full=[],new_spatial=0,new_material=0,weighted_gradient_factorization=m.gradient_factorization);st['branches'].append(b)
                cp176=old['branches'][i]['protected_fine']
                contacts=[carried(grids[0],old['original_material_partners']),[],[],cp176['raw']+cp176['registered']]
                last=None
                for k,summary in enumerate([old,*history,parent],start=4):
                    co,last=material_contacts(grids[k],summary['branches'][i]['held_out']);contacts.append(co)
                if len(contacts)!=len(grids):raise ArithmeticError('incomplete retained spatial contacts')
                b['retained_ordered_contact_labels']=[[(str(name),
                    (str(g.names[src]),*map(float,g.material[src])),(str(g.names[dst]),*map(float,g.material[dst])),int(sign))
                    for name,src,dst,sign in cc] for g,cc in zip(grids,contacts,strict=True)]
                ids=np.unique(np.r_[sites(grids[-1],530),last,[h for _,a,b0,_ in contacts[-1] for h in (a,b0)]]).astype(int)
                preview=SpatialRows(Atlas(grids[-1],d,ids),m)
                lockrow=prior['held_out'];cx=locate(grids[-1],lockrow['curvature_site'][1])
                ball=lockrow['ball_site'][1];source_id=locate(grids[-1],ball['source']);target_id=locate(grids[-1],ball['target'])
                # All three labels were included by the same rule's hot/contacts list.
                locks=[(cx,(0,1,2,3,4,5)),(source_id,(0,1,2)),(target_id,(0,1,2))]
                joint=fitted_directions(m,preview.atlas,contacts[-1],D,controls)
                b['finite_cayley_models']=[z[2] for z in joint]
                controls.extend(z for z in joint if z[0] is not None)
                offers=[]
                for j,(u,v,detail) in enumerate(controls):
                    store[f'controls_{i}_{j}']=np.stack([u,v]);a1=Rotor(m.matrix(u));a2=Rotor(m.matrix(v))
                    offers.append((a1,a2,dict(generator_kind='pointwise angular generator projected to integrable fields',**detail),
                                   (.012,.065,.20,.50,1.)))
                for fixed in (locks,[]):
                    for a1,a2,detail in anchor_arcs(m,preview.atlas,fixed,D):
                        j=len(offers);store[f'plane_{i}_{j}']=np.stack((a1.e,a1.h));store[f'turn_{i}_{j}']=np.array(a1.angle)
                        offers.append((a1,a2,detail,(.015,.065,.2,.55,1.)))
                zero_id=len(offers)
                offers.append((zero_generator,zero_generator,dict(generator_kind='unchanged source with true all-time positive energy scale'),(0.,)))
                first_ids=[];b['first_velocity_fits']=[]
                for en in (False,True):
                    vv,rr=first_velocity(m,preview.atlas,zero,en);b['first_velocity_fits'].append(dict(normalized=en,results=rr))
                    for op in vv:
                        first_ids.append((len(offers),en))
                        offers.append((op,zero_generator,dict(generator_kind='free first physical velocity',fitted_with_whole_scale=en),(.12,.50,1.)))
                offerings=[];raw=[];row_index={}
                def offer(j,g,scaled):
                    a1,a2,detail,_=offers[j]
                    path=Motion(m,a1,a2,g,energy if scaled else None)
                    obs=brief(preview.measure(path,D,(),11,False,5))
                    row_index[j]['preview'].append(dict(gain=g,whole_space_scale=scaled,measure=obs))
                    if obs['curvature']<1.10:offerings.append((j,g,scaled,obs))
                    return obs
                for j,(a1,a2,detail,scales) in enumerate(offers):
                    row=dict(index=j,detail=detail,preview=[]);row_index[j]=row;b['candidates'].append(row)
                    if j==zero_id:
                        offer(j,0.,True);continue
                    for g in scales:
                        if j<zero_id:raw.append((j,g,offer(j,g,False)))
                        else:offer(j,g,dict(first_ids)[j])
                scaled_seeds=[]
                for order in (lambda v:v[2]['point_eta'],lambda v:-v[2]['lower'],lambda v:v[2]['point_eta']-1.25*v[2]['lower']/D):
                    for j,g,_ in sorted(raw,key=order)[:2]:
                        if (j,g) not in scaled_seeds:scaled_seeds.append((j,g))
                for j,g in scaled_seeds:offer(j,g,True)
                save()
                candidates=[(zero_id,0.,True)]
                def take(rows,order):
                    for j,g,scaled,_ in sorted(rows,key=order):
                        if (j,g,scaled) not in candidates:
                            candidates.append((j,g,scaled));break
                quality=lambda z:z[3]['point_eta']-1.25*z[3]['lower']/D
                take([z for z in offerings if z[2] and z[0]!=zero_id],quality)
                take([z for z in offerings if z[0]>zero_id],quality)
                take([z for z in offerings if not z[2]],quality)
                for order in (lambda z:z[3]['point_eta'],lambda z:-z[3]['lower'],quality):take(offerings,order)
                paths={(j,g,en):Motion(m,*offers[j][:2],g,energy if en else None) for j,g,en in candidates[:7]}
                baseline=prior['final']+[prior['held_out']]
                if D!=parent['sampled_D']:
                    baseline=[brief(assess(Atlas(g,d,np.arange(g.n)),nodes,frame,D,contacts[k],RULES[k][3])) for k,g in enumerate(grids)]
                # The old cubic and the new Cayley curve get the same secant estimator for model selection.
                initial=[];pending={key:[] for key in paths}
                for k in (9,8,7,6,5,0,4,3,1,2):
                    a=SpatialRows(Atlas(grids[k],d,np.arange(grids[k].n)),m)
                    eta,site,rem=a.envelope(zero,10);base=brief(baseline[k]).copy()
                    base.update(old_cubic_bound=base['eta'],eta=eta,time_Gram_peak=site,whole_time_tangent_secant_remainder_max=rem)
                    initial.append((k,base))
                    for key,path in paths.items():
                        if all(physical(r) for _,r in pending[key]):
                            obs=a.measure(path,D,contacts[k],RULES[k][3],True,10);pending[key].append((k,brief(obs)))
                    b['full']=[dict(model=j,gain=g,whole_space_scale=en,observations=obs) for (j,g,en),obs in pending.items()];save()
                    del a
                b['baseline']=[v for _,v in sorted(initial)];before=joint_summary(b['baseline'],D);b['sampled_union_before']=before;ok=[]
                for key,read in pending.items():
                    if len(read)==len(grids) and all(physical(r) for _,r in read):
                        obs=joint_summary([r for _,r in read],D);gain=trade(obs,before)
                        if gain<-1.e-10:ok.append((gain,key,read))
                if ok:
                    _,key,read=min(ok,key=lambda z:z[0]);path=paths[key];j,g,en=key
                    b.update(new_spatial=1,selected_model=j,selected_gain=g,positive_whole_space_scale=en,scale_epsilon=energy.epsilon,final=[r for _,r in sorted(read)],
                            directed_material_upper=None)
                    if hasattr(path.a,'matrix'):
                        store[f'accepted_generator_A_{i}']=path.a.matrix;store[f'accepted_generator_B_{i}']=path.b.matrix
                        b['accepted_operator']='two Cayley factors'
                    else:
                        store[f'accepted_plane_{i}']=np.stack((offers[j][0].e,offers[j][0].h))
                        store[f'accepted_plane_angle_{i}']=np.array(offers[j][0].angle)
                        b['accepted_operator']='signed-moment real coefficient-plane rotation'
                    store[f'accepted_gain_{i}']=np.array(g)
                else:
                    path=zero;b.update(final=baseline,positive_whole_space_scale=False,directed_material_upper=prior['directed_material_upper'])
                b['physical_energy_reads']=m.replay(path,independent,np.linspace(0,1,19))
                b['measured_energy_relative_to_initial']={}
                for rule_name in ('defining','independent'):
                    e0=b['physical_energy_reads'][0][rule_name]['parent']
                    if not np.isfinite(e0) or e0<=0:raise ArithmeticError('nonpositive initial Dirichlet energy')
                    b['measured_energy_relative_to_initial'][rule_name]=[
                        dict(t=v['t'],parent_signed=v[rule_name]['parent']/e0-1.,
                            actual_signed=v[rule_name]['finite_correction']/e0-1.) for v in b['physical_energy_reads']]
                b['positive_scale_readback']=[energy.replay(path,float(z)) for z in np.linspace(0,1,19)]
                b['marked_noncongruence']=certify(d,f,nodes,path)
                held=SpatialRows(Atlas(extra,d,np.arange(extra.n)),m);b['held_out']=held.measure(path,D,(),33,True,12)
                b['actual_shape_law']='rho(z)[(X+B q(z)) sqrt(P(z))+B lift (R_B(g z²) R_A(g z)−I)c(z)]; rho=1 or sqrt((E(0)+eps)/(E(z)+eps)) from this actual field'
                save()
            st['complete']=True
        solve()
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),sampled_D=st.get('sampled_D'),
             branches=[dict(index=b['index'],new_spatial=b['new_spatial'],trials=len(b['full']),
                       measured_energy_relative_to_initial=b.get('measured_energy_relative_to_initial'),
                       marked_noncongruence=b.get('marked_noncongruence'),held_out=brief(b.get('held_out',{})))
                       for b in st['branches']],exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','mean','positive','joint','rotation','green','previous','out'):p.add_argument(k,type=Path)
    p.add_argument('--partial',type=Path)
    a=p.parse_args();main(a.donor,a.mean,a.positive,a.joint,a.rotation,a.green,a.previous,a.out,a.partial)
