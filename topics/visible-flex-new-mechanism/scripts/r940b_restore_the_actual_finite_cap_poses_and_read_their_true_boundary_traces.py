"""Read the actual relative-cap-pose fields and evaluate their exact physical traces in the raw annular chart."""
import numpy as np
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import (
    receive as read_shear,read_report,load_arrays)
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import native_labels,compose,unfold,key


class Posed:
    def __init__(self,source,model=None,co=None):
        self.source=source;self.model=model;self.co=co;self.mp=source.mp
    def at(self,g,t,registered):
        y,S=self.source.at(g,t,registered)
        return (y if self.model is None else self.model.apply(y,self.model.fields(S),t,self.co)),S
    def raw(self,S,t):
        names,rp=native_labels(S[:,0]);src=self.source
        raw,K=src.body.native(names,rp,t,src.explore,src.sp);y=compose(raw,*unfold(S,K))
        return y if self.model is None else self.model.apply(y,self.model.fields(S),t,self.co)


def receive(donor,energy,twist,shear,pose):
    shell,f,ss,orig,incs,base,tags,pairs=read_shear(donor,energy,twist,shear)
    fp,st=read_report(pose,'returned-cap-poses-and-interior.npz')
    if st['source_run']!=46600136897 or not st['complete'] or st['fixed_metric']!=ss['fixed_metric']:
        raise ValueError('expected completed finite cap pose return on the original B1 material')
    arrays=load_arrays(fp)
    def physical(choice):
        if choice is None:return Posed(base)
        branch,tag,_=choice
        family=next(v for v in st['branches'] if v['source_branch']==branch)
        for item in family['models']:
            if not any(row['tag']==tag for o in item['fits'] for row in o['actual']):continue
            p=item['model'];model=PoseBasis(p['centers'],p['origins'],p['translation_scale'],p['degree'],p['width'],p['shoulder'],p['free_open_caps'])
            return Posed(incs[branch],model,arrays['co_'+tag])
        raise ValueError('requested physical cap field absent from the corresponding branch')
    selected=st.get('accepted')
    if bool(selected)!=bool(st['new_spatial']):raise ValueError('inconsistent selected physical parent')
    sources=[(selected,physical(selected))]
    for s in (st.get('wide_actual'),st.get('best_actual')):
        if s is not None and all(z is None or z[:2]!=s[:2] for z,_ in sources):sources.append((s,physical(s)))
    tags=set(tags)|{key(z) for z in st['carried_labels']}|{key(z) for z in st['new_diameter_pair']}
    pairs=set(pairs)|{(key(a),key(b),int(s)) for a,b,s in st['carried_pairs']}
    def walk(v):
        if isinstance(v,dict):
            if 'curvature_label' in v:
                tags.update(key(v[k]) for k in ('metric_label','curvature_label'))
                for w in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(w['source']),key(w['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(w['sign'])))
            else:
                for val in v.values():walk(val)
        elif isinstance(v,list):
            for q in v:walk(q)
    walk(st['branches'])
    return shell,f,orig,st,sources,sorted(tags),sorted(pairs)
