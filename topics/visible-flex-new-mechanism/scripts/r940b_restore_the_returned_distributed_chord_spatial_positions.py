"""Recover the selected and wide physical paths from the completed distributed-chord B0 calculation."""
from r940b_restore_the_actual_closed_sphere_weight_polynomial_positions import read as previous, PolynomialBody
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights


def read(donor,energy,joint,large,beam,two,quotient,chart,polynomial,chords):
    shell,f,lb,old,parents,old_large,tags,pairs=previous(donor,energy,joint,large,beam,two,quotient,chart,polynomial)
    fp,st=read_report(chords,'whole-spatial-positions-with-distributed-chord-loads.npz')
    if not st['complete'] or st['source_run']!=46620326282 or st['new_material'] or not st['new_physical']:
        raise ValueError('the reported accepted spatial update of the B0 chord computation is required')
    arrays=load_arrays(fp)
    def body(row):
        i,j,tag,score=row
        branch=st['branches'][i]
        if not any(h['tag']==tag and h['model']==j for h in branch['independent']):
            raise ValueError('no independent spatial readback of the named coefficient')
        v=branch['models'][j]['model']
        model=FullWeights(v['axes'],v['sharpness'],v['degree'],v['clock_degree'],v['D'])
        return PolynomialBody(parents[i][1],model,arrays[tag])
    out=[('selected',body(st['accepted']))]
    if st.get('independent_large') and st['independent_large'][:3]!=st['accepted'][:3]:
        out.append(('wide',body(st['independent_large'])))
    tags=set(tags)|{key(t) for t in st['carried_labels']+st['material_pair']+st['new_diameter_pair']}
    pairs=set(pairs)|{(key(a),key(b),int(s)) for a,b,s in st['carried_pairs']}
    def visit(v):
        if isinstance(v,list):
            for r in v:visit(r)
        elif isinstance(v,dict):
            if 'metric_label' in v and 'curvature_label' in v:
                tags.update(key(v[k]) for k in ('metric_label','curvature_label'))
                for hit in v.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(hit['source']),key(hit['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(hit['sign'])))
            else:
                for w in v.values():visit(w)
    visit(st['selected_observations']);visit(st['branches'])
    return shell,f,lb,st,out,sorted(tags),sorted(pairs)
