"""Recover the completed variable-pole B1 fields, their full material extrema and the original fixed metric."""
import numpy as np
from r940b_restore_the_returned_coupled_sheet_positions_for_the_moving_level_curve_solver import restore as receive
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_restore_the_full_positions_and_material_packets_after_the_measured_covariance_transfers import Body
from r940b_material_level_curves_and_positive_separated_time_poles_on_the_whole_sphere import changed
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import full_model
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


def restore(paths):
    shell,f,orig,prev,donors,medium,tags,pairs,packets=receive(paths[:-1])
    loc,st=read_report(paths[-1],'spatial-shapes-with-variable-real-material-levels.npz')
    if not st.get('complete') or st['parent_run']!=46704328375 or st['fixed_metric']!=prev['fixed_metric']:
        raise ValueError('expected the completely returned moving-level B1 solve on the original material')
    arrays=load_arrays(loc)
    model=full_model(np.asarray(st['base_model']['cartesian']['axes']),st['base_model']['D'])
    def read(item):
        i,tag,obs=item
        if not any(z.get('tag')==tag and 'union' in z for z in st['branches'][i]['fine']):
            raise ValueError('proposed donor was never observed on its independent material grid')
        mod=changed(model,arrays[tag+'_levels'])
        co=arrays[tag].reshape(mod.count,3)
        return ('measured variable material levels',item,Body(donors[i][2],mod,co))
    stable=read(st['accepted']) if st.get('accepted') is not None else donors[0]
    trial=st.get('wide_actual')
    if trial is None:
        rows=[r for r in st['results'] if r[2]['material_lower_over_sampled_D']>=.14]
        trial=min(rows,key=lambda r:max(r[2]['curvature'],r[2]['eta'])) if rows else None
    wide=read(trial) if trial is not None else donors[1]
    labels=set(map(key,tags+st['carried_labels']+st['new_diameter_pair']))
    held={(key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_contacts']}
    peaks=[];ts=set()
    def scan(v):
        if isinstance(v,dict) and 'metric_label' in v and 'curvature_label' in v:
            ts.add(float(v['time']))
            for fld,val in (('metric_label','eta'),('curvature_label','curvature')):
                lab=key(v[fld]);labels.add(lab);peaks.append((float(v[val]),lab,fld))
            for k in v['all_eight_ordered_and_signed_contact_extrema']:
                x,y=key(k['source']),key(k['target']);labels.update((x,y))
                if x!=y:held.add((x,y,int(k['sign'])))
                peaks.append((float(k['defect']),x,'ball'));peaks.append((float(k['defect']),y,'ball'))
        elif isinstance(v,dict):
            for u in v.values():scan(u)
        elif isinstance(v,list):
            for u in v:scan(u)
    for branch in st['branches']:
        scan(branch.get('old_observations',[]));scan(branch.get('full',[]));scan(branch.get('fine',[]))
    return shell,f,orig,st,[stable,wide],sorted(labels),sorted(held),packets,peaks,sorted(ts)
