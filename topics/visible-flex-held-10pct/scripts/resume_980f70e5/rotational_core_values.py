"""Evaluate the original fixed-metric rotational primitive and the exact radial end lift."""
import argparse
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import hashlib,json
import mpmath as mp
from rotational_core import add,sc,deriv,sha,read,upper,lower

def qiv(q):
    q=Q(q)
    return mp.iv.mpf(q.numerator)/q.denominator
def side(t):
    sign,mant,exp,unused=t
    return Q((-1 if sign else 1)*mant)*(Q(2)**exp)
def bounds(t):return side(t._mpi_[0]),side(t._mpi_[1])
def iv_bounds(a,b):return mp.iv.mpf([qiv(a).a,qiv(b).b])
def horner(coeff,x):
    v=mp.iv.mpf(0)
    for q in reversed(coeff):v=v*x+qiv(q)
    return v
def exact_value(coeff,x):
    v=Q(0)
    for q in reversed(coeff):v=v*x+q
    return v
def power_coefficients(c):
    n=len(c)-1
    return [sum(c[i]*comb(n,i)*comb(n-i,k-i)*(-1)**(k-i) for i in range(k+1)) for k in range(n+1)]

class RotationalCore:
    """All radii and coefficients are interpreted as exact reals, including finite binary data."""
    def __init__(self,geometry,core,deep,cap):
        import numpy as np
        mp.iv.dps=140
        from annulus_lobatto import fl
        self.spec=read(core);self.deep=read(deep);ident=self.spec["inputs"]
        assert sha(geometry)==ident["geometry"] and sha(deep)==ident["deep"] and sha(cap)==ident["cap"]
        with np.load(cap) as z:
            self.R=Q(z["knots"][-1]);self.z=Q(z["pole"].item())
        geo=read(geometry);self.raw=geo["log_bernstein"];self.B=Q(self.raw[-1][1]);self.RO=Q(1,100000)
        self.K=fl.K;self.ri=qiv(self.RO)*mp.iv.exp(-qiv(self.B));self.r0=Q(self.spec["inner_disk_upper_r"]);self.rb=Q(self.spec["blend_outer_r"])
        self.coeff=list(map(Q,self.spec["scalar_lift_coefficients"]))
        self.cuff=Q(self.deep["fixed_cuff_bounds"][0]);self.W=Q(self.deep["background_abs_w"]);self.Wp=Q(self.deep["background_dwr"])
        self.cells=[]
        for left,right,controls in self.raw:
            left,right=Q(left),Q(right);d=right-left;c=power_coefficients(list(map(Q,controls)))
            # exp(2*x) times a rational polynomial is the primitive of exp(2*x)*a(x).
            v=[Q(0)]*len(c)
            for j in reversed(range(len(c))):
                v[j]=(c[j]-((j+1)*v[j+1]/d if j+1<len(c) else 0))/2
            self.cells.append((left,right,c,v))
        assert all(u[1]==v[0] for u,v in zip(self.cells,self.cells[1:]))

    def lift(self,r,order=0):
        if order not in (0,1,2):raise ValueError("The endpoint insertion implements orders zero through two")
        r=Q(r)
        if not self.r0<=r<=self.rb:return Q(0)
        c=self.coeff
        for k in range(order):c=deriv(c)
        return exact_value(c,(r-self.r0)/(self.rb-self.r0))/(self.rb-self.r0)**order

    def vertical_jet(self,r,old=None):
        """Absolute upper-cap vertical jet on a material ray; old supplies three prior intervals outside r0.

        Angular derivatives of the correction are zero. For r inside r0 the horizontal
        position and radial two-jet are exactly r*e_theta, e_theta, 0 with e_theta
        denoting the outward horizontal polar direction (cos(theta), sin(theta)).
        """
        r=Q(r)
        if r<=self.r0:
            values=self.inner(r);l,u=values[0]
            return [(self.z+l,self.z+u),*values[1:]]
        if old is None:raise ValueError("The previous cap's three vertical jet intervals are required beyond the new core")
        if len(old)!=3:raise ValueError("Expected the value and its first two radial derivatives")
        return [(Q(l)+self.lift(r,k),Q(u)+self.lift(r,k)) for k,(l,u) in enumerate(old)]

    def macro_primitive(self,r):
        return self.K*(r*r/2-r**4/(6*self.R**2)+r**6/(30*self.R**4))

    def inner(self,r):
        """Return rigorous position offset, Z_r and Z_rr intervals in the actual upper polar chart.

        On a nonflat native microcell the position interval retains its entire true contribution.
        The fine native derivatives can be obtained from the original template parameterization
        described in R209. This interval interface deliberately returns its certified full-cell
        derivative bounds for those microcells.
        """
        r=Q(r)
        if not 0<=r<=self.r0:raise ValueError("The radius lies outside the exact rotational insert")
        if r>=self.RO:
            v=self.K*r*(1-Q(2,3)*(r/self.R)**2+Q(1,5)*(r/self.R)**4)
            d=self.K*(1-(r/self.R)**2)**2
            z=self.macro_primitive(self.r0)-self.macro_primitive(r)
            return [(z,z),(-v,-v),(-d,-d)]
        xm,xM=(bounds(mp.iv.log(qiv(r)/qiv(self.RO))+qiv(self.B)) if r else (Q(-1),Q(-1)))
        integral=qiv(self.macro_primitive(self.r0)-self.macro_primitive(self.RO))
        slopes=[];derivatives=[]
        for l,u,c,v in self.cells:
            d=u-l;low=max(l,min(u,xm));hi=max(l,min(u,xM));x=iv_bounds(low,hi)
            t=(x-qiv(l))/qiv(d)
            if low<u:
                def F(z,t):
                    return qiv(self.RO**2)*mp.iv.exp(2*(z-qiv(self.B)))*horner(v,t)
                integral+=F(qiv(u),qiv(1))-F(x,t)
            if xm<=u and xM>=l:
                aa=horner(c,t);ap=horner(deriv(c),t)/qiv(d)
                slopes.append(bounds(-qiv(r)*aa));derivatives.append(bounds(-aa-ap))
        if xm<=0:
            # The physical template vanishes through its true, proved flat cuff.
            # Its remaining finite/infinite original cells all have nonnegative slope <=W.
            riU=bounds(self.ri)[1]
            integral+=iv_bounds(0,self.W*max(Q(0),riU-max(r,self.cuff)))
            if r<self.cuff:slopes.append((Q(0),Q(0)));derivatives.append((Q(0),Q(0)))
            else:slopes.append((-self.W,Q(0)));derivatives.append((-self.Wp,self.Wp))
        hull=lambda zs:(min(q[0] for q in zs),max(q[1] for q in zs))
        return [bounds(integral),hull(slopes),hull(derivatives)]

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("geometry","core","deep","cap","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();z=RotationalCore(a.geometry,a.core,a.deep,a.cap)
    radii=(Q(0),z.cuff/2,Q(1,10**34),Q(1,10**24),Q(1,10**12),z.RO,z.r0)
    rows=[]
    for r in radii:
        jet=z.inner(r);rows.append({"r":str(r),"offset_and_two_jets":[[lower(l),upper(u)] for l,u in jet],"exact_offset_width_upper":upper(jet[0][1]-jet[0][0])})
    e=z.inner(z.r0);assert all(z.lift(z.r0,k)==e[k][0]==e[k][1] for k in range(3)) and all(z.lift(z.rb,k)==0 for k in range(3))
    # A directed 230-bit dyadic bracket remains inspectable while resolving the complete
    # possible native height below the analytic log cut.
    l,u=z.inner(0)[0];N=1<<230;lo=Q(l.numerator*N//l.denominator,N);hi=Q(-((-u.numerator*N)//u.denominator),N)
    result=dict(source=sha(Path(__file__)),core_sha256=sha(a.core),samples=rows,old_pole_exact=str(z.z),new_pole_height_offset_bracket=[str(lo),str(hi)],
                rigorous_absolute_width=upper(hi-lo),true_native_cut_bracket=[lower(bounds(z.ri)[0]),upper(bounds(z.ri)[1])],
                description="The new upper pole is old_pole_exact plus the enclosed positive physical primitive. Every log cell and the exact macro interval are directly integrated. The original native template below the true cut contributes between zero and its proved nonnegative height upper bound; it is not replaced in the definition.")
    a.out.write_text(json.dumps(result,indent=2)+"\n");print(rows[0],upper(hi-lo),flush=True)
