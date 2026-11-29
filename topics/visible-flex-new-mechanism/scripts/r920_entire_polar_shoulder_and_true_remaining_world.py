"""Join the R920 full polar shoulder to the actual R917 middle and outer shoulders."""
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
from r920_true_polar_first_shoulder_and_all_material_jets import CONTROLS,first_shoulder,radial_breaks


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
            y,d,rec=first_shoulder(scoped,p,values[:len(CONTROLS)],direction[:len(CONTROLS)])
            body[:,inside]=y;variation[:,inside]=d
            meta['shoulder_records']['polar']=rec
        return dict(six=body,column=variation,**meta)


class Candidate(ThreeShoulders):
    def __init__(self,host,data,method,sign,nr=4,nphi=65,length_nodes=24):
        super().__init__(host,data,method,sign,nr,nphi,length_nodes)
        construction='outgoing' if method=='independent_outgoing' else method
        self.world=World(host,data,nr,nphi,construction,sign,length_nodes)
        self.names=CONTROLS+[row for row in self.names if row[0]!='inner']
        self.endpoint_column=338+len(self.names)
        self.port_id=['R920-entire-polar-inner-disk-and-two-actual-shoulders',
                      self.port_id,construction,self.names]

    def limits(self):
        lo,hi=super().limits()
        lo[338:340]=0.;hi[338:340]=1.
        lo[340:350]=-8.;hi[340:350]=8.
        lo[350:360]=-.5;hi[350:360]=.5
        return lo,hi

    def exact_known_pairs(self,q,b):
        _,_,_,values=self.split(q)
        actual=[Q.from_float(float(z)) for z in values[:len(CONTROLS)]]
        key=[self.port_id,float(b),list(map(str,actual))]
        def certify():
            mu,nu=actual[:2]
            valid=0<=mu<=1 and 0<=nu<=1 and all(abs(z)<=Q(1,2) for z in actual[12:])
            if not valid:raise ValueError('invalid polar degree-one mark')
            position=(Q(1224,1000)*mu+Q(847,1000)*nu+sum(map(abs,actual[2:12]),Q(0))/64)
            law=self.world.law.law
            cut=val(ZT)+SIGMA*law.deep.total+law.turn.J
            er,ez=Q(96,100),Q(28,100)
            support=Q(897,1000)*upper_root(er*er+Q(3,4)*ez*ez)
            cone=er*lo(law.d0)*(1-Q(22,7)*Q(108,1000)/4)-ez*hi(cut)-support
            outgoing=er*(lo(law.d0)-Q(68,1000))-ez*hi(cut)-support
            extended=Q(3,4096)+er*Q(1224,1000)/400
            early=min(cone,outgoing)-extended
            late=Q(445,10000)-hi(cut)-Q(769,1000)*WIDTH
            static=min(Q(1319,1000)-Q(902,1000),Q(181,100)-Q(570,1000),Q(445,10000)-Q(ZT))
            if min(early,late,static)<=Q(247,1000):raise ArithmeticError('default complete polar separation unresolved')
            margin=min(early,late,static)-Q(24,100)-position
            return dict(material= self.world.law.terminal['new_material'],first_polar_controls=list(map(str,actual)),
                polar_radius_shape_envelope=str(position),default_early_gap=str(early),default_late_gap=str(late),default_static_gap=str(static),
                original_covered_cut_height=cut.pack(),original_covered_cut_radius=law.d0.pack(),
                old_support_for_core=str(support),unshifted_cone_core=str(cone),unshifted_circular_core=str(outgoing),
                mixed_clearance_excess_over_two_tau=str(margin),marks_identity_on_both_real_collars=True,
                exact_analytic_port_has_named_mixed_clearance=bool(b==1 and margin>0),
                analytic_scope='first polar connector versus the specified short cone, the circular outgoing reference and stationary body',
                numerical_actual_chart_roundoff_certified=False,first_connector_own_reach_certified=False,
                remaining_two_connectors_certified=False,closed_world_certified=False)
        return self.world.book.unit('R920_true_first_shoulder_extent_and_named_pair_envelope',key,certify)

    def cuts(self):
        seeded=super().cuts()
        marker=[self.port_id,self.clock.record,seeded,radial_breaks()]
        def find():
            cuts=set(seeded)
            for x in radial_breaks():
                cuts.add(brentq(lambda t:float(self.clock.at(Jet(t)).value)-x,0.,1.,xtol=5.e-15))
            return sorted(cuts)
        return self.world.book.unit('R920_all_polar_clock_windows_and_fixed_quarter_marks',marker,find)
