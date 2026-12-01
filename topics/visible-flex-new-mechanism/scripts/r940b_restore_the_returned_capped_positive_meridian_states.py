"""Read the physical position and the original material registration from the completed positive-speed B1 job."""
import numpy as np
from r940b_restore_the_completed_annular_flux_cap_positions import read as read_flux
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_material_cap_poses_and_one_periodic_meridian_completion import MeridianField,original
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import key


class SpeedBody:
    def __init__(self,shell,source,model=None,pose=None,co=None,gain=0.,fix=None,free=None):
        self.shell=shell;self.source=source;self.mp=source.mp;self.model=model;self.pose=pose;self.co=co
        self.gain=gain;self.fix=fix;self.free=free
    def at(self,grid,t,registered):
        y,raw=self.source.at(grid,t,registered)
        if self.model is None or t==0.:return y,raw
        material=grid.sphere if registered or not self.mp else moved(grid.sphere,t,self.mp,True)
        z=np.empty_like(y)
        for i in range(0,len(y),160):
            sl=slice(i,i+160);S=material[sl];X=grid.Y[sl] if registered or not self.mp else original(self.shell,S)
            goal=self.model.at(X,self.model.fields(S),t,self.pose,self.co)
            if self.fix is not None:goal=self.fix.apply(goal,self.fix.fields(S),t,self.free)
            z[sl]=y[sl]+self.gain*(goal-y[sl])
        return z,raw
    def raw(self,S,t):
        y=self.source.raw(S,t)
        if self.model is None or t==0.:return y
        P=moved(S,t,self.mp,True) if self.mp else S
        z=np.empty_like(y)
        for i in range(0,len(y),160):
            sl=slice(i,i+160);p=P[sl];X=original(self.shell,p)
            goal=self.model.at(X,self.model.fields(p),t,self.pose,self.co)
            if self.fix is not None:goal=self.fix.apply(goal,self.fix.fields(p),t,self.free)
            z[sl]=y[sl]+self.gain*(goal-y[sl])
        return z


def read(donor,energy,twist,shear,pose,flux,positive):
    shell,f,orig,p,parents,tags,pairs=read_flux(donor,energy,twist,shear,pose,flux)
    fp,st=read_report(positive,'positive-spatial-meridians.npz')
    if not st['complete'] or st['source_run']!=46615483974 or st['fixed_metric']!=p['fixed_metric']:
        raise ValueError('a completed decision on the positive-speed meridians is required')
    az=load_arrays(fp)
    def body(row):
        if row is None:return SpeedBody(shell,parents[0][1])
        i,tag,kind,gain,union=row
        b=st['branches'][i];s=b['spatial_model']
        field=MeridianField(s['origins'],s['D'],s['radial_degree'],s['angular_modes'],s['time_degree'])
        if not any(r['tag']==tag and r['kind']==kind and r['gain']==gain and r['grid']==2 for r in b['fine']):
            raise ValueError('the requested positive-speed candidate has no independent-grid reading')
        fix=co=None
        if kind=='full_cartesian':
            q=b['free_cartesian_model']
            fix=PoseBasis(q['centers'],q['origins'],q['translation_scale'],q['degree'],q['width'],q['shoulder'],q['free_open_caps'])
            co=az[tag+'_free']
        elif kind!='meridian':raise ValueError('unknown physical positive-speed expansion')
        return SpeedBody(shell,parents[i][1],field,az[tag+'_pose'],az[tag+'_co'],float(gain),fix,co)
    select=st.get('accepted');wide=st.get('wide_actual')
    if bool(select)!=bool(st['new_spatial']):raise ValueError('positive-speed count mismatch')
    sources=[(select,body(select))]
    if wide is not None and (select is None or wide[:4]!=select[:4]):sources.append((wide,body(wide)))
    if len(parents)>1:
        sources.append((dict(inherited_flux_candidate=parents[1][0]),SpeedBody(shell,parents[1][1])))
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
    take(st['branches'])
    return shell,f,orig,st,sources,sorted(labels),sorted(contacts)
