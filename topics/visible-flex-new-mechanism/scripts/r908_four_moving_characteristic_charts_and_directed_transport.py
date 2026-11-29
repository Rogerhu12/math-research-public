"""Directed transport on four independently prescribed moving characteristic sectors of R908."""
from fractions import Fraction as Q
from r907_true_material_on_two_complete_collars import DEN,I,val,union,hull,endpoints
from r907_directed_characteristic_strips_and_two_full_traces import (
    START, STOP, clipped, gather, pack, unpack, sector_sources)
from r908_compensated_characteristic_on_an_actual_hard_collar import CUTS,WIDTH,MAX_AMPLITUDE,controls

FULL = union(Q(967,1000),Q(1033,1000))
SOURCE = Q(116,1000)
RATE = Q(41,10)


class Seam:
    def __init__(self,receipt):
        self.epsilon=Q(receipt['epsilon'])
        a,b=map(Q,receipt['compensator'])
        if abs(self.epsilon)>MAX_AMPLITUDE or not -1<=a<=b<=1 or not receipt['exact_compensated_seam_exists']:
            raise ValueError('missing certified R908 source control')
        self.beta=union(a,b)
        self.key=[str(self.epsilon),str(a),str(b)]

    def offset(self,y):
        h,h1=controls(y,self.beta)
        return self.epsilon*h,1+self.epsilon*h1

    def left(self,y):
        # x_left=-X_inverse(y)=-y+epsilon H(X_inverse(y)).
        debt=WIDTH*abs(self.epsilon)
        inside=y+union(-debt,debt)
        for _ in range(3):
            shift,_=self.offset(inside)
            inside=inside.meet(y-shift)
        shift,q=self.offset(inside)
        return shift,1/q


class Sector:
    def __init__(self,right,left):
        self.right,self.left=right,left
        self.key=[right.key,left.key]

    def chart(self,y):
        r,q=self.right.offset(y);l,p=self.left.left(y)
        return (r+l)/2,y+(r-l)/2,p,q


def collect(old,foot,coordinate,boundary):
    lo,hi=endpoints(foot);a,b=clipped(lo,hi)
    values=[]
    if a<=b:values.append(gather(old,a,b,coordinate))
    if lo<=-1 or hi>=1:values.append(boundary[coordinate])
    return hull(values)


def step(collar,sector,old,y0,y1):
    n=len(old);delta=y1-y0
    v=[Q(2*j,n)-1 for j in range(n+1)]
    old_c,old_r,_,_=sector.chart(val(y0))
    end_c,end_r,_,_=sector.chart(val(y1))
    y=union(y0,y1);c,r,bp,bq=sector.chart(y)
    boundary=(bp,bq)
    if old_r.lo<=0 or r.lo<=0:raise ArithmeticError('closed horizontal sector coordinate collapsed')
    whole=[]
    for a,b in zip(v,v[1:]):
        deps=union(a-RATE*delta,b+RATE*delta)
        whole.append(tuple((collect(old,deps,j,boundary)+union(-delta*SOURCE,delta*SOURCE)).meet(FULL)
                           for j in (0,1)))
    top=[]
    for a,b in zip(v,v[1:]):
        lo,hi=clipped(a-RATE*delta,b+RATE*delta)
        p,q=(gather(whole,lo,hi,j) for j in (0,1))
        ratio=(c+r*union(lo,hi))/y
        f,g=sector_sources(collar,y,ratio,p,q)
        end_x=end_c+end_r*union(a,b)
        row=[]
        for j,vel,src in ((0,q,f),(1,-p,g)):
            foot=((end_x-delta*vel)-old_c)/old_r
            actual_time=union(0,delta) if foot.lo<=-DEN or foot.hi>=DEN else val(delta)
            row.append((collect(old,foot,j,boundary)+actual_time*src).meet(whole[len(top)][j]))
        top.append(tuple(row))
    return pack(whole),pack(top)


class FourCharts:
    def __init__(self,book,identity,collar,receipts,radial,angular):
        if len(receipts)!=4 or type(radial)!=int or radial<8 or type(angular)!=int or angular<8:
            raise ValueError('four principal seam identities and explicit partitions required')
        seams=[Seam(row) for row in receipts]
        self.sectors=[Sector(seams[j],seams[(j+1)%4]) for j in range(4)]
        self.collar=collar
        # Each inverted left endpoint is covered over the entire slab even when
        # its true material position lies to either side of the undeformed knot.
        self.y=sorted({START+(STOP-START)*i/radial for i in range(radial+1)}|set(CUTS))
        self.slabs=[[] for j in range(4)]
        for j,sector in enumerate(self.sectors):
            old=[(val(1),val(1))]*angular
            for label,(a,b) in enumerate(zip(self.y,self.y[1:])):
                key=[identity,collar.name,len(collar.knots),radial,angular,j,sector.key,label,str(a),str(b)]
                full,top=book.unit('R908_directed_whole_strip_and_face_on_a_moving_characteristic_sector',key,
                                    lambda:step(collar,sector,old,a,b))
                self.slabs[j].append(unpack(full));old=unpack(top)

    def at(self,j,x,y):
        """Enclose local P,Q wherever the specified Cartesian box meets the true sector."""
        c,r,_,_=self.sectors[j].chart(y)
        a,b=endpoints((x-c)/r);a,b=clipped(a,b)
        if a>b:return None
        lo,hi=endpoints(y)
        if lo<START or hi>STOP:raise ValueError('physical query leaves full transport table')
        hits=[i for i,(l,h) in enumerate(zip(self.y,self.y[1:])) if lo<=h and hi>=l]
        return tuple(hull([gather(self.slabs[j][i],a,b,k) for i in hits]) for k in (0,1))
