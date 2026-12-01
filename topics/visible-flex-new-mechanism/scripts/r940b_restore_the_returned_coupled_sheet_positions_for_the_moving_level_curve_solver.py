"""Read the completed two-sheet solve and preserve its actual spatial families and both orders of all saved contacts."""
import numpy as np
from r940b_restore_the_actual_unrestricted_covariance_fields_and_a_stationary_fixed_metric_sphere import restore as receive,Stationary
from r940b_restore_the_full_positions_and_material_packets_after_the_measured_covariance_transfers import Body
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import SharedFields,MaterialPoleFields
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


def restore(paths):
    shell,f,orig,old,parents,wide,medium,tags,pairs,packet=receive(paths[:-1])
    place,st=read_report(paths[-1],'fixed-initial-null-material-profiles-and-unrestricted-real-space.npz')
    if not st.get('complete') or st['parent_run']!=46689141948 or st['fixed_metric']!=old['fixed_metric']:
        raise ValueError('expected the completed two-sheet donor on the actual fixed B1 metric')
    cfg=st['cartesian_model'];cart=cfg['cartesian'];p=cfg['integrated_material_poles']
    base=SharedFields(FullWeights(cart['axes'],cart['sharpness'],cart['degree'],cart['clock_degree'],cart['D']),
              MaterialPoleFields(p['axes'],p['midpoint'],p['width'],p['degree'],p['rate']))
    co=load_arrays(place)
    def recovered(row):
        i,tag,stat=row
        if i>=len(parents) or not any(v.get('tag')==tag and 'union' in v for v in st['branches'][i]['fine']):
            raise ValueError('the requested measured Cartesian source has no independently stored endpoint field')
        return Body(parents[i][2],base,co[tag])
    res=st.get('accepted')
    choice=('returned_stable',res,recovered(res)) if res is not None else parents[0]
    rows=st['results'];wide_arr=[r for r in rows if r[2]['material_lower_over_sampled_D']>=.20]
    if wide_arr:
        large=max(wide_arr,key=lambda r:r[2]['material_lower_over_sampled_D'])
        # Preserve both the attained largest physical closure and the least damaged genuinely broad target.
        preferred=min(wide_arr,key=lambda r:(max(r[2]['curvature'],r[2]['eta']),r[2]['ball']))
        broad=('returned_broad',large,recovered(large));other=('returned_broad_target',preferred,recovered(preferred))
    else:
        broad=('earlier_measured_broad',wide[0],wide[1]);other=parents[-1]
    tags=set(map(key,tags+st['carried_labels']+st['new_diameter_pair']))
    pairs={(key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_contacts']}
    def add(tree):
        if isinstance(tree,list):
            for item in tree:add(item)
        elif isinstance(tree,dict):
            if 'metric_label' in tree and 'curvature_label' in tree:
                tags.update((key(tree['metric_label']),key(tree['curvature_label'])))
                for z in tree.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(z['source']),key(z['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(z['sign'])))
            else:
                for v in tree.values():add(v)
    add(st['parent_observations'])
    for br in st['branches']:add(br['full']);add(br['fine'])
    for wb in packet:
        for v in wb['packets']:tags.update(map(key,v['labels']))
    return shell,f,orig,st,[choice,broad],other,sorted(tags),sorted(pairs),packet
