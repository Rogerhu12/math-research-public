"""Fit a single rotational reference to different surfaces sharing two hard metrics and a flat cone."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb
from scipy.optimize import linprog
import r938_fit_two_independent_positive_radial_lapses_between_the_hard_shortcuts_and_the_all_phase_cylindrical_lower_bound as compact

base=compact.base
a=base.a
INNER=F(49,50)
OUTER=F(61,50)
AZIMUTH=F(9,10)


def curvature_controls(controls,duration,depth):
    n=len(controls)-1
    one=[n*(v-u)/duration for u,v in zip(controls,controls[1:])]
    two=[(n-1)*(v-u)/duration for u,v in zip(one,one[1:])]
    elevated=[sum((a(F(comb(n-2,j)*comb(2,i-j),comb(n,i)))*two[j]
                   for j in range(max(0,i-2),min(n-2,i)+1)),arb(0)) for i in range(n+1)]
    def halve(x):
        rows=[x]
        while len(rows[-1])>1:
            q=rows[-1];rows.append([(v+w)/2 for v,w in zip(q,q[1:])])
        return [q[0] for q in rows],[q[-1] for q in rows[::-1]]
    def split(p,v,q,dt,n):
        if n:
            l,r=zip(*(halve(x) for x in (p,v,q)))
            return split(*l,dt/2,n-1)+split(*r,dt/2,n-1)
        def whole(x):return min(i.lower() for i in x).union(max(i.upper() for i in x))
        p,v,q=map(whole,(p,v,q))
        return [(dt,p,v,-q/p)]
    return elevated,split(controls,one,two,duration,depth)


class Metric(compact.Clock):
    def __init__(self,edges,c,L,recipe,weights):
        super().__init__(edges,c,L,recipe,weights)
        # Exact rational polar radii fix the middle speed even when its binary display rounds.
        l,s0,s1,h,_=self.ef
        v=(OUTER-INNER)/(s1-s0)
        x0=F(float(self.xl))*F(float(L));x1=F(float(self.xr))*F(float(L))
        w,z=self.extra
        self.ends=[x0,s0+(v-1)*(s0-l)/2+w,s0+(v-1)*(s0-l)/2+w+OUTER-INNER,
                   x1+(v-1)*((s0-l)/2+(s1-s0)+(h-s1)/2)+w+z]
        self.cells=[]
        self.mid_length=float(OUTER-INNER)

    def anchor_jets(self):
        left=[v/a(float(self.L))**j for j,v in enumerate(self.edges.jets(self.xl,0)[1])]
        right=[v/a(float(self.L))**j for j,v in enumerate(self.edges.jets(self.xr,1)[1])]
        return [(left,[a(AZIMUTH*OUTER),-a(AZIMUTH),arb(0)]),
                ([a(AZIMUTH*INNER),-a(AZIMUTH),arb(0)],right)]

    def radius(self,s):
        s=np.asarray(s)
        z=self.length(s)
        rho=float(OUTER)-(s-self.c.s0)*self.c.v
        ans=float(AZIMUTH)*rho
        for j,(left,right) in enumerate(((self.a,self.b),(self.d,self.e))):
            mask=(z>=left)&(z<=right)
            coeff=self.segments[j]['coeff']
            ans[mask]=base.values(np.clip((z[mask]-left)/(right-left),0,1),len(coeff)-1)@coeff
        for side,mask in ((0,z<self.a),(1,z>self.e)):
            ans[mask]=[float(self.edges.jets(float(v/self.L),side)[1][0].mid()) for v in s[mask]]
        return ans

    def solve(self,s,worlds,n,kmax,depth):
        # Each frozen-lapse Schur range is necessary and sufficient at the sampled sites.
        # A single positive polynomial is constrained against *all* time slices simultaneously.
        stations=s[:,0];rate=self.lapse(stations)[:,None];z=self.length(stations)
        coeffs=[]
        for w in worlds:
            t=w[1]/rate[...,None];u=w[2]
            coeffs.append((np.sum(t*t,axis=-1),np.sum(t*u,axis=-1)**2,np.sum(u*u,axis=-1)))
        data=np.stack(coeffs)
        ix=np.r_[0:3,n-2:n+1];free=np.arange(3,n-2)
        A=base.elevated_second(n)
        high=[];self.segments=[];self.cells=[]
        for j,(first,last) in enumerate(self.anchor_jets()):
            initial=self.ends[2*j];final=self.ends[2*j+1];duration=a(final-initial)
            lo,hi=float(initial),float(final);select=(z>=lo)&(z<=hi)
            pev=base.values(np.clip((z[select]-lo)/(hi-lo),0,1),n)
            fixed=base.end_controls(first,n,duration,False)+base.end_controls(last,n,duration,True)[::-1]
            b=np.zeros(n+1);b[ix]=[float(v.mid()) for v in fixed]
            cur=A/float(final-initial)**2
            con=np.vstack((cur-kmax*np.eye(n+1),-cur-kmax*np.eye(n+1)))
            eq=np.vstack((con[:,free],pev[:,free],-pev[:,free]))
            radial=np.take(data[:,:,select,:],0,axis=1)
            mix=data[:,1,select,:];tangent=data[:,2,select,:]
            def trial(M):
                m=1/M
                if not (np.all(radial>m+1e-12) and np.all(radial<M-1e-12)):return None
                upper=((tangent-mix/(radial-m))/m).min(axis=(0,2))
                lower=((tangent+mix/(M-radial))/M).max(axis=(0,2))
                if np.any(upper<lower):return None
                rhs=np.r_[-con@b-.00002,np.sqrt(upper)-pev@b,-np.sqrt(lower)+pev@b]
                sol=linprog(np.zeros(len(free)),A_ub=eq,b_ub=rhs,bounds=[(.18,1.95)]*len(free),method='highs')
                return sol.x if sol.success else None
            low=1.;top=2.;x=trial(top)
            while x is None and top<16384:
                top*=2;x=trial(top)
            if x is None:return dict(gauss=False,leg=j,issue='No clamped positive curvature-bounded fit in the searched stretch box')
            for _ in range(16):
                mid=(low+top)/2
                y=trial(mid)
                if y is None:low=mid
                else:top=mid;x=y
            b[free]=x
            real=fixed[:3]+[a(float(y)) for y in x]+fixed[3:]
            elev,cells=curvature_controls(real,duration,depth)
            margin=min((a(float(kmax))*p-abs(q)).lower() for p,q in zip(real,elev))
            if margin<=0 or any(p<=0 for p in real):
                return dict(gauss=False,leg=j,issue='Directed Bernstein verification failed',margin=str(margin))
            self.segments.append(dict(coeff=b,upper_stretch=top,margin=str(margin),true_free=x.tolist()))
            self.cells.append(cells);high.append(top)
        outside=self.edges.outside(self.xl,self.xr,kmax)
        return dict(gauss=bool(outside[0][1] and outside[1]),outside=outside,degree=n,clock=list(self.weights),
               curvature_margins=[g['margin'] for g in self.segments],common_stretch_bound_by_leg=high,
               free_radius_controls=[g['true_free'] for g in self.segments],central_slope='-9/10',
               physical_total=str(F(float(self.L))+self.ends[-1]-F(float(self.xr))*F(float(self.L))))

    def mean_test(self,e,c,hard_mean,r,n=128):
        # The signed geodesic-curvature integral of the generator equals -integral cos(theta) dt.
        # Angular tangent angle arctan(theta'/sin(theta)) has zero period increment.
        B=(1/a(float(r))).upper()
        er,cr=arb(e),arb(c)
        z=arb(0)
        for i in range(n):
            t=(2*arb.pi()*i/n).lower().union((2*arb.pi()*(i+1)/n).upper())
            z-=(cr+er*(2*t).cos()).cos()/n
        p0=self.edges.jets(self.xl,0)[1][0];p1=self.edges.jets(self.xr,1)[1][0]
        shoulder=(B*abs(p0-1)).upper()
        top=a(float(self.edges.S))*a(float(self.edges.cut)).sin()
        delta=(B*abs(p1-top)).upper()
        return dict(cone_mean=str(z),legs=[base.flux(self.cells[0],-1+(-shoulder).union(shoulder),z,B),
                base.flux(self.cells[1],z,hard_mean+(-delta).union(delta),B)])
