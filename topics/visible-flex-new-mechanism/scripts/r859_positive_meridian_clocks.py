"""R859 literal polynomial meridian clocks, exact cell primitives and true two-sided traces.

All speed controls can carry angular Taylor coefficients and the full block of
shape variations. Callers pass one ordered physical meridian per object. Cells
are subdivided at the common hard-strip endpoints before constructing the clock.
"""
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet,bernstein,lift,positive_inverse


def bern_product(a,b):
    m,n=len(a)-1,len(b)-1
    return [sum((a[j]*b[i-j]*(comb(m,j)*comb(n,i-j)/comb(m+n,i))
                 for j in range(max(0,i-n),min(i,m)+1)),Jet(0.))
            for i in range(m+n+1)]


def elevate(a,degree):
    if degree<len(a)-1:raise ValueError('invalid Bernstein elevation')
    return bern_product(a,[1.]*(degree-len(a)+2))


def add_controls(a,b):
    d=max(len(a),len(b))-1
    return [x+y for x,y in zip(elevate(a,d),elevate(b,d),strict=True)]


def restrict(a,left,right):
    def halves(z,t):
        z=list(z);aa=[z[0]];bb=[z[-1]]
        while len(z)>1:
            z=[(1.-t)*x+t*y for x,y in zip(z,z[1:])]
            aa.append(z[0]);bb.append(z[-1])
        return aa,bb[::-1]
    if not 0<=left<=right<=1:raise ValueError('outside original Bernstein interval')
    if left==0 and right==1:return list(a)
    low=halves(a,right)[0]
    if right==0:return [a[0]]*len(a)
    return halves(low,left/right)[1]


def endpoint_speed_controls(knots,speed,slope):
    """One C1 cubic speed with the actual endpoint values and first derivatives."""
    return [[speed[i],speed[i]+(b-a)*slope[i]/3,
             speed[i+1]-(b-a)*slope[i+1]/3,speed[i+1]]
            for i,(a,b) in enumerate(zip(knots,knots[1:]))]


class Primitive:
    def __init__(self,knots,rows):
        self.x=np.asarray(knots,dtype=float)
        self.rows=[[lift(z) for z in row] for row in rows]
        if (len(rows)!=len(self.x)-1 or self.x[0]!=0 or self.x[-1]!=1 or
                np.any(np.diff(self.x)<=0)):raise ValueError('invalid complete radial partition')
        self.integrals=[];self.totals=[Jet(0.)]
        for (a,b),values in zip(zip(self.x,self.x[1:]),self.rows,strict=True):
            p=[self.totals[-1]]
            for v in values:p.append(p[-1]+(b-a)*v/len(values))
            self.integrals.append(p);self.totals.append(p[-1])

    def cell(self,t,side='right'):
        value=np.asarray(lift(t).value)
        if value.size!=1 or value.item()<0 or value.item()>1:
            raise ValueError('one material point per radial inversion')
        return min(len(self.rows)-1,max(0,int(np.searchsorted(self.x,value.item(),side=side)-1)))

    def at(self,t,integral=False,cell=None,side='right'):
        i=self.cell(t,side) if cell is None else cell
        a,b=self.x[i:i+2];u=(lift(t)-a)/(b-a)
        return bernstein(self.integrals[i] if integral else self.rows[i],u)

    def positive(self):
        return min(float(np.min(v.value)) for line in self.rows for v in line)

    def invert(self,target,side='right'):
        v=lift(target).value
        if np.asarray(v).size!=1:raise ValueError('one material angle per implicit root')
        totals=np.asarray([float(np.asarray(z.value).item()) for z in self.totals])
        i=min(len(self.rows)-1,max(0,int(np.searchsorted(totals,float(v),side=side)-1)))
        a,b=self.x[i:i+2]
        def point(x):
            c=[z.value for z in self.integrals[i]]
            u=(x-a)/(b-a)
            while len(c)>1:c=[(1-u)*p+u*q for p,q in zip(c,c[1:])]
            return c[0]
        result,read=positive_inverse(target,a,b,lambda p:self.at(p,True,i),lambda p:self.at(p,False,i),
                                     scalar_primitive=point)
        read.update(native_cell=int(i),at_internal_knot=bool(float(np.asarray(result.value).item()) in self.x[1:-1]),
                    raw_side=side)
        return result,read


def make_clock(knots,measured,measured_d,fixed_reference,h):
    """The finite speed surrogate, endpoint affine scale and exact finite CDF.

    measured_d are true radial derivatives on the collocation grid, including
    the two hard ends. Nonpositive speed controls leave that grid unresolved.
    Boundaries of the chosen hard collars must be explicit knots.
    """
    x=np.asarray(knots,dtype=float)
    if h not in x or (1.-h) not in x or not 0<h<.5:raise ValueError('unpartitioned hard collars')
    # Limit only the free interior slopes. The analytic bounded slope is C1
    # in every parameter and guarantees both adjacent positive Bernstein rows.
    slopes=list(measured_d)
    for i in range(1,len(x)-1):
        scale=2*measured[i]/max(x[i]-x[i-1],x[i+1]-x[i])
        slopes[i]=measured_d[i]/(1+(measured_d[i]/scale)**2).sqrt()
    phys=Primitive(x,endpoint_speed_controls(x,measured,slopes))
    if phys.positive()<=0:raise ValueError('physical speed interpolant lacks a positive Bernstein lower bound')
    hard=[];free=[];smooth=[0.,0.,0.,1.,1.,1.]
    for i,(a,b) in enumerate(zip(x,x[1:])):
        if b<=h:
            g=restrict(smooth,a/h,b/h)
            e=[measured[0]+t*measured_d[0] for t in (a,b)]
        elif a>=1.-h:
            g=restrict(smooth,(1.-b)/h,(1.-a)/h)[::-1]
            e=[measured[-1]+(t-1.)*measured_d[-1] for t in (a,b)]
        else:
            g=[1.];e=[0.]
        hard.append(bern_product([1.-z for z in g],e))
        free.append(bern_product(g,fixed_reference[i]))
    hpart=Primitive(x,hard);fpart=Primitive(x,free)
    A=hpart.totals[-1];B=fpart.totals[-1]
    if np.any(B.value<=0):raise ValueError('nonpositive integrated reference interior')
    C=(phys.totals[-1]-A)/B
    if np.any(C.value<=0):raise ValueError('real meridian cannot pay the selected hard speed germs')
    ref=Primitive(x,[add_controls(u,[C*z for z in w]) for u,w in zip(hard,free,strict=True)])
    if ref.positive()<=0:raise ValueError('new speed has no positive lower bound')
    return phys,ref,dict(scale=C,full_length=phys.totals[-1],hard_length=A,free_integral=B,
              measured_lower=phys.positive(),assigned_lower=ref.positive())


def assign(phys,ref,t,side='right'):
    v,read=phys.invert(ref.at(t,True),side=side)
    read['normalizing_residual']=float(np.max(abs(phys.totals[-1].value-ref.totals[-1].value)))
    # The analytic derivative of the unrounded polynomial model with anchored
    # terms, evaluated at the numerically bracketed root.
    read['actual_interpolant_speed_ratio']=float(np.asarray(
        ref.at(t).value/phys.at(v,side=side).value).item())
    return v,read
