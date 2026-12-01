"""Recover the two separately stored physical positions from the measured positive-scale B0 decision."""
import numpy as np
from r940b_restore_the_global_positions_after_the_measured_osculating_cylinder_trials import read as previous
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class ReturnedPosition:
    def __init__(self,parents,fraction,field,co):
        self.parents=parents;self.fraction=float(fraction);self.field=field;self.co=np.asarray(co,float);self.cache={}
        if self.co.shape!=(field.count,3):raise ValueError('unexpected full Cartesian parent coefficient array')
    def at(self,g,t):
        f=self.fraction
        if f==0.:z=self.parents[0].at(g,t)
        elif f==1.:z=self.parents[1].at(g,t)
        else:z=(1.-f)*self.parents[0].at(g,t)+f*self.parents[1].at(g,t)
        if not t:return z
        if g not in self.cache:self.cache[g]=self.field.field(g.sphere)
        return self.field.apply(z,self.cache[g],t,self.co)


def restore(paths):
    shell,f,lb,old,parents,tags,pairs=previous(paths[:-1])
    path,st=read_report(paths[-1],'normal-scale-and-phase-five-jet-spatial-position.npz')
    if not st.get('complete') or st['source_run']!=46645098814 or st['new_physical']!=1 or st['new_material']!=0:
        raise ValueError('the actual selected and wide normal-phase return is required')
    arrays=load_arrays(path);p=st['cartesian_model']
    field=FullWeights(p['axes'],p['sharpness'],p['degree'],p['clock_degree'],p['D'])
    end=[]
    for name,wanted in [('accepted','model2_free_0.25'),('independent_large','model35_load0_1')]:
        tag,frac,score=st[name]
        if tag!=wanted:raise ValueError('different archived B0 branch from the specified parent')
        end.append(ReturnedPosition(parents,frac,field,arrays[tag]))
    own=set(tags)|set(map(key,st['material_pair']+st['new_diameter_pair']+st['carried_labels']))
    ball=set((key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_pairs'])
    def collect(x):
        if isinstance(x,list):
            for y in x:collect(y)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                own.update((key(x['metric_label']),key(x['curvature_label'])))
                for d in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(d['source']),key(d['target'])
                    own.update((a,b))
                    if a!=b:ball.add((a,b,int(d['sign'])))
            else:
                for y in x.values():collect(y)
    for k in ('selected_observations','actual_full_observations','independent'):collect(st[k])
    return shell,f,lb,st,end,sorted(own),sorted(ball)
