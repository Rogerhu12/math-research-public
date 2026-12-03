"""Directed whole-angle, whole-time Gram budget for one frozen potential.

The angle reduction uses only even pi-periodic scalar cosines and the actual
broadened waist. Every proof operation on real numbers uses Arb or integers
and Fractions. No FFT, sampled-frame estimate or floating comparison is
used to pass the bound. Radial and angular refinements retain one definition.
"""
from fractions import Fraction as Q
import numpy as np
from flint import arb, arb_mat, ctx


def aq(x):
    x=Q(x);return arb(x.numerator)/x.denominator


def asq(x):
    return Q.from_float(float(x))


def joined(a,b):
    return arb(a).union(arb(b))


def cap1(x):
    return arb(0).max(arb(1).min(x))


def encoded_upper(v):
    b=v.upper()
    if not b.is_finite():return dict(finite=False,display_upper=None,raw=str(b))
    m,r,e=b.mid_rad_10exp(38)
    return dict(numerator=str(int(m)+int(r)),power_of_ten=int(e),
                display_upper=float(np.nextafter(float(b),np.inf)))


def poly_add(x,y):
    return [(x[i] if i<len(x) else 0)+(y[i] if i<len(y) else 0) for i in range(max(len(x),len(y)))]


def poly_mul(x,y):
    z=[Q(0)]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z


def at(x,u):
    total=0
    for c in reversed(x):total=c+u*total
    return total


class ExactMeridian:
    # Rebuild the continuous mathematical law, including all three internal
    # joins. T,peak are the exact binary data. The stated geometric b is 21/100.
    def __init__(self,T,peak):
        self.T=asq(T);self.peak=asq(peak)
        self.edges=[Q(0),Q(9,200),Q(9,100),Q(91,100),Q(1)]
        self.ds=np.diff(np.asarray(self.edges,dtype=object)).tolist()
        S=[Q(s) for s in (0,0,0,0,35,-84,70,-20)]
        om=poly_add([Q(1)],[-s for s in S])
        law=[[Q(0),Q(0),Q(1,4)],
             poly_add(poly_mul(om,[Q(1,4),Q(1,2),Q(1,4)]),S),[Q(1)],om]
        self.prims=[[Q(0),*[a/(i+1) for i,a in enumerate(f)]] for f in law]
        self.sums=[Q(0)]
        for f,dx in zip(self.prims,self.ds,strict=True):self.sums.append(self.sums[-1]+dx*at(f,Q(1)))
        self.unit=self.sums[-1]
        self.joins=[self.T*e for e in self.edges]

    def vdd(self,t0,t1):
        mid=(t0+t1)/2;i=next(i for i in range(4) if self.joins[i]<=mid<=self.joins[i+1])
        if not self.joins[i]<=t0<t1<=self.joins[i+1]:raise ValueError("A meridian interval straddles a join")
        delta=self.ds[i];h=self.T*delta
        ya=(t0-self.joins[i])/h;yb=(t1-self.joins[i])/h
        y=joined(aq(ya),aq(yb));one=arb(1)
        def angle(z):
            return self.peak*(self.sums[i]+delta*at(self.prims[i],z))/self.unit
        # The cumulative law is monotone on each piece.
        A=joined(aq(angle(ya)),aq(angle(yb)))
        S=lambda z:z**4*(35+z*(-84+z*(70-20*z)))
        Sbox=joined(aq(S(ya)),aq(S(yb)))
        if i==0:law=(y/2)**2;g=arb(0);gt=arb(0)
        elif i==1:
            law=(one-Sbox)*((one+y)/2)**2+Sbox;g=Sbox
            gt=140*y**3*(one-y)**3/aq(h)
        elif i==2:law=one;g=one;gt=arb(0)
        else:law=one-Sbox;g=one;gt=arb(0)
        At=aq(self.peak/(self.unit*self.T))*law
        b=arb(21)/100
        v=b*((one-g)*A+g*A.sin())
        second=b*((one-g+g*A.cos())*At+gt*(A.sin()-A))
        return v.nonnegative_part(),second


class Waist:
    # The cumulative integrals of exp[-1/(1-z²)] are enclosed by oriented
    # monotone endpoint sums, including the limiting zero at z=1.
    def __init__(self,count):
        self.count=count
        lo=[arb(0)];hi=[arb(0)]
        vv=[]
        for i in range(count):
            z=arb(i)/count;vv.append((-1/(1-z*z)).exp())
        vv.append(arb(0))
        for i in range(count):
            lo.append(lo[-1]+vv[i+1]/count)
            hi.append(hi[-1]+vv[i]/count)
        self.lo=lo;self.hi=hi;self.mass=joined(lo[-1],hi[-1])
        self.b=arb(21)/100;self.hi_k=arb(100)/31
        self.switch=(1-self.b)*arb.pi()/(2*(self.hi_k-self.b))

    def cumul(self,x):
        # Floating midpoint proposes indices only. The following comparisons
        # certify the chosen dyadic bracket, or enlarge it to the whole table.
        N=self.count
        if x>=1:return self.mass
        if x<=0:return arb(0)
        x=cap1(x)
        j=max(0,min(N-1,int(float(x.mid())*N)))
        l=max(0,j-1);r=min(N,j+2)
        if not x>=arb(l)/N:l=0
        if not x<=arb(r)/N:r=N
        return joined(self.lo[l],self.hi[r])

    def value(self,u):
        z=(u-self.switch)/(arb(15)/100)
        if z>=1:return self.b
        if z<=-1:return self.hi_k
        if z>=0:q=self.cumul(z)
        elif z<=0:q=-self.cumul(-z)
        else:
            e=self.cumul(abs(z));q=joined(-e,e)
        return self.b+(self.hi_k-self.b)*(arb(1)/2-q/(2*self.mass))


def radial_cells(definition,parts,meridian=None):
    t=[asq(a) for a in definition["t"]]
    mer=ExactMeridian(*definition["controls"]) if meridian is None else meridian
    if t[0]!=0 or t[-1]>mer.T:raise ValueError("Different terminal time")
    cuts=set()
    for a,b in zip(t[:-1],t[1:],strict=True):
        cuts.update(a+(b-a)*i/parts for i in range(parts))
    cuts.add(t[-1]);cuts.update(x for x in mer.joins if 0<x<t[-1]);cuts=sorted(cuts)
    j=0;p0=arb(1);ans=[]
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        while j+1<len(t)-1 and a>=t[j+1]:j+=1
        h=aq(b-a);v,pp=mer.vdd(a,b);inc=h*v
        # int v over a partial interval lies between 0 and h sup v.
        p=p0+joined(arb(0),inc);p0+=inc
        if not p>0:raise ArithmeticError("Positive intrinsic radius is unresolved")
        dt=t[j+1]-t[j]
        z=joined(aq((a-t[j])/dt),aq((b-t[j])/dt))
        ans.append((j,z,aq(dt),h,p,v,pp))
    return ans


def time_polynomial_matrix(definition):
    # Construct all time differences in coefficient space BEFORE taking any
    # angular ranges, so DQ is not estimated by two independent angle boxes.
    F=definition["F"];Qdot=definition["Q"];t=definition["t"]
    cols=[]
    for j in range(len(t)-1):
        h=aq(asq(t[j+1])-asq(t[j]))
        a=[arb(float(x)) for x in F[j]]
        b=[h*arb(float(x)) for x in Qdot[j]]
        c=[arb(float(y))-x for y,x in zip(F[j+1],a,strict=True)]
        d=[h*arb(float(x)) for x in Qdot[j+1]]
        power=[a,b,[3*u-2*v-w for u,v,w in zip(c,b,d,strict=True)],
                   [-2*u+v+w for u,v,w in zip(c,b,d,strict=True)]]
        if "bubble_coefficients" in definition:
            # z²(1-z)² times a dyadic polynomial. Construct all three
            # shifted columns before angular enclosure; value and slope at
            # each native endpoint are unchanged in exact arithmetic.
            extra=definition["bubble_coefficients"][j]
            power.extend([[arb(0) for _ in a] for _ in range(len(extra))])
            for i,row in enumerate(extra,2):
                for k,x in enumerate(row):
                    val=arb(float(x))
                    power[i][k]+=val;power[i+1][k]-=2*val;power[i+2][k]+=val
        cols.extend(power)
    return arb_mat([list(r) for r in zip(*cols,strict=True)])


def certify(definition,angles_per_quarter=160,parts_per_cell=8,density_panels=2048,bits=120,on_block=None,*,meridian=None,signed_history=False):
    """Enclose every t,u in this frozen definition, retaining a rational upper.

    Spatial first-order boxes and radial product ranges converge under joint
    refinement. A large upper is inconclusive. The directed outcome is distinct
    from the signed six-jet reconstruction and its convergence at sampled labels.
    """
    if angles_per_quarter<8 or parts_per_cell<1 or density_panels<32 or bits<80:
        raise ValueError("Insufficient positive proof input dimensions")
    if not np.array_equal(definition["waist_parameters"],[.31,.21,.15,.01]):
        raise ValueError("Different exact waist")
    if np.any(definition["F"][0]!=0) or np.any(definition["Q"][0]!=0):
        raise ValueError("Missing true clamped initial potential")
    previous=ctx.prec;ctx.prec=bits
    try:
        time=radial_cells(definition,parts_per_cell,meridian)
        matrix=time_polynomial_matrix(definition)
        width=matrix.ncols()//(len(definition["t"])-1)
        k=[int(x) for x in definition["mode"]]
        if k!=list(range(0,k[-1]+1,2)):raise ValueError("The material symmetry differs")
        waist=Waist(density_panels)
        A=angles_per_quarter;delta=arb.pi()/(2*A)
        max_density=arb(0);max_d=arb(0);max_absolute_d=arb(0);completed=0
        signed_fallback_cells=0
        native_max=[arb(0) for _ in range(len(definition["t"])-1)]
        for first in range(0,A,24):
            nr=min(24,A-first)
            edges=[delta*i for i in range(first,first+nr+1)]
            box=[joined(u,v) for u,v in zip(edges[:-1],edges[1:],strict=True)]
            kappa=[joined(waist.value(u),waist.value(v)) for u,v in zip(edges[:-1],edges[1:],strict=True)]
            # kappa is nonincreasing over this entire quarter-circle. Rows
            # exactly cover every angle. Matrix products are directed Arb dots.
            cs=[[((u*n).cos() if n else arb(1)) for n in k] for u in box]
            sn=[[-n*(u*n).sin() for n in k] for u in box]
            cc=[[-n*n*x for n,x in zip(k,row,strict=True)] for row in cs]
            mats=[arb_mat(rows)*matrix for rows in (cs,sn,cc)]
            table_rows=[m.entries() for m in mats]
            for r in range(nr):
                table=[m[r*matrix.ncols():(r+1)*matrix.ncols()] for m in table_rows]
                Huu=arb(0);J=arb(0);slope=arb(0);budget=arb(0)
                Iw=arb(0);IIw=arb(0);abs_I=arb(0);turn_II=arb(0)
                turn_I=arb(0);double_turn_I=arb(0)
                for j,z,dt,h,p,v,pp in time:
                    col=width*j
                    if width==4:
                        vals=[a[col]+z*(a[col+1]+z*(a[col+2]+z*a[col+3])) for a in table]
                        a=table[0];Ft=(a[col+1]+z*(2*a[col+2]+z*3*a[col+3]))/dt
                    else:
                        vals=[at(a[col:col+width],z) for a in table]
                        a=table[0];Ft=at([i*a[col+i] for i in range(1,width)],z)/dt
                    incH=h*vals[2]/(p*p);incJ=h*v*Ft/p
                    L=kappa[r]+Huu+joined(arb(0),incH)+J+joined(arb(0),incJ)
                    w=L*Ft/p-vals[1]**2/p**3+pp
                    ww=abs(w).upper()
                    # Every intermediate time is bounded by the right endpoint
                    # of the increasing absolute convolution in this subcell.
                    budget+=h*slope+h*h*ww/2;slope+=h*ww
                    absolute_d=(budget/p.lower()).upper()
                    max_absolute_d=max_absolute_d.max(absolute_d)
                    cell_d=absolute_d
                    if signed_history:
                        # At a fixed true u, I'=w, II'=I, (N x T)=e,
                        # e_t=mN and |N_t|=hypot(m,n). Integration by parts
                        # twice controls Delta by |II| + int|II m| +
                        # int(t-s)|I N_t|. Include the one-primitive bound too.
                        part=joined(arb(0),h)
                        Ibox=Iw+part*w
                        IIbox=IIw+part*Iw+joined(arb(0),h*h/2)*w
                        m=vals[1]/(p*p);n=Ft/p
                        # m,n are signed intervals. Square their nonnegative
                        # upper magnitudes; using an interval square that
                        # straddles zero as a sqrt argument may return nan.
                        mu=abs(m).upper();nu=abs(n).upper()
                        angular_turn=(mu*mu+nu*nu).sqrt()
                        if not angular_turn.is_finite():angular_turn=mu+nu
                        velocity=abs(Ibox).upper()*angular_turn.upper()
                        double_turn_I+=h*turn_I+h*h*velocity/2
                        turn_I+=h*velocity
                        abs_I+=h*abs(Ibox).upper()
                        turn_II+=h*abs(IIbox).upper()*abs(m).upper()
                        two=abs(IIbox).upper()+turn_II+double_turn_I
                        one=abs_I+double_turn_I
                        improved=one.min(two)/p.lower()
                        if improved.is_finite():
                            cell_d=absolute_d.min(improved).upper()
                        else:
                            signed_fallback_cells+=1
                        IIw+=h*Iw+h*h*w/2
                        Iw+=h*w
                    max_d=max_d.max(cell_d);native_max[j]=native_max[j].max(cell_d)
                    max_density=max_density.max(ww)
                    Huu+=incH;J+=incJ
                completed+=1
            if on_block is not None:on_block(completed,encoded_upper(max_d))
        gram=2*max_d+max_d**2
        through=[];prior=arb(0)
        for i,value in enumerate(native_max,1):
            prior=prior.max(value);peak=2*prior+prior**2
            through.append(dict(index=i,t=float(definition["t"][i]),operator_upper=encoded_upper(peak),
                                prefix_pass=bool(peak<=arb(1)/10**6)))
        return dict(whole_periodic_time_angle=True,angles_per_quarter=A,temporal_boxes=len(time),
            density_monotone_panels=density_panels,arb_bits=bits,all_density_upper=encoded_upper(max_density),
            native_prefixes=through,d_upper=encoded_upper(max_d),signed_history_integration=bool(signed_history),
            original_absolute_d_upper=encoded_upper(max_absolute_d),signed_fallback_cells=signed_fallback_cells,whole_relative_Gram_operator_upper=encoded_upper(gram),
            whole_strip_Gram_at_most_1e_6=bool(gram<=arb(1)/10**6),
            immersion_by_this_budget=bool(max_d<1),embedding_certified=False,
            whole_surface_reach_certified=False)
    finally:ctx.prec=previous
