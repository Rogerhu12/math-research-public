"""Directed local strain test for one finite closed Hermite sphere.

Inputs are the preserved finite-map definition and actual measured material
labels. No bridge fitting or flow integration is performed. Every failed
threshold witness is for the full continuous map. A full-domain upper bound
requires a complete cover; open leaves are returned explicitly.
"""
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_right
from collections import deque

import numpy as np
from flint import arb, acb, ctx

import r938_compact_true_axial_rims_for_the_new_polar_material as geo


def b(q):
    q=F(q)
    return arb(q.numerator)/q.denominator


def dy(x):
    return F(float(x))


def sym(a):
    v=abs(a).upper()
    return (-v).union(v)


def point(x):
    return b(dy(x))


def add(x,y): return [a+c for a,c in zip(x,y)]
def sub(x,y): return [a-c for a,c in zip(x,y)]
def scale(x,s): return [v*s for v in x]
def dot(x,y): return sum(a*c for a,c in zip(x,y))
def zero(): return [arb(0)]*3


def simpson(fn, a, z, fourth):
    if a==z:return [arb(0)]*2
    m=(a+z)/2
    left,mid,right=fn(a),fn(m),fn(z)
    error=b(fourth*(z-a)**5/F(2880))
    return [(l+4*c+r)*b((z-a)/6)+sym(error) for l,c,r in zip(left,mid,right)]


class Waist:
    """Directed convolution and the centered, full circular arclength primitive."""
    def __init__(self,n):
        if n<24:raise ValueError("Too few waist quadrature panels")
        self.n=n
        z=[arb(0),arb(0)]
        self.K=[z]
        for j in range(n):
            z=add(z,self.kernel_piece(F(-1)+F(2*j,n),F(-1)+F(2*j+2,n)))
            self.K.append(z)
        if not self.K[-1][0]>b(F(1,4)):raise ArithmeticError("Waist convolution normalization unresolved")
        z=[arb(0),arb(0)]
        self.G=[z]
        for j in range(n):
            z=add(z,self.arc_piece(F(j,n),F(j+1,n)))
            self.G.append(z)
        self.center=scale(self.arc(F(1,2)),b(F(1,2)))

    @staticmethod
    @lru_cache(maxsize=32768)
    def kernel(q):
        if abs(q)==1:return [arb(0),arb(0)]
        x=b(q);val=(-1/(1-x*x)).exp()
        return [val,x*val]

    def kernel_piece(self,a,z):
        # y=(1-v²)^(-1), |y^(j)|<=2,10,72,696 times y^(j+1), j=1..4.
        # From derivatives of exp(-y), sup |h''''|, |(vh)''''|<10^6;
        # all endpoint derivatives are zero. Composite Simpson encloses both.
        return simpson(self.kernel,a,z,10**6)

    def cum(self,s):
        if s<=-1:return [arb(0),arb(0)]
        if s>=1:return self.K[-1]
        q=max(F(-1),min(F(1),dy(float(s.mid()))))
        j=min(self.n-1,int((q+1)*self.n/2))
        a=F(-1)+F(2*j,self.n)
        v=add(self.K[j],self.kernel_piece(a,q))
        # Projection of s to [-1,1] is 1-Lipschitz; both primitives are 1-Lipschitz.
        return [x+sym(s-b(q)) for x in v]

    @lru_cache(maxsize=32768)
    def theta(self,q):
        j=(2*q+F(1,2))//1
        pi=arb.pi();x=pi*b(2*q-j);switch=b(F(8,25))*(pi/2-51*pi/452)
        eps=b(F(1,25));low=b(F(3,10));jump=b(F(25,8)-F(3,10))
        if x<=-switch-eps: raw=-switch
        elif x>=switch+eps: raw=switch
        elif x>=-switch+eps and x<=switch-eps: raw=x
        else:
            Ma,Pa=self.cum((x-switch)/eps)
            Mb,Pb=self.cum((x+switch)/eps)
            M=self.K[-1][0]
            raw=(switch*Ma+x*(Mb-Ma)-eps*(Pb-Pa)-switch*(M-Mb))/M
        return j*pi+low*x+jump*raw

    @lru_cache(maxsize=32768)
    def tangent(self,q):
        theta=self.theta(q)
        return [-theta.sin(),theta.cos()]

    def arc_piece(self,a,z):
        # For unit arclength, |k|<4, |k'|<600, |k''|<30000,
        # |k'''|<14250000. Twice the maximal individual bump derivative
        # includes both smoothed edges. Thus |(exp(i theta))''''|<2e7.
        # Parameter q is physical angle divided by 2*pi.
        if a==z:return [arb(0),arb(0)]
        L=2*arb.pi()*b(z-a)
        e=sym(20000000*L**5/2880)
        vals=[self.tangent(i) for i in (a,(a+z)/2,z)]
        return [(x+4*y+w)*L/6+e for x,y,w in zip(*vals)]

    def arc(self,q):
        j=min(self.n-1,int(q*self.n))
        return add(self.G[j],self.arc_piece(F(j,self.n),q))

    def traces(self,lo,hi):
        q=(lo+hi)/2; rad=arb.pi()*b(hi-lo)
        gam=sub(self.arc(q),self.center)
        tan=self.tangent(q)
        return ([v+sym(rad) for v in gam]+[b(F(1,100))],
                [v+sym(b(F(25,8))*rad) for v in tan]+[arb(0)])


def rigid_rim(phi,sigma,pole,nseries):
    """Return three t-jets and one angular derivative for the true absolute disk."""
    r=b(F(1,10));sr,cr=r.sin(),r.cos()
    su,cu=phi.sin(),phi.cos()
    arg=sr*cu
    a=1-arg**2;st=a.sqrt();h=1/(1+sigma).sqrt()
    y=-arg.asin();alpha=(sr*su/cr).atan()/h
    xx=h*st*alpha.cos();yy=h*st*alpha.sin()
    sd,cd=y.sin(),y.cos()
    Ik=y;height=y;co=F(1);factor=arb(1)
    # Integral of sqrt(1-h² sin² z) from 0 to y, |y|<=.1.
    for k in range(1,nseries+1):
        Ik=((2*k-1)*Ik-sd**(2*k-1)*cd)/(2*k)
        co=co*(F(1,2)-(k-1))/k
        factor*=-h*h
        height+=b(co)*factor*Ik
    j=b(F(11,1000))
    height+=sym(b(F(1,10))*j**(nseries+1)/(1-j))
    def pose(a):return [-a[2],a[1],a[0]]
    X=add(pose([xx,yy,height]),[arb(0),arb(0),pole-h])
    zp=(1-(h*arg)**2).sqrt()
    xt=pose([h*arg*alpha.cos(),h*arg*alpha.sin(),zp])
    xf=pose([-st*alpha.sin(),st*alpha.cos(),arb(0)])
    e=add(scale(xt,su/st),scale(xf,cr*cu/a))
    T=sub(scale(xt,cr*cu/st),scale(xf,su/a))
    N=pose([-zp*alpha.cos(),-zp*alpha.sin(),h*arg])
    g=-su/st;hh=-cr*cu/st;lam=(1+sigma/a).sqrt()
    v=1/lam-lam
    ell=lam+v*g*g;m=v*g*hh;n=lam+v*hh*hh
    ap=2*sr**2*cu*su
    lp=-sigma*ap/(2*lam*a*a)
    vp=-(1+1/(lam*lam))*lp
    hp=cr*su/st-hh*ap/(2*a)
    nu=lp+vp*hh*hh+2*v*hh*hp
    Tu=add(scale(e,-cr),scale(N,sr*m))
    Nu=scale(add(scale(e,ell),scale(T,m)),-sr)
    return [(X,scale(e,sr)),(T,Tu),(scale(N,n),add(scale(N,nu),scale(Nu,n)))]


def precise_integral(kind,L,x):
    if not x:return arb(0)
    # The velocities here are polynomials or sine of entire polynomials in
    # normalized time. All inverse trigonometric terms in geo.segment are
    # constants. No integrand branch test with a variable argument is needed.
    y=b(x)
    fn=lambda z,analytic: geo.segment(kind,z*y,L,True)[0]
    z=acb.integral(fn,acb(0),acb(1))
    if not z.is_finite():raise ArithmeticError("Directed fixed-profile integral unresolved")
    return L*y*z.real


class Metric:
    def __init__(self):
        pi=arb.pi();u=b(F(15,100));W=b(F(183,100));self.A=F(1,10)
        w=[b(F(38,100)),None,b(F(25,1000)),
           (pi/2-b(F(18,100))+u.asin())/b(F(17,10))-b(F(25,1000)),
           b(F(25,1000)),None,b(F(4,100)),b(F(6,100))]
        p=1+b(F(7,100))*b(self.A)**4
        free=W-sum(v for v in w if v is not None)
        fixed=sum(precise_integral(k,L,F(1)) for k,L in zip(geo.KEYS,w) if L is not None)
        v2=-b(F(18,100)).cos();w[1]=(b(F(1,10)).sin()-p-fixed-v2*free)/(u-v2)
        w[5]=free-w[1]
        self.width=w;self.p=[p];self.t=[b(self.A)]
        for k,L in zip(geo.KEYS,w):
            self.p.append(self.p[-1]+precise_integral(k,L,F(1)))
            self.t.append(self.t[-1]+L)
        if not w[1]>0 or not w[5]>0:raise ArithmeticError("True metric platform widths unresolved")

    @lru_cache(maxsize=32768)
    def center(self,t):
        if t<=self.A:return 1+b(F(7,100))*b(t)**4
        i=min(7,max(0,bisect_right([float(a.mid()) for a in self.t],float(t))-1))
        xi=min(F(1),max(F(0),dy(float(((b(t)-self.t[i])/self.width[i]).mid()))))
        pref=self.p[i]+precise_integral(geo.KEYS[i],self.width[i],xi)
        # Even at an uncertain breakpoint, |p'|<=1 globally.
        return pref+sym(b(t)-self.t[i]-self.width[i]*b(xi))

CARDS=((0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,F(1,2),-1,F(1,2)))


def cardinal(z,j,order):
    a=CARDS[j];y=arb(0)
    for i in range(len(a)-1,order-1,-1):
        y=y*z+b(F(a[i])*(i if order else 1))
    return y


class LocalMap:
    def __init__(self,definition,waist,metric,nseries):
        self.waist=waist;self.metric=metric;self.nseries=nseries
        self.t=[dy(v) for v in definition["knots_t"]]
        self.t[0]=F(0);self.t[-1]=F(193,100)
        self.coeff=definition["real_Fourier_coefficients"]
        self.sigma=point(definition["true_disk_sigma"]);self.pole=point(definition["true_disk_pole"])
        self.start=F(148,100);self.width=F(9,20)
        if not all(x<y for x,y in zip(self.t,self.t[1:])):raise ValueError("Bad exact knot order")

    @lru_cache(maxsize=1024)
    def trig(self,ql,qr):
        phi=2*arb.pi()*b(ql).union(b(qr))
        return [(k,(k*phi).sin(),(k*phi).cos()) for k in range(self.coeff.shape[2])]

    @lru_cache(maxsize=1024)
    def knot(self,i,ql,qr):
        result=[]
        for aa in self.coeff[:,i]:
            v=zero();u=zero()
            for (k,s,c),xyz in zip(self.trig(ql,qr),aa):
                for d,w in enumerate(xyz):
                    if w==0:continue
                    real,imag=point(w.real),point(w.imag)
                    v[d]+=real*c-imag*s
                    u[d]-=k*(real*s+imag*c)
            result.append((v,u))
        return result

    @lru_cache(maxsize=1024)
    def rawrim(self,ql,qr):
        X,Xu=self.waist.traces(ql,qr)
        v=self.knot(len(self.t)-1,ql,qr)
        z=rigid_rim(2*arb.pi()*b(ql).union(b(qr)),self.sigma,self.pole,self.nseries)
        return [(sub(z[j][0], add(v[j][0],X) if j==0 else v[j][0]),
                 sub(z[j][1], add(v[j][1],Xu) if j==0 else v[j][1])) for j in range(3)]

    def gram(self,i,tl,tr,ql,qr):
        h=self.t[i+1]-self.t[i]
        s=(b(tl).union(b(tr))-b(self.t[i]))/b(h)
        ut=zero()
        u=self.waist.traces(ql,qr)[1]
        for side in range(2):
            v=self.knot(i+side,ql,qr)
            for j in range(3):
                z=s if side else 1-s
                sign=1 if side else (-1)**j
                u=add(u,scale(v[j][1],sign*b(h**j)*cardinal(z,j,0)))
                ut=add(ut,scale(v[j][0],(sign if side else -sign)*b(h**(j-1))*cardinal(z,j,1)))
        if tl>=self.start:
            zz=(b(tl).union(b(tr))-b(self.start))/b(self.width)
            for j,(g,gu) in enumerate(self.rawrim(ql,qr)):
                u=add(u,scale(gu,b(self.width**j)*cardinal(zz,j,0)))
                ut=add(ut,scale(g,b(self.width**(j-1))*cardinal(zz,j,1)))
        elif tr>self.start:
            raise ArithmeticError("Verifier crossed a fixed Hermite support edge")
        pm=self.metric.center((tl+tr)/2)+sym(b((tr-tl)/2))
        if not pm>0: raise ArithmeticError("The material radius enclosure crossed zero")
        return [dot(ut,ut)-1,dot(ut,u)/pm,dot(u,u)/(pm*pm)-1]

    def index(self,t):
        return min(len(self.t)-2,max(0,bisect_right(self.t,t)-1))


def encode(cell):
    i,a,z,l,r,dt,du=cell
    return [i,*[str(q) for q in (a,z,l,r)],dt,du]


def assess(definition,position,settings):
    from time import perf_counter_ns
    start=perf_counter_ns()
    ctx.prec=int(settings["bits"])
    Waist.kernel.cache_clear()
    threshold=b(F(1,10**6));steps=int(settings["waist_panels"])
    waist=Waist(steps);metric=Metric()
    sphere=LocalMap(definition,waist,metric,int(settings.get("disk_series",12)))
    ans=dict(bits=ctx.prec,waist_panels=steps,closed_material=True,threshold="1/1000000",
             directed_point_checks=[],cover_passed=False,unknown_embedding_and_reach=True)
    # Optional valid early negative answer for this one C² representative.
    # It requires an Arb interval excluding the target, even if the floating
    # position selector suggested a failure at all three reported extrema.
    for node in position["worst_sampled_material_gram_nodes"]:
        tt=dy(node["t"]);q=F(node["azimuth_index"],node["azimuth_count"])
        if tt<0 or tt>sphere.t[-1]:continue
        i=sphere.index(tt)
        vals=sphere.gram(i,tt,tt,q,q)
        info=dict(t=str(tt),turns=str(q),entries=[str(y) for y in vals])
        ans["directed_point_checks"].append(info)
        if any(abs(y)>threshold for y in vals):
            ans.update(status="directed violation at an actual material label",proven_Gram_threshold_violation=True,
                       elapsed_ns=perf_counter_ns()-start)
            return ans
    angles=int(settings["initial_angle_cells"])
    limit=int(settings["maximum_cells"]);maxd=int(settings["maximum_depth_per_coordinate"])
    if steps<24 or angles<1 or limit<1 or maxd<1:
        raise ValueError("Invalid directed cover settings")
    work=deque()
    for i,(a,z) in enumerate(zip(sphere.t,sphere.t[1:])):
        ends=[a,sphere.start,z] if a<sphere.start<z else [a,z]
        for l,r in zip(ends,ends[1:]):
            for j in range(angles):
                work.append((i,l,r,F(j,angles),F(j+1,angles),0,0))
    seen=passed=0;unclear=[];bounds=[arb(0)]*3
    while work and seen<limit:
        cell=work.popleft();i,a,z,l,r,dt,du=cell
        vals=sphere.gram(i,a,z,l,r);seen+=1
        if all(abs(y)<=threshold for y in vals):
            bounds=[h.union(abs(y)) for h,y in zip(bounds,vals)];passed+=1
            continue
        if any(abs(y)>threshold for y in vals):
            ans.update(status="directed violation throughout a complete material rectangle",
                       proven_Gram_threshold_violation=True,rectangle=encode(cell),entries=[str(y) for y in vals],
                       consumed_cells=seen,elapsed_ns=perf_counter_ns()-start)
            return ans
        if dt>=maxd and du>=maxd:
            unclear.append(encode(cell));continue
        # Both directions refine if needed. Dimensionless time is local to
        # the physical knot interval so one short radial knot cannot starve theta.
        ht=(z-a)/(sphere.t[i+1]-sphere.t[i]);hu=(r-l)*angles
        if du>=maxd or (dt<maxd and ht>=hu):
            mid=(a+z)/2
            work.extend(((i,a,mid,l,r,dt+1,du),(i,mid,z,l,r,dt+1,du)))
        else:
            mid=(l+r)/2
            work.extend(((i,a,z,l,mid,dt,du+1),(i,a,z,mid,r,dt,du+1)))
    remaining=unclear+[encode(cell) for cell in work]
    ans.update(status=("whole relative Gram criterion certified" if not remaining else "incomplete directed cover"),
               cover_passed=not remaining,proven_Gram_threshold_violation=False,
               consumed_cells=seen,covered_leaves=passed,open_rectangles=remaining,
               covered_entries_upper=[str(x.abs_upper()) for x in bounds],
               method="direct Arb box evaluation of the true waist, binary coefficient map and single analytic disk",
               exact_regions=["physical waist cylinder","two true spindle disks","reflected lower half"],
               elapsed_ns=perf_counter_ns()-start)
    return ans
