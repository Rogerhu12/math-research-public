"""A long-turn fixed metric and initial bridges constructed from the G43 source shape."""
import numpy as np
from scipy.interpolate import BPoly

from r885_complete_named_scientific_operands import aid,sha,raw
from r935_actual_broad_shoulder_and_shared_closed_material import (
    Material as ShortMaterial, A,B,R,V0,Z0,ELEFT,ERIGHT,turn_table,endpoint,one_minus_window,
)
from r935_area_on_the_shared_r937_open_wings import Input
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import ZTOP
from r935_closed_r937_core_and_two_true_wings import lower_pose_translation
from r935_shallow_stationary_relief_for_reach_one_tenth import ID as CAP

ID='R935 18/25 shoulder, positively clocked center, shallow held disks and reach D/10 v1'
ELL=18/25
CV=ELL/(B-A)
HW=1/16


class Material(ShortMaterial):
    def __init__(self,book,panels=96):
        self.book=book;self.frozen=self;self.base=self;self.q=np.zeros(0)
        self.input=Input(book,[],[])
        old,_,_=turn_table(panels)
        origin=np.array([R,ZTOP])
        self.turn=BPoly(origin+(old.c-origin)*(9/4),old.x)
        self.r1,self.z1=map(float,self.turn(1.))
        self.re,self.ve,self.vpe=endpoint()
        self.dz=self.z1-Z0
        mid=(self.dz-HW*(V0+CV)/2)/(A-HW)
        cuts=np.array([0.,HW,A-HW,A])
        speeds=np.array([[V0]*3+[mid]*3,[mid]*6,[mid]*3+[CV]*3])
        pos=Z0;coeff=[]
        for i,w in enumerate(np.diff(cuts)):
            a=pos+np.r_[0.,np.cumsum(w*speeds[i]/6)]
            pos=a[-1];coeff.append(a)
        self.height=BPoly(np.array(coeff).T,cuts)
        self.middle=(R-self.re-.5*(ELEFT*CV+ERIGHT*self.ve)+self.vpe*ERIGHT**2/7)/(1-B-(ELEFT+ERIGHT)/2)
        if min(mid,self.middle,self.ve,self.ve-ERIGHT*self.vpe)<=0:raise ValueError('nonpositive new material clock')
        self.cuts=np.unique(np.r_[cuts,B,1.,B+ELEFT,1.-ERIGHT,B-(B-A)*np.array([.125,.5,.875])])
        self.desc=dict(identity=ID,torso_waist='33/40',source_waist_center='11/20',
            port=['1/80','1/400','1/640'],bend_start_radius='9/10',turn_length='18/25',
            turn_angle='inherited symmetric S5 speed ramp with parameter length 1/8',
            central_shape_arclength_coefficient='6/5',height_speed_endcaps='1/16',
            joins=['29/50','17/20'],flat_clock_windows=['1/40','1/2048'],finite_turn_panels=panels,
            finite_turn_table='translate the original common Bernstein controls about (R,ZTOP) and scale by 9/4',
            phase_zero_diameter='entire closed shell',reach_ratio='1/10',held_disks=CAP)
        self._tag=[ID,sha(raw(self.desc))]

    def reference(self,y):
        result=super().reference(y)
        return dict(result,identity=ID,source_tag=self.tag())

    def flat(self,y):
        t=y-B;s=(1-y)/ERIGHT
        p,dp,left,_=one_minus_window(t/ELEFT)
        q,dq,right,right1=one_minus_window(s)
        m=self.middle;k=self.ve-m-self.vpe*(1-y)
        speed=m+(CV-m)*p+k*q
        derivative=(CV-m)*dp/ELEFT+self.vpe*q-k*dq/ERIGHT
        radius=R-m*t-(CV-m)*ELEFT*left-ERIGHT*((self.ve-m)*(.5-right)-self.vpe*ERIGHT*(1/7-right1))
        return radius,-speed,-derivative


class Initial:
    def __init__(self,material,source,amount):
        self.base=material;self.book=material.book;self.source=source;self.amount=float(amount)
        self.own_waist_translation=self.amount*lower_pose_translation(source,0.)[:2]
    def tag(self):
        return [self.base.tag(),'registered G43 displacement relative to its prescribed unfitted source',
                self.source.tag(),self.amount]
    def original(self,*args):
        return self.base.original(*args)
    def added_displacement(self):
        return self.base.added_displacement()+abs(self.amount)*self.source.added_displacement()
    def orbit(self,y,p,beta):
        if self.amount==0.:return self.base.orbit(y,p,beta)
        def read():
            y0=self.base.orbit(y,p,beta)['six']
            old=self.source.base.orbit(y,p,beta)['six']
            final=self.source.orbit(y,p,beta)['six']
            return dict(six=y0+self.amount*(final-old))
        return self.book.unit('G43 residual on the long new geometry with six full spatial derivatives',
                              [self.tag(),aid(y),aid(p),float(beta)],read)
