"""Continuous position bounds for the original R851 zero Cartesian field.

The input consists of the already-paid literal finite Fourier/Bernstein tensor,
the corresponding zero vector and the witness returned by r857_literal_shoulder.
No ray solve, marking, optimizer or scientific archive transport is performed.
The caller supplies an independently bounded cylinder for the remaining deep
collar and the stationary cap (including every mark), with its provenance.
The depth coverage declares either a specified continuous completion or only
the original verified queried circles. A literal binary64 outer spline can lose
distinct microscopic knots. No unevaluated radius is inferred from a grid.
"""
from fractions import Fraction as Q
import math

import numpy as np

from r857_literal_shoulder_axis_and_bottom_pairs import literal, restrict


def down(x):
    return np.nextafter(x,-np.inf)


def up(x):
    return np.nextafter(x,np.inf)


class R:
    """Outward enclosing operation on arrays of ordinary IEEE binary64 intervals."""
    def __init__(self,lo,hi=None):
        self.lo = np.asarray(lo,dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi,dtype=float)

    def __add__(self,b):
        b = rng(b)
        return R(down(self.lo+b.lo),up(self.hi+b.hi))

    __radd__ = __add__

    def __neg__(self):
        return R(-self.hi,-self.lo)

    def __sub__(self,b):
        return self+(-rng(b))

    def __rsub__(self,b):
        return rng(b)+(-self)

    def __mul__(self,b):
        b = rng(b)
        p = np.broadcast_arrays(self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return R(down(np.minimum.reduce(p)),up(np.maximum.reduce(p)))

    __rmul__ = __mul__

    def __truediv__(self,b):
        b = rng(b)
        if np.any(b.lo<=0):
            raise ValueError("a required positive denominator has lost its enclosure")
        return self*R(down(1/b.hi),up(1/b.lo))

    def __getitem__(self,k):
        return R(self.lo[k],self.hi[k])


def rng(x):
    return x if isinstance(x,R) else R(x)


def nonnegative(x):
    return R(np.maximum(0,x.lo),np.maximum(0,x.hi))


def square(x):
    x = rng(x)
    lower = np.maximum(0,np.maximum(x.lo,-x.hi))
    upper = np.maximum(np.abs(x.lo),np.abs(x.hi))
    return nonnegative(R(down(lower*lower),up(upper*upper)))


def root(x):
    # Verify the endpoint products outward too; this avoids assigning a
    # transcendental accuracy budget to the platform square-root approximation.
    if np.any(x.hi<0):
        raise ValueError("negative square")
    x = nonnegative(x)
    lo = np.maximum(0,down(np.sqrt(x.lo)))
    hi = up(np.sqrt(x.hi))
    for _ in range(5):
        m = (lo>0)&(up(lo*lo)>x.lo)
        n = (x.hi>0)&(down(hi*hi)<x.hi)
        if not np.any(m) and not np.any(n):
            return R(lo,np.where(x.hi==0,0.,hi))
        lo = np.where(m,down(lo),lo)
        hi = np.where(n,up(hi),hi)
    raise ArithmeticError("could not verify exact square-root endpoint ordering")


def rational(x):
    # Conversion may round either way; retain the adjacent binary neighbors.
    v=float(x)
    return R(down(v),up(v))


def compose(rows,coeff):
    acc = rng(0.)
    for n,term in enumerate(coeff):
        acc = acc+rows[:,:,n]*term
    return acc


def trigonometric(kmax,quad,j,total):
    """Centered rational circle chart. The physical angular width is bounded by 2 du."""
    u=Q(2*j+1,2*total)
    x,y=(1-u*u)/(1+u*u),2*u/(1+u*u)
    for _ in range(quad):
        x,y=-y,x
    p,q=Q(1),Q(0)
    cs=[];ss=[]
    for k in range(kmax+1):
        if not k:
            cs.append(R(1.));ss.append(R(0.))
        else:
            delta=Q(k,total)
            cs.append(R(rational(max(Q(-1),p-delta)).lo,rational(min(Q(1),p+delta)).hi))
            ss.append(R(rational(max(Q(-1),q-delta)).lo,rational(min(Q(1),q+delta)).hi))
        p,q=p*x-q*y,p*y+q*x
    return cs,ss


def weights(a,b):
    out = []
    for k in range(6):
        out.append(restrict([Q(i==k) for i in range(6)],a,b))
    return list(zip(*out))


def restriction_tables(knots,sub):
    cells=[];t0=[];t1=[];ref=[];cor=[]
    for i,(a,b) in enumerate(zip(knots,knots[1:])):
        for j in range(sub):
            l=Q(j,sub);h=Q(j+1,sub)
            s=a+(b-a)*l;e=a+(b-a)*h
            cells.append(i);t0.append(s);t1.append(e)
            ref.append(weights(s/knots[-1],e/knots[-1]))
            cor.append(weights(l,h))
    def matrix(z):
        a=np.asarray(z,dtype=float)
        return R(np.maximum(0,down(a)),np.minimum(1,up(a)))
    return np.asarray(cells),t0,t1,matrix(ref),matrix(cor)


def hull_controls(x):
    return R(np.min(x.lo,axis=1),np.max(x.hi,axis=1))


def six(v,w,duration):
    h=rational(duration/5)
    b=rational(literal(float(duration)**2)/20)
    p,dp,ddp=v;q,dq,ddq=w
    return [p,p+h*dp,p+2*h*dp+b*ddp,q-2*h*dq+b*ddq,q-h*dq,q]


def finite_shoulder(net,table,cs,ss):
    k,lo,hi,w,v=table
    c=np.asarray(net['coefficients'])
    outer=net['outer_material'][0]
    # On each angular interval each (degree, radial cell, component) has
    # an interval, even when the original DFT has small non-symmetric modes.
    corr=R(c[0].real)
    for m in range(1,len(c)):
        corr=corr+2*(R(c[m].real)*cs[m]-R(c[m].imag)*ss[m])
    T=.75
    f=R(T*T+T**6/9)+(-2*T**4/3)*cs[4]
    rho=root(f)
    dr=(R(T+T**5/3)+(-4*T**3/3)*cs[4])/rho
    ddr=(R(1+5*T**4/3)+(-4*T**2)*cs[4]-square(dr))/rho
    duration=literal(.82)
    c0=six((rho,.60*dr,.60**2*ddr),(R(outer[0]),R((1.02/.22)*(1/512)/(1-.82)),R(0)),duration)
    c1=six((T*T*cs[2],(2*T*.60)*cs[2],(2*.60**2)*cs[2]),tuple(R(q) for q in outer[1:4]),duration)
    out=[]
    for z,base in enumerate((c0,c1)):
        d=compose(v,[corr[i,k,z][:,None] for i in range(6)])
        out.append(hull_controls(d+compose(w,base)))
    r,height=out
    # h=.60 t(1-S(t/.025)) vanishes beyond this cutoff and is nonnegative.
    # Near zero split at .025/2: t(1-S)<=.0125 on both halves.
    gmax=up(float(Q(3,4)+literal(.60)*literal(.025)/2))
    g=R(T,np.asarray([gmax if t<literal(.025) else T for t in lo]))
    third=rational(Q(1,3))  # both exact 1/3 and its stored nearest binary scalar
    gx=g*cs[1]-third*(g*square(g))*cs[3]
    gy=g*ss[1]+third*(g*square(g))*ss[3]
    length=root(square(gx)+square(gy))
    prov=(rng(T)*(1-square(g)*third)).lo
    length=R(np.maximum(length.lo,prov),length.hi)
    return r*(gx/length),r*(gy/length),height


def disk(cs,ss,n):
    radial=R(np.arange(n)*(.75/n),np.arange(1,n+1)*(.75/n))
    # Adjacent binary endpoints cover the closed interval including .75.
    radial=R(np.maximum(0,down(radial.lo)),up(radial.hi))
    radial=R(radial.lo,np.where(np.arange(1,n+1)==n,.75,radial.hi))
    p=radial*square(radial)*rational(Q(1,3))
    return radial*cs[1]-p*cs[3],radial*ss[1]+p*ss[3],square(radial)*cs[2]


def bounds3(x):
    lo=np.stack([e.lo for e in x],axis=-1)
    hi=np.stack([e.hi for e in x],axis=-1)
    if not (np.isfinite(lo).all() and np.isfinite(hi).all() and (hi>=lo).all()):
        raise ValueError("invalid world-position enclosure")
    return lo,hi


def point_box_gap2(x,lo,hi):
    a=np.maximum(0,np.maximum(down(lo-x.hi),down(x.lo-hi)))
    return np.maximum(0,down(down(down(a[:,0]**2)+down(a[:,1]**2))+down(a[:,2]**2)))


def axis_lower_to_opposite(x,z,lo,hi):
    # Rotate the high +x witness backwards by a quarter turn. The original
    # three Cartesian axes are unchanged for the opposite active surface.
    p=R([0.,float(-x.hi),float(z.lo)],[0.,float(-x.lo),float(z.hi)])
    return np.min(point_box_gap2(p,lo,hi))


def diam2_upper(a,b,c,d):
    h0=up(b-c);h1=up(d-a)
    v=np.maximum(h0,h1)
    return float(up(up(up(v[0]*v[0])+up(v[1]*v[1]))+up(v[2]*v[2])))


def active_diameter_upper(lo,hi,threshold,leaf_size,pair_budget):
    # Bisection decisions select a partition only. Every leaf and every
    # unordered pair stays covered, including any budget-limited remainder.
    class Node:
        def __init__(self,ids):
            self.ids=ids;self.low=lo[ids].min(axis=0);self.high=hi[ids].max(axis=0)
            self.children=None
        def split(self):
            if self.children is None:
                j=int(np.argmax(self.high-self.low));ids=self.ids
                val=(lo[ids,j]+hi[ids,j])/2
                mid=len(ids)//2;order=np.argpartition(val,mid)
                self.children=(Node(ids[order[:mid]]),Node(ids[order[mid:]]))
            return self.children
    n=Node(np.arange(len(lo)));todo=[(n,n)];peak=0.;visits=0
    target=float(down(threshold*threshold))
    while todo:
        a,b=todo.pop();u=diam2_upper(a.low,a.high,b.low,b.high);visits+=1
        if (u<=target or visits>=pair_budget or
                (len(a.ids)<=leaf_size and len(b.ids)<=leaf_size)):
            peak=max(peak,u);continue
        if a is b:
            x,y=a.split();todo.extend(((x,x),(x,y),(y,y)))
        elif len(a.ids)>=len(b.ids) and len(a.ids)>leaf_size:
            todo.extend((child,b) for child in a.split())
        else:
            todo.extend((a,child) for child in b.split())
    return peak,visits


def position_budget(net,q,high_axis,remaining,*,angular=32,radial_sub=2,disk_steps=48,
                    diameter_goal=2.26,leaf=3,pair_budget=2_000_000):
    """Bounds for quarter separation and all-phase diameter, no derivative claims.

    remaining requires radius_upper,z_lower,z_upper for the entire deep collar
    and full stationary body (all marks and cylindrical fillets included). Its
    bound is an explicit conditional input, not produced by this function.
    high_axis is one actual point returned by actual_two_rays on the SAME net.
    """
    if np.asarray(q).ndim!=1 or not len(q) or not np.all(np.asarray(q)==0):
        raise ValueError("need the original zero spatial field")
    coverage=remaining.get("coverage")
    if coverage not in ("continuous_completion","verified_queried_deep_circles"):
        raise ValueError("explicit coverage of remaining real radii required")
    if any(type(n) is not int or n<1 for n in (angular,radial_sub,disk_steps,leaf,pair_budget)):
        raise ValueError("invalid subdivision parameters")
    if not math.isfinite(diameter_goal) or diameter_goal<=0:
        raise ValueError("invalid target")
    from r857_literal_shoulder_axis_and_bottom_pairs import two_axis_polynomials,split
    # Reconstruct the supplied attained witness from its original exact
    # represented axis; never trust a scalar witness from another donor.
    unrat=lambda v: Q(int(v[0]),int(v[1]))
    t=unrat(high_axis["t"]);xp=unrat(high_axis["rho"]);zp=unrat(high_axis["z"])
    matches=False
    for a,b,rc,zc in two_axis_polynomials(net,0):
        if a<=t<=b:
            u=(t-a)/(b-a)
            matches |= (split(rc,u)[0][-1]==xp and split(zc,u)[0][-1]==zp)
    if not matches:
        raise ValueError("quarter witness does not belong to these control coefficients")
    xt,zt=rational(xp),rational(zp)
    knots=[literal(x) for x in net['points']];table=restriction_tables(knots,radial_sub)
    maxk=max(4,len(net['coefficients'])-1)
    lower=[];upper=[]
    with np.errstate(over="raise",divide="raise",invalid="raise"):
        for quad in range(4):
            for j in range(angular):
                cs,ss=trigonometric(maxk,quad,j,angular)
                for field in (finite_shoulder(net,table,cs,ss),disk(cs,ss,disk_steps)):
                    l,h=bounds3(field);lower.append(l);upper.append(h)
        lo=np.concatenate(lower);hi=np.concatenate(upper)
        R0=up(float(remaining["radius_upper"]));z0=down(float(remaining["z_lower"]));z1=up(float(remaining["z_upper"]))
        if not (remaining.get("source") and np.isfinite([R0,z0,z1]).all() and R0>0 and z0<=z1):
            raise ValueError("need an independent full deep and static world cylinder")
        mixed=root(square(R(lo[:,0],hi[:,0]))+square(R(lo[:,1],hi[:,1]))).hi
        dz=np.maximum(up(hi[:,2]-z0),up(z1-lo[:,2]))
        max_mixed=(square(R(up(mixed+R0)))+square(R(dz))).hi.max()
        fixed=(square(R(up(2*R0)))+square(R(up(z1-z0)))).hi
        act,count=active_diameter_upper(lo,hi,diameter_goal,leaf,pair_budget)
        diameter=float(root(R(max(act,max_mixed,float(fixed)))).hi)
        gap2=axis_lower_to_opposite(xt,zt,lo,hi)
        radgap=nonnegative(root(square(xt))-R0)
        vertgap=nonnegative(zt-z1)
        other=(square(radgap)+square(vertgap)).lo
        lower_gap=float(root(R(min(float(gap2),float(other)))).lo)
    return dict(conditional_on_remaining_world_cylinder=remaining,deep_radius_domain=coverage,
                bounds_include_intermediate_deep_radii=(coverage=="continuous_completion"),
                active_boxes=len(lo),active_diameter_tree_visits=count,
                active_active_diameter_squared_upper=act,
                active_remaining_diameter_squared_upper=float(max_mixed),
                remaining_remaining_diameter_squared_upper=float(fixed),
                whole_diameter_upper=diameter,true_quarter_witness_distance_lower=lower_gap,
                diameter_normalized_distance_lower=float(down(lower_gap/diameter)),
                q_kind="original_zero_field",derivative_or_normal_ball_bounds_inferred=False)
