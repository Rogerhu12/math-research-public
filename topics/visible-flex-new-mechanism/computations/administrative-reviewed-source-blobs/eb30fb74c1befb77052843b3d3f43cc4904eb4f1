"""Recover the actual Gauss-sweep decisions, measured wider alternatives, and the complete old native contact labels."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r940c_recover_both_coupled_spatial_positions_and_their_measured_native_pairs import recovered
from r940c_restore_the_actual_two_wide_spatial_bodies_and_their_native_contact_labels import ID,NativeSites,field


def merged_sites(world,old,reads):
    new=NativeSites(world,reads);rows={}
    def group(t):return rows.setdefault(float(t),[{},set(),set()])
    for src in (old,new):
        for t,tags,X,S,ref,pairs,images in src.frames:
            jets,c,b=group(t);keys=list(map(tuple,tags))
            for j,tag in enumerate(keys):
                if tag not in jets:jets[tag]=(X[j],S[j],ref[j])
            for dest,edges in ((c,pairs),(b,images)):
                for i,j in edges:
                    if keys[i]!=keys[j]:dest.add((keys[i],keys[j]))
    for rd in reads:
        for z in rd.get('carried',{}).get('rows',[]):
            edge=z.get('image_material')
            if edge and tuple(edge[0])!=tuple(edge[1]):
                jets,_,pairs=group(z['beta']);a,b=map(tuple,edge);pairs.add((a,b))
                for tag in (a,b):jets.setdefault(tag,None)
    frames=[]
    for t,(jets,pairs,images) in sorted(rows.items()):
        missing=[k for k,v in jets.items() if v is None]
        if missing:
            X,S,r=field(world,t,missing)
            for j,k in enumerate(missing):jets[k]=(X[j],S[j],r[j])
        tags=list(jets);ids={k:i for i,k in enumerate(tags)}
        X,S,r=(np.stack(c) for c in zip(*jets.values(),strict=True))
        def mapped(edges):
            return np.asarray([(ids[a],ids[b]) for a,b in sorted(edges)],int).reshape(-1,2)
        frames.append((t,tags,X,S,r,mapped(pairs),mapped(images)))
    dia=list(dict.fromkeys([*map(tuple,old.diameter_tags),*map(tuple,new.diameter_tags)]))
    X,S,_=field(world,0.,dia)
    return SimpleNamespace(frames=frames,diameter_tags=dia,diameter_X=X,diameter_S=S)


def returned(sweep,coupled,marker,older,reference,family_type):
    w,ancestor,branches,family,sites,current=recovered(coupled,marker,older,reference,family_type)
    p=next(Path(sweep).rglob('moving-plane-two-jet-positions.npz'))
    st=json.loads(p.with_name('summary.json').read_text())
    if (not st.get('complete') or st['fixed_metric']!=ID or st['parent_run']!=46710436102
        or st['parent_artifact']!=15523554889
        or st['parent_sha256']!='8adb6520f3d4e2921669c1a11f36f02d23a4318751e4a206ef3e0cfeaeb7b100'
        or st['parent_new_exclusive_ns']!=ancestor['new_exclusive_scientific_ns']
        or st['number_of_affine_position_columns']!=family.size):
        raise ValueError('incomplete or different physical Gauss-sweep parent')
    rows={z['parent_index']:z for z in st['branches']};reads=[];bodies=[]
    oldrows={z['parent_index']:z for z in ancestor['branches']}
    with np.load(p,allow_pickle=False) as z:
        for i,br in enumerate(branches):
            tag=br['index'];r=rows[tag];key=str(tag)+'_source'
            if not r.get('complete') or len(r['accepted'])>1 or not np.array_equal(z[key],current[i][1]):
                raise ValueError('the saved Gauss-sweep physical entry disagrees with its actual parent')
            kept=r['accepted'][0]['array'] if r['accepted'] else key
            if r.get('held') and r['accepted'] and kept!=r['held']['array']:
                raise ValueError('the recorded accepted physical field was not held out')
            choices=[]
            def offer(k,c,v):
                if v is not None:
                    choices.append((float(v['material_lower_over_D_upper']),k,np.asarray(c).copy()))
            offer('previous_measured_macro_ancestor',family.inherited(i),oldrows[tag].get('held_source'))
            offer(key,z[key],r.get('held_source') or r.get('base'))
            if r.get('held'):offer(r['held']['array'],z[r['held']['array']],r['held']['measurement'])
            larger=r.get('independent_larger_motion_proposal')
            if larger:offer(larger['array'],z[larger['array']],larger['measurement'])
            if not choices:raise ValueError('no recorded measured macroscopic position')
            m,k,c=max(choices,key=lambda x:x[0])
            bodies.append(dict(kept_array=kept,c=np.asarray(z[kept]).copy(),wider_array=k,wider=c,
                earlier_finite_material_fraction=m,prior_steps=len(r['accepted'])))
            for a in ('base','held_source'):
                if r.get(a):reads.append(r[a])
            for a in ('held','independent_larger_motion_proposal'):
                if r.get(a):reads.append(r[a]['measurement'])
            reads.extend(v['measurement'] for v in r['candidates'] if v.get('measurement'))
    return w,st,branches,family,merged_sites(w,sites,reads),bodies
