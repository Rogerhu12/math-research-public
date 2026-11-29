"""Reuse the R877 inputs and change the literal active target, meridian registration and cone cut for R902."""
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet,variable
from r861_fixed_arclength_reference_and_error import upward
from r864_fixed_conformal_clock_and_radius import downward
from r871_enneper_interval_equations import val
from r874_certified_first_parabolic_circle import raw
from r879_registered_full_arclength_material import TC,RIGHT
from r884_two_full_shoulders_one_registered_position import midpoint
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r895_complete_positive_material_clock import PhysicalClock,middle
from r895_registered_shoulder_and_right_cone_world import RegisteredShoulders,bridge
from r895_rotational_outgoing_wing_and_released_material_cauchy_traces import (
    OuterWing,components,smooth,CUT)
from r895_two_registered_worlds_and_all_shape_columns import Input,labels
from r902_registered_two_ramp_meridian_and_exact_primitive import Meridian,ORIGIN,ZT,SIGMA,bounds
from r902_complete_old_infinite_exterior import DeepExterior
from r902_entire_circular_band_six_and_directed_reach import (
    bound_proof,material_six,arclength_six)
from r906_exact_hard_data_and_new_stationary_clearance import certify

IDENTITY='R902-two-ramp-old-active-registration/R906-equatorial-61-64'


class RegisteredTarget:
    def __init__(self,law,deep):
        self.law=law;self.deep=deep
        self.terminal={'new_material':IDENTITY}

    def point(self,book,t,original):
        # The donor defines a Cartesian field on the same labels. Its earlier central
        # target values cannot be intersected with the replacement target.
        x=Q.from_float(float(t));key=[IDENTITY,str(x)]
        def read():
            box=self.law.bound(x,x) if x<TC else self.deep.bound(x,x)
            out=[[downward(a),upward(b)] for a,b in map(bounds,box)]
            if any(lo<=0 or hi<lo for lo,hi in out):
                raise ArithmeticError('R902 speed or radius unresolved at '+str(x))
            return dict(exact_dyadic=[z.pack() for z in box],outward=out)
        return book.unit('R906_true_R902_target_on_registered_material_labels',key,read)['outward']


class RegisteredClock:
    def __init__(self,previous,law):
        self.previous=previous;self.knots=previous.knots
        old_flat=previous.right-ORIGIN
        # Derive both cuts and the change of mass from the very same finite
        # right-edge representative, keeping the two hard labels exactly anchored.
        self.flat=old_flat
        self.shift=middle(law.length)-previous.prefix[-2]
        self.d0=middle(law.d0)
        if old_flat<=0 or 1+min(0,self.shift)*Q(15,8)/old_flat<=0:
            raise ValueError('finite registered speed lost positivity')
        def map_length(s):
            x=max(Q(0),min(Q(1),(s-ORIGIN)/old_flat))
            return s+self.shift*x**3*(10-15*x+6*x*x)
        self.prefix=list(map(map_length,previous.prefix))
        self.right=map_length(previous.right);self.left=self.right-Q(1,8)
        self.total=self.prefix[-1]
        if self.prefix[-2]-self.right!=RIGHT:raise ValueError('misplaced turn in the finite registration')
        self.record=dict(material=IDENTITY,original=previous.record,old_finite_cone=str(old_flat),
            finite_length_change=str(self.shift),new_finite_prefix=list(map(str,self.prefix)),
            new_finite_cone_cuts=list(map(str,(self.left,self.right))),nodes=list(map(str,self.knots)),
            exact_mass_change=law.delta.pack(),finite_clock_is_cartesian_registration=True)

    def at(self,t):
        s=self.previous.at(t)
        return s+float(self.shift)*smooth((s-float(ORIGIN))/float(self.flat))


def physical_reference(law,deep,n=8):
    rows=[];cut=val(ZT)+SIGMA*deep.total
    for i,(first,last) in enumerate(zip(law.edges[:-1],law.edges[1:],strict=True)):
        for j in range(n+1):
            if i and j==0:continue
            x=first+(last-first)*Q(j,n)
            r,z,c,s,k=law.turn_point(x)
            boxes=dict(r=r,z=cut+z,rs=c,zs=-s,rss=-k*s,zss=-k*c)
            # Error of the actual binary Hermite datum against its exact node.
            errors={}
            for name,box in boxes.items():
                a,b=bounds(box);v=Q.from_float(float(middle(box)))
                errors[name]=[str(v-b),str(v-a)]
            rows.append(dict(x=str(x),**{name:box.pack() for name,box in boxes.items()},
                             binary_datum_minus_exact=errors))
    endpoints=[]
    for q in [val(ORIGIN),val(ORIGIN)+law.flat-val(Q(1,8)),val(ORIGIN)+law.flat,law.length]:
        jets=arclength_six(law,deep,q)
        endpoints.append(dict(s=q.pack(),cylindrical_six=[[v.pack() for v in row] for row in jets]))
    deep_rows=[]
    for t in [TC, (3*TC+1)/4,(TC+1)/2,(TC+3)/4,Q(1)]:
        jets,m,d=material_six(law,deep,t)
        deep_rows.append(dict(t=str(t),speed=m.pack(),radius=d.pack(),six=[[v.pack() for v in row] for row in jets]))
    return dict(nodes=rows,original_deep=deep.receipt(),actual_reference_cut_six=endpoints,
        actual_infinite_exterior_examples=deep_rows,continuous_outgoing_proof=bound_proof(law,deep),
        revised_entire_static_and_conditional_active_proof=certify(Q(198,100)),
        scope='The old R902 reference and the R906 band projection margins jointly certify circular outgoing pairs only.')


def prepare(host):
    old=host.precision_law;folder=Path('r879-completed-r877')
    inputs=json.loads((folder/'selected-original-material-primitives.json').read_bytes())
    deep=DeepExterior(folder)
    key=[IDENTITY,old.terminal['original_outer_cut_unit'],deep.summary_identity,old.speed.record]
    record=host.book.unit('R906_R902_exact_piecewise_angular_primitives_and_registered_mass',key,
                          lambda:Meridian(inputs,deep.bound,retained=old).receipt())
    law=Meridian.from_receipt(old,record)
    key+=['8 subdivisions per ramp',deep.tokens]
    reference=host.book.unit('R906_R902_exact_source_cut_world_and_entire_outgoing_proof',key,
                             lambda:physical_reference(law,deep))
    clock=RegisteredClock(PhysicalClock(old),law)
    port_clock=dict(host.precision_port.clock);port_clock['d0']=midpoint(law.d0)
    zcut=midpoint(val(ZT)+SIGMA*deep.total+law.J)
    cone=SlopeShoulders(host.book,port_clock,zcut,host.precision_port.half_order)
    return dict(target=RegisteredTarget(law,deep),clock=clock,port=cone,reference=reference)


class FiniteTurn(OuterWing):
    def __init__(self,world,reference):
        self.clock=world.clock
        self.left=float(self.clock.right);self.right=float(self.clock.prefix[-2]);self.h=self.right-self.left
        self.edges=[];self.jets=[]
        for row in reference['nodes']:
            self.edges.append(self.left+float(Q(row['x'])))
            self.jets.append(tuple(tuple(float(middle(raw(row[k]))) for k in pair)
                              for pair in [('r','z'),('rs','zs'),('rss','zss')]))
        self.edges[0]=self.left;self.edges[-1]=self.right
        if not np.all(np.diff(self.edges)>0):raise ValueError('collapsed R902 finite turn cell')
        self.record=dict(unreleased_exact_outer_radial_Gram_relative_bound=str(64*CUT**6))

    def base(self,s,phi):
        result=[Jet(0.),Jet(0.)]
        for i,(a,b) in enumerate(zip(self.edges[:-1],self.edges[1:],strict=True)):
            inside=(s.value>=a)&((s.value<b) if i<len(self.edges)-2 else (s.value<=b))
            if not np.any(inside):continue
            y=(s.where(inside,a)-a)/(b-a)
            left=tuple((u,v,Jet(0.)) for u,v in self.jets[i])
            right=tuple((u,v,Jet(0.)) for u,v in self.jets[i+1])
            v=bridge(left,right,b-a,y)
            result=[v[j].where(inside,result[j]) for j in (0,1)]
        return components(*result,phi)


class Shoulders(RegisteredShoulders):
    def __init__(self,h,data,nr,na,method,sign,order):
        self.method=method;self.sign=sign;self.order=order
        self.book=h.book;self.joined=data['port'];self.law=data['target']
        self.clock=data['clock'];self.cells=nr;self.count=na
        self.outer=FiniteTurn(self,data['reference']) if method=='outgoing' else None
        self.clock_record=self.clock.record


class Candidate(Input):
    def __init__(self,h,data,method,sign,nr=4,nphi=65,length_nodes=24):
        self.two_phase=(method=='independent_outgoing')
        construction='outgoing' if self.two_phase else method
        self.world=Shoulders(h,data,nr,nphi,construction,sign,length_nodes)
        # The interpolated ancestor is evaluated with its own original material chart.
        self.original=h.joined;self.names=labels(construction);self.clock=self.world.clock
        self.endpoint_column=338+len(self.names) if self.two_phase else None
        self.method=method;self.sign=sign
        self.port_id=[IDENTITY,h.joined.port_id,method,sign,nr,nphi,length_nodes,
                      str(self.clock.left),str(self.clock.right),str(self.clock.d0),self.names]

    def cuts(self):
        parent=super().cuts()
        if self.world.method!='outgoing':
            return parent
        key=[self.port_id,self.world.outer.edges]
        def find_knots():
            cuts=set(parent)
            for s in self.world.outer.edges[1:-1]:
                cuts.add(brentq(lambda t:float(self.clock.at(Jet(t)).value)-s,0.,1.,xtol=5.e-15))
            return sorted(cuts)
        return self.world.book.unit('R906_R902_all_finite_turn_junction_material_labels',key,find_knots)

    def phase_plan(self,q,a,scheduled):
        phases,report=super().phase_plan(q,a,scheduled)
        report.pop('conditional_exact_full_cone_and_complete_isometry_fails_radius_point12')
        report['circular_phase_has_proved_outgoing_R902_reference']=report['continuous_range_contains_zero']
        report['finite_world_matches_exact_reference']=False
        return phases,report
