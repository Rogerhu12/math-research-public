"""Enclose a retained Fourier--Bernstein rotor's two radial metric densities.

All input table coefficients are treated as their literal binary rationals.
Each cell integrates ranges of m and m*D. This encloses the indicated
finite interpolant, separately from its pre-interpolation meridian formula.
"""
import math
from fractions import Fraction as Q
import numpy as np
from mpmath import iv
from numpy.polynomial import Legendre, Polynomial

iv.dps = 45


def down(x):
    return np.nextafter(x, -np.inf)


def up(x):
    return np.nextafter(x, np.inf)


class Box:
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=float)

    def __add__(self, other):
        other = box(other)
        return Box(down(self.lo + other.lo), up(self.hi + other.hi))

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        other = box(other)
        v = np.stack((self.lo*other.lo, self.lo*other.hi,
                      self.hi*other.lo, self.hi*other.hi))
        return Box(down(v.min(axis=0)), up(v.max(axis=0)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        if np.any(other.lo <= 0):
            raise ArithmeticError('a divisor has no positive lower bound')
        return self * Box(down(1/other.hi), up(1/other.lo))

    def __rtruediv__(self, other):
        return box(other)/self

    def __getitem__(self, key):
        return Box(self.lo[key], self.hi[key])

    def square(self):
        a, b = self.lo**2, self.hi**2
        near = np.where((self.lo <= 0) & (self.hi >= 0), 0, np.minimum(a,b))
        return Box(np.maximum(0.,down(near)), up(np.maximum(a,b)))

    def sqrt_nonnegative(self):
        if np.any(self.hi < 0):
            raise ArithmeticError('negative upper endpoint in a square root')
        return Box(np.maximum(0.,down(np.sqrt(np.maximum(0.,self.lo)))),
                   up(np.sqrt(self.hi)))

    def sum(self, axis):
        n = self.lo.shape[axis]
        mag = np.maximum(abs(self.lo),abs(self.hi)).sum(axis=axis)
        err = up((n+3)*2.0**-50*(1+mag))
        return Box(down(self.lo.sum(axis=axis)-err),up(self.hi.sum(axis=axis)+err))


def box(x):
    if isinstance(x,Box):
        return x
    if isinstance(x,Q):
        f=float(x)
        return Box(down(f),up(f))
    return Box(x)


def bounds_iv(x):
    return Box(down(float(x.a)),up(float(x.b)))


def stack(items,axis=0):
    return Box(np.stack([v.lo for v in items],axis=axis),np.stack([v.hi for v in items],axis=axis))


def hull(a,b):
    return Box(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))


def split(c,t):
    # First axis contains Bernstein controls in increasing order.
    levels=[c]
    for _ in range(len(c.lo)-1):
        v=levels[-1]
        levels.append((1-t)*v[:-1]+t*v[1:])
    return stack([s[0] for s in levels]),stack([s[-1] for s in reversed(levels)])


def restrict(c,l,r):
    if l==0:
        return split(c,box(r))[0]
    right=split(c,box(l))[1]
    return split(right,box((r-l)/(1-l)))[0]


def bernstein(power,degree):
    # Input is a list of exact power coefficients; elevation is included.
    return [sum(a*Q(math.comb(i,k),math.comb(degree,k)) for k,a in enumerate(power[:i+1]))
            for i in range(degree+1)]


def angular_data(N,K):
    p=np.arange(N)*2*np.pi/N
    co=np.empty((N,K+1));si=co.copy();ce=co.copy();se=co.copy()
    for j in range(N):
        exact=2*iv.pi*j/N
        lo=min(float(exact.a),float(p[j]));hi=max(float(exact.b),float(p[j]))
        angle=iv.mpf([down(lo),up(hi)])
        for k in range(K+1):
            c=bounds_iv(iv.cos(k*angle));s=bounds_iv(iv.sin(k*angle))
            co[j,k],ce[j,k]=c.lo,c.hi
            si[j,k],se[j,k]=s.lo,s.hi
    return Box(co,ce),Box(si,se)


def contract(c,w,debt):
    # BLAS dot products on midpoint data; all propagated uncertainties and
    # forward reduction error are charged against products of absolute values.
    wm=(w.lo+w.hi)/2;wr=up(np.maximum(w.hi-wm,wm-w.lo))
    v=c@wm.T
    mag=abs(c)@np.maximum(abs(w.lo),abs(w.hi)).T
    error=up(2*(abs(c)@wr.T)+2*debt*(1+np.maximum(abs(w.lo),abs(w.hi)).sum(axis=1))
             +(3*c.shape[-1]+8)*2.0**-50*(1+mag))
    return Box(down(v-error),up(v+error))


def project_table(poly,co,si,debt):
    c=poly.c.transpose(0,1,3,2)
    k=np.arange(c.shape[-1]);scale=np.ones(len(k))*2;scale[0]=1
    val=contract(c.real,co*scale,debt)+contract(c.imag,-si*scale,debt)
    ang=contract(c.real,-si*(scale*k),debt)+contract(c.imag,-co*(scale*k),debt)
    def reorder(v):
        return Box(np.swapaxes(v.lo,-2,-1),np.swapaxes(v.hi,-2,-1))
    return reorder(val),reorder(ang)


def correction(P,q,co,si):
    b=P.cfg;nr=b['radial_polynomials'];order=6+nr-1
    if b['flat_frequencies'] or np.any(P.template[4:]):
        raise ValueError('this material receiver requires the retained polynomial design')
    W=q[4:].reshape(nr,2*b['modes']+1,3)
    zero=Box(np.zeros(len(co.lo)));one=Box(np.ones(len(co.lo)))
    basis=[one];dbasis=[zero]
    for j in range(1,b['modes']+1):
        basis.extend((co[:,j],si[:,j]));dbasis.extend((-si[:,j]*j,co[:,j]*j))
    radial=Polynomial([0,0,0,64,-192,192,-64]);linear=Polynomial([-1,2])
    # Include both the exact shifted Legendre and the coefficients used by
    # the parent's numpy.polynomial conversion (which are finite rationals).
    rb=[]
    for k in range(nr):
        stored=radial*Legendre.basis(k).convert(kind=Polynomial)(linear)
        a=[Q.from_float(float(t)) for t in stored.coef]
        exact=[Q(0)]*(k+7)
        for j in range(k+1):
            leg=(-1)**(k-j)*math.comb(k,j)*math.comb(k+j,j)
            for t,v in enumerate((64,-192,192,-64)):
                exact[j+t+3]+=v*leg
        rb.append([hull(box(x),box(z)) for x,z in zip(bernstein(a,order),bernstein(exact,order))])
    e=Q.from_float(float(b['open_fraction']));length=1-2*e
    gap=Q.from_float(float(P.gap));start=Q.from_float(float(P.a))+gap*e
    s5=[1,0,0,-10,15,-6]
    rr=[start*v for v in s5]+[Q(0)]
    for k,v in enumerate(s5):
        rr[k+1]+=gap*length*v
    wr=bernstein(rr,order);ws=bernstein(s5,order)
    r0=iv.mpf(float(P.template[0]));r1=iv.mpf(float(q[0]))
    dc=hull(bounds_iv(iv.cos(r1)-iv.cos(r0)),box(np.cos(q[0]))-box(np.cos(P.template[0])))
    dz=hull(bounds_iv(iv.sin(r0)-iv.sin(r1)),box(np.sin(P.template[0]))-box(np.sin(q[0])))
    dt=box(q[1:4])-box(P.template[1:4])
    def one_set(ang,px,translation):
        terms=[]
        for k in range(nr):
            terms.append(sum(V[:,None]*W[k,j] for j,V in enumerate(ang)))
        pose=stack((px*dc,zero,px*dz),axis=-1)
        return stack([pose*box(wr[i])+translation*box(ws[i])
                      +sum(rb[k][i]*terms[k] for k in range(nr)) for i in range(order+1)])
    position=one_set(basis,co[:,1],dt)
    angular=one_set(dbasis,-si[:,1],box(np.zeros(3)))
    return (position[1:]-position[:-1])*(order/box(length)),angular


def unwrap_shape(v):
    return Box(v.lo[None],v.hi[None])


def bisect_many(c):
    # Axis 0 is the polynomial degree and axis 1 the subcell.
    levels=[c]
    for _ in range(len(c.lo)-1):
        prev=levels[-1]
        levels.append(Box(down((prev.lo[:-1]+prev.lo[1:])*.5),
                          up((prev.hi[:-1]+prev.hi[1:])*.5)))
    left=stack([z[0] for z in levels]);right=stack([z[-1] for z in reversed(levels)])
    lo=np.stack((left.lo,right.lo),axis=2)
    hi=np.stack((left.hi,right.hi),axis=2)
    shape=(lo.shape[0],lo.shape[1]*2,*lo.shape[3:])
    return Box(lo.reshape(shape),hi.reshape(shape))


def hull_subcells(c,depth):
    c=stack([unwrap_shape(c[i]) for i in range(len(c.lo))])
    for _ in range(depth):
        c=bisect_many(c)
    return Box(c.lo.min(axis=0),c.hi.max(axis=0))


def smooth(v):
    t=Box(np.clip(v.lo,0,1),np.clip(v.hi,0,1))
    def at(x):
        z=Box(x)
        return z*z*z*(10+z*(-15+6*z))
    return Box(np.maximum(0,at(t.lo).lo),np.minimum(1,at(t.hi).hi))


class Profile:
    def __init__(self,P,q,debt):
        self.P=P;self.q=q;self.poly=P.table.poly;self.knots=self.poly.x
        self.e=Q.from_float(float(P.cfg['open_fraction']))
        k=self.poly.c.shape[2]-1
        co,si=angular_data(P.cfg['material_angles'],k)
        self.position,self.angular=project_table(self.poly,co,si,debt)
        self.cr,self.ca=correction(P,q,co,si)
        b=P.cfg
        c=(box(q[1:3]).square().sum(axis=0)+box(Q(1,10**12))).sqrt_nonnegative()
        self.budget=box(P.a)+box(b['budget_radius'])*(bounds_iv(3*iv.pi/2)-1)+((P.b+c).square()+box(q[3]).square()).sqrt_nonnegative()
        self.route_original_float_only=True

    def cells(self,depth):
        P=self.P;e=self.e;n=P.cfg['material_angles'];core=[]
        for i,(a,b) in enumerate(zip(self.knots,self.knots[1:])):
            l=Q.from_float(float(a));r=Q.from_float(float(b));width=r-l
            x0=(l-e)/(1-2*e);x1=(r-e)/(1-2*e)
            O=(self.position[1:,i]-self.position[:-1,i])*(5/box(width))
            cor_r=hull_subcells(restrict(self.cr,x0,x1),depth)
            cor_a=hull_subcells(restrict(self.ca,x0,x1),depth)
            # At a rounded exterior knot t can straddle the flat extension.
            if x0<0 or x1>1:
                at=0 if x0<0 else -1
                edger=Box(cor_r.lo.copy(),cor_r.hi.copy())
                edgea=Box(cor_a.lo.copy(),cor_a.hi.copy())
                edger.lo[at]=np.minimum(cor_r.lo[at],0);edger.hi[at]=np.maximum(cor_r.hi[at],0)
                edgea.lo[at]=np.minimum(cor_a.lo[at],0);edgea.hi[at]=np.maximum(cor_a.hi[at],0)
                cor_r,cor_a=edger,edgea
            R=hull_subcells(O,depth)+cor_r
            A=hull_subcells(self.angular[:,i],depth)+cor_a
            E=R.square().sum(-1).sum(-1)/n;F=(R*A).sum(-1).sum(-1)/n;G=A.square().sum(-1).sum(-1)/n
            if np.any(G.lo<=0):
                raise ArithmeticError('angular square not separated on this subdivision')
            m0=(E-F.square()/G).sqrt_nonnegative();D=G.sqrt_nonnegative()
            k=1<<depth
            edges=[l+width*Q(j,k) for j in range(k+1)]
            y=Box(down(np.array([float(x) for x in edges[:-1]])),up(np.array([float(x) for x in edges[1:]])))
            t=(y-box(e))/box(1-2*e);ramp=box(P.cfg['length_window'])
            w=smooth(t/ramp)*smooth((1-t)/ramp)/(box(1-2*e)*(1-ramp))
            floor=P.gap+w*(self.budget-P.gap)
            # Soft maximum is monotone in BOTH arguments and nonnegative epsilon.
            def soft(x,y,z):
                return (Box(x)+Box(y)+((Box(x)-Box(y)).square()+Box(z).square()).sqrt_nonnegative())/2
            ml=soft(m0.lo,floor.lo,np.maximum(0,down(np.maximum(0,w.lo)*1e-5)))
            mh=soft(m0.hi,floor.hi,up(np.maximum(0,w.hi)*1e-5))
            m=Box(np.maximum(floor.lo,ml.lo),mh.hi)
            h=box(width/Q(k))
            core.append((edges,m*h,(m*D)*h))
        def flat(l,r):
            # Exact planar collar (and the declared 89 angles rounded to
            # binary64); generous absolute enclosure covers every trig entry.
            gap=Q.from_float(float(P.gap));a=Q.from_float(float(P.a))
            length=gap*(r-l);area=length*(a+gap*(r+l)/2)
            fudge=box(Q(1,10**11))
            return ([l,r],stack([box(length)*(1+Box(-fudge.hi,fudge.hi))]),stack([box(area)*(1+Box(-fudge.hi,fudge.hi))]))
        allcells=[flat(Q(0),Q.from_float(float(self.knots[0]))),*core,flat(Q.from_float(float(self.knots[-1])),Q(1))]
        stations=[float(allcells[0][0][0])]
        for edge,_,_ in allcells:
            stations.extend(map(float,edge[1:]))
        def join(j):
            return Box(np.concatenate([v[j].lo for v in allcells]),np.concatenate([v[j].hi for v in allcells]))
        return np.array(stations),join(1),join(2)
