"""Reconstruct each retained physical B0 pose and all Cartesian increments from the actual two-coordinate return."""
import numpy as np
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import (
    receive,carried,read_report,load_arrays)
from r940b_three_noncommuting_spatial_rates_and_the_exact_primitive_of_the_closed_ring_frame import ThreeAxis,align_basis,Frame
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import TwoCoordinates
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import sphere_rows,key
from r940b_physical_curvature_and_contact_jet_updates_with_free_terminal_tangents import Update


def frame_from_description(desc,labels):
    z=object.__new__(ThreeAxis);z.labels=labels;z.rim=float(desc['open_end_width']);z.degree=int(desc['degree']);z.cache={}
    names=np.array([v[0] for v in labels]);native=np.array([v[1:] for v in labels]);p=sphere_rows(names,*native.T)[:,0]
    d=p[1]-p[0];z.ell=d/np.linalg.norm(d);z.u0=p[0]@z.ell;z.span=d@z.ell;z.e2,z.e3=align_basis(z.ell)
    z.x1=np.asarray(desc['terminal_source_frame']);v=z.x1[1]-z.x1[0];z.d=np.linalg.norm(v)
    z.e=v/z.d;z.center=z.x1.mean(axis=0);z.axes=np.asarray(desc['axes']);z.rates=np.asarray(desc['rates'])
    z.base_rates=np.asarray(desc['base_rates']);z.frame=Frame(z.axes,z.rates,z.e)
    z.goal=float(desc['physical_endpoint_target'])
    return z


class Actual:
    def __init__(self,normal,large,source,arrays,index):
        self.index=index;self.root=large if index==-2 else normal
        if self.root is None:raise ValueError('exploratory body was absent in its actual parent')
        self.op=None;self.co=None;self.post=[];self.cache={}
        if index is None:return
        if index>=0:
            design=next(d for d in source['designs'] if d['index']==index)
            params=design['description'];labels=[key(v) for v in source['two_material_points']]
            if 'second_spatial_axis' in params:
                self.op=TwoCoordinates(frame_from_description(params['first_frame'],labels),
                                       params['second_spatial_axis'],params['second_pitch'])
                # These were already normalized in the published physical object.
                self.op.axis=np.asarray(params['second_spatial_axis'])
            else:self.op=frame_from_description(params,labels)
            self.co=np.asarray(design['co'])
        hist=next((h for h in source['full_physical_trials'] if h['index']==index),None)
        if hist is None:return
        for j,r in enumerate(hist['iterations']):
            if 'chosen' not in r:continue
            m=r['chosen'];tag=f'{index}_{j}'
            op=Update(arrays['sites_'+tag],arrays['times_'+tag],m['width'],m['time_width'],arrays['coeff_'+tag],arrays['anchors_'+tag])
            self.post.append((op,m['gain']))
        if len(self.post)!=hist['updates']:raise ValueError('incomplete received final spatial field')
    def physical(self,g,t):
        ident=g,float(t)
        if ident not in self.cache:
            y=self.root(g,t)
            if self.op is not None:y=self.op.apply(y,g.sphere,t,self.co)
            for a,b in self.post:y=y+b*a.value(g,t)
            self.cache[ident]=y
        return self.cache[ident]
    def source_repair(self,g,t):
        if not self.post:return np.zeros_like(g.sphere)
        return sum(k*a.value(g,t) for a,k in self.post)


def receive_two(donor,energy,joint,large,beam,latest):
    shell,f,lb,bb,normal,other=receive(donor,energy,joint,large,beam)
    fp,st=read_report(latest,'common-three-rate-bending-fields.npz')
    if (not st['complete'] or st['source_run']!=46596933758 or st['new_material'] or
        bool(st.get('accepted'))!=bool(st['new_physical'])):raise ValueError('not the completed two-coordinate B0 branch')
    arr=load_arrays(fp);ix=st['accepted']['index'] if st.get('accepted') else None
    prev=Actual(normal,other,st,arr,ix)
    parents=[(r['index'],r['full']) for r in st['full_physical_trials'] if 'full' in r]
    designs={d['index']:d for d in st['designs'] if 'description' in d}
    options=[(i,v) for i,v in parents if i in designs and 'second_spatial_axis' in designs[i]['description']]
    return shell,f,lb,bb,st,arr,normal,other,prev,options


def gallery(st):
    tags={key(v) for v in st['labels_in_every_rule']}
    pairs={(key(a),key(b),int(c)) for a,b,c in st['ordered_contacts']}
    tags.update(key(v) for v in st['new_rule_diameter_witness']['labels'])
    def read(v):
        if isinstance(v,dict):
            if 'metric_label' in v and 'curvature_label' in v:
                tags.update(key(v[n]) for n in ('metric_label','curvature_label'))
                for a in v['all_eight_ordered_and_signed_contact_extrema']:
                    i,j=key(a['source']),key(a['target']);tags.update((i,j))
                    if i!=j:pairs.add((i,j,int(a['sign'])))
            else:
                for w in v.values():read(w)
        elif isinstance(v,list):
            for w in v:read(w)
    for k in ('actual_parent','designs','full_physical_trials'):read(st[k])
    return tags,pairs


class TransportedFirst:
    """Transport an old post-frame physical field through the inverse old screw at the same material point."""
    def __init__(self,actual):
        self.actual=actual;self.base=actual.op.first
        self.rules={};self.values={}
    def __getattr__(self,name):return getattr(self.base,name)
    def register(self,S,g,subset=None):
        item=self.rules.setdefault(id(S),(S,g,subset))
        if item[0] is not S or item[1] is not g:raise ValueError('inconsistent grouping of material labels')
    def transported(self,S,t):
        if not self.actual.post or t==0.:return None
        tag=id(S),float(t)
        if tag not in self.values:
            from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import rotate
            _,g,idx=self.rules[id(S)]
            post=self.actual.source_repair(g,t)
            if idx is not None:post=post[idx]
            w=self.actual.op.field(S,t,self.actual.co)[-1]
            self.values[tag]=rotate(post,-w,self.actual.op.axis)
        return self.values[tag]
    def apply(self,X,S,t,co):
        y=self.base.apply(X,S,t,co);extra=self.transported(S,t)
        return y if extra is None else y+extra


def transported_frame(source):
    inner=TransportedFirst(source)
    result=TwoCoordinates(inner,source.op.axis,source.op.pitch)
    result.axis=source.op.axis.copy()
    return result


def initialize_two_on_return(normal,other,received,arrays,prev,grid,labels,D):
    """The exact zero-second-angle extension of a real first-frame trial, or a new small frame on the returned selected body."""
    from types import SimpleNamespace
    from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import merit
    old=[d for d in received['designs'] if 'first_frame' not in d.get('description',{}) and 'rates' in d.get('description',{}) and 'co' in d]
    if old:
        rec=min(old,key=lambda v:merit(v['train']['union'],D))
        actual=Actual(normal,other,received,arrays,rec['index'])
        frame=actual.op;q=actual.co;physical=actual.physical
        return SimpleNamespace(root=actual.root,post=actual.post,op=TwoCoordinates(frame,frame.e+.28*frame.axes[1],.13*D),
            co=np.r_[q,np.zeros(2*len(q))],source_repair=actual.source_repair,physical=physical),dict(kind='exact_zero_second_angle_on_received_first_frame',index=rec['index'])
    ids=[grid.index[k] for k in labels]
    x=prev.physical(grid,1.)[ids,0];p=grid.sphere[ids,0];d=np.linalg.norm(x[1]-x[0]);e=(x[1]-x[0])/d
    a,b=align_basis(e);rates=np.array([.47,.26,-.12]);axes=np.array([a,b,a])
    desc=dict(open_end_width=.075,degree=4,terminal_source_frame=x,axes=axes,rates=rates,base_rates=rates,
              physical_endpoint_target=d*np.linalg.norm(Frame(axes,rates,e).chord()))
    first=frame_from_description(desc,labels);two=TwoCoordinates(first,e+.28*b,.13*D);n=first.material_field(grid.sphere[ids])[1].shape[-1]
    co=np.zeros(3*n)
    def physical(h,t):return two.apply(prev.physical(h,t),h.sphere,t,co)
    return SimpleNamespace(root=prev.physical,post=[],op=two,co=co,physical=physical),dict(kind='new_explicit_small_three_axis_frame_on_received_selected_body',
        first_frame=desc,second_spatial_axis=two.axis,second_pitch=two.pitch,old_parent=prev.index)
