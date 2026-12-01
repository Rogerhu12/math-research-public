"""Recover the two measured macroscopic C surfaces and the same points on their complete space-time domain."""
import json
from pathlib import Path
import numpy as np
from r940c_restore_both_ends_and_native_contacts_of_a_returned_periodic_cartesian_family import saved,turn
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import ID,keys,marked_positions_and_jets
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart


def restore(parent,older,reference):
    original,prior,branches=saved(older,reference)
    path=next(Path(parent).rglob('continued-rim-positions.npz'))
    st=json.loads(path.with_name('summary.json').read_text())
    if (not st.get('complete') or st['fixed_metric']!=ID or st['physical_parent_run']!=46668094973
            or st['physical_parent_archive_sha256']!='0005874225408242ed17dbb972d1ee90806d967d7f86cfab8068fb8bf6146985'):
        raise ValueError('expected the actual returned marker-rim continuation of the two distinct C180 spatial candidates')
    entries={b['index']:b for b in branches}
    if set(entries)!={85,47} or {b['parent_index'] for b in st['branches']}!=set(entries):
        raise ValueError('the measured wide and image C180 positions must both be present')
    reads=[]
    with np.load(path,allow_pickle=False) as z:
        for v in st['branches']:
            idx=v['parent_index'];b=entries[idx]
            if not v.get('complete') or not np.array_equal(z['parent_'+str(idx)],b['q']):
                raise ValueError('the received complete Cartesian coefficients differ from the saved branch')
            if len(v['accepted'])>1:raise ValueError('unrecognized branch history')
            if v['accepted']:
                b['q']=np.asarray(z[v['accepted'][0]['spatial_array']],float).reshape(60,3)
            b['updates_on_this_branch']=len(v['accepted'])
            reads.append(b['candidate']['measurement'])
            for key in ('base','parent_independent'):
                if v.get(key):reads.append(v[key])
            for candidate in v['actual']:reads.append(candidate['measurement'])
            if v.get('independent'):reads.append(v['independent']['measurement'])
    return original,st,[entries[85],entries[47]],reads


def field(original,t,tags):
    names=np.array([a[0] for a in tags]);coords=np.array([a[1:] for a in tags],float)
    ref=marked_positions_and_jets(names,coords)
    S=chart(original.world.mer,names,coords)
    R,b=original.op.pose(t);X=ref@R.T;X[:,0]+=b
    return X,S,ref


class NativeSites:
    def __init__(self,original,reads):
        self.original=original;self.groups={};self.diameters=set()
        def tag(item):
            name,r,p=keys(item)
            return (str(name),float(r),float(p))
        def diameter(pair):
            if pair:self.diameters.add(tuple(tag(v) for v in pair))
        def get(t):
            return self.groups.setdefault(round(float(t),14),dict(beta=float(t),tags={},pairs=set(),image=set()))
        def add(group,v):
            return group['tags'].setdefault(v,len(group['tags']))
        def add_storage(t,labels,pairs=(),images=()):
            group=get(t)
            def point(p):
                name,r,a=tag(p)
                return add(group,(name,r,turn(a-t*(1+original.winding))))
            for p in labels:point(p)
            for key,rows in (('pairs',pairs),('image',images)):
                for a,b in rows:
                    i,j=point(a),point(b)
                    if i!=j:group[key].add((i,j))
        def add_native(t,labels,pairs):
            group=get(t)
            for p in labels:add(group,tag(p))
            for a,b in pairs:
                i,j=add(group,tag(a)),add(group,tag(b))
                if i!=j:group['pairs'].add((i,j))
        diameter(original.pair)
        for (n,k,offset,steps),m,c,a,b,sign,phase_id in original.rows:
            for j in set(range(0,k,k//steps))|{int(phase_id)}:
                add_storage(2*np.pi*j/k,(m,c,a,b),[(a,b)] if j==phase_id else [])
        for x in reads:
            diameter(x.get('pooled_diameter_labels'))
            for row in x.get('grid_rows',[]):
                for r in row['phases']:
                    t=2*np.pi*r['j']/r['angles'];pair=r['pair']
                    image=r.get('image_chord',{}).get('positive_phase_storage_labels')
                    add_storage(t,(r['eta_label'],r['curvature_label']),[(pair['source'],pair['target'])],
                                [tuple(image)] if image else [])
            for r in x.get('carried',{}).get('rows',[]):
                pair=r.get('material_pair')
                add_native(r['beta'],(r['eta_material'],r['curvature_material']),[pair] if pair else [])
        self.frames=[]
        for _,g in sorted(self.groups.items()):
            tags=list(g['tags']);X,S,ref=field(original,g['beta'],tags)
            self.frames.append((g['beta'],tags,X,S,ref,np.array(sorted(g['pairs']),int).reshape(-1,2),
                                np.array(sorted(g['image']),int).reshape(-1,2)))
        self.diameter_tags=list(dict.fromkeys(x for pair in sorted(self.diameters) for x in pair))
        self.diameter_X,self.diameter_S,_=field(original,0.,self.diameter_tags)
