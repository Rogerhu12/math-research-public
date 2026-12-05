"""Directed tests against every radial metric, including endpoints free on both whole hard circles."""
from fractions import Fraction as Q
from math import comb

import numpy as np
from flint import arb
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist

import r938_test_both_true_conormals_at_every_registered_early_wide_rim_mark_with_a_penalized_annular_distance as ends
import r938_bend_rigid_horizontal_sections_by_an_integrated_rational_heading_and_fit_the_actual_vertical_metric_factor as beam

a, norm, dot = ends.a, ends.norm, ends.dot


def midpoint(x):
    return np.array([float(v.mid()) for v in x])


def distance(x, y):
    return norm([u-v for u,v in zip(x,y)])


def rim_cells(native, ring, count):
    rows, u2, t1 = ends.lower_rims(native,ring,count)
    half=arb.pi()/count
    out=[]
    for row in rows:
        X,T,speed,tsize,conormal_size=row
        error=(half*speed+half**2*u2/2).upper()
        tilt=arb.pi().upper()
        if half*u2<speed:
            v=((t1*half+tsize*half*u2/speed)/conormal_size).upper()
            if v<1:tilt=v.asin().upper()
        out.append((X,T,error,tilt))
    return out


def polar_cells(count, cap, shift, pose, section):
    rr,dd=section.strict_rigid()
    R=[[a(v) for v in row] for row in rr]
    move=[a(v) for v in dd]
    def rotate(x):
        return [dot(row,x) for row in R]
    def position(x):
        return [v+d for v,d in zip(rotate(x),move)]
    half=arb.pi()/count
    rows=[]
    for j in range(count):
        x,t,e,alpha=ends.cap_enclosure(2*arb.pi()*j/count,half,cap,shift,pose)
        rows.append((position(x),[-v for v in rotate(t)],e.upper(),alpha.upper()))
    yaw=a(float(pose[0]));c,s=yaw.cos(),yaw.sin()
    sx,sy,sz=[a(float(v)) for v in shift]
    pole=position([c*sx-s*sy+a(float(pose[1])),s*sx+c*sy+a(float(pose[2])),
                   a(float(cap[1]))+sz+a(float(pose[3]))])
    return rows,(pole[2]/5).lower()


def lower_leg(p, cells, r, budget):
    d=[max(arb(0),(distance(p,x)-e).lower()) for x,t,e,alpha in cells]
    ids=np.argsort([float(z.mid()) for z in d])[:budget]
    base=min(d)
    for j in ids:
        x,t,err,tilt=cells[j]
        delta=[v-z for v,z in zip(p,x)]
        v=midpoint(delta)
        if np.linalg.norm(v)<1e-10:continue
        v/=np.linalg.norm(v)
        t0=midpoint(t)
        for weight in (0.,.16,.37,.64,1.08,1.7):
            proposal=v-weight*t0
            if np.linalg.norm(proposal)<1e-10:continue
            w=ends.unit([a(float(z)) for z in proposal])
            theta=max(arb(0),(ends.angle(w,t)-tilt).lower())
            # The loss must use the lower bound on the chord, independent of
            # every previously computed turn correction at this rim cell.
            chord=max(arb(0),(distance(p,x)-err).lower())
            charge=ends.loss(theta,chord,(1/r).upper())
            d[j]=max(d[j],(dot(w,delta)-err+charge).lower())
    return base,min(d)


def certificate(point, chain, rims, r, eps, budget):
    def nearest(z,rows):
        i=min(range(len(rows)),key=lambda j:float(distance(z,rows[j][0]).mid()))
        return i,rows[i][0]
    j,x=nearest(chain[0],rims[0]);k,y=nearest(chain[-1],rims[1])
    actual=[x,*chain[1:-1],y]
    chords=[distance(v,w).upper() for v,w in zip(actual,actual[1:])]
    def length(delta):
        U=arb(0)
        for i,d in enumerate(chords):
            d=d+delta*(int(i>0)+int(i+1<len(chords)))
            if not d<2*r:return None
            U+=2*r*(d/(2*r)).asin()
        return U.upper()
    L=length(arb(0))
    if L is None:
        return dict(finite_chain=False,reach_lower=str(r),edges=[str(d) for d in chords])
    legs=[lower_leg(point,g,r,budget) for g in rims]
    chord=sum((w[0] for w in legs),arb(0)).lower()
    charged=sum((w[1] for w in legs),arb(0)).lower()
    ratio=((1+eps)/(1-eps)).sqrt().upper()
    def margin(delta):
        U=length(delta)
        if U is None:return None
        # Norm and scalar projection are 1-Lipschitz in p. The turning loss
        # has derivative in the length argument between 0 and 2.
        far=max(chord-2*delta,charged-6*delta)
        return (far-ratio*U).lower()
    gap=margin(arb(0))
    lo=Q(0);hi=Q(1,5)
    if gap>0:
        for _ in range(36):
            mid=(lo+hi)/2;g=margin(a(mid))
            if g is not None and g>0:lo=mid
            else:hi=mid
    eps0=max(arb(0),((charged**2-L**2)/(charged**2+L**2)).lower())
    return dict(finite_chain=True,anchor=[str(v) for v in point],true_rim_cells=[j,k],
                original_endpoint_adjustments=[str(distance(chain[0],x).upper()),str(distance(chain[-1],y).upper())],
                chord_lower=[str(v[0]) for v in legs],directed_leg_lower=[str(v[1]) for v in legs],
                reach_lower=str(r),edge_upper=[str(d) for d in chords],chain_upper=str(L),excess_lower=str(gap),
                relative_error_lower=str(eps0),spatial_tolerance=str(lo),strict=bool(gap>0))


def bern(n,t):
    return [comb(n,i)*t**i*(1-t)**(n-i) for i in range(n+1)]


def spline_basis(knots,t):
    # Exact clamped cubic B-spline at a rational parameter, including 1.
    count=len(knots)-4
    if t==1:return [Q(0)]*(count-1)+[Q(1)]
    v=[Q(l<=t<r) for l,r in zip(knots,knots[1:])]
    for d in (1,2,3):
        w=[]
        for i in range(len(v)-1):
            l=knots[i+d]-knots[i];r=knots[i+d+1]-knots[i+1]
            w.append((v[i]*(t-knots[i])/l if l else 0)+(v[i+1]*(knots[i+d+1]-t)/r if r else 0))
        v=w
    return v


class Core:
    """At cardinal angular knots all Bezier controls are rational."""
    def __init__(self,net,intervals,floor,lock,transition):
        self.net=net
        self.N=intervals
        self.floor=Q(float(floor))
        self.edge=Q(float(lock))+Q(float(transition))
        breaks=[Q(i,intervals) for i in range(intervals+1)]
        knots=[Q(0)]*3+breaks+[Q(1)]*3
        self.greville=[bern(7,sum(knots[i+1:i+4])/3) for i in range(len(knots)-4)]
        self.integrals=[[Q(0)]*(len(knots)-4)]
        for l,r in zip(breaks,breaks[1:]):
            vl,vm,vr=[spline_basis(knots,t) for t in (l,(l+r)/2,r)]
            old=self.integrals[-1]
            self.integrals.append([p+(r-l)*(v+4*w+z)/6 for p,v,w,z in zip(old,vl,vm,vr)])
        self.cache={}

    def angular(self,j):
        if j not in self.cache:
            ids=(j+np.arange(-2,3))%len(self.net)
            weights=[Q(v,120) for v in (1,26,66,26,1)]
            c=[[sum(w*Q(float(self.net[i,k,h])) for i,w in zip(ids,weights)) for h in range(3)] for k in range(9)]
            d=[[8*(w-v) for v,w in zip(l,r)] for l,r in zip(c,c[1:])]
            f=[]
            for b in self.greville:
                v=[sum(w*p[h] for w,p in zip(b,d)) for h in range(3)]
                f.append(a(sum(z*z for z in v)+self.floor**2).sqrt())
            self.cache[j]=c,f
        return self.cache[j]

    def point(self,level,j):
        c,speed=self.angular(j)
        t=Q(int(level),self.N)
        S=sum((a(v)*w for v,w in zip(self.integrals[level],speed)),arb(0))
        L=sum((a(v)*w for v,w in zip(self.integrals[-1],speed)),arb(0))
        w=S/L
        if not (w>a(self.edge) and w<1-a(self.edge)):
            raise ValueError('A candidate point is outside the exposed meridian patch')
        b=bern(8,t)
        return [a(sum(v*p[h] for v,p in zip(b,c))) for h in range(3)],str(w)

    def select(self,rims,r,levels):
        net=self.net
        c=sum(w*np.roll(net,-j,axis=0) for j,w in zip((-2,-1,0,1,2),np.array([1,26,66,26,1])/120))
        P=np.array([np.einsum('k,nkd->nd',np.asarray(bern(8,l/self.N)),c) for l in levels])
        df=8*np.einsum('ik,nkd->nid',np.asarray(self.greville,dtype=float),np.diff(c,axis=1))
        speed=np.sqrt((df*df).sum(axis=2)+float(self.floor)**2)
        integrals=np.asarray(self.integrals,dtype=float)
        w=(integrals[levels]@speed.T)/(integrals[-1]@speed.T)[None]
        used=(w>float(self.edge)+1e-6)&(w<1-float(self.edge)-1e-6)
        arrays=[np.array([midpoint(z[0]) for z in rows]) for rows in rims]
        near=[cKDTree(g).query(P)[0] for g in arrays]
        through=np.where(used,near[0]+near[1],-np.inf)
        if not np.isfinite(through).any():return dict(available=False)
        last=float(r.mid());choices=[]
        for first in range(min(3,len(levels))):
            for end in range(max(first+2,len(levels)-3),len(levels)):
                layer=[arrays[0]]+list(P[first:end+1])+[arrays[1]]
                valid=[np.ones(len(arrays[0]),bool)]+list(used[first:end+1])+[np.ones(len(arrays[1]),bool)]
                price=np.zeros(len(layer[0]));previous=[]
                for n,(aa,bb) in enumerate(zip(layer,layer[1:])):
                    d=cdist(aa,bb);e=np.full_like(d,np.inf)
                    keep=(d<2*last)&valid[n][:,None]&valid[n+1][None]
                    e[keep]=2*last*np.arcsin(d[keep]/(2*last))
                    cost=price[:,None]+e;prev=cost.argmin(axis=0)
                    previous.append(prev);price=cost[prev,np.arange(len(bb))]
                j=int(price.argmin())
                if not np.isfinite(price[j]):continue
                path=[j]
                for prev in previous[::-1]:path.append(int(prev[path[-1]]))
                choices.append((float(price[j]),first,end,path[::-1]))
        if not choices:return dict(available=False,anchor_available=True)
        _,first,end,ids=min(choices,key=lambda item:item[0])
        i,j=np.unravel_index(int(np.argmax(through)),through.shape)
        anchor,ac=self.point(levels[i],int(j))
        chain=[rims[0][ids[0]][0]];clock=[]
        for k,ind in zip(range(first,end+1),ids[1:-1]):
            z,el=self.point(levels[k],ind);chain.append(z);clock.append(el)
        chain.append(rims[1][ids[-1]][0])
        return dict(available=True,anchor=anchor,chain=chain,anchor_clock=ac,chain_clocks=clock,
                    anchor_index=[levels[i],int(j)],levels=levels[first:end+1],indices=ids)
