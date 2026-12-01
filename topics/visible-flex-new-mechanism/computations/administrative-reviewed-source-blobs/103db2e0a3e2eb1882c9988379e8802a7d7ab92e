"""Recover genuine B0 local-pose and complete Cartesian coefficients from the independent-grid decision."""
import numpy as np
from r940b_restore_the_two_full_sphere_trajectories_after_the_normal_phase_return import restore as previous
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import Bank
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_joint_whole_surface_dual_quaternion_translations_and_finite_cartesian_geometry_steps import deformed
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class Returning:
    def __init__(self,source,bank,model,coeff):
        self.source=source;self.bank=bank;self.model=model;self.coeff=np.asarray(coeff,float)
        self.cache={}
    def at(self,g,t):
        x=self.source.at(g,t)
        if t==0.:return x
        if g not in self.cache:self.cache[g]=(self.bank.field(g.sphere),self.model.field(g.sphere))
        w,F=self.cache[g]
        return deformed(self.bank,self.model,x,w,F,t,self.coeff)


def restore(paths):
    shell,f,lb,old,(origin,large),tags,pairs=previous(paths[:-1])
    a,st=read_report(paths[-1],'distributed-physical-poses-and-global-cartesian-basis.npz')
    if not st.get('complete') or st['source_run']!=46667418507 or st['new_material']!=0:
        raise ValueError('the complete returned local-pose motion is needed')
    coeff=load_arrays(a);p=st['cartesian_model']
    model=FullWeights(p['axes'],p['sharpness'],p['degree'],p['clock_degree'],p['D'])
    def take(row):
        tag,i,_=row
        if not any(v.get('tag')==tag and 'union' in v for v in st['independent']):
            raise ValueError('missing independent reading of the actual retained positions')
        return Returning(origin,Bank(**st['bank_specs'][i]),model,coeff[tag])
    retained=st.get('accepted');wide=st.get('independent_large')
    best=take(retained) if retained else origin
    big=take(wide) if wide else large
    seeds=[]
    if retained:seeds.append(('accepted_bank',retained,best))
    eligible=[row for row in st.get('finite_results',[]) if row[2]['material_lower_over_sampled_D']>.14]
    if eligible:
        mid=min(eligible,key=lambda v:v[2]['eta']+2*max(0.,v[2]['curvature']-1.)+5*max(0.,v[2]['ball']))
        if mid!=retained:seeds.append(('measured_large_bank',mid,take(mid)))
    own=set(tags)|set(map(key,st['material_pair']+st['new_diameter_pair']+st['carried_labels']))
    balls={(key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_pairs']}
    def collect(x):
        if isinstance(x,list):
            for y in x:collect(y)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                own.update((key(x['metric_label']),key(x['curvature_label'])))
                for r in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(r['source']),key(r['target']);own.update((a,b))
                    if a!=b:balls.add((a,b,int(r['sign'])))
            else:
                for y in x.values():collect(y)
    for k in ('selected_observations','actual_full_observations','independent'):collect(st[k])
    return shell,f,lb,st,(best,big),seeds,sorted(own),sorted(balls)
