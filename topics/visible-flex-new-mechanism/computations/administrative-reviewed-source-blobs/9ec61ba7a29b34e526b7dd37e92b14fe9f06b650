"""Restore each actually retained coupled position and its original native space-time contact witnesses."""
import json
from pathlib import Path
import numpy as np
from r940c_restore_the_actual_two_wide_spatial_bodies_and_their_native_contact_labels import (
    restore,NativeSites,ID,field)


def recovered(coupled,marker,older,reference,family_type):
    world,marker_state,branches,reads=restore(marker,older,reference)
    family=family_type(branches,max(b['model'].D for b in branches))
    filename=next(Path(coupled).rglob('coupled.npz'))
    state=json.loads(filename.with_name('summary.json').read_text())
    if (not state.get('complete') or state['fixed_metric']!=ID or state['parent_run']!=46702058799
            or state['parent_artifact']!=15519317701
            or state['parent_sha256']!='0daee9571f2ec18a1c26d4d30edf31f089d7d9682de9311dff03b78488e86072'):
        raise ValueError('the two complete actual space-time positions must match their archived physical parents')
    rows={b['parent_index']:b for b in state['branches']}
    if set(rows)!={85,47} or state['number_of_affine_position_columns']!=family.size:
        raise ValueError('physical branch or coefficient ordering differs from the coupled world')
    states=[]
    with np.load(filename,allow_pickle=False) as arrays:
        for i,b in enumerate(branches):
            r=rows[b['index']]
            if not r['complete'] or len(r['accepted'])>1:raise ValueError('incomplete physical decision')
            original=str(b['index'])+'_source'
            if not np.array_equal(arrays[original],family.inherited(i)):
                raise ValueError('the inherited physical position differs from its saved coefficients')
            key=r['accepted'][0]['array'] if r['accepted'] else original
            states.append((key,np.array(arrays[key],float)))
            reads.extend(r[k] for k in ('base','held_source') if r.get(k))
            reads.extend(v['measurement'] for v in r['candidates'] if v.get('measurement'))
            if r.get('held'):reads.append(r['held']['measurement'])
    sites=NativeSites(world,reads)
    # Original native endpoint chords are physical comparisons even where they are not rolling partners.
    images={}
    for r in reads:
        for rec in r.get('carried',{}).get('rows',[]):
            q=rec.get('image_material')
            if q and len(q)==2 and tuple(q[0])!=tuple(q[1]):
                images.setdefault(float(rec['beta']),set()).add(tuple(map(tuple,q)))
    for t,pairs in sorted(images.items()):
        tags=sorted({p for v in pairs for p in v});lookup={p:i for i,p in enumerate(tags)}
        X,S,ref=field(world,t,tags)
        edges=np.array([(lookup[x],lookup[y]) for x,y in sorted(pairs)],int)
        sites.frames.append((t,tags,X,S,ref,np.empty((0,2),int),edges))
    return world,state,branches,family,sites,states
