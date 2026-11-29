"""One short-cone metric, two real curves and a single registered world in both grids."""
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet
from r861_fixed_arclength_reference_and_error import upward
from r864_fixed_conformal_clock_and_radius import downward
from r871_enneper_interval_equations import val
from r874_certified_first_parabolic_circle import raw
from r879_registered_full_arclength_material import TC,RIGHT
from r884_two_full_shoulders_one_registered_position import midpoint
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r895_complete_positive_material_clock import middle
from r910_positive_clock_with_a_prescribed_exact_rational_mass import ExactCentralClock
from r895_two_registered_worlds_and_all_shape_columns import Input,labels
from r902_registered_two_ramp_meridian_and_exact_primitive import Meridian,ORIGIN,ZT,SIGMA,bounds
from r902_complete_old_infinite_exterior import DeepExterior
from r902_entire_circular_band_six_and_directed_reach import bound_proof,arclength_six,material_six
from r917_tilted_annulus_and_exact_three_connector_material import (
    ID,EXTENSION,RING_START,RING_END,LEFT,WIDTH,SHIFT,RIGHT_START,TOTAL,Meridian as FixedMeridian)
from r917_directed_tilted_ring_and_complete_connector_bounds import certify
from r917_two_Enneper_fields_and_three_registered_shoulders import CompleteShoulders

IDENTITY=ID
A_MIN,A_MAX=upward(Q(3,40)),downward(Q(9,100))
B_MIN,B_MAX=upward(Q(11,100)),downward(Q(1,8))


class Target:
    def __init__(self,law):
        self.law=law
        self.terminal=law.terminal

    def point(self,book,t,original):
        x=Q.from_float(float(t))
        def read():
            boxes=self.law.bound(x,x)
            terms=[[downward(a),upward(b)] for a,b in map(bounds,boxes)]
            if any(lo<=0 or hi<lo for lo,hi in terms):
                raise ArithmeticError('nonpositive R910 radius or speed')
            return dict(dyadic=[v.pack() for v in boxes],outward=terms)
        return book.unit('R917_actual_target_on_shared_material_label',[ID,str(x)],read)['outward']


def translated_six(rows):
    moved=[row.copy() for row in rows]
    moved[0][0]+=SHIFT
    moved[2][1]+=SHIFT
    moved[5][0]-=SHIFT
    return [[v.pack() for v in row] for row in moved]


def reference(law,n=8):
    turn,deep=law.turn,law.deep
    nodes=[]
    cut=val(ZT)+SIGMA*deep.total
    for i,(start,stop) in enumerate(zip(turn.edges[:-1],turn.edges[1:],strict=True)):
        for j in range(n+1):
            if i and j==0:continue
            x=start+(stop-start)*Q(j,n)
            r,z,c,s,k=turn.turn_point(x)
            boxes=dict(r=r+SHIFT,z=cut+z,rs=c,zs=-s,rss=-k*s,zss=-k*c)
            debts={}
            for name,box in boxes.items():
                a,b=bounds(box)
                f=Q.from_float(float(middle(box)))
                debts[name]=list(map(str,(f-b,f-a)))
            nodes.append(dict(x=str(x),**{n:v.pack() for n,v in boxes.items()},
                              binary_datum_minus_exact=debts))
    endpoints=[]
    for x in (LEFT,RIGHT_START,TOTAL):
        old_s=val(x-RIGHT_START+ORIGIN)+turn.flat
        jets=arclength_six(turn,deep,old_s)
        endpoints.append(dict(arclength=str(x),cylindrical_six=translated_six(jets)))
    outside=[]
    for t in (TC,(3*TC+1)/4,(TC+1)/2,(TC+3)/4,Q(1)):
        jets,m,d=material_six(turn,deep,t)
        outside.append(dict(t=str(t),cylindrical_six=translated_six(jets),
                            speed=m.pack(),radius=(d+SHIFT).pack()))
    # These are concrete checks for the original pieces used in the proof of
    # the widened circular exterior. Never inherit the old full diameter.
    extra=certify(law)
    return dict(nodes=nodes,retained_true_deep=deep.receipt(),wide_cut_and_seam_six=endpoints,
        wide_complete_exterior_samples=outside,revised_entire_static_and_conditional_active_proof=extra,
        continuous_outgoing_proof=dict(original_meridian_and_mixed_inequalities=bound_proof(turn,deep),
              radial_addition=str(SHIFT),new_geometry_and_diameter=extra,
              actual_material=ID,entire_noncircular_shoulders_solved=False))


def prepare(host):
    old=host.precision_law
    folder=Path('r879-completed-r877')
    operands=json.loads((folder/'selected-original-material-primitives.json').read_bytes())
    deep=DeepExterior(folder)
    original_key=['R902-two-ramp-old-active-registration/R906-equatorial-61-64',
                  old.terminal['original_outer_cut_unit'],deep.summary_identity,old.speed.record]
    rec=host.book.unit('R906_R902_exact_piecewise_angular_primitives_and_registered_mass',original_key,
                        lambda:Meridian(operands,deep.bound,retained=old).receipt())
    turn=Meridian.from_receipt(old,rec)
    key=[ID,old.terminal['original_outer_cut_unit'],turn.d0.pack(),deep.summary_identity,deep.tokens]
    observed=host.book.unit('R917_complete_positive_material_and_all_connector_cells',key,
                             lambda:FixedMeridian(turn,deep).receipt())
    law=FixedMeridian.from_receipt(turn,deep,observed)
    result=host.book.unit('R917_full_widened_body_proof_and_exact_outgoing_reference',key+[8],
                          lambda:reference(law,8))
    clock=ExactCentralClock(law,TOTAL)
    if (clock.left,clock.right,clock.prefix[-2])!=(LEFT,RIGHT_START,TOTAL):
        raise ValueError('wrong finite material cuts')
    pc=dict(host.precision_port.clock)
    pc['d0']=midpoint(law.d0)
    zcut=midpoint(val(ZT)+SIGMA*deep.total+turn.J)
    cone=SlopeShoulders(host.book,pc,zcut,host.precision_port.half_order)
    return dict(target=Target(law),clock=clock,port=cone,reference=result)


class Candidate(Input):
    def __init__(self,h,data,method,sign,nr=4,nphi=65,length_nodes=24):
        self.two_phase=True
        construction='outgoing' if method=='independent_outgoing' else method
        self.world=CompleteShoulders(h,data,nr,nphi,construction,sign,length_nodes)
        self.original=h.joined
        original=labels(construction)
        self.names=original+[('middle',*v[1:]) for v in original if v[0]=='inner']
        self.clock=self.world.clock
        self.endpoint_column=338+len(self.names)
        self.method,self.sign=method,sign
        self.port_id=[ID,h.joined.port_id,method,sign,nr,nphi,length_nodes,str(self.clock.d0),self.names]

    def pack(self,q,old_a,old_b):
        vector=super().pack(q,old_a,old_b)
        vector[self.endpoint_column]=.1125 if self.method=='outgoing' else .12
        return vector

    def limits(self):
        low,high=super().limits()
        low[self.endpoint_column],high[self.endpoint_column]=B_MIN,B_MAX
        low[-2],high[-2]=A_MIN,A_MAX
        return low,high

    def amplitude(self,q,a,phase):
        if not A_MIN<=a<=A_MAX or not B_MIN<=q[self.endpoint_column]<=B_MAX:
            raise ValueError('the two independent noncircular endpoint controls exceed their allowed ranges')
        return super().amplitude(q,a,phase)

    def certificate_labels(self):
        # Evaluate at least one material label strictly inside each new shoulder.
        mid=[(EXTENSION+RING_START)/2,(RING_END+LEFT)/2,(RIGHT_START+TOTAL)/2]
        return np.array([brentq(lambda v:float(self.clock.at(Jet(v)).value)-float(center),
                               0.,1.,xtol=5.e-15) for center in mid]+[1.])

    def cuts(self):
        old=super().cuts()
        # The warm extension and true core both end on the same hard collar.
        knots=[EXTENSION,EXTENSION+Q(11,200),Q(1,10),Q(7,10),
               RING_START-Q(1,20),RING_START,(RING_START+RING_END)/2,RING_END,RING_END+Q(1,20)]
        if self.world.method=='outgoing':knots.extend(self.world.outer.edges)
        key=[self.port_id,old,list(map(str,knots))]
        def choose():
            cuts=set(old)
            for s in knots:
                v=brentq(lambda t:float(self.clock.at(Jet(t)).value)-float(s),0.,1.,xtol=5.e-15)
                cuts.add(v)
            return sorted(cuts)
        return self.world.book.unit('R917_prescribed_disk_and_all_finite_material_cuts',key,choose)

    def phase_plan(self,q,a,scheduled):
        phases,info=super().phase_plan(q,a,scheduled)
        info.pop('conditional_exact_full_cone_and_complete_isometry_fails_radius_point12')
        if info['continuous_range_contains_zero']:raise ArithmeticError('unexpected zero amplitude')
        info.update(tilted_Enneper_registered_at_every_phase=True,positive_amplitudes_strictly_ordered=True)
        info['finite_world_matches_exact_reference']=False
        return phases,info

    def exterior_certificate(self,q):
        # The R895 proof was for the smaller radius. Its tangent,
        # circumferential normalization and all released controls must use the new radius.
        from r910_widened_infinite_tail_with_released_controls import full_tail
        if self.world.method!='outgoing':return None
        _,_,_,values=self.split(q)
        names_data=[(v,x) for v,x in zip(self.names,values,strict=True) if v[0]=='outer' and v[1]=='trace']
        names=[v for v,_ in names_data]
        data=np.array([x for _,x in names_data])
        from r851_native_paid_book import aid
        key=[ID,names,aid(data),16]
        obj=self.world.book.unit('R917_every_deep_cell_all_angles_and_actual_released_traces',key,
                                 lambda:full_tail(names,data,16))
        return dict(paid_key=key,eta_upper=obj['eta_upper'],curvature_upper=obj['curvature_upper'],
                    cells=len(obj['cells']),covers_only_complete_new_exterior=True)
