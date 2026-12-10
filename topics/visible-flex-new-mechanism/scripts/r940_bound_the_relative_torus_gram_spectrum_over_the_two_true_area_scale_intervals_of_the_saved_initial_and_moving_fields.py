"""Area-scale sensitivity of the measured coframes, using the certified slab area intervals."""
import json
from pathlib import Path
import numpy as np
from flint import arb
from actual_integrable_bent_cylinder_torus_step import digest, designs, support_table, apply
from selected_embedded_reference import mix, DEN as WORLD_DEN, time_row, rational_jets


class PhysicalScales:
    def __init__(self,root,B):
        self.B=B
        self.area=np.load(root/'initial_full_step_raw_area_slabs_for_the_same_332_physical_segments.npz')
        identity=json.loads((root/'identity_and_endpoint_areas_of_the_certified_full_step_raw_world.json').read_text())
        if (identity['successor_identity']['changed']!=digest(B.K) or
            identity['own_endpoints']['physical_s0']!=B.proof['physical_s0'] or
            not np.array_equal(self.area['time'],B.ts)):
            raise ArithmeticError('different area scale integral')
        self.s0=[arb(v) for v in B.proof['physical_s0']]
        self.cache={}

    def ratio(self,t):
        if t not in self.cache:
            B=self.B;maps=B.g['maps'];j,row=time_row(maps['knots'],t)
            b=row@(maps['centers'][j:j+2]/int(maps['denominator']))
            X=rational_jets(B.area_basis.jets(mix(B.ts,t,B.K)/WORLD_DEN),b)
            nominal=np.sqrt(B.g['astar']/np.linalg.norm(np.cross(X[:,1],X[:,2]),axis=1).mean())
            if t==0:
                lo,hi=self.s0
            else:
                k=int(np.clip(np.searchsorted(B.ts,t,side='right')-1,0,len(B.ts)-2))
                lo=self.s0[0]*int(self.area['lower'][k])/2**32
                hi=self.s0[1]*int(self.area['upper'][k])/2**32
                if t==1:
                    # The endpoint enclosure includes the same true scale by its independent evaluation.
                    z=[arb(x) for x in B.proof['relative_scales']]
                    lo=max(lo.lower(),(self.s0[0]*z[0]).lower())
                    hi=min(hi.upper(),(self.s0[1]*z[1]).upper())
            low=float(np.nextafter(float((lo/arb(nominal)).lower()),-np.inf))
            high=float(np.nextafter(float((hi/arb(nominal)).upper()),np.inf))
            if not (0<low<=high):raise ArithmeticError(('invalid normalization scale window',t,low,high))
            self.cache[t]=(low,high)
        return self.cache[t]


def gram(x):return x@x.swapaxes(-1,-2)


def extremes(G,H):
    # Generalized eigenvalues of symmetric 2x2 pairs. H must be positive.
    L=np.linalg.inv(np.linalg.cholesky(H))
    Q=L@G@L.swapaxes(-1,-2);Q=(Q+Q.swapaxes(-1,-2))*.5
    tr=(Q[:,0,0]+Q[:,1,1])*.5
    rad=np.hypot((Q[:,0,0]-Q[:,1,1])*.5,Q[:,0,1])
    return tr-rad,tr+rad


def intervals(raw,added,pair):
    a,b=pair
    begin=a*raw+added;end=b*raw+added
    A=gram(begin);B=gram(end)
    # Gram'(a) is the minimum Loewner derivative, since its derivative is 2 Gram(raw).
    derivative=begin@raw.swapaxes(-1,-2)
    derivative+=derivative.swapaxes(-1,-2).copy()
    lo=np.linalg.eigvalsh(derivative)[:,0]
    tol=3e-12*(1.+np.linalg.norm(derivative,axis=(1,2)))
    monotone=lo>tol
    # For nonmonotone directions, Gram((1-y)a+yb) is the chord minus
    # y(1-y)(b-a)^2 Gram(raw); 0<=y(1-y)<=1/4.
    penalty=((b-a)**2/4)*gram(raw)
    return A,B,penalty,monotone


def window_peak(initial,moving):
    a,b,p,ma=initial;c,d,r,mt=moving
    lower=1-extremes(c,b)[0];upper=extremes(d,a)[1]-1
    other=~(ma&mt)
    if np.any(other):
        q=np.flatnonzero(other)
        lower[q]=-np.inf;upper[q]=-np.inf
        for end in (c[q],d[q]):
            for start in (a[q],b[q]):
                lower[q]=np.maximum(lower[q],1-extremes(end-r[q],start)[0])
                upper[q]=np.maximum(upper[q],extremes(end,start-p[q])[1]-1)
    return np.column_stack((lower,upper)),int(other.sum())


def additive_disk(B,t,q):
    empty=np.zeros((len(q),6,3))
    return apply(empty,designs(B.patches,t,support_table(B.patches,q)),B.c)

def directed_point_window(raw0,add0,range0,raw,added,ranges,guess):
    """An Arb certificate conditional on the displayed binary coframe coefficients."""
    def jet(A,B,x):
        return [[arb(float(B[i,j]))+x*arb(float(A[i,j])) for j in range(3)] for i in range(2)]
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def cov(x):return [dot(x[0],x[0]),dot(x[0],x[1]),dot(x[1],x[1])]
    def psd(x):return x[0]>=0 and x[2]>=0 and x[0]*x[2]-x[1]*x[1]>=0
    def bracket(A,B,pair):
        a,b=map(lambda v:arb(float(v)),pair)
        V=jet(A,B,a);X=jet(A,np.zeros_like(A),arb(1))
        derivative=[2*dot(V[0],X[0]),dot(V[0],X[1])+dot(V[1],X[0]),2*dot(V[1],X[1])]
        ends=[cov(V),cov(jet(A,B,b))]
        if psd(derivative):return [ends[0]],[ends[1]],True
        correction=[(b-a)**2*y/4 for y in cov(X)]
        return [[v-w for v,w in zip(e,correction)] for e in ends],ends,False
    Al,Au,ia=bracket(raw0,add0,range0);Bl,Bu,ib=bracket(raw,added,ranges)
    for k in (44,40,36,32,27,22):
        e=arb(float(guess))+arb(1)/2**k
        upper=all(psd([(1+e)*x-y for x,y in zip(a,b)]) for a in Al for b in Bu)
        lower=e>=1 or all(psd([y-(1-e)*x for x,y in zip(a,b)]) for a in Au for b in Bl)
        if lower and upper:return dict(bound=str(e.upper()),monotone=[ia,ib],rounding_slack_power=k)
    return dict(bound=None,monotone=[ia,ib],rounding_slack_power=None)


def directed_defect_witness(raw0,add0,interval0,raw,added,interval,sign):
    """A lower defect bound for every pair of scales, for the supplied binary coframes."""
    original=raw0+add0
    present=raw+added
    inv=np.linalg.inv(np.linalg.cholesky(original@original.T))
    M=inv@present
    _,V=np.linalg.eigh(M@M.T)
    direction=inv.T@V[:,sign]
    v=[arb(float(x)) for x in direction]
    def extrema(R,D,pair):
        z=[sum(v[i]*arb(float(R[i,j])) for i in range(2)) for j in range(3)]
        h=[sum(v[i]*arb(float(D[i,j])) for i in range(2)) for j in range(3)]
        a,b=[arb(float(x)) for x in pair]
        def value(s):return sum((s*x+y)**2 for x,y in zip(z,h))
        u,w=value(a),value(b)
        hi=max(u.upper(),w.upper())
        alpha=sum(x*x for x in z)
        beta=sum(x*y for x,y in zip(z,h))
        if alpha>0:
            bottom=-beta/alpha
            if bottom<a:lo=u
            elif bottom>b:lo=w
            else:lo=sum(y*y for y in h)-beta**2/alpha
        else:
            # Independent componentwise lower bounds also cover an exactly constant ray.
            lo=arb(0)
            for x,y in zip(z,h):
                x0=a*x+y;x1=b*x+y
                if x0>0 and x1>0:lo+=min(x0.lower(),x1.lower())**2
                elif x0<0 and x1<0:lo+=max(x0.upper(),x1.upper())**2
        return max(arb(0),lo.lower()),hi
    denominator=extrema(raw0,add0,interval0)
    numerator=extrema(raw,added,interval)
    if denominator[0]<=0:raise ArithmeticError('uncertified witness denominator')
    defect=1-numerator[1]/denominator[0] if sign==0 else numerator[0]/denominator[1]-1
    return dict(sign=sign,lower=str(defect.lower()),direction=direction.tolist())
