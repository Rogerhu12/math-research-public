"""Directed primitive bounds for the original fixed R877 radius law.

The archived interval records are inputs. New precision comes from integration
of the same prescribed acceleration and turn, with no change of material.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from r871_enneper_interval_equations import DEN, I, val, union
from r874_certified_first_parabolic_circle import raw
from r877_two_arc_and_long_negative_material import right_angle_kernel
from r879_registered_full_arclength_material import T, R0, U0, FIRST, LEFT, RIGHT, CONE, integral

START=Q(1,25)
TRANSITION=Q(6,25)
PGRID=2**176
DEGREE=38


def bounds(x):
    return Q(x.lo,DEN),Q(x.hi,DEN)


def scale(p,c):
    return [c*v for v in p]


def add(p,q):
    y=[Q(0)]*max(len(p),len(q))
    for i,x in enumerate(p):y[i]+=x
    for i,x in enumerate(q):y[i]+=x
    return y


def multiply(p,q):
    y=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,z in enumerate(q):y[i+j]+=x*z
    return y


def evaluate(p,x):
    z=Q(0)
    for value in reversed(p):z=z*x+value
    return z


def integral_coeff(p):
    return [Q(0)]+[x/(j+1) for j,x in enumerate(p)]


def reduced_series(x,atan):
    # A fixed rational mesh bounds every rounded multiplication. For log,
    # x=(v-1)/(v+1), so the result is log(v)/2. For atan subtract pi/4.
    if abs(x)>Q(1,3):raise ValueError('reduced series outside certified interval')
    neg=x<0
    x=abs(x);power_lo=power_hi=x;z=x*x;lo=hi=Q(0)
    for j in range(68):
        if atan and j%2:
            lo-=power_hi/(2*j+1);hi-=power_lo/(2*j+1)
        else:
            lo+=power_lo/(2*j+1);hi+=power_hi/(2*j+1)
        power_lo=Q((power_lo*z*PGRID).__floor__(),PGRID)
        power_hi=Q((power_hi*z*PGRID).__ceil__(),PGRID)
    tail=power_hi/(137*(1-z))
    return (-hi-tail,-lo+tail) if neg else (lo-tail,hi+tail)


def mapped_interval(c,a,b):
    l,r=c*a,c*b
    return min(l,r),max(l,r)


S=[-T-T**3/3,Q(1),Q(0),Q(1,3)]


class RationalPrimitive:
    """Numerator over (1+x*x)^2, decomposed before directed endpoint evaluation."""
    def __init__(self,num):
        self.num=num
        p=num.copy()
        while len(p)>1 and p[-1]==0:p.pop()
        whole=[Q(0)]*max(1,len(p)-4)
        while len(p)>4:
            k=len(p)-5
            top=p.pop()
            whole[k]=top
            p[k]-=top;p[k+2]-=2*top
        p.extend([Q(0)]*(4-len(p)))
        a,b=p[2],p[3];c,d=p[0]-a,p[1]-b
        self.polynomial=integral_coeff(whole)
        self.atan=a+c/2;self.log=b;self.c,self.d=c,d

    def at(self,l,r):
        x=(l+r)/2;v=1+x*x
        a,b=reduced_series((x-1)/(x+1),True)
        e,f=reduced_series((v-1)/(v+1),False)
        a,b=mapped_interval(self.atan,a,b);e,f=mapped_interval(self.log,e,f)
        mid=evaluate(self.polynomial,x)+(self.c*x-self.d)/(2*v)
        # Bound the endpoint displacement using the original integrand. Each
        # denominator is >=1 and l,r in [3/4,1]; cancellation need not be used.
        debt=(r-l)/2*sum(abs(y) for y in self.num)
        return union(mid+a+e-debt,mid+b+f+debt)


def first_pair(piece):
    envelope=[Q(1)]
    if piece:
        x=scale(add(S,[-START]),1/TRANSITION)
        x2=multiply(x,x);x3=multiply(x,x2)
        sm=multiply(x3,add([Q(10)],multiply(x,add([Q(-15)],scale(x,6)))))
        envelope=add(envelope,scale(sm,-2))
    p=multiply([Q(0),Q(4)],envelope)
    return RationalPrimitive(p),RationalPrimitive(multiply(p,S))


@lru_cache(maxsize=1024)
def root(s):
    if not 0<=s<=FIRST:raise ValueError('arclength before first transition required')
    if s==0:return T,T
    l,r=T,Q(1)
    for _ in range(126):
        x=(l+r)/2
        if evaluate(S,x)<=s:l=x
        else:r=x
    return l,r


class FirstArc:
    def __init__(self):
        self.pieces=[first_pair(j) for j in (0,1)]
        self.offset=[(val(0),val(0))]
        self.origins=[]
        for j,s in enumerate((Q(0),START)):
            self.origins.append(tuple(p.at(*root(s)) for p in self.pieces[j]))
            if j==0:self.offset.append(self.moments(START,0))

    def moments(self,s,j=None):
        if j is None:j=int(s>START)
        return tuple(b+p.at(*root(s))-z for b,p,z in zip(self.offset[j],self.pieces[j],self.origins[j],strict=True))

    def radius(self,s):
        if s==0:return val(R0)
        u,v=self.moments(s)
        return val(R0+U0*s)+s*u-v


class Turn:
    def __init__(self,source_acceleration,exact_acceleration):
        _,d,first,last,original_p=right_angle_kernel(source_acceleration)
        w=Q(1,512)**4/2
        p=(val(-exact_acceleration/w)*val(1+w*w).sqrt()).meet(original_p)
        controls=[first,first,last-d*p/3,last]
        mid=[sum(bounds(z))/2 for z in controls]
        uncertainty=max((hi-lo)/2 for lo,hi in map(bounds,controls))
        theta=[mid[0],3*(mid[1]-mid[0]),3*(mid[0]-2*mid[1]+mid[2]),-mid[0]+3*mid[1]-3*mid[2]+mid[3]]
        cap=max(map(abs,mid))
        if cap>=3:raise ArithmeticError('right turn angle outside three radians')
        self.error=uncertainty+cap**(DEGREE+1)/factorial(DEGREE+1)
        # Exact Taylor composition at the centered cubic. Either integral may be
        # evaluated at any rational subcell, independently of the archived mesh.
        power=[Q(1)];trig=[[Q(0)],[Q(0)]]
        for j in range(DEGREE+1):
            trig[j%2]=add(trig[j%2],scale(power,Q((-1)**(j//2),factorial(j))))
            if j<DEGREE:power=multiply(power,theta)
        # Round coefficient storage once, including its total integral error
        # uniformly on [0,1]. The constant term remains exactly zero.
        self.primitive=[]
        coeff_debt=Q(0)
        for poly in trig:
            true=integral_coeff(poly)
            packed=[Q(round(v*PGRID),PGRID) for v in true]
            coeff_debt=max(coeff_debt,sum(abs(a-b) for a,b in zip(true,packed,strict=True)))
            self.primitive.append(packed)
        self.coeff_debt=coeff_debt
        self.error+=coeff_debt

    def at(self,y,mode=0):
        if not 0<=y<=1:raise ValueError('outside right circular turn')
        value=RIGHT*evaluate(self.primitive[mode],y)
        err=RIGHT*y*self.error
        return union(value-err,value+err)


class MeridionalPrimitives:
    def __init__(self,design,first,cells):
        if design['new_material']!='R877-a1over25-w6over25-fixed-two-angle-shoulder-v1':
            raise ValueError('different selected R877 material')
        self.first=FirstArc()
        Rcut,Ucut,Aold=map(raw,design['outer_cut_radius_and_derivatives'])
        cut=Q(1,512);rb=Q.from_float(1.02);sim=rb/Q.from_float(.22)
        w=cut**4/2;wp=2*cut**3
        self.Rcut=val(rb-sim*cut).meet(Rcut)
        exact_acceleration=w*wp/(sim*(1+w*w)**2)
        acceleration=val(exact_acceleration).meet(Aold)
        if (1/val(1+w*w).sqrt()).meet(Ucut).lo<=0:raise ArithmeticError('wrong true exterior orientation')
        self.turn=Turn(acceleration,exact_acceleration)
        r=union(*root(FIRST))
        source=[self.first.radius(FIRST),val(U0)+self.first.moments(FIRST)[0],
                -4*r/((1+r.sq())*(1+r.sq()).sq())]
        self.Rs,self.Us,self.As=[z.meet(raw(old)) for z,old in zip(source,design['starting_radius_and_derivatives'],strict=True)]
        self.left_U=[self.Us,self.As*LEFT,3*(CONE-self.Us)-2*LEFT*self.As,2*(self.Us-CONE)+LEFT*self.As]
        self.cone_R=self.Rs+LEFT*integral(self.left_U,Q(1))
        self.ir=self.turn.at(Q(1)).meet(raw(design['actual_signed_right_radius_integral']))
        self.d0=self.Rcut-self.ir
        self.flat=((self.cone_R-self.d0)/(-CONE)).meet(raw(design['exactly_determined_flat_length']))
        self.length=(val(FIRST+LEFT+RIGHT)+self.flat).meet(raw(design['new_central_length']))
        self.zcut=val(Q.from_float(-.61))+union(0,2*sim*cut**4)+self.turn.at(Q(1),1)
        self.first_source=first;self.right_source=cells
        if not first or not cells:raise ValueError('missing original interval rows')
        self.checked_first=[];a=Q(0);oldm=(val(0),val(0))
        for lo,hi,old in first:
            if lo!=a or hi<=lo:raise ValueError('different original first-arc partition')
            m=self.first.moments(hi)
            delta=m[0]-oldm[0];second=FIRST*delta-(m[1]-oldm[1])
            self.checked_first.append([str(lo),str(hi),delta.meet(raw(old['slope_increment'])).pack(),
                                       second.meet(raw(old['radius_moment_increment'])).pack()])
            oldm=m;a=hi
        if a!=FIRST:raise ValueError('incomplete original first-arc partition')
        self.checked_right=[];old=val(0)
        for j,record in enumerate(cells):
            new=self.turn.at(Q(j+1,len(cells)))
            self.checked_right.append((new-old).meet(raw(record)).pack())
            old=new

    def radius(self,sbox):
        l,r=bounds(sbox);pieces=[]
        if max(l,0)<=min(r,FIRST):
            x,y=max(l,Q(0)),min(r,FIRST)
            pieces.append(self.first.radius((x+y)/2)+union(-3*(y-x)/2,3*(y-x)/2))
        if max(l,FIRST)<=min(r,FIRST+LEFT):
            x,y=max(l,FIRST),min(r,FIRST+LEFT)
            v=self.Rs+LEFT*integral(self.left_U,((x+y)/2-FIRST)/LEFT)
            pieces.append(v+union(-3*(y-x)/2,3*(y-x)/2))
        left=FIRST+LEFT;cone_end=self.length-RIGHT;cl,ch=bounds(cone_end)
        if max(l,left)<=min(r,ch):
            pieces.append(self.cone_R+CONE*(union(max(l,left),min(r,ch))-left))
        if r>=cl and l<=bounds(self.length)[1]:
            x,y=bounds((sbox-cone_end)/RIGHT);x,y=max(Q(0),x),min(Q(1),y)
            if x<=y:pieces.append(self.d0+self.turn.at((x+y)/2)+union(-RIGHT*(y-x)/2,RIGHT*(y-x)/2))
        if not pieces:raise ValueError('arclength outside the prescribed R877 central law')
        return I(min(z.lo for z in pieces),max(z.hi for z in pieces))

    def receipt(self):
        return dict(Rs=self.Rs.pack(),Us=self.Us.pack(),As=self.As.pack(),right_integral=self.ir.pack(),
                    cone_R=self.cone_R.pack(),outgoing_radius=self.d0.pack(),flat=self.flat.pack(),
                    length=self.length.pack(),outgoing_height=self.zcut.pack(),angle_integrand_error=str(self.turn.error),
                    series_degree=DEGREE,first_arc_root_bisections=126,
                    coefficient_rounding_error=str(self.turn.coeff_debt),
                    right_integral_coefficients=[[str(int(v*PGRID)) for v in p] for p in self.turn.primitive],
                    coefficient_denominator=str(PGRID),
                    checked_original_first_intervals=self.checked_first,checked_original_right_masses=self.checked_right,
                    original_initial_cells=len(self.first_source),original_right_cells=len(self.right_source))
