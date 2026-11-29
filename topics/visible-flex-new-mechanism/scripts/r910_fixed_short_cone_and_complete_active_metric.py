"""The R910 fixed moving metric on every old material label, including the infinite tip."""
from fractions import Fraction as Q
from math import comb
from r871_enneper_interval_equations import I,DEN,val,union
from r874_certified_first_parabolic_circle import raw
from r879_registered_full_arclength_material import (
    T,TC,EDGE,RIGHT,CONE,polyadd,polyproduct,restrict,endpoints)
from r879_positive_common_weight_Bernstein_clock import MeridianClock
from r902_registered_two_ramp_meridian_and_exact_primitive import span,strict

EXTENSION=Q(1,200)
LEFT=Q(119,100)
WIDTH=Q(1,8)
SHIFT=Q(3,10)
INNER=LEFT-EXTENSION
RIGHT_START=LEFT+WIDTH
TOTAL=RIGHT_START+RIGHT
ID='R910-Enneper-.005-inner-1.185-flat-.125-turn-.4-wide-.30-R906-deep'


def enneper_radius(s):
    if not 0<=s<=EXTENSION:
        raise ValueError('arclength lies outside the prescribed continuation')
    if s==0:return val(T)
    target=T+T**3/3+s
    a,b=T,T+EXTENSION
    for _ in range(94):
        x=(a+b)/2
        if x+x**3/3<=target:a=x
        else:b=x
    return union(a,b)


def enneper_D(s):
    r=enneper_radius(s)
    return r*(1+r.sq())


def slope(j,amp,bend):
    polynomial=[val((-1)**i*comb(j,i)) for i in range(j+1)]
    return polyadd([val(CONE)],polyproduct(polynomial,[amp,j*amp+INNER*bend]))


class FixedShortMeridian:
    def __init__(self,turn,deep):
        self.turn=turn
        self.deep=deep
        self.length=val(TOTAL)
        self.speed=MeridianClock(self.length)
        self.terminal=dict(new_material=ID)
        r=self.r=enneper_radius(EXTENSION)
        g=1+r.sq()
        self.da=r*g
        self.ua=(1+3*r.sq())/g
        self.aa=4*r/(g*g.sq())
        self.d0=turn.d0+SHIFT
        self.left_radius=self.d0-CONE*WIDTH
        amp=self.ua-CONE
        def mean(j):
            return CONE+2*amp/(j+2)+INNER*self.aa/((j+1)*(j+2))
        i3=mean(3)
        i5=mean(5)
        wanted=(self.left_radius-self.da)/INNER
        self.weight=(i3-wanted)/(i3-i5)
        strict(self.weight,0,1)
        strict(wanted,Q(8,100),Q(12,100))
        self.u=polyadd([(1-self.weight)*v for v in slope(3,amp,self.aa)],
                       [self.weight*v for v in slope(5,amp,self.aa)])
        self.d=[self.da]+[v*INNER/(i+1) for i,v in enumerate(self.u)]
        self.curvature_derivative=[i*v/INNER for i,v in enumerate(self.u) if i]
        for y,d,u,acc in [(0,self.da,self.ua,self.aa),(1,self.left_radius,val(CONE),val(0))]:
            restrict(self.d,y,y).meet(d)
            restrict(self.u,y,y).meet(u)
            restrict(self.curvature_derivative,y,y).meet(acc)
        # Cell proofs supplement the symbolic single-maximum argument. Each
        # cell uses the complete Bernstein controls, including their uncertainty.
        self.sections=[]
        for j in range(32):
            a,b=Q(j,32),Q(j+1,32)
            row=[restrict(p,a,b) for p in (self.d,self.u,self.curvature_derivative)]
            if row[0].lo<=Q(117,100)*DEN or max(abs(row[2].lo),abs(row[2].hi))>=8*DEN:
                raise ArithmeticError('the actual inner material bounds are unresolved')
            self.sections.append(row)
        speed,radius=deep.bound(TC,TC)
        turn.turn_point(RIGHT)[0].meet(radius)
        speed.meet(self.speed.range(TC,TC))

    def receipt(self):
        return dict(material=ID,turn_outgoing=self.turn.d0.pack(),deep_source=self.deep.summary_identity,
            knots=[str(t) for t in self.speed.knots],clock=self.speed.record,
            a=str(EXTENSION),left=str(LEFT),flat=str(WIDTH),central=str(TOTAL),outward_shift=str(SHIFT),
            r=self.r.pack(),da=self.da.pack(),ua=self.ua.pack(),aa=self.aa.pack(),
            d0=self.d0.pack(),left_radius=self.left_radius.pack(),weight=self.weight.pack(),
            slope_power=[v.pack() for v in self.u],radius_power=[v.pack() for v in self.d],
            second_radius_s=[v.pack() for v in self.curvature_derivative],
            inner_D_Ds_Dss_on_32_closed_cells=[[v.pack() for v in row] for row in self.sections],
            denominator=str(DEN))

    @classmethod
    def from_receipt(cls,turn,deep,rec):
        if (rec['material']!=ID or rec['deep_source']!=deep.summary_identity or
            rec['turn_outgoing']!=turn.d0.pack() or rec['central']!=str(TOTAL) or rec['outward_shift']!=str(SHIFT)):
            raise ValueError('different retained physical metric')
        law=cls.__new__(cls)
        law.turn,law.deep=turn,deep
        law.length=val(TOTAL)
        law.terminal=dict(new_material=ID)
        for name in ('r','da','ua','aa','d0','left_radius','weight'):
            setattr(law,name,raw(rec[name]))
        law.u=list(map(raw,rec['slope_power']))
        law.d=list(map(raw,rec['radius_power']))
        law.curvature_derivative=list(map(raw,rec['second_radius_s']))
        law.sections=[[raw(x) for x in row] for row in rec['inner_D_Ds_Dss_on_32_closed_cells']]
        clock=law.speed=MeridianClock.__new__(MeridianClock)
        clock.record=rec['clock']
        clock.knots=list(map(Q,rec['knots']))
        if clock.knots!=[0,EDGE,2*EDGE,TC-2*EDGE,TC-EDGE,TC] or clock.record['full_original_length']!=law.length.pack():
            raise ValueError('different retained common registered speed')
        clock.controls=[[raw(x) for x in p] for p in clock.record['speed_controls']]
        clock.primitives=[[raw(x) for x in p] for p in clock.record['primitive_controls']]
        clock.before=list(map(raw,clock.record['prefix_integrals']))
        clock.c=raw(clock.record['shared_free_speed'])
        return law

    def arc(self,t):
        if not 0<=t<=TC:raise ValueError('outside central material')
        return self.length if t==TC else self.speed.arc(t)

    def radius(self,s):
        a,b=endpoints(s)
        pieces=[]
        if a<=EXTENSION and b>=0:
            lo,hi=max(Q(0),a),min(EXTENSION,b)
            pieces.append(span(enneper_D(lo),enneper_D(hi)))
        if b>=EXTENSION and a<=LEFT:
            lo=(max(a,EXTENSION)-EXTENSION)/INNER
            hi=(min(b,LEFT)-EXTENSION)/INNER
            for j,row in enumerate(self.sections):
                x,y=max(lo,Q(j,32)),min(hi,Q(j+1,32))
                if x<=y:pieces.append(restrict(self.d,x,y).meet(row[0]))
        if b>=LEFT and a<=RIGHT_START:
            x=union(max(LEFT,a),min(RIGHT_START,b))
            pieces.append(self.d0+CONE*(x-RIGHT_START))
        if b>=RIGHT_START and a<=TOTAL:
            lo=max(a,RIGHT_START)-RIGHT_START
            hi=min(b,TOTAL)-RIGHT_START
            mid=(lo+hi)/2
            pieces.append(self.turn.turn_point(mid)[0]+SHIFT+union(-(hi-lo)/2,(hi-lo)/2))
        if not pieces:raise ValueError('arclength does not intersect the central annulus')
        return I(min(p.lo for p in pieces),max(p.hi for p in pieces))

    def bound(self,a,b):
        if not 0<=a<=b<=1:raise ValueError('invalid material interval')
        if a>=TC:
            m,d=self.deep.bound(a,b)
            return m,d+SHIFT
        if b>TC:return tuple(span(x,y) for x,y in zip(self.bound(a,TC),self.bound(TC,b),strict=True))
        return self.speed.range(a,b),self.radius(span(self.arc(a),self.arc(b)))
