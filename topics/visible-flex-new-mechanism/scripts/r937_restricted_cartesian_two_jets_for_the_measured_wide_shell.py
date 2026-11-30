"""Restricted Cartesian two-jet boxes for the accepted R937 annulus and its two retained neighbor displacements."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import J,Jet
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import bend
from r937_directed_two_open_collars_and_frozen_target import T,END,START,TOP,meridian,window,source,interval_jets
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import PORTS,W,ORDERS,controls
from r937_reversible_spatial_neighbor_averages_and_all_six_material_traces import PRODUCT

ZERO=interval(0)
ONE=interval(1)


def envelope(values):
    v=tuple(values)
    if not v:raise ArithmeticError('no actual interval contribution')
    return I(min(x.lo for x in v),max(x.hi for x in v))


def intersection(x,y):
    lo=max(x.lo,y.lo);hi=min(x.hi,y.hi)
    if lo>hi:raise ArithmeticError('two outward enclosures disagree')
    return I(lo,hi)


def de_casteljau(c,x):
    l=[c[0]];r=[c[-1]]
    while len(c)>1:
        c=[a+x*(b-a) for a,b in zip(c[:-1],c[1:],strict=True)]
        l.append(c[0]);r.append(c[-1])
    return l,r[::-1]


def restricted(c,l,r):
    if not 0<=l<=r<=1:raise ArithmeticError('interval outside polynomial cell')
    if l==1:return [c[-1]]*len(c)
    if l:c=de_casteljau(c,l)[1]
    return c if r==1 else de_casteljau(c,(r-l)/(1-l))[0]


def bern_bounds(c,l,r):
    cc=restricted(c,l,r)
    return hull(min(cc),max(cc))


def pow_bounds(c,l,r):
    return bern_bounds(controls(c,len(c)-1),l,r)


def deriv(c,h):
    return [(len(c)-1)*(b-a)/h for a,b in zip(c[:-1],c[1:],strict=True)]


def angular(j,p,q):
    if j==0:return ONE,ZERO,ZERO
    c,s=wave(p,q,abs(j))
    f,df=(s,abs(j)*c) if j<0 else (c,-j*s)
    return f,df,-j*j*f


def join(tables):
    data=tuple(tables)
    if len(data)==1:return data[0]
    return [[envelope(t[i][k] for t in data) for k in range(3)] for i in range(6)]


def segments(a,b,cuts):
    if a==b:return [(a,b)]
    edges=[a]+sorted({x for x in cuts if a<x<b})+[b]
    return zip(edges[:-1],edges[1:],strict=True)


def scalar_rows(u,v,lookup,order):
    left,dl=lookup(u);right,dr=lookup(v)
    h=v-u
    rows=[left,{i:left[i]+h*dl[i]/3 for i in left},
          {i:right[i]-h*dr[i]/3 for i in right},right]
    for k in range(order):
        rows=[{i:(len(rows)-1)*(b[i]-a[i])/h for i in a} for a,b in zip(rows[:-1],rows[1:],strict=True)]
    return rows


class BaseBoxes:
    def __init__(self,world):
        self.base=world.parent.base
        self.cuts=sorted(set(self.base.edges)|{END-(END-T)*r for l,r,*_ in self.base.splines}|
                         {END-(END-T)*l for l,r,*_ in self.base.splines})
        self.splines=[SplineBoxes(s) for s in world.parent.splines]
        self.local=world.direct
        self.point=world.directed

    def cap(self,a,b,p,q):
        patch='return' if a>=T else 'bridge'
        Y=source(patch,(a,b,p,q),(),(),PORTS)
        lo=(END-b)/(END-T);hi=(END-a)/(END-T)
        if patch!='return' or hi<=W or lo>=3*W:return Y
        t,z=interval_jets((a,b,p,q));rho,_,w=meridian(t)
        if lo>=2*W:
            val,v,d=self.base.edge;e=hull(lo-2*W,hi-2*W)
            cap=[val+v*e+d*e.sq()/2,v+d*e,interval(d)]
        else:
            local=[(l,r,c) for l,r,*c in self.base.splines if l<=lo<=hi<=r]
            if not local:raise ArithmeticError('missing restricted terminal primitive cell')
            l,r,c=local[0]
            cap=[bern_bounds(v,(lo-l)/(r-l),(hi-l)/(r-l)) for v in c]
        radius=rho+w.chain(*cap)
        sn,cs=z.sincos()
        sheet=bend(radius*cs,radius*sn,J(TOP),PORTS[1],PORTS[2])
        mix=1-window((w-2*W)/W)
        orig=[Jet([u[k] for u in Y]) for k in range(3)]
        return list(map(list,zip(*[(x+mix*(z-x)).d for x,z in zip(orig,sheet,strict=True)],strict=True)))

    @lru_cache(maxsize=96)
    def coeff(self,a,b):
        i=self.base.slab((a+b)/2);u,v=self.base.edges[i:i+2]
        if not u<=a<=b<=v:raise ArithmeticError('missed old radial polynomial edge')
        x,z=(a-u)/(v-u),(b-u)/(v-u)
        return {key:[envelope(pow_bounds(poly,x,z) for poly in branches) for branches in zip(*pair,strict=True)]
                for key,pair in self.base.polynomials(i).items()}

    def one(self,a,b,p,q):
        Y=self.cap(a,b,p,q)
        waves={j:angular(j,p,q) for j in self.base.harmonics}
        for (j,k),rad in self.coeff(a,b).items():
            for i,(dt,dp) in enumerate(ORDERS):Y[i][k]+=rad[dt]*waves[j][dp]
        for model in self.splines:model.add(Y,a,b,p,q)
        for layer in self.local:local_add(Y,layer,a,b,p,q)
        return Y

    @lru_cache(maxsize=256)
    def field(self,a,b,p,q):
        if not START<=a<=b<=END:raise ValueError('radial coordinate outside the true moving annulus')
        if a==b and p==q:return self.point(a,p%1)
        if p<0 or q>1 or p>q:raise ValueError('split physical angles in a single turn')
        if a==b or p==q:raise ValueError('non-point cells need two positive widths')
        return join(self.one(l,r,p,q) for l,r in segments(a,b,self.cuts))


class SplineBoxes:
    def __init__(self,field):self.f=field

    @lru_cache(maxsize=192)
    def radial(self,a,b,order):
        f=self.f;u=f.coord(a);v=f.coord(b)
        # Round only outwards, to avoid large clock denominators in cubic basis evaluation.
        den=2**66;u=Q((u*den).__floor__(),den);v=Q((v*den).__ceil__(),den)
        if not u<v:raise ArithmeticError('a positive true clock interval lost its width')
        rows=[]
        for x,y in segments(u,v,f.k):
            for w in scalar_rows(x,y,f.radial,order):
                nz=[(i,c) for i,c in w.items() if c]
                rows.append(tuple(tuple(sum((c*f.q[i][j][k] for i,c in nz),Q(0))
                               for k in range(3)) for j in range(f.n)))
        return rows

    @lru_cache(maxsize=192)
    def clock(self,a,b):
        f=self.f;values=[[],[]]
        j0=max(0,bisect_right(f.x,a)-1);j1=min(len(f.bern),bisect_right(f.x,b))
        for j in range(j0,j1):
            l,r=f.x[j:j+2];x=max(a,l);y=min(b,r)
            if x>y:continue
            h=r-l;c=[v/f.mass[-1] for v in f.bern[j]]
            for d in range(2):
                c=deriv(c,h)
                values[d].append(bern_bounds(c,(x-l)/h,(y-l)/h))
        return tuple(envelope(s) for s in values)

    @lru_cache(maxsize=160)
    def period(self,p,q,dp):
        f=self.f
        if f.harm is not None:return [tuple(angular(j,p,q)[dp] for j in f.harm)]
        rows=[]
        for l,r in segments(p,q,(Q(i,f.n) for i in range(1,f.n))):
            rows.extend(tuple(interval(v)/(2*PI if dp==1 else 4*PI.sq() if dp==2 else ONE)
                              for v in row.values()) for row in scalar_rows(l,r,f.azimuth,dp))
        return rows

    def add(self,Y,a,b,p,q):
        f=self.f;l=max(a,f.x[0]);r=min(b,f.x[-1])
        if l>=r:return
        v,acc=self.clock(l,r)
        @lru_cache(None)
        def component(dt,dp):
            rad=self.radial(l,r,dt);ang=self.period(p,q,dp)
            return [envelope(sum((z*s[j][k] for j,z in enumerate(h) if z.lo or z.hi),ZERO)
                             for s in rad for h in ang) for k in range(3)]
        for i,(dt,dp) in enumerate(ORDERS):
            x=component(dt,dp)
            if dt==1:x=[j*v for j in x]
            if dt==2:x=[j*v.sq()+e*acc for j,e in zip(x,component(1,dp),strict=True)]
            for k,s in enumerate(x):
                if l>a or r<b:s=envelope((ZERO,s))
                Y[i][k]+=s


@lru_cache(maxsize=1024)
def local_bounds(lo,hi,o,d):
    # Bernstein expansion after the affine substitution x=lo+(hi-lo)u on the actual support.
    c=[Q(0)]*o+[Q(1),Q(0),Q(-3),Q(0),Q(3),Q(0),Q(-1)]
    for j in range(d):c=[k*x for k,x in enumerate(c) if k]
    shifted=[sum(c[i]*comb(i,k)*lo**(i-k)*(hi-lo)**k for i in range(k,len(c))) for k in range(len(c))]
    return pow_bounds(shifted,Q(0),Q(1))


def local_add(Y,layer,a,b,p,q):
    for (center,angle,h,width),block in zip(layer.centres,layer.q,strict=True):
        if b<=center-h or a>=center+h:continue
        x0=max(Q(-1),(a-center)/h);x1=min(Q(1),(b-center)/h)
        for shift in (-2,-1,0,1,2):
            aa=(2*PI*hull(p-shift,q-shift)-angle)/width
            if aa.hi<=-1 or aa.lo>=1:continue
            y0=max(Q(-1),aa.lo);y1=min(Q(1),aa.hi)
            outer=a<center-h or b>center+h or aa.lo<-1 or aa.hi>1
            for i,(dt,dp) in enumerate(ORDERS):
                v=[ZERO]*3
                for (m,n,f),co in zip(((0,0,1),(1,0,1),(0,1,1),(2,0,Q(1,2)),
                                        (1,1,1),(0,2,Q(1,2))),block,strict=True):
                    s=(f/(h**dt*width**dp))*local_bounds(x0,x1,m,dt)*local_bounds(y0,y1,n,dp)
                    for k in range(3):v[k]+=s*co[k]
                for k,z in enumerate(v):Y[i][k]+=envelope((z,ZERO)) if outer else z


def power(x,n):
    out=ONE
    for _ in range(n):out*=x
    return out


def quintic(t):
    l=max(Q(0),t.lo);r=min(Q(1),t.hi)
    if l>r:return (ZERO,ZERO,ZERO) if t.hi<0 else (ONE,ZERO,ZERO)
    candidates=[]
    for c in ((0,0,0,10,-15,6),(0,0,30,-60,30),(0,60,-180,120)):
        candidates.append(pow_bounds(tuple(map(Q,c)),l,r))
    for side,flag in ((ZERO,t.lo<0),(ONE,t.hi>1)):
        if flag:candidates=[envelope((c,side if j==0 else ZERO)) for j,c in enumerate(candidates)]
    return candidates


def shifted_angles(p,q):
    n=p.__floor__();v,z=p-n,q-n
    return [(v,z)] if z<=1 else [(v,Q(1)),(Q(0),z-1)]


class AcceptedBoxes:
    def __init__(self,world,exact):
        self.base=BaseBoxes(world);self.exact=exact
        self.terms=[(s,A) for s,A in zip(exact.recs,exact.weights,strict=True) if any(any(v) for v in A)]
        self.cuts=sorted(set(self.base.cuts)|{u for (l,a,b,r,*_),_ in self.terms for u in (l,a,b,r)})
        self.cuts=sorted(set(self.cuts)|{u+sg*h for (lo,_,_,hi,h,*_),_ in self.terms
                                         for u in self.base.cuts for sg in (-1,1) if lo<u+sg*h<hi})

    def raw(self,l,r,p,q):
        base=self.base.field(l,r,p,q);out=[list(x) for x in base]
        for (lo,a,b,hi,h,d,pc,n),matrix in self.terms:
            if l>=hi or r<=lo:continue
            if l<lo or r>hi:raise ArithmeticError('split at the real neighbor window boundary')
            lf=quintic((hull(l,r)-lo)/(a-lo));rf=quintic((hi-hull(l,r))/(hi-b))
            z=lf[0]*rf[0];dz=lf[1]*rf[0]/(a-lo)-lf[0]*rf[1]/(hi-b)
            ddz=lf[2]*rf[0]/(a-lo)**2-2*lf[1]*rf[1]/((a-lo)*(hi-b))+lf[0]*rf[2]/(hi-b)**2
            if n:
                c,s=wave(p-pc,q-pc,1);u=(1+c)/2;v=-s/2
                ang=[power(u,n),n*power(u,n-1)*v,n*(n-1)*power(u,n-2)*v.sq()-n*power(u,n-1)*c/2]
            else:ang=[ONE,ZERO,ZERO]
            win=[z*ang[0],dz*ang[0],z*ang[1],ddz*ang[0],dz*ang[1],z*ang[2]]
            plus=join(self.base.field(l+h,r+h,x,y) for x,y in shifted_angles(p+d,q+d))
            minus=join(self.base.field(l-h,r-h,x,y) for x,y in shifted_angles(p-d,q-d))
            for i,terms in enumerate(PRODUCT):
                for k in range(3):
                    out[i][k]+=sum((c*win[j]*((plus[v][m]+minus[v][m])/2-base[v][m])*matrix[m][k]
                                   for j,v,c in terms for m in range(3) if matrix[m][k]),ZERO)
        return out

    @lru_cache(maxsize=192)
    def field(self,a,b,p,q):
        if not START<=a<b<=END or not 0<=p<q<=1:raise ValueError('invalid moving cell')
        y=join(self.raw(l,r,p,q) for l,r in segments(a,b,self.cuts))
        t=(a+b)/2;v=(p+q)/2;pt=self.exact.directed(t,v)
        dt=hull(a-t,b-t);da=2*PI*hull(p-v,q-v)
        for i,j,k in ((1,3,4),(2,4,5),(0,1,2)):
            y[i]=[intersection(e,c+dt*du+da*dv) for e,c,du,dv in zip(y[i],pt[i],y[j],y[k],strict=True)]
        return y
