"""Nested R893 and R895 worlds on the same original material labels, with every shape column."""
from fractions import Fraction as Q
import numpy as np
from r851_native_paid_book import aid
from r884_two_full_shoulders_one_registered_position import material_gram
from r884_whole_changed_shell_and_all_mixed_observations import local_gram_qualifier
from r884_inherited_and_new_material_rows import new_rows as original_R893_rows
from r895_registered_shoulder_and_right_cone_world import RegisteredShoulders
from r895_continuous_all_angle_bounds_for_the_released_exterior import full_tail


def labels(method):
    if method=='rounded':
        types=[('rate',0,0),('rate',1,0),('roll',0,0)]
        harmonics=[(0,0),(1,0),(1,1),(2,0),(2,1)]
    elif method=='outgoing':
        harmonic=[(0,0),(1,0),(1,1),(2,0),(2,1)]
        inner=[('inner',name,i,0,n,si) for name,i in [('rate',0),('rate',1),('roll',0)] for n,si in harmonic]
        modes=[('middle',0)]+[('trace',j) for j in range(3)]
        return inner+[('outer',name,i,j,n,si) for name,i in modes for j in range(3) for n,si in harmonic]
    elif method=='hodograph':
        types=[('duration',j,0) for j in range(10)]+[('bow',i,j) for i in range(8) for j in range(3)]
        harmonics=[(0,0),(2,0),(2,1)]
    else:raise ValueError('unknown complete shoulder')
    return [(side,action,i,j,h,s) for side in ('inner','outer')
            for action,i,j in types for h,s in harmonics]


def phase_weight(angle):
    if angle==0:return 1.
    if angle==np.pi/4:return .5
    if angle==np.pi/2:return 0.
    return float(np.cos(angle)**2)


class Input:
    def __init__(self,h,method,sign,nr=4,nphi=65,length_nodes=24):
        self.two_phase=(method=='independent_outgoing')
        construction='outgoing' if self.two_phase else method
        self.world=RegisteredShoulders(h,nr,nphi,construction,sign,length_nodes)
        self.original=h.joined
        self.names=labels(construction);self.clock=self.world.clock
        self.endpoint_column=338+len(self.names) if self.two_phase else None
        self.method=method;self.sign=sign
        self.port_id=['R895','right-hand-eighth',h.joined.port_id,method,sign,nr,nphi,length_nodes,
                      str(self.clock.left),str(self.clock.right),str(self.clock.total),self.names]

    def pack(self,q,old_a,old_b):
        if np.asarray(q).shape!=(346,) or abs(old_a)>.15 or not 0<=old_b<=1:
            raise ValueError('different genuine parent pose')
        end=[self.sign*.075] if self.two_phase else []
        return np.r_[q[:-10],old_a,old_b,np.zeros(len(self.names)),end,q[-10:]]

    def split(self,q):
        if not np.isfinite(q).all() or len(q)!=348+len(self.names)+int(self.two_phase):
            raise ValueError('different complete shape basis')
        return np.r_[q[:336],q[-10:]],q[336],q[337],q[338:338+len(self.names)]

    def amplitude(self,q,a,phase):
        w=phase_weight(phase)
        if not self.two_phase:return float(a*w)
        second=float(q[self.endpoint_column])
        if abs(a)>.15 or abs(second)>.15:raise ValueError('endpoint cone amplitude outside source domain')
        u=Q.from_float(w)
        return float(u*Q.from_float(float(a))+(1-u)*Q.from_float(second))

    def phase_plan(self,q,a,scheduled):
        phases=list(scheduled)
        second=float(q[self.endpoint_column]) if self.two_phase else 0.
        first=Q.from_float(float(a));last=Q.from_float(second)
        intersects=min(first,last)<=0<=max(first,last)
        ratio=None
        if intersects and first!=last:
            ratio=-last/(first-last)
        # A fourth slot on the new family keeps the qualification vector the
        # same size at every candidate. Include any interior circular phase.
        if self.two_phase:
            extra=np.pi/8
            if ratio is not None and 0<ratio<1:
                extra=float(np.arccos(np.sqrt(float(ratio))))
            phases.append(extra)
        return phases,dict(end_amplitudes=[float(a),second],continuous_range_contains_zero=intersects,
                    exact_zero_cosine_squared=None if ratio is None else str(ratio),
                    identically_circular=first==last==0,
                    actual_amplitudes=[self.amplitude(q,a,p) for p in phases],
                    conditional_exact_full_cone_and_complete_isometry_fails_radius_point12=intersects)

    def limits(self):
        widths=[2. if tag[1] in ('rate','duration') else np.pi if tag[1]=='roll' else .65 for tag in self.names]
        if self.two_phase:widths.append(.15)
        return (np.r_[np.full(336,-np.inf),-.15,0.,-np.asarray(widths),-.15,0.],
                np.r_[np.full(336, np.inf), .15,1., np.asarray(widths), .15,1.])

    def meridians(self,t,p,amp,values,parameter=None,certification=None):
        amplitude_direction=float(parameter=='amplitude')
        d=np.zeros(len(self.names))
        if isinstance(parameter,int):d[parameter]=1.
        key=[self.port_id,aid(np.asarray(t)),aid(np.asarray(p)),float(amp),aid(values),parameter,certification]
        return self.world.book.unit('R895_one_complete_two_ended_world_and_selected_variation',key,
               lambda:self.world.material(t,p,amp,self.names,values,d,amplitude_direction,certification))

    def exterior_certificate(self,q):
        if self.world.method!='outgoing':return None
        _,_,_,values=self.split(q)
        select=[i for i,row in enumerate(self.names) if row[0]=='outer' and row[1]=='trace']
        names=[self.names[i] for i in select];data=values[select]
        key=[self.world.law.terminal['new_material'],names,aid(data),16]
        obj=self.world.book.unit('R895_all_deep_labels_and_all_angles_released_Gram_and_curvature',key,
                                 lambda:full_tail(names,data,16))
        return dict(paid_key=key,eta_upper=obj['eta_upper'],curvature_upper=obj['curvature_upper'],
                    cells=len(obj['cells']),covers_only_complete_new_exterior=True)

    def cuts(self):
        from r859_material_two_jets_with_variations import Jet
        from scipy.optimize import brentq
        def compute():
            def find(s):
                return brentq(lambda t:float(self.clock.at(Jet(t)).value)-s,0.,1.,xtol=5.e-15)
            points=[find(s) for s in np.linspace(float(self.clock.left),float(self.clock.right),self.world.cells+1)]
            if self.world.method=='outgoing':
                end=float(self.clock.prefix[-2]);start=float(self.clock.right);te=float(self.clock.knots[-2])
                points.extend(find(start+(end-start)*y) for y in (.25,.5,.75))
                points.extend([te,te+(1-te)/4,te+(1-te)/2,te+3*(1-te)/4])
            return sorted(set(points))
        return self.world.book.unit('R895_all_shared_finite_cut_material_coordinates',
                                   [self.clock.record,self.world.cells]+(['outgoing'] if self.world.method=='outgoing' else []),compute)


def rows(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase):
    old,old_a,old_b,values=joined.split(q);free=len(q)-10;factor=phase_weight(phase)
    if any(i<0 or i>free+1 for i in cols) or not 0<=b<=1:raise ValueError('invalid independent coordinates')
    oldcols=[i for i in cols if i<338]
    # Exactly the original R893 field key, including the original amplitude at this actual phase.
    key=[level,joined.original.port_id,aid(old),float(old_a*factor),float(old_b),k,sc,aid(t),aid(p),list(oldcols)]
    parent=book.unit('R884_registered_parent_and_cone_all_literal_six_and_requested_columns',key,
                     lambda:original_R893_rows(model,joined.original,old,old_a*factor,old_b,k,sc,t,p,oldcols))
    base=parent['body'];dc=parent['direction'];old_target=parent['source']
    target=np.asarray([joined.world.law.point(book,v,z) for v,z in zip(t,old_target,strict=True)])
    need_world=b!=0 or free+1 in cols
    native=joined.meridians(t,p,a,values) if need_world else None
    delta=native['six']-base if need_world else None
    body=base if b==0 else native['six'] if b==1 else base+b*delta
    directions=[]
    for i in cols:
        if i<338:directions.append(dc[...,oldcols.index(i)]*((1.-b)*(factor if i==336 else 1.)))
        elif i==free+1:directions.append(delta)
        elif b==0:directions.append(np.zeros_like(base))
        elif joined.two_phase and i==joined.endpoint_column:
            directions.append((1-factor)*b*joined.meridians(t,p,a,values,'amplitude')['column'])
        else:
            parameter='amplitude' if i==free else i-338
            directions.append(b*joined.meridians(t,p,a,values,parameter)['column'])
    d=np.stack(directions,axis=-1) if cols else np.empty(base.shape+(0,))
    g,j=material_gram(body,d,target[:,0].mean(axis=1),target[:,1].mean(axis=1))
    return dict(original_parent_source=old_target,original_parent_gram=parent['rows'],body=body,direction=d,rows=g,columns=j,
                qualifier=local_gram_qualifier(body,target[:,0],target[:,1]),source=target,
                parent_inverse_proofs=parent['old_inverse_proofs'])
