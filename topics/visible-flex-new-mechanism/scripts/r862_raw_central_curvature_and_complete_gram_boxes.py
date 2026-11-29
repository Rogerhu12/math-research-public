"""Certified cells of the unsynchronized R862 two-axis Cartesian surface on the central annulus."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

from r860_enclosed_material_metric_and_hard_traces import I, add, bound, div, mul, neg, sqrtI, sub
from r860_whole_positive_outer_collar import frac, pack, pack_interval
from r862_true_frozen_length_chord_seed import ChordSeed, binary
from r862_two_marked_axis_curvatures_and_same_physical_seed import slope_derivative, value


def hull(*boxes):
    return min(I(a)[0] for a in boxes), max(I(a)[1] for a in boxes)


def square(z):
    a,b=I(z)
    return bound(0 if a<=0<=b else min(a*a,b*b),max(a*a,b*b))


def cut(controls,y,interval=False):
    rows=[list(controls)]
    while len(rows[-1])>1:
        p=rows[-1]
        if interval:
            q=[add(mul(1-y,x),mul(y,z)) for x,z in zip(p,p[1:])]
        else:
            q=[(1-y)*x+y*z for x,z in zip(p,p[1:])]
        rows.append(q)
    return [p[0] for p in rows],[p[-1] for p in rows[::-1]]


def polygon(c,a,b,interval=False):
    if not 0<=a<=b<=1:
        raise ValueError('Invalid Bernstein restriction.')
    if a==b:
        k=cut(c,a,interval)[0][-1]
        return [k]*len(c)
    q=c if a==0 else cut(c,a,interval)[1]
    return q if b==1 else cut(q,(b-a)/(1-a),interval)[0]


def degree_seven(samples):
    """Exact Newton forward interpolation at j/7, then power-to-Bernstein elevation."""
    seq=list(samples);p=[Q(0)]*8;basis=[Q(1)]
    for k in range(8):
        for i,x in enumerate(basis):p[i]+=seq[0]*x
        seq=[v-u for u,v in zip(seq,seq[1:])]
        poly=[Q(0)]*(len(basis)+1)
        for i,x in enumerate(basis):
            poly[i]-=k*x/(k+1);poly[i+1]+=7*x/(k+1)
        basis=poly
    return [sum(p[j]*Q(comb(k,j),comb(7,j)) for j in range(k+1)) for k in range(8)]


def dot(v,w):
    return add(add(mul(v[0],w[0]),mul(v[1],w[1])),mul(v[2],w[2]))


def norm2(v):
    return add(add(square(v[0]),square(v[1])),square(v[2]))


def cross(v,w):
    return tuple(sub(mul(v[(j+1)%3],w[(j+2)%3]),mul(v[(j+2)%3],w[(j+1)%3])) for j in range(3))


def axis_boxes(axis,ra,rb):
    y0,y1=(ra-axis.r0)/axis.D,(rb-axis.r0)/axis.D
    if not 0<=y0<=y1<=1:raise ValueError('Axis radius outside both marked cuts.')
    first=min(bisect_right(axis.edges,y0)-1,len(axis.edges)-2)
    boxes=[[],[],[]]
    for i in range(first,len(axis.slope)):
        l,r=axis.edges[i:i+2]
        if l>y1:break
        a,b=(max(l,y0)-l)/(r-l),(min(r,y1)-l)/(r-l)
        c=axis.slope[i];step=(r-l)*axis.D
        z=[axis.prefix[i]]
        for v in c:z.append(z[-1]+step*v/5)
        for row,poly in zip(boxes,(z,c,slope_derivative(c,step)),strict=True):
            bpoly=polygon(poly,a,b)
            row.append((min(bpoly),max(bpoly)))
    return tuple(hull(*row) for row in boxes)


class RawCentralAtlas:
    """Use book.unit for the two axis tables before instantiation. Each cell is an independent paid unit."""
    def __init__(self,seed,target):
        self.seed=seed;self.target=target
        if target.t0!=seed.t0:
            raise ValueError('Different physical radial labels.')
        self.breaks=seed.true_material_breaks;self.tau=binary(.068)
        self.det_floor=frac(ChordSeed.source_receipt(seed)['positive_det_x_phi_lower'])/seed.t0
        self.patches=[]
        for a,b in zip(self.breaks,self.breaks[1:]):
            q=[ChordSeed.radial(seed,a+(b-a)*Q(j,7))[0][:2] for j in range(8)]
            self.patches.append(tuple(degree_seven(z) for z in zip(*q)))

    @lru_cache(maxsize=1024)
    def radial(self,patch,t0,t1):
        l,r=self.breaks[patch:patch+2];h=r-l
        a,b=(t0-l)/h,(t1-l)/h
        xy=[];radii=[]
        for c in self.patches[patch]:
            radii.append((value(c,a),value(c,b)))
            jet=[]
            for k in range(3):
                small=polygon(c,a,b);jet.append((min(small),max(small)))
                if k<2:c=slope_derivative(c,h)
            xy.append(jet)
        rhos=[sum(q) for q in zip(*radii)]
        high,low=(axis_boxes(axis,*rhos) for axis in self.seed.ax)
        rt=add(xy[0][1],xy[1][1]);rtt=add(xy[0][2],xy[1][2])
        m=[];n=[]
        profiles=[]
        for z,s,d in (high,low):
            profiles.append((z,mul(s,rt),add(mul(d,square(rt)),mul(s,rtt))))
        for p,q in zip(*profiles):
            m.append(mul(Q(1,2),add(p,q)));n.append(mul(Q(1,2),sub(p,q)))
        # Positive exact source density and its meridian primitive use the same R860 Target.
        w0,w1=t0/self.target.t0,t1/self.target.t0
        speed=hull(*polygon(self.target.cm,w0,w1,True))
        length=hull(*polygon(self.target.anti,w0,w1,True))
        y0,y1=div(length,self.target.length)
        radius=hull(*polygon(self.target.cD,max(Q(0),y0),min(Q(1),y1),True))
        return xy,m,n,speed,radius

    def cell(self,patch,t0,t1,c0,c1,sine_sign):
        if not (0<=patch<len(self.patches) and self.breaks[patch]<=t0<=t1<=self.breaks[patch+1]
                and -1<=c0<=c1<=1 and sine_sign in (-1,1)):
            raise ValueError('Invalid complete physical (t,cos(2phi),sign) patch.')
        c=(Q(c0),Q(c1));rr=square(c)
        s=sqrtI((max(Q(0),1-rr[1]),min(Q(1),1-rr[0])))
        if sine_sign==-1:s=neg(s)
        co=sub(mul(2,rr),1);si=mul(2,mul(c,s))
        (a,b),m,n,ms,ds=self.radial(patch,Q(t0),Q(t1))
        def along(k):
            return (add(a[k],mul(b[k],co)),neg(mul(b[k],si)),add(m[k],mul(n[k],c)))
        def angle(k):
            return (mul(-3,mul(b[k],si)),sub(a[k],mul(3,mul(b[k],co))),mul(-2,mul(n[k],s)))
        v,w=along(1),angle(0)
        tt,ta=along(2),angle(1)
        aa=(neg(add(a[0],mul(9,mul(b[0],co)))),mul(9,mul(b[0],si)),mul(-4,mul(n[0],c)))
        E,F,G=norm2(v),dot(v,w),norm2(w);N=cross(v,w)
        if N[2][1]<self.det_floor:raise ArithmeticError('Inconsistent positive Cartesian projection.')
        N=(N[0],N[1],(max(self.det_floor,N[2][0]),N[2][1]))
        area=sqrtI(norm2(N));scale=div(area,self.tau)
        II=[dot(N,z) for z in (tt,ta,aa)]
        forms=[];decisions=[]
        for sign in (1,-1):
            entries=[add(mul(scale,j),mul(sign,bj)) for j,bj in zip((E,F,G),II,strict=True)]
            u,v,w=entries;d=sub(mul(u,w),square(v))
            decisions.append('positive_definite' if u[0]>0 and d[0]>0 else
                             'negative_direction_for_all_points' if min(u[1],w[1],d[1])<0 else 'undecided')
            forms.append([pack_interval(z) for z in (*entries,d)])
        gram=[sub(div(E,square(ms)),1),div(F,mul(ms,ds)),sub(div(G,square(ds)),1)]
        return dict(patch=patch,t=[pack(Q(t0)),pack(Q(t1))],cos2phi=[pack(c[0]),pack(c[1])],
                    sin2phi_sign=sine_sign,all_material_preimages=True,
                    gram=[pack_interval(z) for z in (E,F,G)],normalized_gram_error=[pack_interval(z) for z in gram],
                    world_area_factor=pack_interval(area),normal_dot_second_jets=[pack_interval(z) for z in II],
                    signed_forms_and_determinants=forms,sign_order=[1,-1],decisions=decisions,
                    both_signed_curvatures_strictly_inside_radius=all(q=='positive_definite' for q in decisions),
                    entire_box_violates_curvature=any(q=='negative_direction_for_all_points' for q in decisions))


def paid_cell(book,key,atlas,patch,t0,t1,c0,c1,sign):
    """key binds the genuine raw field and original exact source. Inputs are rational material cells."""
    spec=[patch,*[pack(Q(t)) for t in (t0,t1,c0,c1)],sign]
    return book.unit('r862_raw_central_curvature_and_three_gram_box',list(key)+spec,
                     lambda:atlas.cell(patch,Q(t0),Q(t1),Q(c0),Q(c1),sign))


def begin_cover(atlas,depth):
    """Initial complete central cover. The caller stores this state with the true input identity."""
    if not isinstance(depth,int) or not 0<=depth<=24:raise ValueError('Unsupported refinement depth.')
    todo=[[p,pack(a),pack(b),pack(Q(-1)),pack(Q(1)),sign,0]
          for p,(a,b) in enumerate(zip(atlas.breaks,atlas.breaks[1:])) for sign in (-1,1)]
    return dict(depth=depth,pending=todo[::-1],passed=[],unresolved=[],violations=[])


def advance_cover(book,key,atlas,state):
    """One native cell transaction. Replaying a saved step consumes its paid cell without recomputation."""
    if not state['pending']:return False
    spec=state['pending'][-1]
    p,x,y,c,d,sign,level=spec
    x,y,c,d=map(frac,(x,y,c,d))
    rec=paid_cell(book,key,atlas,p,x,y,c,d,sign)
    if rec['entire_box_violates_curvature']:store='violations'
    elif rec['both_signed_curvatures_strictly_inside_radius']:store='passed'
    elif level==state['depth']:store='unresolved'
    else:store=None
    if store:
        state[store].append(spec)
        state['pending'].pop()
    else:
        if level%2==0:
            m=(c+d)/2;children=((x,y,c,m),(x,y,m,d))
        else:
            m=(x+y)/2;children=((x,m,c,d),(m,y,c,d))
        state['pending'].pop()
        state['pending'].extend([p,*map(pack,ch),sign,level+1] for ch in reversed(children))
    return True
