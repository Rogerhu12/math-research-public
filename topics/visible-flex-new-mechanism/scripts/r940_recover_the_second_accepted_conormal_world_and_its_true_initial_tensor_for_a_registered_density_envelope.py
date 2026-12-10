"""Open both real conormal layers and the original eighth-supported world at every material point."""
import json
from pathlib import Path
import numpy as np
from flint import arb
import actual_contact_eighth as one
from affine_conformal_rows import Periods
from physical_contact_lift import evaluate

RUN=48559461409
ZIP='bb48c0dc3c6b2fb92e03f6e58b01187925658c2daca494328322701ddd130184'
FIRST='the_actual_one_eighth_world_after_a_position_dependent_change_of_the_physical_gauss_map.json'
SECOND='the_second_physical_conormal_displacement_of_the_quarter_world_with_both_ordered_foot_loads.json'
FIRST_BANK='physical_position_and_conormal_terms_on_the_one_eighth_integrated_torus.npz'
SECOND_BANK='second_position_and_conormal_coefficients_on_the_actual_quarter_physical_world.npz'


def child_tube(R, cert):
    if not cert['embedded'] or not cert['absolute_curvature_upper']:
        raise ArithmeticError(('accepted independently sampled image lacks a global embedding bound',cert))
    u=arb(cert['least_stretch_lower']).lower();d=arb(cert['displacement']).upper()
    K=arb(cert['absolute_curvature_upper']).upper();A=(2-u).upper()
    phi=min((arb.pi()/2).lower(),(arb.pi()/(2*R*A*K)).lower())
    chord=(R*phi.sin()).lower();reserve=(chord-d).lower()
    for j in range(1,33):
        theta=arb.pi()*j/64
        near=(1-(1-u)*theta/theta.sin()).lower()
        far=(1-d/(R*theta.sin())).lower()
        reserve=max(reserve,(min(near,far)*chord).lower())
    return min(reserve,(1/K).lower())


class InitialTensor:
    def __init__(self,parent):
        self.parent=parent;self.sha='induced-by-the-unchanged-initial-one-eighth-odd-support'
    def at(self,q):
        tangents=self.parent.query(0.,q)[1]
        return tangents@tangents.swapaxes(-1,-2)
    def period(self,shape):
        t=self.parent.query(0.,one.points(shape))[1]
        return Periods(t.reshape(*shape,2,3)).H


class Actual:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        first=json.loads((p/FIRST).read_text());second=json.loads((p/SECOND).read_text())
        if (bound['run']!=RUN or bound['sha256']!=ZIP or first['parent']!=48532695219
                or second['parent']!=48549135693
                or first['gains'][first['selected']]!=.25 or second['gains'][second['selected']]!=.5):
            raise ArithmeticError('incorrect chain of two true normal changes')
        self.old=one.Parent(p,expected=RUN);self.B=self.old.B;self.ts=self.old.ts;self.qh=self.B.qh;self.g=self.B.g
        record=json.loads((p/'preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json').read_text())
        self.coeff=np.load(p/'selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz')
        self.h=.125
        if (float(self.coeff['gain'])!=self.h or record['selected_gain']!=self.h or self.old.h>=0
                or record['base_raw']!=self.old.rec['source_world']):
            raise ArithmeticError('incorrect original supported surface')
        self.layers=[]
        for row,name in ((first,FIRST_BANK),(second,SECOND_BANK)):
            with np.load(p/name) as z:
                gain=row['gains'][row['selected']]
                if (float(z['selected'])!=gain or np.any(z['ticks'][0]) or int(z['denominator'])!=one.DEN):
                    raise ArithmeticError('wrong stored applied world motion')
                self.layers.append((row['terms'],z['axis'].copy(),z['ticks'].copy(),z['clock'].copy(),gain))
        self.world='two-contact-axes-from-certified-eighth-at-gains-one-quarter-and-one-half'
        self.ref=InitialTensor(self);k=second['selected'];Dc=arb(second['diameter'])
        self.D=Dc.upper();self.r=np.nextafter(float((self.D/10).upper()),np.inf)
        self.signed=[(arb(a).lower()*Dc.lower()).lower() for a in second['signed'][k]]
        self.raw_mark_scale=arb(1);self.proof=self.B.proof;self.image=arb(second['image'][k]).lower()
        self.reach=child_tube(arb(second['first_contact_reach']).lower(),second['continuous_embedding'][k])
        print('second true conormal field',self.world,'accepted certificate',second['continuous_embedding'][k],
              'parent reach',second['first_contact_reach'],'new absolute reach',str(self.reach),
              'stations',second['times_and_sites'],'D',str(self.D),flush=True)
        self.center_depth=next((v for v in (.125,.09375,.0625,.046875,.03125,.015625,.0078125,.00390625,.001953125)
                                if arb(v)<self.reach*arb(4)/5),None)
        if self.center_depth is None:
            raise ArithmeticError(('insufficient proven signed-center radius',str(self.reach)))
    def query(self,t,q):
        state=one.Seed.query(self,t,q)
        for terms,axis,ticks,clock,gain in self.layers:
            state=evaluate(*state,axis,terms,gain*one.physical_clock(ticks,t,clock))
        return state
