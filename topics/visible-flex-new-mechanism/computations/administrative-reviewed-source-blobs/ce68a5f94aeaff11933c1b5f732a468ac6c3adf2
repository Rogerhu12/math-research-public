"""Recover both actual B0 volume-flow bodies, the old clocks and the named physical extrema."""
import numpy as np
from r940b_transport_the_true_large_pose_landmarks_and_repair_the_normal_curvature_of_the_retained_shell import read_sources
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_spatial_rotations_in_round_shells_and_two_curvature_normal_shears_on_the_true_pose_return import all_six
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key,sphere_rows,native_labels


class VolumeReturn:
    def __init__(self,source,model,seed,coefficients):
        self.source=source
        self.model=model
        self.seed=seed
        self.coefficients=coefficients
        self.fields={}

    def at(self,g,t):
        if g not in self.fields:self.fields[g]=self.model.field(g.sphere)
        return all_six(self.source.at(g,t),self.fields[g],self.model,self.seed['items'],t,self.coefficients)


def neighborhoods(tags,centres):
    """Add material rings in four directions at each of two true spherical scales."""
    out=set(tags)
    for k,x,p in centres:
        S=sphere_rows(np.array([k]),np.array([x]),np.array([p]))[0,0]
        a=np.eye(3)[np.argmin(abs(S))]
        e=a-S*(a@S);e/=np.linalg.norm(e);v=np.cross(S,e)
        P=[np.cos(d)*S+np.sin(d)*(np.cos(w)*e+np.sin(w)*v)
           for d in (.021,.077,.165) for w in np.arange(8)*np.pi/4]
        parts,coords=native_labels(np.asarray(P))
        out.update(key((k,*a)) for k,a in zip(parts,coords,strict=True))
    return sorted(out)


def restore(paths):
    shell,f,lb,_,sources,model,tags,pairs,_=read_sources(paths[:-1])
    loc,old=read_report(paths[-1],'spatial-ball-rotations-and-cylinder-curvature.npz')
    if (not old.get('complete') or old.get('accepted') or old['new_physical'] or old['new_material']
        or old['source_run']!=46711604228 or old['exclusive_scientific_ns']!=2632548224048):
        raise ValueError('the complete physical B0 zero-update volume return is required')
    data=load_arrays(loc);row=old['independent_large'];seed=old['seeds'][int(row[1])]
    donors=(sources[0],VolumeReturn(sources[int(seed['side'])],model,seed,data[row[0]]))
    tags=set(map(key,tags+old['carried_labels']+old['new_diameter_pair']+old['material_pair']))
    pairs={(key(a),key(b),int(s)) for a,b,s in list(pairs)+old['carried_pairs']}
    rows=[]
    def visit(o):
        if isinstance(o,list):
            for r in o:visit(r)
        elif isinstance(o,dict):
            if 'metric_label' in o and 'curvature_label' in o:
                tags.update((key(o['metric_label']),key(o['curvature_label'])));rows.append(o)
                for c in o['all_eight_ordered_and_signed_contact_extrema']:
                    a,b=key(c['source']),key(c['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(c['sign'])))
            else:
                for r in o.values():visit(r)
    for field in ('selected_observations','actual_full_observations','independent'):visit(old[field])
    peaks=[]
    for k,v in (('curvature','curvature_label'),('eta','metric_label')):
        for pred in (lambda t:t==0.,lambda t:t==1.,lambda t:0.<t<1.):
            part=[a for a in rows if pred(a['time'])]
            if part:peaks.append(key(max(part,key=lambda a:a[k])[v]))
    zero=key(('tube',4.733009708737864,3.213037879897259))
    peaks=list(dict.fromkeys([zero,*peaks]));tags.update(peaks)
    return shell,f,lb,old,donors,neighborhoods(tags,peaks),sorted(pairs),peaks,rows
