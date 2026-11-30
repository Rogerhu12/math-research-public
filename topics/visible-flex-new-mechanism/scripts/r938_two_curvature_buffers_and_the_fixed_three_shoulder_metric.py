"""Exact arclength, radius, slope and acceleration for the two buffered R938 connectors."""
from fractions import Fraction as Q
from functools import lru_cache
from r871_enneper_interval_equations import I,DEN,val,union
from r879_registered_full_arclength_material import T,TC,endpoints
from r917_tilted_annulus_and_exact_three_connector_material import (
    L1,L2,EXTENSION,RING_START,RING_END,LEFT,RIGHT_START,TOTAL,RM,RP,SCALE)
from r917_positive_tilted_annulus_family_and_all_shoulder_controls import (
    prepare as original_prepare,downward,upward)
from r910_directed_core_cone_and_stationary_clearance import lo,hi

ID='R938-two-curvature-buffers-both-hard-Enneper-ends-and-whole-exterior-v1'
E=Q(1,2048)
H=Q(1,32)
QUARTER=Q(1,4)


@lru_cache(maxsize=8192)
def enneper(which,right,t):
    if which==1 and not right:
        start,lam,relative=T,Q(1),t+EXTENSION
    elif which==1:
        start,lam,relative=RM,SCALE,t-L1
    else:
        if right:raise ValueError('the second right edge is the cone')
        start,lam,relative=RP,SCALE,t
    target=start+start**3/3+relative/lam
    a,b=sorted((start,start+relative/lam))
    if a+a**3/3>target or b+b**3/3<target:
        raise ArithmeticError('Enneper arclength inverse has no verified bracket')
    for _ in range(94):
        m=(a+b)/2
        if m+m**3/3<target:a=m
        else:b=m
    r=union(a,b);g=1+r.sq()
    return lam*r*g,(1+3*r.sq())/g,4*r/(lam*g*g.sq())


def poly_moments(a,b,c,t):
    """Integral of beta and x beta on [a,t], using powers in (x-a)/(b-a)."""
    width=b-a;v=(t-a)/width
    mass=sum((cj*width*v**(i+1)/(i+1) for i,cj in enumerate(c)),val(0))
    offset=sum((cj*width**2*v**(i+2)/(i+2) for i,cj in enumerate(c)),val(0))
    return mass,a*mass+offset


def pulse(a,b,s):
    length=b-a;v=min(Q(1),max(Q(0),(s-a)/length))
    mass=10*v**3-15*v**4+6*v**5
    first=a*mass+length*(Q(15,2)*v**4-12*v**5+5*v**6)
    density=30*v*v*(1-v)**2/length
    return mass,first,density


class Bridge:
    def __init__(self,which,cone=None):
        self.which=which;self.l=L1 if which==1 else L2;l=self.l
        self.left=enneper(which,False,Q(0))
        self.right=enneper(1,True,l) if which==1 else (cone,val(-Q(3,4)),val(0))
        if self.right[0] is None:raise ValueError('second bridge requires the authentic cone radius')
        left_acc=enneper(which,False,E)[2]
        parts=[(0,E,None),(E,H,(left_acc,QUARTER-left_acc)),(H,l-H,(QUARTER,))]
        if which==1:
            ar=enneper(1,True,l-E)[2]
            parts.extend([(l-H,l-E,(QUARTER,ar-QUARTER)),(l-E,l,None)])
            fractions=(Q(1,8),Q(5,8),Q(15,16))
        else:
            parts.append((l-H,l,(QUARTER,-2*QUARTER,QUARTER)))
            fractions=(Q(3,8),Q(3,4),Q(15,16))
        self.parts=tuple((Q(a),b,c) for a,b,c in parts)
        a,b,c=[l*x for x in fractions];self.pulses=((a,b),(b,c))
        self.knots=sorted({t for a,b,_ in self.parts for t in (a,b)}|{a,b,c})
        self.prefix=[];mass,first=val(0),val(0)
        for a,b,co in self.parts:
            self.prefix.append((mass,first))
            v,w,_=self.segment(a,b,co,b)
            mass,first=mass+v,first+w
        self.mu0,self.mu1=mass,l*mass-first
        d=self.right[1]-self.left[1]-mass
        h=self.right[0]-self.left[0]-l*self.left[1]-self.mu1
        cm,cp=[(a+b)/2 for a,b in self.pulses]
        self.A=(d*(l-cp)-h)/(cp-cm);self.B=self.A+d
        if min(self.A.lo,self.B.lo)<=0:raise ArithmeticError('two positive unique bending masses are unresolved')
        for x,v in zip(self.jet(l),self.right,strict=True):x.meet(v)

    def segment(self,a,b,c,t):
        if c is None:
            right=a>0
            ds,us,acc=enneper(self.which,right,t);da,ua,_=enneper(self.which,right,a)
            mass=us-ua
            return mass,t*us-a*ua-(ds-da),acc
        mass,first=poly_moments(a,b,c,t)
        v=(t-a)/(b-a)
        return mass,first,sum((z*v**i for i,z in enumerate(c)),val(0))

    @lru_cache(maxsize=16384)
    def jet(self,t):
        t=Q(t)
        if not 0<=t<=self.l:raise ValueError('outside selected buffered bridge')
        for (a,b,co),(prev,prior) in zip(self.parts,self.prefix,strict=True):
            if a<=t<=b:
                m,n,acc=self.segment(a,b,co,t);break
        else:raise ArithmeticError('missing radial acceleration segment')
        m=m+prev;n=n+prior
        for coefficient,(a,b) in zip((-self.A,self.B),self.pulses,strict=True):
            f,g,h=pulse(a,b,t)
            m=m+coefficient*f;n=n+coefficient*g;acc=acc+coefficient*h
        return self.left[0]+self.left[1]*t+t*m-n,self.left[1]+m,acc

    def radius(self,a,b):
        return self.jet((a+b)/2)[0]+union(-4*(b-a),4*(b-a))

    def receipt(self):
        a,b=self.pulses[0];w=b-a;l=self.l
        inner=(val(w)/(120*self.A)).sqrt()
        rad=(1-4*inner).sqrt()
        x=a+w*(1-rad)/2;y=a+w*(1+rad)/2
        def near(z):
            low,high=endpoints(z);return self.radius(low,high)
        dx,dy=near(x),near(y)
        left_variation=dx-self.left[0]
        if self.right[1].hi<0:
            right_variation=dy-self.right[0]
        else:
            lo0,hi0=hi(y),l
            if self.jet(lo0)[1].hi>=0 or self.jet(hi0)[1].lo<=0:
                raise ArithmeticError('missing final convex minimum')
            for _ in range(72):
                mid=(hi0+lo0)/2;v=self.jet(mid)[1]
                if v.hi<0:lo0=mid
                elif v.lo>0:hi0=mid
                else:
                    # D' is increasing, but a dyadic enclosure may contain zero.
                    # Keep the proven outer bracket without replacing it by a midpoint.
                    break
            minr=self.radius(lo0,hi0)
            right_variation=dy+self.right[0]-2*minr
        records=[]
        pi_over_three=union(Q(3141592653589793,10**15)/3,Q(3141592653589794,10**15)/3)
        for side,length,tv in [('left',x,left_variation),('right',l-y,right_variation)]:
            real=(2*length+pi_over_three*tv)/Q(12,100)
            if real.lo<=DEN or tv.hi<0:raise ArithmeticError('buffer does not clear old signed transport obstruction')
            records.append(dict(edge=side,travel=length.pack(),variation=tv.pack(),
                                sector_width_pi_over_three_budget=real.pack()))
        Dmin=Q(43,100) if self.which==1 else Q(121,100)
        # The last elliptic point is after the center of the negative pulse.
        cm=sum(self.pulses[0])/2
        dl=self.left[0];dr=self.right[0]
        if self.right[1].lo>0:dr=dr+self.right[1]*(cm-l)
        if min(dl.lo,dr.lo)<=Dmin*DEN:raise ArithmeticError('insufficient global positive radius')
        abs_acc=max(Q(81,100),hi(self.A)*Q(15,8)/(b-a),
                    QUARTER+hi(self.B)*Q(15,8)/(self.pulses[1][1]-self.pulses[1][0]))
        slope_bound=max(hi(self.left[1]+self.mu0+self.B),-lo(self.left[1]-self.A))
        if slope_bound>=8 or abs_acc/Dmin>=1/Q(12,100)**2:
            raise ArithmeticError('slope/radius enclosure budget failed')
        return dict(bridge=self.which,knots=list(map(str,self.knots)),left=[v.pack() for v in self.left],
                    right=[v.pack() for v in self.right],mu0=self.mu0.pack(),mu1=self.mu1.pack(),
                    A=self.A.pack(),B=self.B.pack(),uniform_abs_slope_upper=str(slope_bound),
                    positive_K_edges=[x.pack(),y.pack()],two_transports=records,
                    K_absolute_upper=str(abs_acc/Dmin),exact_C2_radius=True)


class Law:
    def __init__(self,old):
        self.original=old
        self.turn,self.deep,self.d0,self.speed,self.length=old.turn,old.deep,old.d0,old.speed,old.length
        self.bridges=(Bridge(1),Bridge(2,old.left_radius))
        self.terminal=dict(old.terminal,new_material=ID)
        self.input=[ID,old.left_radius.pack(),str(EXTENSION),str(RING_END),str(L1),str(L2)]

    def bound(self,x,y):
        if x>=TC:return self.original.bound(x,y)
        if y>TC:
            return tuple(union(a,b) for a,b in zip(self.bound(x,TC),self.bound(TC,y),strict=True))
        a,b=endpoints(union(self.original.arc(x),self.original.arc(y)))
        a=max(Q(0),a);b=min(TOTAL,b)
        parts=[]
        for l,r in ((0,EXTENSION),(RING_START,RING_END),(LEFT,TOTAL)):
            if max(a,l)<=min(b,r):parts.append(self.original.radius(union(max(a,l),min(b,r))))
        for l,bridge in zip((EXTENSION,RING_END),self.bridges,strict=True):
            low,high=max(a,l),min(b,l+bridge.l)
            if low<=high:parts.append(bridge.radius(low-l,high-l))
        if not parts:raise ValueError('uncovered true arclength')
        return self.speed.range(x,y),I(min(z.lo for z in parts),max(z.hi for z in parts))


class Target:
    def __init__(self,old):
        self.original=old;self.law=Law(old.law);self.terminal=self.law.terminal

    def point(self,book,t,original):
        x=Q.from_float(float(t));law=self.law
        def compute():
            m,d=law.bound(x,x)
            if min(m.lo,d.lo)<=0:raise ArithmeticError('nonpositive buffered target')
            return dict(m=m.pack(),D=d.pack(),outward=[[downward(lo(z)),upward(hi(z))] for z in (m,d)])
        return book.unit('R938_two_buffered_material_radius_and_speed_on_the_true_mark',
                         [law.input,str(x)],compute)['outward']


def prepare(host):
    old=original_prepare(host);target=Target(old['target'])
    evidence=host.book.unit('R938_two_curvature_buffers_whole_domains_and_two_true_transport_budgets',
                 target.law.input,lambda:[b.receipt() for b in target.law.bridges])
    return dict(old,target=target,reference=dict(old['reference'],two_buffered_bridges=evidence))
