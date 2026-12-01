"""Reconstruct the complete previous physical functions of material and time from their recorded coefficients."""
import numpy as np
from r940b_restore_the_received_complete_local_pose_and_cartesian_surface_coefficients import restore as previous
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import Bank
from r940b_change_every_local_pose_rotation_and_translation_in_one_global_dual_quaternion_sphere import ChangingBank,apply
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key
from r940b_full_homogeneous_quaternion_pose_controls_on_both_physical_clocks import HomogeneousBank


class Received:
    def __init__(self,kind,seed,source,model,prior,controls,D):
        self.kind=kind;self.seed=seed;self.source=source;self.model=model;self.prior=prior
        self.controls=np.asarray(controls)
        cut=12*prior.count
        self.bank=HomogeneousBank(prior,self.controls[:cut],D)
        self.old_cart=self.controls[cut:].reshape(model.count,3)
        self.cache={}
    def at(self,g,t):
        y=self.source.at(g,t)
        if not t:return y
        if g not in self.cache:self.cache[g]=(self.prior.bank.field(g.sphere),self.model.field(g.sphere))
        w,F=self.cache[g]
        return apply(self.prior,self.model,y,w,F,t,self.controls)


def restore(paths):
    shell,f,lb,old,(stable,wide),seeds,tags,pairs=previous(paths[:-1])
    loc,st=read_report(paths[-1],'complete-rotations-translations-and-cartesian-trajectory.npz')
    if not st.get('complete') or st['source_run']!=46685847468 or st['new_material']:
        raise ValueError('need the completed two-clock physical decision on the local pose sphere')
    saved=load_arrays(loc);spec=st['branch_specs']
    def receive(tag,i):
        cfg=spec[i]
        model=FullWeights(cfg['cartesian']['axes'],cfg['cartesian']['sharpness'],cfg['cartesian']['degree'],
                          cfg['cartesian']['clock_degree'],cfg['cartesian']['D'])
        prior=ChangingBank(Bank(**cfg['bank']),cfg['pose_translation_D'],cfg['offset'])
        if cfg['source_record'] is None:source=stable
        else:
            label=cfg['source_record'][0]
            donors=[body for _,rec,body in seeds if rec[0]==label]
            if len(donors)!=1:raise ValueError('ambiguous previously registered physical base')
            source=donors[0].source
        return Received(cfg['kind'],(tag,i),source,model,prior,saved[tag],st['sampled_D'])
    resolved={}
    def body(row):
        k=(row[0],row[1])
        if k not in resolved:resolved[k]=receive(*k)
        return resolved[k]
    identity=next((i for i,d in enumerate(spec) if d['kind']=='new_pose_0'),None)
    if identity is None:raise ValueError('identity physical chart missing')
    stationary_parent=body((spec[identity]['initial_coefficient'],identity))
    selected=body(st['accepted']) if st.get('accepted') else stationary_parent
    maximum=body(st['independent_large']) if st.get('independent_large') else wide
    choices=[selected]
    result=st.get('finite_results',[])
    if result:
        for row in (max(result,key=lambda r:r[2]['material_lower_over_sampled_D']),
                    min(result,key=lambda r:r[2]['curvature'])):
            z=body(row)
            if z not in choices:choices.append(z)
    if len(choices)<2 and seeds:
        for i,cfg in enumerate(spec):
            if cfg['source_record']:
                z=body((cfg['initial_coefficient'],i))
                if z not in choices:choices.append(z)
                break
    labels=set(tags)|set(map(key,st['material_pair']+st['new_diameter_pair']+st['carried_labels']))
    contacts={(key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_pairs']}
    def carry(x):
        if isinstance(x,list):
            for item in x:carry(item)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                labels.update((key(x['metric_label']),key(x['curvature_label'])))
                for r in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(r['source']),key(r['target']);labels.update((a,b))
                    if a!=b:contacts.add((a,b,int(r['sign'])))
            else:
                for v in x.values():carry(v)
    for field in ('selected_observations','actual_full_observations','independent'):carry(st[field])
    return shell,f,lb,st,(selected,maximum),choices,sorted(labels),sorted(contacts)
