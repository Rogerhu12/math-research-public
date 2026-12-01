"""Restore both complete spatial sides of the unrestricted covariance return on its original induced sphere."""
import numpy as np
from r940b_restore_the_full_positions_and_material_packets_after_the_measured_covariance_transfers import read as previous,Body
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import SharedFields,MaterialPoleFields
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class Stationary:
    mp=None
    def at(self,g,t,registered):
        return g.Y,g.sphere


def restore(paths):
    shell,f,orig,old,donors,tags,pairs,packets=previous(*paths[:-1])
    loc,st=read_report(paths[-1],'unrestricted-endpoint-covariance-and-complete-spatial-positions.npz')
    if not st.get('complete') or st['fixed_metric']!=old['fixed_metric']:
        raise ValueError('a completed unrestricted covariance branch on this same fixed metric is required')
    if st['parent_run']!=46667391498:
        raise ValueError('the new scientific parent must be the completed unrestricted covariance job')
    coeff=load_arrays(loc);s=st['cartesian_model'];p=s['cartesian'];k=s['integrated_material_poles']
    model=SharedFields(FullWeights(p['axes'],p['sharpness'],p['degree'],p['clock_degree'],p['D']),
                        MaterialPoleFields(k['axes'],k['midpoint'],k['width'],k['degree'],k['rate']))
    def body(row):
        i,tag,_=row
        if not any(r.get('tag')==tag and 'union' in r for r in st['branches'][i]['fine']):
            raise ValueError('retained coefficient lacks its independent spatial reading')
        return Body(donors[i][1],model,coeff[tag])
    chosen=st.get('accepted');stable=donors[0] if chosen is None else (chosen,body(chosen))
    sources=[('received',*stable),('static_fixed_g',None,Stationary())]
    measured=[(row,body(row)) for row in st['results']]
    # Choose a real measured large target with a preference for low geometric damage in the .27-D band.
    near=[r for r in measured if r[0][2]['material_lower_over_sampled_D']>=.27]
    if near:
        row,b=min(near,key=lambda v:max(v[0][2]['curvature'],v[0][2]['eta'],1.+v[0][2]['ball']))
        sources.append(('measured_packet',row,b))
    else:sources.append(('earlier_measured_packet',*donors[1]))
    wide=st.get('wide_actual')
    if wide is not None:extreme=(wide,body(wide))
    else:extreme=donors[2]
    mids=donors[1]
    tags=set(tags)|set(map(key,st['carried_labels']+st['new_diameter_pair']))
    pairs={(key(i),key(j),int(s)) for i,j,s in list(pairs)+st['carried_contacts']}
    packets=list(packets)
    def collect(x):
        if isinstance(x,list):
            for z in x:collect(z)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                tags.update((key(x['metric_label']),key(x['curvature_label'])))
                for v in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(v['source']),key(v['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(v['sign'])))
            else:
                for z in x.values():collect(z)
    collect(st['parent_observations'])
    for br in st['branches']:
        collect(br['full']);collect(br['fine'])
        obs=br.get('witnesses')
        if obs is not None:
            packets.append(obs)
            for v in obs['packets']:tags.update(map(key,v['labels']))
    return shell,f,orig,st,sources,extreme,mids,sorted(tags),sorted(pairs),packets
