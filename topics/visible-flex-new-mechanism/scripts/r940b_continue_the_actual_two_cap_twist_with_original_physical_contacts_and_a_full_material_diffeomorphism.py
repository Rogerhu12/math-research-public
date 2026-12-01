"""Continue the actual B1 cap packets through material shears, physical curvature repair and rotation cells."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,SCIENCE,listify,measured)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import DeformedSurface,Labels,reading,key,label,merit,combined
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import Profile,MovingAxis,volume_inertia,packet_certificate
from r940b_continue_the_second_trajectory_by_full_cap_rotations_and_volume_moments import quadrature
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import solve
from r940b_directed_first_marker_departure_on_the_actual_two_cap_twist import certify as marked_departure
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import (
    SphereShears,SavedTwist,moved,coverage,material_directions)


def pooled(tab,D):
    return combined([r for table in tab for r in table],D)


def short(rows,D):
    return dict(union=combined(rows,D),phases=[{k:v[k] for k in ('time','metric_label','curvature_label','eta',
        'curvature','ball','free_ball','all_eight_ordered_and_signed_contact_extrema','original_ordered_contact',
        'material_lower','material_finite_upper','finite_upper_alignment_label_count')} for v in rows])


def collect(st):
    sites=set(key(p) for p in st['carried_material_labels'])
    pairs={(key(a),key(b),int(s)) for a,b,s in st['ordered_contacts']}
    for obj in [st['true_independent']]+st['previous_on_new_rules']+[v['training'] for v in st['design'] if 'training' in v]:
        for r in obj['phases']:
            sites.update((key(r['metric_label']),key(r['curvature_label'])))
            for w in r['ordered']:
                a=key(w['source']);b=key(w['target']);sites.update((a,b))
                if a!=b:pairs.add((a,b,int(w['sign'])))
    for a,b,_ in pairs:sites.update((a,b))
    return sorted(sites),sorted(pairs)


def main(donor,energy,parent,out):
    out.mkdir(parents=True,exist_ok=True)
    ep,er=source(energy,'two-unitary-exact-position-arcs.npz')
    pp,state=source(parent,'physical-height-packets.npz')
    if (not state['complete'] or state['fixed_metric']!=ID or state['previous_run']!=46587462699 or
        state['previous_new_updates']!=0 or state['new_spatial']!=0 or state['selected_design']!=0 or
        state['exploratory_updates']!=3 or not er['complete'] or er['branches'][1]['new_spatial']!=1):
        raise ValueError('expected the actual unchanged second branch and its three-step physical cap-twist proposal')
    with np.load(ep,allow_pickle=False) as z:raw={k:z[k] for k in z.files}
    with np.load(pp,allow_pickle=False) as z:data={k:z[k] for k in z.files}
    st=dict(parent_run=46592585446,received_seed=0,previous_exploratory=3,previous_new_spatial=0,
            previous_scientific_ns=state['exclusive_scientific_ns'],complete=False,fixed_metric=ID,new_spatial=0,new_material=0,
            qualified=False,continuous_geometry_verified=False,continuous_three_Gram_verified=False,
            unlabelled_positive_gap_verified=False,branches=[])
    outdata={};timer={}
    @checkpoint_io
    def save():
        f=STACK[-1] if STACK else None
        running=max(0,perf_counter_ns()-timer['begin']-f[0]) if f is not None and f is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+running;st['science']=SCIENCE
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        p=out/'new.tmp.npz';np.savez_compressed(p,**outdata);p.replace(out/'joint-cap-spatial-and-material-state.npz')
    @measured('B1_material_and_spatial_recovery_of_the_returned_three_update_cap_trajectory_on_both_handednesses')
    def run():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1]);world,_=actual(donor);fields=Fields();surf=DeformedSurface(world,fields,raw)
        pm=ReturnedModel(MomentProjection(world,raw),raw,1);path=returned_path(pm,raw,1,er['branches'][1],TrueEnergy(pm))
        i=state['selected_design'];k=next(k for k in state['design'] if k['id']==i)
        prof=Profile(k['lower'],k['upper']);op=MovingAxis(np.array(k['origin']),np.array(k['axis']),np.array(k['transverse_direction']),prof,
                                                    np.asarray(k['co']),k['sweep'])
        source_branch=next(z for z in state['branches'] if z['design']==i)
        original=[(data[f'centres_{i}_{j}'],v['width'],v['degree'],data[f'co_{i}_{j}'],v['gain'])
                  for j,v in enumerate(source_branch['rounds']) if 'chosen' in v]
        if len(original)!=3:raise ValueError('missing one of the three actual exploratory spatial corrections')
        body=SavedTwist(surf,path,op,original)
        tags,pairs=collect(state)
        grids=[Labels(surf,fields,rule,tags,pairs,[],budget) for rule,budget in (
            ((42,63,.413),720),((59,88,.693),1060),((84,122,.391),None))]
        clouds=[];cloud_labels=[]
        for g in grids:
            hull=ConvexHull(g.Y[:,0]).vertices;clouds.append(g.Y[hull,0]);cloud_labels.extend(key(label(g,int(j))) for j in hull)
        chord,ends=diameter(np.vstack(clouds));newpair=[cloud_labels[j] for j in ends];D=max(state['sampled_D'],float(chord))
        if any(p not in g.index for p in newpair for g in grids):
            tags=sorted(set(tags).union(newpair));grids=[Labels(surf,fields,c.rule,tags,pairs,[],budget) for c,budget in zip(grids,(720,1060,None),strict=True)]
        for g in grids:
            g.large_pairs=[tuple(g.index[p] for p in newpair)]
            g.cap_packets=[np.array([g.index[key(p)] for p in group],int) for group in state['cap_labels']]
        st['current_diameter_labels']=newpair;st['current_diameter_lower']=chord
        clocks=((.28,.53,.8,.90,1.),(.14,.39,.65,.8,.86,.93,1.),tuple(np.unique(np.r_[np.linspace(0.,1.,17),.80,.90])))
        pools={g:np.unique(np.r_[np.linspace(0,g.n-1,min(210,g.n),dtype=int),[g.index[k] for k in tags]]) for g in grids}
        st.update(sampled_D=D,material_labels=tags,carried_contacts=pairs,phase_rules=clocks)
        def read(g,tt,explore,sp,mp):
            rows=[]
            for t in tt:
                y=body.surface_at(g,float(t),explore,sp,mp);r=reading(g,y,D,float(t))
                packet=packet_certificate(g.Y[:,0],y[:,0],g.cap_packets)
                r['material_lower']=max(r['material_lower'],packet['absolute_lower']);r['cap_packets']=packet;rows.append(r)
            return rows
        def score(rows,phys):
            q=pooled(rows,D);older=pooled(phys,D)
            return merit(dict(q,curvature=max(q['curvature'],older['curvature']),ball=max(q['ball'],older['ball'])),D)
        def both(g,tt,explore,sp,mp):
            rr=read(g,tt,explore,sp,mp)
            pp=read(g,tt,explore,sp,[]) if mp else rr
            return rr,pp
        quad,qw=quadrature(surf,fields,5,38,[])
        init_I=volume_inertia(quad.Y,qw,quad.orientation)
        finals=[];threshold=None
        for explore in (False,True):
            record=dict(physical_parent='restored three-update proposal' if explore else 'accepted stable parent',rounds=[])
            st['branches'].append(record);sp=[];mp=[];g,h,fine=grids
            rr,pp=both(g,clocks[0],explore,sp,mp);vr,vp=both(h,clocks[1],explore,sp,mp)
            record['initial']=dict(train=short(rr,D),validation=short(vr,D))
            if not explore:
                old_fine=read(fine,clocks[2],False,[],[]);original_union=pooled([rr,vr,old_fine],D)
                threshold=merit(original_union,D);st['stable_original_on_all_new_rules']=original_union
            save()
            for r in range(3):
                rec=dict(material=[],spatial=[]);record['rounds'].append(rec)
                samples=[(t,body.surface_at(g,t,explore,sp,mp)) for t in clocks[0]]
                axis0=np.eye(3) if r%2==0 else np.array([[1.,1.,0.],[-1.,1.,1.],[1.,-.4,1.]])
                axis0=axis0/np.linalg.norm(axis0,axis=1)[:,None]
                options,covers=material_directions(g,samples,D,axis0,pools[g]);rec['weighted_registration_cells']=covers
                baseline=score([rr,vr],[pp,vp]);best=None
                # A finite, explicit two-axis order exercises the other basin of the true material map.
                if r==0:
                    coeff=np.array([[.74,-1.12,.31,.18],[-.58,.21,1.05,-.16],[.27,-.33,.16,.45]])
                    options.extend((SphereShears(axis0,s*coeff),dict(global_signed_time_swing=s)) for s in (1.,-1.))
                for j,(m,info) in enumerate(options):
                    for gain in (1.,.38,.12):
                        p=SphereShears(m.axes,m.co*gain);mnew=mp+[p];a=read(g,clocks[0],explore,sp,mnew)
                        tr=dict(index=j,gain=gain,train=combined(a,D));rec['material'].append(tr)
                        if score([a],[pp])>baseline+.015:continue
                        b=read(h,clocks[1],explore,sp,mnew);value=score([a,b],[pp,vp]);tr['actual_score']=value
                        if value<baseline-1e-9 and (best is None or value<best[0]):best=(value,p,info,a,b)
                changed=False
                if best:
                    _,p,info,rr,vr=best;mp.append(p);changed=True
                    rec['selected_map']=dict(info,axes=p.axes,controls=p.co,whole_sphere_analytic_inverse=True)
                # Compute physical repair in its own original material labels, preserving every saved physical contact.
                orig_samples=[(t,body.surface_at(g,t,explore,sp,[])) for t in clocks[0]]
                contact=[]
                for readout in pp:
                    c={(a,b) for a,b,_ in g.carry}
                    c.update((g.index[key(w['source'])],g.index[key(w['target'])]) for w in readout['all_eight_ordered_and_signed_contact_extrema'])
                    contact.append(sorted(c))
                mdl,opts,meta=solve(g.Y,g.h,g.sphere,orig_samples,D,contact,degree=4+r,gauss_fit=True);rec['physical_model']=meta
                baseline=score([rr,vr],[pp,vp]);best=None
                for k,(co,info) in enumerate(opts):
                    for gain in (1.,.42,.13,.044):
                        step=(mdl.centres,mdl.width,mdl.degree,co,gain)
                        a,b=both(g,clocks[0],explore,sp+[step],mp)
                        q=score([a],[b]);tr=dict(offer=k,gain=gain,registered=combined(a,D),physical=combined(b,D));rec['spatial'].append(tr)
                        if q>baseline+.02:continue
                        av,bv=both(h,clocks[1],explore,sp+[step],mp);q=score([a,av],[b,bv]);tr['actual_score']=q
                        if q<baseline-1.e-9 and (best is None or q<best[0]):best=(q,step,k,info,a,b,av,bv)
                if best:
                    _,step,k,info,rr,pp,vr,vp=best;sp.append(step);changed=True
                    centers,width,degree,co,gain=step
                    sk=f'{int(explore)}_{r}';outdata['centres_'+sk]=centers;outdata['co_'+sk]=co
                    rec['selected_spatial']=dict(offer=k,parameters=info,width=width,degree=degree,gain=gain,storage_key=sk)
                save()
                if not changed:break
            a,b=both(fine,clocks[2],explore,sp,mp);q=pooled([rr,vr,a],D);phys=pooled([pp,vp,b],D)
            mm=sorted(a,key=lambda row:-row['material_lower'])[:3]
            certs=[]
            for brow in mm:
                t=brow['time'];ids=pools[fine];x=fine.Y[ids,0];y=body.surface_at(fine,t,explore,sp,mp)[ids,0]
                _,c=coverage(x,y,D,.3,250);c['time']=t;certs.append(c)
                if c['double_cover']:q['material_lower_over_sampled_D']=max(q['material_lower_over_sampled_D'],.3)
            if mp:
                test=moved(fine.sphere,1.,mp);back=moved(test,1.,mp,True)
                recov=[float(np.max(np.abs(back[:,k]-fine.sphere[:,k]))) for k in range(6)]
            else:recov=[0.]*6
            vals=[]
            for t in (.8,1.):
                m=volume_inertia(body.surface_at(quad,t,explore,sp,[]),qw,quad.orientation)
                vals.append(dict(time=t,physical_inertia=m,centered_difference=m['centered_second_moment']-init_I['centered_second_moment']))
            q['curvature']=max(q['curvature'],phys['curvature']);q['ball']=max(q['ball'],phys['ball'])
            marker=dict(strict_tetrahedron_departure=None,reason='the received initial positive frame or coefficient origin is not exactly the specified physical source')
            if np.array_equal(pm.P[0],np.eye(3)) and not np.any(pm.nodes[0]):
                marker=marked_departure(op if explore else None,(original if explore else [])+sp)
                marker['smooth_initial_energy_scale_means_the_same_defining_energy_functional_at_zero']=True
                marker['proof_uses_the_mathematical_source_and_embeddedness_hypotheses']=True
            record.update(final=q,original_physical=short(b,D),registered_final=short(a,D),volume_moments=vals,
                          directed_singular_tetrahedron=marker,
                          binary_coordinate_rotation_cover=certs,full_map_and_inverse_six_errors=recov,stored_updates=[len(sp),len(mp)])
            finals.append((merit(q,D),explore,q,sp,mp));save()
        value,explore,q,sp,mp=min(finals,key=lambda u:u[0]);good=q['curvature']<=1. and q['ball']<=3.e-8
        st.update(complete=True,selected_exploratory_source=explore,selected_final=q,finite_geometry=good,
                  selected_spatial_updates=len(sp),selected_material_updates=len(mp))
        st['independent_branch_returns']=[dict(large_parent=a[1],observed=a[2],exploratory_spatial=len(a[3]),material=len(a[4])) for a in finals]
        st['singular_tetrahedron_by_branch']=[r['directed_singular_tetrahedron'] for r in st['branches']]
        if good and value<threshold-1.e-9 and (explore or sp or mp):
            st['new_spatial']=int(bool(explore or sp));st['new_material']=int(bool(mp))
    try:run()
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','selected_exploratory_source','selected_final','finite_geometry',
            'new_spatial','new_material','selected_spatial_updates','selected_material_updates','independent_branch_returns','singular_tetrahedron_by_branch','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('donor','energy','parent','out'):parser.add_argument(k,type=Path)
    a=parser.parse_args();main(a.donor,a.energy,a.parent,a.out)
