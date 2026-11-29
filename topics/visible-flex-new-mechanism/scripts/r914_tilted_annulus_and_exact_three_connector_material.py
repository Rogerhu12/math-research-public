"""One registered metric for the tilted Enneper ring, its two adjacent bridges and the outgoing cone."""
from fractions import Fraction as Q
from math import comb
from r871_enneper_interval_equations import DEN,I,val,union
from r874_certified_first_parabolic_circle import raw
from r879_registered_full_arclength_material import T,TC,EDGE,RIGHT,CONE,endpoints,restrict
from r879_positive_common_weight_Bernstein_clock import MeridianClock
from r902_registered_two_ramp_meridian_and_exact_primitive import span
from r910_fixed_short_cone_and_complete_active_metric import EXTENSION,SHIFT,WIDTH,enneper_D,enneper_radius

R=Q(1,32)
RM,RP=R-Q(1,2048),R+Q(1,2048)
SCALE=Q(6,5)/(R+R**3)
HEIGHT=Q(4,25)
COS=(1-R*R)/(1+R*R)
SIN=2*R/(1+R*R)
L1,L2=Q(43,40),Q(13,20)
RING_START=EXTENSION+L1
ELL=SCALE*(RP-RM+(RP**3-RM**3)/3)
RING_END=RING_START+ELL
LEFT=RING_END+L2
RIGHT_START=LEFT+WIDTH
TOTAL=RIGHT_START+RIGHT
ID='R914-two-Enneper-regions-positive-independent-amplitudes-and-three-spatial-bridges-v1'


def triple(r,scale):
    g=1+r*r
    return (scale*r*g,(1+3*r*r)/g,4*r/(scale*g**3))


def ring_radius(s):
    if not RING_START<=s<=RING_END:raise ValueError('arclength outside the second Enneper annulus')
    if s==RING_START:return val(RM)
    if s==RING_END:return val(RP)
    target=RM+RM**3/3+(s-RING_START)/SCALE
    a,b=RM,RP
    for _ in range(94):
        x=(a+b)/2
        if x+x**3/3<=target:a=x
        else:b=x
    return union(a,b)


def controls(left,right,h):
    d,u,a=left;e,v,b=right
    return [d,d+h*u/5,d+2*h*u/5+h*h*a/20,
            e-2*h*v/5+h*h*b/20,e-h*v/5,e]


def powers(c):
    n=len(c)-1
    return [comb(n,j)*sum(((-1)**(j-i)*comb(j,i)*c[i] for i in range(j+1)),val(0)) for j in range(n+1)]


def derivatives(c,h):
    return [(len(c)-1)*(b-a)/h for a,b in zip(c[:-1],c[1:],strict=True)]


class Meridian:
    def __init__(self,turn,deep):
        self.turn,self.deep=turn,deep
        self.length=val(TOTAL)
        self.speed=MeridianClock(self.length)
        self.terminal=dict(new_material=ID)
        self.r=enneper_radius(EXTENSION)
        self.d0=turn.d0+SHIFT
        self.left_radius=self.d0-CONE*WIDTH
        g=1+self.r.sq()
        hard=[self.r*g,(1+3*self.r.sq())/g,4*self.r/(g*g.sq())]
        pairs=[(hard,list(map(val,triple(RM,SCALE))),L1),
               (list(map(val,triple(RP,SCALE))),[self.left_radius,val(CONE),val(0)],L2)]
        self.bridges=[]
        for left,right,h in pairs:
            c=controls(left,right,h)
            if min(v.lo for v in c)<=Q(73,100)*DEN:raise ArithmeticError('positive bridge radius is unresolved')
            u=derivatives(c,h);acc=derivatives(u,h)
            poly=[powers(v) for v in (c,u,acc)]
            for p,x,y in zip(poly,left,right,strict=True):
                restrict(p,0,0).meet(x);restrict(p,1,1).meet(y)
            cells=[[restrict(p,Q(j,32),Q(j+1,32)) for p in poly] for j in range(32)]
            self.bridges.append((c,poly,cells))
        m,d=deep.bound(TC,TC)
        m.meet(self.speed.range(TC,TC));turn.turn_point(RIGHT)[0].meet(d)

    def receipt(self):
        return dict(material=ID,deep=self.deep.summary_identity,turn=self.turn.d0.pack(),radius=self.d0.pack(),
                    central=str(TOTAL),knots=list(map(str,self.speed.knots)),clock=self.speed.record,
                    ring_parameters=list(map(str,(RM,RP,SCALE,HEIGHT,RING_START,RING_END,ELL,LEFT,RIGHT_START))),
                    hard_radius=self.r.pack(),left_cut=self.left_radius.pack(),
                    bridges=[dict(bernstein=[v.pack() for v in c],power=[[v.pack() for v in p] for p in poly],
                            whole_cells=[[v.pack() for v in row] for row in cells]) for c,poly,cells in self.bridges])

    @classmethod
    def from_receipt(cls,turn,deep,rec):
        if (rec['material']!=ID or rec['deep']!=deep.summary_identity or rec['turn']!=turn.d0.pack()
            or rec['central']!=str(TOTAL) or rec['ring_parameters']!=list(map(str,(RM,RP,SCALE,HEIGHT,RING_START,RING_END,ELL,LEFT,RIGHT_START)))):
            raise ValueError('different three-bridge material input')
        law=cls.__new__(cls)
        law.turn,law.deep=turn,deep;law.length=val(TOTAL);law.terminal=dict(new_material=ID)
        law.r,law.d0,law.left_radius=map(raw,(rec['hard_radius'],rec['radius'],rec['left_cut']))
        law.bridges=[(list(map(raw,b['bernstein'])),[list(map(raw,p)) for p in b['power']],
                      [list(map(raw,row)) for row in b['whole_cells']]) for b in rec['bridges']]
        clock=law.speed=MeridianClock.__new__(MeridianClock)
        clock.record=rec['clock'];clock.knots=list(map(Q,rec['knots']))
        if clock.knots!=[0,EDGE,2*EDGE,TC-2*EDGE,TC-EDGE,TC] or clock.record['full_original_length']!=law.length.pack():
            raise ValueError('different positive material clock')
        clock.controls=[[raw(x) for x in p] for p in clock.record['speed_controls']]
        clock.primitives=[[raw(x) for x in p] for p in clock.record['primitive_controls']]
        clock.before=list(map(raw,clock.record['prefix_integrals']))
        clock.c=raw(clock.record['shared_free_speed'])
        return law

    def arc(self,t):
        if not 0<=t<=TC:raise ValueError('outside the central active material')
        return self.length if t==TC else self.speed.arc(t)

    def radius(self,s):
        a,b=endpoints(s);pieces=[]
        if a<=EXTENSION and b>=0:
            pieces.append(span(enneper_D(max(a,Q(0))),enneper_D(min(b,EXTENSION))))
        for k,(l,r) in enumerate(((EXTENSION,RING_START),(RING_END,LEFT))):
            if a>r or b<l:continue
            lo=(max(a,l)-l)/(r-l);hi=(min(b,r)-l)/(r-l)
            c,p,cells=self.bridges[k]
            for j,row in enumerate(cells):
                x,y=max(lo,Q(j,32)),min(hi,Q(j+1,32))
                if x<=y:pieces.append(restrict(p[0],x,y).meet(row[0]).meet(I(min(v.lo for v in c),max(v.hi for v in c))))
        if a<=RING_END and b>=RING_START:
            r=span(ring_radius(max(a,RING_START)),ring_radius(min(b,RING_END)))
            pieces.append(SCALE*r*(1+r.sq()))
        if a<=RIGHT_START and b>=LEFT:
            pieces.append(self.d0+CONE*(union(max(a,LEFT),min(b,RIGHT_START))-RIGHT_START))
        if a<=TOTAL and b>=RIGHT_START:
            l,r=max(a,RIGHT_START)-RIGHT_START,min(b,TOTAL)-RIGHT_START
            pieces.append(self.turn.turn_point((l+r)/2)[0]+SHIFT+union(-(r-l)/2,(r-l)/2))
        if not pieces:raise ValueError('material arclength missed every physical section')
        return I(min(p.lo for p in pieces),max(p.hi for p in pieces))

    def bound(self,a,b):
        if not 0<=a<=b<=1:raise ValueError('invalid full material interval')
        if a>=TC:
            m,d=self.deep.bound(a,b)
            return m,d+SHIFT
        if b>TC:return tuple(span(x,y) for x,y in zip(self.bound(a,TC),self.bound(TC,b),strict=True))
        return self.speed.range(a,b),self.radius(span(self.arc(a),self.arc(b)))
