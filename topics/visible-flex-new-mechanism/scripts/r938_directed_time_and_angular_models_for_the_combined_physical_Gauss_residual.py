"""Directed time and angular ingredients for the combined physical Gauss residual.

All proofs of enclosures in this module use rationals and Arb. The smooth
untruncated original waist is used at every angular node; its Fourier tail
bounds the comparison with one existing trigonometric polynomial. The
cutoff is solely for this estimate. It never changes the frozen embedding.
"""
from fractions import Fraction as Q
from math import comb
from flint import arb,arb_poly,arb_series,acb,ctx
import numpy as np
import r938_enclose_the_continuous_curvature_budget_of_one_frozen_Codazzi_potential as base


def ap(x):return base.aq(x)
def ab(x):return abs(x).upper()
def box(x,y):return base.joined(x,y)
def poly(row):return arb_poly(list(row))
def upper(row):return sum((ab(x) for x in row),arb(0)).upper()


def derivative_terms(order):
    # For y=1/(1-z²), d^r exp(-y)/dz^r = exp(-y) P_r(z,y).
    d={(0,0):1};out=[d]
    for _ in range(order):
        new={}
        for (j,k),a in d.items():
            if j:new[j-1,k]=new.get((j-1,k),0)+j*a
            if k:new[j+1,k+1]=new.get((j+1,k+1),0)+2*k*a
            new[j+1,k+2]=new.get((j+1,k+2),0)-2*a
        d={s:a for s,a in new.items() if a};out.append(d)
    return out


def density_bound(terms,x0,x1):
    lo=ap(x0);hi=ap(x1);z=box(lo,hi);ylo=ap(1/(1-x0*x0))
    yhi=ap(1/(1-x1*x1)) if x1<1 else None
    major=arb(0)
    for (j,k),coef in terms.items():
        t=max(x0*0+1/(1-x0*x0),Q(k))
        if x1<1:t=min(t,1/(1-x1*x1))
        a=ap(t);major+=abs(coef)*hi**j*a**k*(-a).exp()
    if yhi is not None:
        y=box(ylo,yhi)
        direct=sum((coef*z**j*y**k for (j,k),coef in terms.items()),arb(0))
        major=major.upper().min(ab(direct)*(-ylo).exp())
    return major.upper()


class ExactDensity:
    def __init__(self,panels,harmonics,orders):
        self.n=panels;self.eps=ap(Q(15,100));self.b=ap(Q(21,100));self.K=ap(Q(100,31))
        self.switch=(1-self.b)*arb.pi()/(2*(self.K-self.b))
        P=derivative_terms(max(4,max(orders)));self.four=[];total={r:arb(0) for r in orders}
        self.sums=[arb(0)];dx=ap(Q(1,panels))
        for i in range(panels):
            a,b=Q(i,panels),Q(i+1,panels)
            for r in orders:total[r]+=dx*density_bound(P[r],a,b)
            cap=density_bound(P[4],a,b);self.four.append(cap)
            self.sums.append(self.sums[-1]+self.integral(ap(a),ap(b),cap))
        self.mass=self.sums[-1]
        if not self.mass>0:raise ArithmeticError("Unresolved true half mass")
        # k=2j cosine coefficient is 2 Delta sin(2js0)/(pi j) times
        # the Fourier transform of the normalized even mollifier.
        self.tails={r:((2*(self.K-self.b)/arb.pi())*(total[r]/self.mass)/
                     (r*(2*self.eps*harmonics)**r)).upper() for r in orders}
        self.tail=min(v.upper() for v in self.tails.values())

    @staticmethod
    def density(x):
        if x==1:return arb(0)
        return (-1/(1-x*x)).exp()

    def integral(self,a,b,cap):
        # Two Gauss-Legendre nodes; signed error ≤ |h|^5 sup|f''''|/4320.
        h=b-a;mid=(a+b)/2;q=h/(2*arb(3).sqrt())
        val=h*(self.density(mid-q)+self.density(mid+q))/2
        err=ab(h)**5*cap/4320
        return val+box(-err,err)

    def partial(self,x):
        if x<=0:return arb(0)
        if x>=1:return self.mass
        # Hold the proposed gridpoint and integrate the small remaining
        # interval; if x straddles a break, enclose using either neighbor.
        i=max(0,min(self.n-1,int(float(x.mid())*self.n)))
        a=ap(Q(i,self.n));b=ap(Q(i+1,self.n))
        if x>=a and x<=b:return self.sums[i]+self.integral(a,x,self.four[i])
        left=max(0,i-1);right=min(self.n,i+2)
        if x>=ap(Q(left,self.n)) and x<=ap(Q(right,self.n)):
            # Only uncertainty in the residual distance is charged. The
            # density is nonnegative and bounded by one.
            return self.sums[i]+box(-ab(x-a),ab(x-a))
        raise ArithmeticError("The proposed physical CDF cell was not enclosed")

    def kappa(self,u):
        z=(u-self.switch)/self.eps
        if z>=1:return self.b
        if z<=-1:return self.K
        if z>=0:c=self.partial(z)
        elif z<=0:c=-self.partial(-z)
        else:c=box(-ab(z),ab(z))
        return self.b+(self.K-self.b)*(arb(1)/2-c/(2*self.mass))


def series_values(mer,idx,point,h,p0,order):
    # Return jets, in the normalized physical variable x, of v,p^(-2),
    # v/p,1/p,p^(-3),p''. Constant 'point' may enclose the entire cell for
    # the uniform Taylor remainder. p0 then encloses p at every such point.
    d=mer.ds[idx];z=arb_series([(point-ap(mer.joins[idx]))/ap(d*mer.T),h/ap(d*mer.T)],prec=order)
    def ratpoly(coeff):
        val=arb_series([arb(0)],prec=order)
        for a in reversed(coeff):val=val*z+ap(a)
        return val
    A=(ratpoly(mer.prims[idx])*ap(d)+ap(mer.sums[idx]))*ap(mer.peak/mer.unit)
    S=z**4*(35+z*(-84+z*(70-20*z)))
    zero=z*0;one=zero+1
    if idx==0:law=(z/2)**2;gate=zero;gt=zero
    elif idx==1:
        gate=S;law=(1-S)*((1+z)/2)**2+S;gt=140*z**3*(1-z)**3/ap(d*mer.T)
    elif idx==2:law=one;gate=one;gt=zero
    else:law=1-S;gate=one;gt=zero
    sine=A.sin();cosine=A.cos();b=ap(Q(21,100))
    v=b*(A+gate*(sine-A))
    pp=b*((1-gate+gate*cosine)*law*ap(mer.peak/(mer.unit*mer.T))+gt*(sine-A))
    ppow=arb_series([p0,*[h*v[j]/(j+1) for j in range(order-1)]],prec=order)
    inv=1/ppow
    return (v,inv**2,v*inv,inv,inv**3,pp)


def profile_boxes(definition,parts,degree):
    mer=base.ExactMeridian(*definition["controls"]);times=[base.asq(t) for t in definition["t"]]
    if not times[-1]<=mer.T or times[0]!=0:raise ValueError("Wrong old negative metric")
    ans=[];p0=arb(1)
    for j,(left,right) in enumerate(zip(times[:-1],times[1:],strict=True)):
        cuts={left+(right-left)*Q(i,parts) for i in range(parts+1)}
        cuts.update(a for a in mer.joins if left<a<right);cuts=sorted(cuts)
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            h=ap(b-a);mid=(a+b)/2;idx=next(k for k in range(4) if mer.joins[k]<=mid<=mer.joins[k+1])
            vel,_=mer.vdd(a,b);pbox=p0+box(arb(0),h*vel)
            if not pbox>0:raise ArithmeticError("Physical meridian positivity unresolved")
            front=series_values(mer,idx,ap(a),h,p0,degree+2)
            cover=series_values(mer,idx,box(ap(a),ap(b)),h,pbox,degree+2)
            pol=[poly(w[k] for k in range(degree+1)) for w in front]
            err=[ab(w[degree+1]) for w in cover]
            nextp=p0+h*pol[0].integral()(arb(1))
            p0=nextp+box(-h*err[0],h*err[0])
            if not all(y.is_finite() for y in err):raise ArithmeticError("Increase time subdivision for finite Taylor enclosure")
            ans.append(dict(j=j,t0=a,t1=b,h=h,z0=ap((a-left)/(right-left)),dz=ap((b-a)/(right-left)),
                            native_dt=ap(right-left),p=pbox,scalar=pol[1:],errors=err[1:]))
    return ans


def angle_tables(coeff,m,A):
    # Return F, F_u and F_uu at every actual 2pi j/(4A). F and F_uu are
    # packed into the real and imaginary components of the same inverse DFT.
    N=4*A;K=m[-1]
    if N<=2*K:raise ValueError("Unresolved finite field")
    outs=[[],[],[]]
    for row in coeff:
        spec=[acb(0) for _ in range(N)];other=list(spec)
        spec[0]=N*row[0]
        for k,value in zip(m[1:],row[1:],strict=True):
            val=N*value/2;spec[k]=acb(val,-k*k*val);spec[-k]=spec[k]
            other[k]=acb(0,k*val);other[-k]=-other[k]
        z=acb.dft(spec,inverse=True);zu=acb.dft(other,inverse=True)
        outs[0].append([e.real for e in z[:A+1]]);outs[1].append([e.real for e in zu[:A+1]])
        outs[2].append([e.imag for e in z[:A+1]])
    return outs


def time_coefficients(definition,j):
    f0=definition["F"][j];f1=definition["F"][j+1];q0=definition["Q"][j];q1=definition["Q"][j+1]
    h=ap(base.asq(definition["t"][j+1])-base.asq(definition["t"][j]));m=len(f0)
    a=[arb(float(v)) for v in f0];b=[h*arb(float(v)) for v in q0]
    jump=[arb(float(v))-x for v,x in zip(f1,a,strict=True)];d=[h*arb(float(v)) for v in q1]
    rows=[a,b,[3*t-2*r-s for t,r,s in zip(jump,b,d,strict=True)],[-2*t+r+s for t,r,s in zip(jump,b,d,strict=True)]]
    extra=definition.get("bubble_coefficients")
    if extra is not None:
        e=extra[j]
        while len(e) and np.all(e[-1]==0):e=e[:-1]
        rows.extend([[arb(0) for _ in range(m)] for _ in range(len(e))])
        for k,row in enumerate(e,2):
            for l,x in enumerate(row):
                n=arb(float(x));rows[k][l]+=n;rows[k+1][l]-=2*n;rows[k+2][l]+=n
    return rows


def finite_sup(coeff,m,z0,dz,dt):
    # l1 angular bounds on the actual native interval, z in [z0,z0+dz].
    # Using zero-coefficient parity is exact.
    z=box(z0,z0+dz);ans=[arb(0)]*3
    for k,cc in zip(m,zip(*coeff),strict=True):
        f=base.at(cc,z);ft=base.at([l*cc[l] for l in range(1,len(cc))],z)/dt
        ans[0]+=ab(ft);ans[1]+=k*ab(f);ans[2]+=k*k*ab(f)
    return tuple(a.upper() for a in ans)


def cosine_nodes(degree,oversample):
    n=max(4,degree*oversample)
    nodes=[(1-(arb.pi()*i/n).cos())/2 for i in range(n+1)]
    # For a real trigonometric polynomial a maximizer of |P| has P'=0.
    # Twice Bernstein and Taylor give factor 1/(1-(pi d/2n)^2/2).
    den=1-(arb.pi()*degree/(2*n))**2/2
    if not den>0:raise ValueError("Too few time nodes")
    return nodes,1/den


def maxabs_values(p,nodes):
    # Iterative evaluation is stable for interval coefficients, including
    # nearly coincident true-material and binary storage knots.
    return max((ab(v) for v in p.evaluate(nodes,algorithm="iter")),default=arb(0))
