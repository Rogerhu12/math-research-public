"""One R924 fixed radius with genuine Enneper collars, two short joins and the R917 clock."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import DEN,I,val,union
from r879_registered_full_arclength_material import T,TC,endpoints,restrict
from r902_registered_two_ramp_meridian_and_exact_primitive import span
from r910_directed_core_cone_and_stationary_clearance import lo,hi,upper_root
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,L1,RM,SCALE,RING_START
from r917_positive_tilted_annulus_family_and_all_shoulder_controls import (
    prepare as prepare_r917,downward,upward)

ID='R924-Enneper-collars-1over2048-and-full-unit-speed-first-connector-v1'
EPS=Q(1,2048)
KNOTS=(EXTENSION,EXTENSION+EPS,EXTENSION+2*EPS,RING_START-2*EPS,RING_START-EPS,RING_START)


def true_radius(s,right):
    if right:
        start,scale,ds=RM,SCALE,s-RING_START
    else:
        start,scale,ds=T,Q(1),s
    target=start+start**3/3+ds/scale
    a,b=sorted((start,start+ds/scale))
    if a+a**3/3>target or b+b**3/3<target:raise ArithmeticError('missing true continued radius')
    for _ in range(94):
        mid=(a+b)/2
        if mid+mid**3/3<target:a=mid
        else:b=mid
    r=union(a,b)
    return scale*r*(1+r.sq())


def smooth(u):
    return u**3*(10-15*u+6*u*u)


class MatchedLaw:
    def __init__(self,original):
        self.original=original
        self.turn,self.deep,self.d0=original.turn,original.deep,original.d0
        self.speed,self.length=original.speed,original.length
        self.terminal=dict(original.terminal,new_material=ID)

    def subradius(self,a,b):
        mid=(a+b)/2
        if not (KNOTS[0]<=mid<=KNOTS[2] or KNOTS[3]<=mid<=KNOTS[5]):
            return self.original.radius(union(a,b))
        right=mid>=KNOTS[3]
        u,v=(RING_START-b,RING_START-a) if right else (a-EXTENSION,b-EXTENSION)
        genuine=span(true_radius(a,right),true_radius(b,right))
        if v<=EPS:return genuine
        if u>=2*EPS:return self.original.radius(union(a,b))
        w=union(smooth(max(Q(0),(u-EPS)/EPS)),smooth(min(Q(1),(v-EPS)/EPS)))
        poly=self.original.radius(union(a,b))
        mixed=genuine+w*(poly-genuine)
        return mixed.meet(span(genuine,poly))

    def radius(self,range_s):
        a,b=endpoints(range_s)
        if a==b:return self.subradius(a,b)
        edges=[a]+[z for z in KNOTS if a<z<b]+[b]
        parts=[self.subradius(lo_,hi_) for lo_,hi_ in zip(edges[:-1],edges[1:],strict=True)]
        return I(min(z.lo for z in parts),max(z.hi for z in parts))

    def bound(self,a,b):
        if not 0<=a<=b<=1:raise ValueError('invalid whole material interval')
        if a>=TC:return self.original.bound(a,b)
        if b>TC:return tuple(span(u,v) for u,v in zip(self.bound(a,TC),self.bound(TC,b),strict=True))
        return self.speed.range(a,b),self.radius(span(self.original.arc(a),self.original.arc(b)))


class Target:
    def __init__(self,old):
        self.original=old
        self.law=MatchedLaw(old.law)
        self.terminal=self.law.terminal

    def point(self,book,t,original):
        x=Q.from_float(float(t))
        if x>=TC:return self.original.point(book,t,original)
        s=self.law.original.arc(x)
        a,b=endpoints(s)
        if all(b<l or a>r for l,r in ((KNOTS[0],KNOTS[2]),(KNOTS[3],KNOTS[5]))):
            return self.original.point(book,t,original)
        def read():
            m,d=self.law.bound(x,x)
            if min(m.lo,d.lo)<=0:raise ArithmeticError('uncertain true collar metric')
            return dict(m=m.pack(),radius=d.pack(),outward=[[downward(lo(z)),upward(hi(z))] for z in (m,d)])
        return book.unit('R924_true_material_radius_at_either_Enneper_collar',[ID,str(x),s.pack()],read)['outward']


def evidence(target):
    law=target.law
    edges=[]
    for a,b in zip(KNOTS[:-1],KNOTS[1:],strict=True):
        edges.append(dict(section=[str(a),str(b)],radius=law.radius(union(a,b)).pack()))
    d,u,acc=law.original.bridges[0][1]
    left=restrict(d,Q(0),Q(0))
    right=restrict(d,Q(1),Q(1))
    us=restrict(u,Q(0),Q(0));vs=restrict(u,Q(1),Q(1))
    aa=restrict(acc,Q(0),Q(0));bb=restrict(acc,Q(1),Q(1))
    third=(right-left-(2*vs+3*us)*L1/5+(bb-3*aa)*L1**2/20)*60/L1**3
    if hi(third)>=-58:raise ArithmeticError('original curvature mismatch not recovered')
    for i in (0,1):
        a=KNOTS[0] if i==0 else KNOTS[-1]
        genuine=true_radius(a,bool(i))
        genuine.meet(law.original.radius(val(a)))
    source=law.turn
    from r902_registered_two_ramp_meridian_and_exact_primitive import ZT,SIGMA
    z=val(ZT)+SIGMA*law.deep.total+source.J
    if lo(law.d0)<=Q(1198,1000) or hi(z)>=Q(-31399,100000):
        raise ArithmeticError('different true cone placement')
    ranges=[]
    for x,y,h,k in ((0,14,960,280),(14,46,900,435),(46,72,800,600)):
        h,k=Q(h,1000),Q(k,1000)
        cone=lo(law.d0)*(1-Q(22,7)*Q(108,1000)/4)*h-hi(z)*k+min(Q(0),Q(59,100)*h-Q(769,1000)*k)/8
        left=Q(897,1000)*upper_root(h*h+3*k*k/4)+3*EPS/2
        right=Q(1224,1000)*h-Q(445,10000)*k
        vals=[cone-(1-v)*left-v*right+Q(88,100)*k*v*(1-v) for v in (Q(x,100),Q(y,100))]
        if h*h+k*k>1 or min(vals)<=Q(24,100):raise ArithmeticError('insufficient full angular separation')
        ranges.append(dict(v=[x,y],h=str(h),k=str(k),rational_endpoint_margins=list(map(str,vals))))
    return dict(material=ID,source_target=target.original.terminal['new_material'],sections=edges,
                original_third_derivative=third.pack(),original_frozen_collar_angular_error_lower='1/1000000000',
                full_collar_grams_exact_on_analytic_world=True,unchanged_arclength=str(L1),cone_sections=ranges,
                positive_height_last_section=[str(Q(-570,1000)*(1-v)+Q(445,10000)*v+Q(88,100)*v*(1-v))
                                               for v in (Q(72,100),Q(1))],
                entire_first_analytic_meridional_gram_exact=True,whole_shell_metric_proved=False)


def prepare(host):
    data=prepare_r917(host)
    target=Target(data['target'])
    record=host.book.unit('R924_fixed_material_and_whole_collar_geometry',[ID,target.law.deep.summary_identity,
                           target.law.turn.d0.pack(),str(EPS)],lambda:evidence(target))
    reference=dict(data['reference'],R924_matched_material_and_analytic_connector=record)
    return dict(data,target=target,reference=reference)
