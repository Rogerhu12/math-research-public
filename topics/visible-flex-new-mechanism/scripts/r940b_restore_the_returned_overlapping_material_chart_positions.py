"""Restore the accepted overlapping chart field and its wide measured alternative on the same B0 input."""
from r940b_restore_the_actual_two_coordinate_sphere_and_transport_its_spatial_updates import receive_two
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_overlapping_material_charts_with_independent_finite_rigid_poses import PoseGraph
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class Body:
    def __init__(self,stable,op,co):self.stable=stable;self.op=op;self.co=co;self.cache={}
    def at(self,g,t):
        k=g,float(t)
        if k not in self.cache:
            x=self.stable.physical(g,float(t))
            if self.op is not None:x=self.op.apply(x,self.op.fields(g.sphere),float(t),self.co)
            self.cache[k]=x
        return self.cache[k]


def read(donor,energy,joint,large,beam,two,quotient,latest):
    _,qr=read_report(quotient,'two-material-potentials-and-whole-space.npz')
    fp,st=read_report(latest,'complete-overlapping-material-pose-fields.npz')
    if (not qr['complete'] or qr['source_run']!=46602864121 or qr['new_physical'] or not st['complete']
        or st['source_run']!=46607149122 or st['new_material']):raise ValueError('expected the actual completed B0 chart computation')
    shell,f,lb,bb,before,data,small,wide,stable,oldopts=receive_two(donor,energy,joint,large,beam,two)
    q=load_arrays(fp);tags={key(x) for x in st['carried_labels']};tags.update(key(x) for x in st['diameter_current_labels'])
    pairs={(key(a),key(b),int(k)) for a,b,k in st['carried_contacts']}
    def gather(v):
        if isinstance(v,dict):
            if 'metric_label' in v and 'curvature_label' in v:
                tags.update(key(v[n]) for n in ('metric_label','curvature_label'))
                for c in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(c['source']),key(c['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(c['sign'])))
            else:
                for x in v.values():gather(x)
        elif isinstance(v,list):
            for x in v:gather(x)
    gather(st['independent']);gather(st['charts']);gather(st['baseline'])
    def take(choice):
        if choice is None:return Body(stable,None,None)
        i,name,z=choice;d=next(x for x in st['charts'] if x['index']==i)
        r=d['model'];op=PoseGraph(r['centers'],r['pivots'],r['sampled_D'],r['sharpness'])
        return Body(stable,op,q['coeff_'+name])
    a=st.get('accepted');b=st.get('large_exploratory')
    if bool(a)!=bool(st['new_physical']):raise ValueError('inconsistent prior physical count')
    body=take(a);branches=[('selected',body)]
    if b is not None and (a is None or a[:2]!=b[:2]):branches.append(('independent_wide',take(b)))
    return shell,f,lb,st,branches,sorted(tags),sorted(pairs)
