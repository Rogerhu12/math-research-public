"""Read the physical position and the original material registration from the completed transverse-clock B1 job."""
from r940b_restore_the_returned_capped_positive_meridian_states import read as read_speed, SpeedBody
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_material_cap_poses_and_one_periodic_meridian_completion import MeridianField
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key

def read(donor,energy,twist,shear,pose,flux,positive,transverse):
    shell,f,orig,p,parents,tags,pairs=read_speed(donor,energy,twist,shear,pose,flux,positive)
    fp,st=read_report(transverse,'compatible-spatial-meridians.npz')
    if not st['complete'] or st['source_run']!=46630614574 or st['fixed_metric']!=p['fixed_metric']:
        raise ValueError('a completed decision on the transverse-clock meridians is required')
    az=load_arrays(fp)
    def body(row):
        if row is None:return SpeedBody(shell,parents[0][1])
        i,tag,kind,gain,union=row
        b=st['branches'][i];s=b['spatial_model']
        field=MeridianField(s['origins'],s['D'],s['radial_degree'],s['angular_modes'],s['time_degree'])
        if not any(r['tag']==tag and r['kind']==kind and r['gain']==gain and r['grid']==2 for r in b['fine']):
            raise ValueError('the requested transverse-clock candidate has no independent-grid reading')
        fix=co=None
        if kind=='full_cartesian':
            q=b['free_cartesian_model']
            fix=PoseBasis(q['centers'],q['origins'],q['translation_scale'],q['degree'],q['width'],q['shoulder'],q['free_open_caps'])
            co=az[tag+'_free']
        elif kind!='meridian':raise ValueError('unknown physical transverse-clock expansion')
        return SpeedBody(shell,parents[i][1],field,az[tag+'_pose'],az[tag+'_co'],float(gain),fix,co)
    select=st.get('accepted');wide=st.get('wide_actual')
    if bool(select)!=bool(st['new_spatial']):raise ValueError('transverse-clock count mismatch')
    sources=[(select,body(select))]
    if wide is not None and (select is None or wide[:4]!=select[:4]):sources.append((wide,body(wide)))
    for index,(previous,body0) in enumerate(parents[1:],start=1):
        sources.append((dict(inherited_parent_index=index,previous=previous),SpeedBody(shell,body0)))
    labels=set(tags)|{key(v) for v in st['carried_labels']+st['new_diameter_pair']}
    contacts=set(pairs)|{(key(a),key(b),int(s)) for a,b,s in st['carried_contacts']}
    def take(row):
        if isinstance(row,list):
            for v in row:take(v)
        elif isinstance(row,dict):
            if 'metric_label' in row and 'curvature_label' in row:
                labels.update(key(row[k]) for k in ('metric_label','curvature_label'))
                for y in row.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(y['source']),key(y['target']);labels.update((a,b))
                    if a!=b:contacts.add((a,b,int(y['sign'])))
            else:
                for v in row.values():take(v)
    take(st['branches']);take(st.get('actual_accepted_trajectory',{}))
    return shell,f,orig,st,sources,sorted(labels),sorted(contacts)
