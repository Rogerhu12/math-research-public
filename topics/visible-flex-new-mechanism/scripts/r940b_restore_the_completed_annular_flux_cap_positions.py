"""Recover the completed flux-based B1 body and keep the two physically distinct source choices."""
from r940b_restore_the_actual_finite_cap_poses_and_read_their_true_boundary_traces import receive as prior
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class FluxBody:
    def __init__(self,src,model=None,q=None):
        self.src=src;self.model=model;self.q=q;self.mp=src.mp
    def at(self,g,t,registered):
        X,S=self.src.at(g,t,registered)
        return (X if self.model is None else self.model.apply(X,self.model.fields(S),t,self.q)),S
    def raw(self,S,t):
        Y=self.src.raw(S,t)
        return Y if self.model is None else self.model.apply(Y,self.model.fields(S),t,self.q)


def read(donor,energy,twist,shear,pose,flux):
    shell,f,orig,pose_record,prior_sources,labels,pairs=prior(donor,energy,twist,shear,pose)
    file,st=read_report(flux,'annular-flux-cap-pose-and-interior.npz')
    if not st['complete'] or st['source_run']!=46608362758 or st['fixed_metric']!=pose_record['fixed_metric']:
        raise ValueError('expected complete original B1 metric and true measured cap return')
    arrays=load_arrays(file);tags={key(x) for x in st['carried_labels']}|set(labels)
    tags.update(key(x) for x in pose_record['new_diameter_pair']+st['new_diameter_pair'])
    pairs=set(pairs)|{(key(a),key(b),int(s)) for a,b,s in st['carried_contacts']}
    def visit(v):
        if isinstance(v,dict):
            if 'curvature_label' in v:
                tags.update(key(v[k]) for k in ('curvature_label','metric_label'))
                for item in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(item['source']),key(item['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(item['sign'])))
            else:
                for item in v.values():visit(item)
        elif isinstance(v,list):
            for item in v:visit(item)
    visit(st['branches'])
    def restore(row):
        if row is None:return FluxBody(prior_sources[0][1])
        i,tag,_=row;src=prior_sources[i][1];p=st['branches'][i]['physical_model']
        if not any(tag==trial['tag'] for seed in st['branches'][i]['seeds'] for trial in seed['actual']):
            raise ValueError('unknown accepted cap or spatial coefficients')
        model=PoseBasis(p['centers'],p['origins'],p['translation_scale'],p['degree'],p['width'],p['shoulder'],p['free_open_caps'])
        return FluxBody(src,model,arrays[tag])
    a=st.get('accepted');b=st.get('wide_actual')
    if bool(a)!=bool(st['new_spatial']):raise ValueError('inconsistent saved flux update')
    sources=[(a,restore(a))]
    if b is not None and (a is None or b[:2]!=a[:2]):sources.append((b,restore(b)))
    return shell,f,orig,st,sources,sorted(tags),sorted(pairs)
