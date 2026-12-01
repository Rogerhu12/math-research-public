"""Restore both actual registered and physical branches of the completed dual-packet return."""
import numpy as np
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import source,checkpoint_io,MomentProjection
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import load_arrays
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import DeformedSurface,key
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import Profile,MovingAxis
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import SphereShears,SavedTwist,moved

read_report=checkpoint_io(source)


class Received:
    def __init__(self,body,explore,sp,mp):
        self.body=body;self.explore=explore;self.sp=sp;self.mp=mp
    def at(self,g,t,registered):
        maps=self.mp if registered else []
        y=self.body.surface_at(g,float(t),self.explore,self.sp,maps)
        S=moved(g.sphere,float(t),maps) if maps else g.sphere
        return y,S


def receive(donor,energy,twist,latest):
    ep,er=read_report(energy,'two-unitary-exact-position-arcs.npz')
    tp,ts=read_report(twist,'physical-height-packets.npz')
    fp,st=read_report(latest,'joint-cap-spatial-and-material-state.npz')
    if not (st['complete'] and st['parent_run']==46592585446 and st['fixed_metric']==ID and
            ts['complete'] and ts['selected_design']==0 and ts['exploratory_updates']==3 and er['complete']):
        raise ValueError('the expected completed B1 packet states are missing')
    e,td,fd=map(load_arrays,(ep,tp,fp));world,_=actual(donor);f=Fields();surf=DeformedSurface(world,f,e)
    pm=ReturnedModel(MomentProjection(world,e),e,1);path=returned_path(pm,e,1,er['branches'][1],TrueEnergy(pm))
    desc=next(k for k in ts['design'] if k['id']==0)
    op=MovingAxis(np.asarray(desc['origin']),np.asarray(desc['axis']),np.asarray(desc['transverse_direction']),
                  Profile(desc['lower'],desc['upper']),np.asarray(desc['co']),desc['sweep'])
    initial=next(z for z in ts['branches'] if z['design']==0)
    original=[(td[f'centres_0_{j}'],v['width'],v['degree'],td[f'co_0_{j}'],v['gain'])
              for j,v in enumerate(initial['rounds']) if 'chosen' in v]
    if len(original)!=3:raise ValueError('incomplete previous spatial body')
    body=SavedTwist(surf,path,op,original);incs=[]
    for exp,rec in zip((False,True),st['branches'],strict=True):
        sp=[];mp=[]
        for k in rec['rounds']:
            m=k.get('selected_map')
            if m:
                a=SphereShears(m['axes'],m['controls']);a.axes=np.asarray(m['axes']);mp.append(a)
            a=k.get('selected_spatial')
            if a:
                tag=a['storage_key']
                sp.append((fd['centres_'+tag],a['width'],a['degree'],fd['co_'+tag],a['gain']))
        if rec['stored_updates']!=[len(sp),len(mp)]:raise ValueError('missing a received cap packet update')
        incs.append(Received(body,exp,sp,mp))
    true_selected=(int(st['selected_exploratory_source']) if st['new_spatial'] or st['new_material'] else None)
    baseline=incs[true_selected] if true_selected is not None else Received(body,False,[],[])
    tags={key(v) for v in st['material_labels']};pairs={(key(a),key(b),int(s)) for a,b,s in st['carried_contacts']}
    tags.update(key(v) for v in st['current_diameter_labels'])
    def take(v):
        if isinstance(v,dict):
            if 'metric_label' in v and 'curvature_label' in v:
                tags.update(key(v[k]) for k in ('metric_label','curvature_label'))
                for w in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(w['source']),key(w['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(w['sign'])))
            else:
                for x in v.values():take(x)
        elif isinstance(v,list):
            for x in v:take(x)
    take(st['branches'])
    for p in ts['cap_labels']:tags.update(key(w) for w in p)
    return surf,f,st,ts,incs,baseline,sorted(tags),sorted(pairs)
