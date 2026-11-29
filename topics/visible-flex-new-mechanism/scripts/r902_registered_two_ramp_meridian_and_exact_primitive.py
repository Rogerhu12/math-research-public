"""Fixed R902 meridian using the paid R877 operands and three signed angle primitives."""
from fractions import Fraction as Q
from math import factorial
from r871_enneper_interval_equations import DEN, I, val, union
from r874_certified_first_parabolic_circle import raw
from r877_two_arc_and_long_negative_material import right_angle_kernel
from r879_registered_full_arclength_material import FIRST, LEFT, RIGHT, CONE, TC
from r879_positive_common_weight_Bernstein_clock import Material as Original, bound
from r895_refined_primitives_of_the_fixed_R877_material import (
    PGRID, DEGREE, add, scale, multiply, evaluate, integral_coeff, bounds)

C=Q(1,512)
RB=Q.from_float(1.02)
SIGMA=RB/Q.from_float(.22)
ZT=Q.from_float(-.61)
ORIGIN=FIRST+LEFT
RAMP=RIGHT/8


def span(a,b):
    return I(min(v.lo for v in (a,b)),max(v.hi for v in (a,b)))


def clamp(x):
    lo,hi=bounds(x)
    return union(max(Q(0),min(Q(1),lo)),max(Q(0),min(Q(1),hi)))


def strict(x,l,h):
    if not l*DEN<x.lo<=x.hi<h*DEN:
        raise ArithmeticError('certified quantity outside its prescribed margin: '+str((x.pack(),l,h)))


def point_trig(x):
    """Both functions for an exact rational angle with an outward remainder."""
    if abs(x)>3:raise ValueError('angle outside Taylor domain')
    p=Q(1)
    z=[Q(0),Q(0)]
    for k in range(DEGREE+1):
        z[k%2]+=(-1)**(k//2)*p/factorial(k)
        p*=x
    e=abs(p)/factorial(DEGREE+1)
    return tuple(union(v-e,v+e) for v in z)


def trig(x):
    lo,hi=bounds(x);m=(lo+hi)/2
    pad=union(-(hi-lo)/2,(hi-lo)/2)
    return tuple(z+pad for z in point_trig(m))


class AnglePiece:
    def __init__(self,width,theta):
        self.width=width
        self.theta=theta
        bounded=[bounds(x) for x in theta]
        mid=[(a+b)/2 for a,b in bounded]
        self.angle_error=sum((b-a)/2 for a,b in bounded)
        # The actual angle is monotone and stays in [0,theta0]<2.42.
        if self.angle_error>Q(1,100):raise ArithmeticError('angle control uncertainty exceeds the Taylor domain')
        tr=[[Q(0)],[Q(0)]]
        power=[Q(1)]
        for j in range(DEGREE+1):
            tr[j%2]=add(tr[j%2],scale(power,Q((-1)**(j//2),factorial(j))))
            if j<DEGREE:power=multiply(power,mid)
        self.primitives=[];self.errors=[]
        for p in tr:
            exact=integral_coeff(p)
            packed=[Q(round(z*PGRID),PGRID) for z in exact]
            self.primitives.append(packed)
            debt=sum(abs(x-y) for x,y in zip(packed,exact,strict=True))
            self.errors.append(self.angle_error+Q(3**(DEGREE+1),factorial(DEGREE+1))+debt)

    def at(self,y,k):
        if not 0<=y<=1:raise ValueError('angle primitive outside true material piece')
        x=self.width*evaluate(self.primitives[k],y)
        debt=self.width*y*self.errors[k]
        return union(x-debt,x+debt)

    def theta_at(self,y):
        a=val(0)
        for q in reversed(self.theta):a=a*y+q
        return a

    def rate_at(self,y):
        a=val(0)
        for j in reversed(range(1,len(self.theta))):a=a*y+j*self.theta[j]
        return a/self.width

    def receipt(self):
        return dict(width=str(self.width),angle_power=[p.pack() for p in self.theta],
                    primitive_numerators=[[str(int(x*PGRID)) for x in row] for row in self.primitives],
                    denominator=str(PGRID),uniform_integrand_and_integrated_coefficient_debt=list(map(str,self.errors)))


class Meridian:
    """True R902 law on the original material labels; no finite spline interpretation."""
    def __init__(self,source,old_outer,retained=None):
        f=sorted((Q(a),Q(b),z) for a,b,z in source['first'])
        d=source['design']
        self.old=Original(d,f,source['right'],old_outer) if retained is None else retained
        dcut,ucut,acut=map(raw,d['outer_cut_radius_and_derivatives'])
        self.cut=val(RB-SIGMA*C).meet(dcut)
        w=C**4/2
        root=val(1+w*w).sqrt()
        (1/root).meet(ucut)
        (val(w*2*C**3/SIGMA)/val(1+w*w).sq()).meet(acut)
        _,h,start,end,pold=right_angle_kernel(acut)
        p=(val(-2*C**3/SIGMA)/(root*val(1+w*w))).meet(pold)
        self.M=(start-end+p*RAMP/3)/(h-2*RAMP/3)
        strict(self.M,Q(659,100),Q(662,100))
        strict(p,Q(-1,10**7),0)
        self.p=p
        self.start=start;self.end=end
        u=start-2*self.M*RAMP/3
        v=end+(2*self.M-p)*RAMP/3
        self.widths=[RAMP,h-2*RAMP,RAMP]
        self.edges=[Q(0),RAMP,h-RAMP,h]
        self.pieces=[AnglePiece(RAMP,[start,val(0),-self.M*RAMP,self.M*RAMP/3]),
                     AnglePiece(h-2*RAMP,[u,-self.M*(h-2*RAMP)]),
                     AnglePiece(RAMP,[v,-self.M*RAMP,val(0),(self.M+p)*RAMP/3])]
        self.prefix=[[val(0),val(0)]]
        for j,piece in enumerate(self.pieces):
            if j:
                prev=self.pieces[j-1]
                prev.theta_at(1).meet(piece.theta_at(0))
                prev.rate_at(1).meet(piece.rate_at(0))
            self.prefix.append([old+piece.at(1,k) for k,old in enumerate(self.prefix[-1])])
        self.pieces[0].theta_at(0).meet(start);self.pieces[0].rate_at(0).meet(val(0))
        self.pieces[-1].theta_at(1).meet(end);self.pieces[-1].rate_at(1).meet(p)
        self.I,self.J=self.prefix[-1]
        strict(self.I,Q(99,1000),Q(112,1000))
        strict(self.J,Q(268,1000),Q(296,1000))
        old_radius=self.cut-raw(d['actual_signed_right_radius_integral'])-CONE*self.old.flat
        self.left=self.old.cone_R.meet(old_radius)
        self.d0=self.cut-self.I
        self.flat=(self.left-self.d0)/(-CONE)
        strict(self.flat,Q(110,100),Q(114,100))
        strict(self.d0,Q(898,1000),Q(913,1000))
        self.delta=self.flat-self.old.flat
        strict(self.delta,Q(-4,100),Q(4,100))
        self.length=val(ORIGIN+RIGHT)+self.flat
        self.floor=val(1)+union(min(Q(0),bounds(self.delta)[0]),0)*Q(15,8)/self.old.flat
        if self.floor.lo<=Q(931,1000)*DEN:raise ArithmeticError('nonpositive registered arclength derivative')

    def arc(self,t):
        if not 0<=t<=TC:raise ValueError('central material required')
        old=self.old.arc(t)
        if t==TC:return self.length
        v=clamp((old-ORIGIN)/self.old.flat)
        # Bernstein controls of S5. Exact endpoint selections return the original values.
        l,r=bounds(v)
        z=bound([val(i) for i in (0,0,0,1,1,1)],l,r)
        return old+self.delta*z

    def central_speed(self,a,b):
        lo=bounds(self.old.arc(a))[0];hi=bounds(self.old.arc(b))[1]
        v=clamp((union(lo,hi)-ORIGIN)/self.old.flat);l,r=bounds(v)
        w=bound([val(i) for i in (0,0,5,0,0)],l,r).meet(union(0,Q(15,8)))
        return self.old.central_speed(a,b)*(1+self.delta*w/self.old.flat)

    def turn_point(self,x):
        if not 0<=x<=RIGHT:raise ValueError('outside true R902 turn')
        i=next(j for j in range(3) if x<=self.edges[j+1])
        y=(x-self.edges[i])/self.widths[i];p=self.pieces[i]
        R=self.d0+self.prefix[i][0]+p.at(y,0)
        # Z minus the genuine deep cut height. The anchor is supplied separately.
        Z=self.J-self.prefix[i][1]-p.at(y,1)
        c,s=trig(p.theta_at(y))
        return R,Z,c,s,p.rate_at(y)

    def radius(self,s):
        l,r=bounds(s);hits=[]
        if l<=ORIGIN and r>=0:
            hits.append(self.old.radius(union(max(0,l),min(ORIGIN,r))))
        st=val(ORIGIN)+self.flat
        if r>=ORIGIN and l<=bounds(st)[1]:
            hits.append(self.left+CONE*(union(max(ORIGIN,l),min(r,bounds(st)[1]))-ORIGIN))
        if r>=bounds(st)[0] and l<=bounds(self.length)[1]:
            a,b=bounds(s-st);a=max(Q(0),a);b=min(RIGHT,b)
            if a<=b:
                mid=(a+b)/2
                hits.append(self.turn_point(mid)[0]+union(-(b-a)/2,(b-a)/2))
        if not hits:raise ValueError('material radius outside the prescribed central support')
        return I(min(x.lo for x in hits),max(x.hi for x in hits))

    def bound(self,a,b):
        if not 0<=a<=b<=1:raise ValueError('outside the shared original material labels')
        if a>=TC:return self.old.outer(a,b)
        if b>TC:return [span(x,y) for x,y in zip(self.bound(a,TC),self.bound(TC,b),strict=True)]
        s=span(self.arc(a),self.arc(b))
        return [self.central_speed(a,b),self.radius(s)]

    def receipt(self):
        return dict(old_positive_clock=self.old.speed.record,source_cut=self.cut.pack(),
                    start_angle=self.start.pack(),end_angle=self.end.pack(),
                    angle_ramp_M=self.M.pack(),cut_rate=self.p.pack(),signed_RZ_integrals=[self.I.pack(),self.J.pack()],
                    piece_coefficients=[p.receipt() for p in self.pieces],incoming_radius=self.left.pack(),
                    outgoing_radius=self.d0.pack(),original_cone_length=self.old.flat.pack(),
                    new_cone_length=self.flat.pack(),registered_mass_change=self.delta.pack(),
                    registration_derivative_lower=self.floor.pack(),registered_turn_end=self.length.pack(),
                    measures='actual rational enclosures at the original material labels',
                    old_fees_replayed=0)

    @classmethod
    def from_receipt(cls,old,rec):
        law=cls.__new__(cls);law.old=old
        if rec['old_positive_clock']!=old.speed.record:
            raise ValueError('different original positive speed and radial labels')
        for name,key in (('cut','source_cut'),('M','angle_ramp_M'),('p','cut_rate'),
                ('start','start_angle'),('end','end_angle'),('left','incoming_radius'),('d0','outgoing_radius'),
                ('flat','new_cone_length'),('delta','registered_mass_change'),('floor','registration_derivative_lower'),
                ('length','registered_turn_end')):
            setattr(law,name,raw(rec[key]))
        law.I,law.J=map(raw,rec['signed_RZ_integrals'])
        law.widths=[RAMP,RIGHT-2*RAMP,RAMP];law.edges=[Q(0),RAMP,RIGHT-RAMP,RIGHT]
        law.pieces=[];law.prefix=[[val(0),val(0)]]
        for width,row in zip(law.widths,rec['piece_coefficients'],strict=True):
            p=AnglePiece.__new__(AnglePiece);p.width=width
            if Q(row['width'])!=width or int(row['denominator'])!=PGRID:
                raise ValueError('different paid material turn primitive')
            p.theta=[raw(a) for a in row['angle_power']]
            p.primitives=[[Q(int(x),PGRID) for x in a] for a in row['primitive_numerators']]
            p.errors=list(map(Q,row['uniform_integrand_and_integrated_coefficient_debt']))
            law.pieces.append(p)
            law.prefix.append([v+p.at(1,i) for i,v in enumerate(law.prefix[-1])])
        for v,z in zip(law.prefix[-1],(law.I,law.J),strict=True):v.meet(z)
        return law
