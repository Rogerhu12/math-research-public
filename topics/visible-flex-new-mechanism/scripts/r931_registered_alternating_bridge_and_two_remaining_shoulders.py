"""Join the R931 alternating registered bridge to the real R917 middle annulus and outgoing shoulder."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet,variable
from r871_enneper_interval_equations import val
from r902_registered_two_ramp_meridian_and_exact_primitive import SIGMA, ZT
from r910_directed_core_cone_and_stationary_clearance import lo,hi,upper_root
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,RING_START,WIDTH
from r917_two_Enneper_fields_and_three_registered_shoulders import CompleteShoulders
from r917_positive_tilted_annulus_family_and_all_shoulder_controls import Candidate as ThreeShoulders
from r931_alternating_two_mode_spatial_bridge_and_positive_clock import SHAPES as CONTROLS,first_shoulder
from r931_all_sampled_forward_and_reverse_marked_sphere_contacts import measure
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import ID,EPS,KNOTS


class World(CompleteShoulders):
    def material(self,t,phi,amplitude,shape=(),values=(),direction=(),da=0.,certification=None):
        tt=np.asarray(t,float)
        pp=np.asarray(phi,float)
        if tt.ndim!=1 or pp.ndim!=1 or not len(tt) or not len(pp):raise ValueError('empty or incompatible material net')
        if not 0.<amplitude<=.15:raise ValueError('invalid positive log amplitude')
        if len(shape)!=len(values) or len(values)!=len(direction) or list(shape[:len(CONTROLS)])!=CONTROLS:
            raise ValueError('the first registered shoulder controls have different labels')
        tjet=variable(tt[:,None],(1,0,0))
        s=self.clock.at(tjet)
        coordinate=np.asarray(s.value).reshape(len(tt))
        inside=(coordinate>=float(EXTENSION)) & (coordinate<=float(RING_START))
        dimensions=(6,len(tt),len(pp),3)
        body=np.empty(dimensions);variation=np.empty(dimensions)
        meta=dict(shoulder_records={},shared_ring_normalization=[],native_inverse_residual=None,
                  minimum_native_C=None,minimum_native_H=None,original_target_must_be_read_separately=True)
        if np.any(~inside):
            other=super().material(tt[~inside],pp,amplitude,shape[len(CONTROLS):],values[len(CONTROLS):],
                        direction[len(CONTROLS):],da,certification)
            body[:,~inside]=other.pop('six')
            variation[:,~inside]=other.pop('column')
            meta=other
        if np.any(inside):
            scoped=self.clock.at(variable(tt[inside,None],(1,0,0)))
            p=variable(pp[None,:],(0,1,0))
            y,d,rec=first_shoulder(self.book,scoped,p,values[:len(CONTROLS)],direction[:len(CONTROLS)],self.order,self.widths)
            body[:,inside]=y;variation[:,inside]=d
            meta['shoulder_records']['polar']=rec
        return dict(six=body,column=variation,**meta)


class Candidate(ThreeShoulders):
    def __init__(self,host,data,method,sign,nr=4,nphi=65,length_nodes=24,widths=(.1,.1),tau=.12,start_pulses=(0.,)*6):
        super().__init__(host,data,method,sign,nr,nphi,length_nodes)
        construction='outgoing' if method=='independent_outgoing' else method
        self.world=World(host,data,nr,nphi,construction,sign,length_nodes)
        self.world.widths=tuple(float(w) for w in widths)
        self.tau=float(tau)
        self.fitted=None
        self.start_pulses=np.asarray(start_pulses,float)
        if self.start_pulses.shape!=(6,) or np.any(~np.isfinite(self.start_pulses)) or np.any(abs(self.start_pulses)>.65):
            raise ValueError("six real end displacements required in the original shape bounds")
        self.names=CONTROLS+[row for row in self.names if row[0]!='inner']
        self.endpoint_column=338+len(self.names)
        self.port_id=['R931-signed-height-arch-on-the-actual-matched-open-collars',list(widths),
                      self.port_id,construction,self.names,ID]
        self.analyzed_reference=data['reference']['R924_matched_material_and_analytic_connector']


    def pack(self,q,old_a,old_b):
        z=super().pack(q,old_a,old_b)
        if self.fitted is None:z[338+30:338+36]=self.start_pulses
        else:z[338:338+len(CONTROLS)]=self.fitted
        return z

    def rejected_complete_insertion(self,q,insertion):
        # The raised-arch same-height theorem in R929 assumes a different spatial field.
        return False

    def exact_known_pairs(self,q,insertion):
        _,_,_,values=self.split(q)
        controls=np.asarray(values[:len(CONTROLS)])
        try:raw=self.transition_geometry(controls)
        except (ValueError,ArithmeticError,FloatingPointError) as err:
            if insertion==1.:raise
            return dict(full_insertion=False,applied_to_blended_world=False,insert_screen_error=repr(err),
                        complete_continuous_shell=False)
        return dict(full_insertion=bool(insertion==1.),control_coefficients=controls.tolist(),
                    width_pair=list(self.world.widths),actual_insert_curvature=raw['maximum_absolute_principal'],
                    actual_insert_ordered_balls=raw['ordered_ball_worst'],old_pair_four_reserves=raw['former_pair_reserves'],
                    sampled_both_ways_from_mark=raw['marked_pair_diagnostics'],
                    corresponding_ideal_exact_bridge_has_the_marked_two_sign_theorem=bool(insertion==1.
                        and self.world.widths==(.1,.1) and np.all(controls==0)),
                    analytic_and_finite_clock_require_separate_comparison=True,
                    applied_to_blended_world=bool(insertion==1.),unperturbed_analytic_unit_speed=bool(np.all(controls==0)
                        and self.world.widths==(.1,.1)),
                    other_two_bridges_certified=False,complete_continuous_shell=False)

    def transition_geometry(self,controls):
        return measure(self.world.book,controls,self.world.order,self.world.widths,self.tau)

    def transition_open_cuts(self):
        return [EXTENSION+EPS/2,RING_START-EPS/2,EXTENSION+3*EPS/2,RING_START-3*EPS/2]

    def certificate_labels(self):
        old=super().certificate_labels()
        cuts=self.transition_open_cuts()
        labels=[brentq(lambda t:float(self.clock.at(Jet(t)).value)-float(x),0.,1.,xtol=5.e-15) for x in cuts]
        return np.unique(np.r_[old,labels])

    def cuts(self):
        original=super().cuts()
        def find():
            fixed=list(KNOTS)+self.transition_open_cuts()
            extra=[brentq(lambda t:float(self.clock.at(Jet(t)).value)-float(x),0.,1.,xtol=5.e-15) for x in fixed]
            return sorted(set(original+extra))
        return self.world.book.unit('R931_complete_matched_metric_and_true_open_collar_material_locations',
                                    [self.port_id,self.clock.record,original],find)
