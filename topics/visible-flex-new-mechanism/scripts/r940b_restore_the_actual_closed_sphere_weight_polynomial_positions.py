"""Recover the complete polynomial B0 trajectory and its actual independently measured large-displacement sibling."""
from r940b_restore_the_returned_overlapping_material_chart_positions import read as previous
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class PolynomialBody:
    def __init__(self,source,model=None,co=None):
        self.source=source;self.model=model;self.co=co;self.stored={}
    def at(self,g,t):
        x=self.source.at(g,t)
        if self.model is None:return x
        if g not in self.stored:self.stored[g]=self.model.field(g.sphere)
        return self.model.apply(x,self.stored[g],t,self.co)


def read(donor,energy,joint,large,beam,two,quotient,chart,polynomial):
    shell,f,lb,qr,branches,tags,pairs=previous(donor,energy,joint,large,beam,two,quotient,chart)
    fp,st=read_report(polynomial,'material-weight-polynomial-positions.npz')
    if not st['complete'] or st['source_run']!=46612705233 or st['new_material']:
        raise ValueError('expected the completed physical weight-polynomial run on the retained B0 metric')
    qs=load_arrays(fp);tags=set(tags)|{key(v) for v in st['carried_labels']+st['new_diameter_pair']+st['material_pair']}
    pairs=set(pairs)|{(key(a),key(b),int(s)) for a,b,s in st['carried_pairs']}
    def visit(v):
        if isinstance(v,dict):
            if 'curvature_label' in v:
                tags.update(key(v[n]) for n in ('curvature_label','metric_label'))
                for q in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(q['source']),key(q['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(q['sign'])))
            else:
                for q in v.values():visit(q)
        elif isinstance(v,list):
            for q in v:visit(q)
    visit(st['selected_observations']);visit(st['branches'])
    def take(c):
        if c is None:return PolynomialBody(branches[0][1])
        i,j,tag,_=c;d=st['branches'][i]['models'][j];p=d['model']
        if tag not in {p.get('tag') for p in d['trial_paths']}:raise ValueError('absent measured complete polynomial trial')
        m=FullWeights(p['axes'],p['sharpness'],p['degree'],p['clock_degree'],p['D'])
        return PolynomialBody(branches[i][1],m,qs[tag])
    a=st.get('accepted');b=st.get('independent_large')
    if bool(a)!=bool(st['new_physical']):raise ValueError('inconsistent measured number of physical changes')
    ret=[('selected',take(a))]
    if b and (a is None or b[:3]!=a[:3]):ret.append(('large',take(b)))
    guide=take(b) if b else PolynomialBody(branches[-1][1])
    return shell,f,lb,st,ret,guide,sorted(tags),sorted(pairs)
