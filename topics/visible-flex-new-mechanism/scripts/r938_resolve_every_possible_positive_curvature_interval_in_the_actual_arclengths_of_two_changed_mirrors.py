"""Enclose every definite-curvature island of the returned dyadic curves in normalized physical arclength."""
from bisect import bisect_left,bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from flint import arb,ctx
import numpy as np
from scipy.optimize import brentq
from r938_reconstruct_the_physical_length_and_gauss_signs_of_a_returned_wide_mirror_pair_without_refitting import curvature_numerator,product,split
import r938_replace_both_excluded_wide_mirror_meridians_by_cartesian_curves_with_one_true_common_arclength as plane


def interval(q):
    if isinstance(q,arb):return q
    q=Q(q)
    return arb(q.numerator)/q.denominator


def combine(a,b):
    return a.union(b)


def many_splits(x,depth):
    cells=[x]
    for _ in range(depth):cells=[c for xs in cells for c in split(xs)]
    return cells


def lower(x):return float(np.nextafter(float(x.lower()),-np.inf))
def upper(x):return float(np.nextafter(float(x.upper()),np.inf))


class ArcChart:
    def __init__(self,C,depth):
        C=[[Q(float(v)) for v in p] for p in C]
        n=len(C)-1;xx,yy=map(list,zip(*C,strict=True))
        dx=[n*(b-a) for a,b in zip(xx[:-1],xx[1:],strict=True)]
        dy=[n*(b-a) for a,b in zip(yy[:-1],yy[1:],strict=True)]
        speed=[a+b for a,b in zip(product(dx,dx),product(dy,dy),strict=True)]
        curv=curvature_numerator(np.array(C,dtype=float))
        # Store interval de Casteljau rows. Squared speed, numerator and positions
        # are exact rational polynomials before transfer to Arb.
        def divide(v):return many_splits(list(map(interval,v)),depth)
        sx,sy,vel,turn=map(divide,(xx,yy,speed,curv))
        self.cap=[];self.total=arb(0);end=[self.total]
        for x,y,v,c in zip(sx,sy,vel,turn,strict=True):
            chord=((x[-1]-x[0])**2+(y[-1]-y[0])**2).sqrt()
            poly=sum(((x[i+1]-x[i])**2+(y[i+1]-y[i])**2).sqrt() for i in range(n))
            self.total+=combine(chord,poly);end.append(self.total)
            ss=v[0]
            for a in v[1:]:ss=combine(ss,a)
            tt=c[0]
            for a in c[1:]:tt=combine(tt,a)
            if not ss>0:raise ArithmeticError('Insufficient Bernstein subdivision to prove positive curve speed')
            self.cap.append(tt/(ss*ss.sqrt()))
        if not self.total>0:raise ArithmeticError('Zero curve length')
        self.low=[lower(v/self.total) for v in end];self.high=[upper(v/self.total) for v in end]
        if any(x>y for x,y in zip(self.low,self.low[1:])) or any(x>y for x,y in zip(self.high,self.high[1:])):
            raise ValueError('Nonmonotone arc bounds')
        self.crossings=[]
        for j,v in enumerate(self.cap):
            if not (v>0 or v<0):self.crossings.append([max(0.,self.low[j]),min(1.,self.high[j+1])])
    def range(self,x,y):
        lo=float(np.nextafter(float(x),-np.inf));hi=float(np.nextafter(float(y),np.inf))
        a=max(0,bisect_left(self.high,lo)-1);b=min(len(self.cap)-1,bisect_right(self.low,hi)-1)
        if a>b:raise ArithmeticError('The arc inverse cover is empty')
        v=self.cap[a]
        for w in self.cap[a+1:b+1]:v=combine(v,w)
        return v


def deboor(knots,control,t):
    n=len(control);k=3;j=min(n-1,max(k,bisect_right(knots,t)-1));D=control[j-k:j+1].copy()
    for a in range(1,k+1):
        for i in range(k,a-1,-1):
            lo=knots[j-k+i];hi=knots[j+1+i-a];b=(t-lo)/(hi-lo)
            D[i]=(1-b)*D[i-1]+b*D[i]
    return D[-1]


def cubic(knots,control,a,b):
    v=[deboor(knots,control,a+(b-a)*j/3) for j in range(4)]
    x=27*v[1]-8*v[0]-v[-1];y=27*v[2]-v[0]-8*v[-1]
    return [v[0],(2*x-y)/18,(2*y-x)/18,v[-1]]


def gate(x,ends):
    if x<=ends[0]:return Q(0)
    if x>=ends[1]:return Q(1)
    b=(x-ends[0])/(ends[1]-ends[0])
    return b**3*(10-15*b+6*b*b)


def compress(states):
    out=[]
    for a,b,k in states:
        if out and out[-1][2]==k and out[-1][1]==a:out[-1]=(out[-1][0],b,k)
        else:out.append((a,b,k))
    return [[float(a),float(b),k,str(a),str(b)] for a,b,k in out]


def audit(curves,W,Qf,knots,sign_scale,ends,depth,subdepth,negative_blend=0.):
    ctx.prec=160
    A=[ArcChart(c,depth) for c in curves]
    knots=[Q(float(t)) for t in knots];W=[Q(float(t)) for t in W];Qf=[Q(float(t)) for t in Qf]
    ends=list(map(lambda x:Q(float(x)),ends));c=interval(Q(float(sign_scale)))
    if min(W+Qf)<0:raise ArithmeticError('A negative field control contradicts the sign definition')
    if min(knots)!=0 or max(knots)!=1:raise ValueError('Expected the normalized curve on its whole unit interval')
    top=sorted(set(knots+[g for g in ends if 0<g<1]));S=[]
    def visit(a,b,w,q,d):
        f0,f1=[m.range(a,b) for m in A]
        prod=f0*f1
        def normalized(v):
            return v/(v*v+c*c).sqrt()
        if b<=ends[0] or prod<=0 or negative_blend>0 and (f0>=0 or f1>=0):
            S.append((a,b,'nonpositive K'));return
        sf=combine(normalized(prod.lower()),normalized(prod.upper()))
        ww=combine(interval(min(w)),interval(max(w)))
        qq=combine(interval(min(q)),interval(max(q)))
        gg=combine(interval(gate(a,ends)),interval(gate(b,ends)))
        if negative_blend>0.:
            limits=[Q(0),Q(float(negative_blend))]
            for fv in (f0,f1):
                # The activation is monotone in the negative curvature. Binary
                # endpoints are widened before exact smoothstep evaluation.
                lo=Q(float(np.nextafter(-upper(fv),-np.inf)));hi=Q(float(np.nextafter(-lower(fv),np.inf)))
                gg*=combine(interval(gate(lo,limits)),interval(gate(hi,limits)))
        z=ww*sf-qq*gg
        if z>=0:S.append((a,b,'nonpositive K'));return
        if prod>0 and z<0:
            if f0>0:S.append((a,b,'positive K with positive meridian shapes'));return
            if f0<0:S.append((a,b,'positive K with negative meridian shapes'));return
        if d>=subdepth:
            S.append((a,b,'undecided positive sign' if f0>0 else 'undecided negative sign' if f0<0 else 'undecided sign'));return
        mid=(a+b)/2;wl,wr=split(w);ql,qr=split(q)
        visit(a,mid,wl,ql,d+1);visit(mid,b,wr,qr,d+1)
    for a,b in zip(top[:-1],top[1:],strict=True):
        w,q=[cubic(knots,k,a,b) for k in (W,Qf)];visit(a,b,w,q,0)
    # The same normalized arclength coordinate is defined independently on the two
    # stored finite curves, whose two exact lengths have separate enclosures.
    return dict(partition=compress(S),length_bounds=[[lower(k.total),upper(k.total)] for k in A],
                meridian_zero_covers=[k.crossings for k in A],status_cells=len(S),dyadic_parameter_depth=depth,
                subdivision_per_radius_span=subdepth)
