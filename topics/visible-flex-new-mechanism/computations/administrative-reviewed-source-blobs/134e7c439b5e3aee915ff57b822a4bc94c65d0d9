"""Restore exactly the chosen and the separately wide complete B1 endpoint-variance trajectories."""
import numpy as np
from r940b_restore_the_spatial_and_material_cap_states_after_the_transverse_clock_decision import read as predecessor
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class Body:
    def __init__(self,source,model,co):
        self.source=source;self.mp=source.mp;self.model=model;self.co=np.asarray(co,float)
        if self.co.shape!=(model.count,3):raise ValueError('the archived global Cartesian coefficient count changed')
    def at(self,g,t,reg):
        y,raw=self.source.at(g,t,reg)
        if not t:return y,raw
        s=g.sphere if reg or not self.mp else moved(g.sphere,t,self.mp,True)
        yy=np.empty_like(y)
        for i in range(0,len(y),768):
            k=slice(i,i+768);yy[k]=self.model.apply(y[k],self.model.field(s[k]),t,self.co)
        return yy,raw


def read(*paths):
    shell,f,orig,old,b,labels,pairs=predecessor(*paths[:-1])
    loc,st=read_report(paths[-1],'full-packet-variance-spatial-positions.npz')
    if (not st.get('complete') or st['parent_run']!=46642597618 or st['fixed_metric']!=old['fixed_metric'] or
            st['new_physical']!=0 or st.get('accepted') is not None):
        raise ValueError('a complete returned packet trajectory on the same frozen metric is required')
    co=load_arrays(loc);p=st['cartesian_model'];model=FullWeights(p['axes'],p['sharpness'],p['degree'],p['clock_degree'],p['D'])
    def load(row):
        i,tag,score=row
        if not any(v.get('tag')==tag and 'union' in v for v in st['branches'][i]['fine']):
            raise ValueError('separate branch coefficient has no final-grid observation')
        return Body(b[i][1],model,co[tag])
    selected=st.get('accepted');wide=st.get('wide_actual')
    sources=[(selected,load(selected))] if selected is not None else [b[0]]
    intermediate=next(row for row in st['results'] if row[:2]==[3,'b3_q0'])
    if wide is None or wide[:2]!=[0,'b0_q3']:raise ValueError('missing separately returned wide packet')
    sources.extend(((intermediate,load(intermediate)),(wide,load(wide))))
    own=set(labels)|set(map(key,st['carried_labels']+st['new_diameter_pair']))
    ball={(key(i),key(j),int(s)) for i,j,s in list(pairs)+st['carried_contacts']}
    packets=[]
    def collect(x):
        if isinstance(x,list):
            for v in x:collect(v)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                own.update((key(x['metric_label']),key(x['curvature_label'])))
                for row in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(row['source']),key(row['target']);own.update((a,b))
                    if a!=b:ball.add((a,b,int(row['sign'])))
            else:
                for v in x.values():collect(v)
    collect(st['parent_observations'])
    for br in st['branches']:
        collect(br['full']);collect(br['fine'])
        obs=br.get('witnesses')
        if obs is not None:
            packets.append(obs)
            for row in obs['packets']:own.update(map(key,row['labels']))
    return shell,f,orig,st,sources,sorted(own),sorted(ball),packets
