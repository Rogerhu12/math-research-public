"""Freeze the actual finite cylindrical coordinate archive and restore its single C2 spline.

The function snapshot reads the already constructed UniformRing and the actual
Cayley seed once. No isothermal fitting, Galerkin solve or PDE solve is run.
Every interval evaluation uses the common not-a-knot interpolation problem
and the value spline, rather than separately archived approximate derivatives.
"""
from fractions import Fraction as Q
from math import comb, factorial
from flint import arb
from r935_directed_whole_atlas_Levi_Civita_and_regular_polar_meridian import Jet, KEY, a, positive, Undecided


def snapshot(U,ref,seed,target_x,target_phi):
    import numpy as np
    r=np.linspace(0.,U.R+8,max(12001,round((U.R+8)*1300)+1))
    values=np.r_[-r[:0:-1],r]
    knots=np.asarray(U.to_r.x)
    if len(knots)!=len(values) or len(knots)<4:
        raise ValueError('actual native coordinate spline grid differs')
    # U.to_r.c is not used as the definition of a rigorous C2 spline.
    # The common node second derivatives are only a residual preconditioner.
    c=np.asarray(U.to_r.c)
    left=2*c[1]
    incoming=np.r_[left,2*c[1,-1]+6*c[0,-1]*(knots[-1]-knots[-2])]
    B=np.einsum('...ak,t...kj,...bj->t...ab',ref.Q,seed['M'],ref.Q,optimize=True)
    return dict(native_spline_knots=knots,native_spline_values=values,second_guess=incoming,
                forward_value_real=U.fields[0].real,forward_value_imag=U.fields[0].imag,
                forward_mean=np.array([U.mean.real,U.mean.imag]),period_half_width=np.array(U.R),
                P=np.array(U.g.P),A=np.array(ref.A),target_x=np.asarray(target_x),
                target_phi=np.asarray(target_phi),ambient_generator_values=B)


def dy(x):
    return Q.from_float(float(x))


def union_jets(items):
    if not items:
        raise Undecided('no material chart pieces cover the requested box')
    def hull(k):
        v=items[0].get(k)
        for part in items[1:]:
            v=v.union(part.get(k))
        return v
    return Jet({k:hull(k) for k in KEY})


class NotAKnot:
    def __init__(self,knots,values,guesses):
        self.x=list(map(dy,knots))
        self.y=list(map(dy,values))
        q=list(map(dy,guesses))
        n=len(q)
        if n<4 or len(self.x)!=n or len(self.y)!=n:
            raise ValueError('a nondegenerate true not-a-knot system requires at least four nodes')
        h=[v-u for u,v in zip(self.x,self.x[1:])]
        if min(h)<=0 or any(v<=u for u,v in zip(self.y,self.y[1:])):
            raise ValueError('native coordinate data must be strictly increasing')
        slopes=[(v-u)/k for u,v,k in zip(self.y,self.y[1:],h)]
        rad=Q(0)
        for i in range(1,n-1):
            l,r=h[i-1],h[i]
            L,D,R=l,2*(l+r),r
            if i==1:
                L,D,R=Q(0),3*l+2*r+l*l/r,r-l*l/r
            elif i==n-2:
                L,D,R=l-r*r/l,2*l+3*r+r*r/l,Q(0)
            gap=D-abs(L)-abs(R)
            if gap<=0:
                raise ArithmeticError('not-a-knot reduced row lacks diagonal dominance')
            residual=6*(slopes[i]-slopes[i-1])-(L*q[i-1]+D*q[i]+R*q[i+1])
            rad=max(rad,abs(residual)/gap)
        self.exact_uniform_interior_error=rad
        m=[a(v-rad).union(a(v+rad)) for v in q]
        m[0]=m[1]+a(h[0]/h[1])*(m[1]-m[2])
        m[-1]=m[-2]+a(h[-1]/h[-2])*(m[-2]-m[-3])
        self.p=[]
        self.speed=[]
        for i,k in enumerate(h):
            hh=a(k*k)
            b=a(self.y[i+1]-self.y[i])-hh*(2*m[i]+m[i+1])/6
            c=hh*m[i]/2
            d=hh*(m[i+1]-m[i])/6
            v=[t/a(k) for t in (b,b+c,b+2*c+3*d)]
            self.speed.append(v[0].union(v[1]).union(v[2]))
            self.p.append((a(self.y[i]),b,c,d))

    def inverse(self,r,steps=6):
        if not (r.v.lower()>=a(self.y[0]) and r.v.upper()<=a(self.y[-1])):
            raise Undecided('native ordinate not contained in stored increasing spline interval')
        # Two exact-order binary searches include possible equality at knots.
        def first(pred):
            lo,hi=0,len(self.p)
            while lo<hi:
                j=(lo+hi)//2
                if pred(j): hi=j
                else: lo=j+1
            return lo
        l=first(lambda i:not a(self.y[i+1])<r.v)
        h=first(lambda i:a(self.y[i])>r.v)
        out=[]
        for i in range(l,h):
            v0,b,c,d=self.p[i]
            slope=positive(self.speed[i],'native coordinate spline monotonicity')
            dx=a(self.x[i+1]-self.x[i])
            z=arb(0).union(arb(1))
            target=r.v.intersection(a(self.y[i]).union(a(self.y[i+1])))
            for j in range(steps):
                mid=z.mid()
                F=((d*mid+c)*mid+b)*mid+v0-target
                z=z.intersection(mid-F/(dx*slope))
            y0=a(self.x[i])+dx*z
            f1=positive(((3*d*z+2*c)*z+b).intersection(dx*slope)/dx,'native local spline speed')
            f2=(c+3*d*z)/dx**2
            f3=d/dx**3
            out.append(r.compose([y0,1/f1,-f2/f1**3,2*f2*f2/f1**5-f3/f1**4]))
        return union_jets(out)


def card5(x):
    # Centered cardinal quintic B-spline. The truncated positive fifth
    # power is C4, so all value/derivative jets here agree at its knots.
    out=Jet.scalar(0)
    for j in range(7):
        z=x+(3-j)
        if not z.v<0:
            p=z.v.max(arb(0))
            out+=z.compose([comb(5,i)*p**(5-i) for i in range(4)])*((-1)**j*comb(6,j))
    return out/factorial(5)


def card_spline(table,x,p,R):
    n,m=table.shape
    if min(n,m)<7 or not a(R)>0:
        raise ValueError('periodic grid too short for the frozen quintic')
    u=(x+a(R))*n/(2*a(R))
    v=p*m/(2*arb.pi())
    def terms(z):
        start=int((z.v.lower()-3).lower().ceil().fmpz())
        end=int((z.v.upper()+3).upper().floor().fmpz())
        return [(i,card5(z-i)) for i in range(start,end+1)]
    I,J=terms(u),terms(v)
    return sum((b*c*a(dy(table[i%n,j%m])) for i,b in I for j,c in J),Jet.scalar(0))


def atan(z):
    u=z.v
    h=1+u**2
    return z.compose([u.atan(),1/h,-u/h**2,(3*u**2-1)/(3*h**3)])


def phase(x,y):
    # On each regular longitude box, choose any continuous lift. All
    # consumers have period 2*pi. Boxes unresolved in both axes are split.
    if x.v>0:
        return atan(y/x)
    if x.v<0:
        return atan(y/x)+arb.pi()
    if y.v>0:
        return -atan(x/y)+arb.pi()/2
    if y.v<0:
        return -atan(x/y)-arb.pi()/2
    raise Undecided('longitude requires a smaller box outside the polar neighborhood')


def sincos(x):
    s,c=x.v.sin(),x.v.cos()
    return x.compose([s,c,-s/2,-c/6]),x.compose([c,-s,-c/2,s/6])


def step5(t):
    # C5 clipped step, with exact first three derivatives from the same value.
    if t.v<0:
        return Jet.scalar(0)
    if t.v>1:
        return Jet.scalar(1)
    v=Jet.variable(t.v.intersection(arb(0).union(arb(1))),0)
    p=v**6*sum((comb(5+i,i)*(1-v)**i for i in range(6)),Jet.scalar(0))
    coeff=[p.get((i,0)) for i in range(4)]
    if not t.v>0: coeff=[z.union(arb(0)) for z in coeff]
    if not t.v<1: coeff=[z.union(arb(int(i==0))) for i,z in enumerate(coeff)]
    return t.compose(coeff)


class Argument:
    """Forward-only fixed scalar argument; returns the old coordinates on its declared core."""
    def __init__(self,archive,inner,outer):
        self.s=NotAKnot(archive['native_spline_knots'],archive['native_spline_values'],archive['second_guess'])
        self.W=[archive['forward_value_real'],archive['forward_value_imag']]
        self.P=list(map(dy,archive['P']))
        self.mean=list(map(dy,archive['forward_mean']))
        self.R=dy(archive['period_half_width'])
        self.inner,self.outer=Q(inner),Q(outer)
        if not 0<self.inner<self.outer:
            raise ValueError('invalid native collar')
        self.pole=a(self.outer).tanh()

    def read(self,n):
        x,y,z=n
        if z.v>self.pole or z.v < -self.pole:
            return n,None
        if not (z.v> -1 and z.v<1):
            raise Undecided('split native polar collar')
        r=((1+z)/(1-z)).log()/2
        u=self.s.inverse(r)
        if not (u.v>-a(self.R) and u.v<a(self.R)):
            raise Undecided('forward spline reached its period seam')
        p=phase(x,y)
        sp,cp=sincos(p)
        aa,bb=[1/a(v).sqrt() for v in self.P[:2]]
        rad=(cp*cp*aa**2+sp*sp*bb**2).log()/2
        shift=atan((sp*cp*(bb-aa))/(cp*cp*aa+sp*sp*bb))
        e=(2*u).exp()
        old_h=u-(e-1)/(e+1)*rad+u*a(self.mean[0])+card_spline(self.W[0],u,p,self.R)
        old_p=p+shift+u*a(self.mean[1])+card_spline(self.W[1],u,p,self.R)
        # Even cutoff in native r, polynomial in r^2. No |r| kink.
        chi=1-step5((r*r-a(self.inner**2))/a(self.outer**2-self.inner**2))
        hh=r+chi*(old_h-r)
        pp=p+chi*(old_p-p)
        w=hh.exp()
        den=w*w+1
        sp,cp=sincos(pp)
        return [2*w*cp/den,2*w*sp/den,(w*w-1)/den],(old_h,old_p,chi)

def weight_pieces(values,t,periodic=False):
    """C5 neighbor blends of nodal degree-six stencils, on the stored value knots."""
    xs=values
    n=len(xs)
    if n<7:
        raise ValueError('seven samples are required')
    period=2*arb.pi()
    def node(k):
        if periodic:
            d,j=divmod(k,n)
            return a(xs[j])+d*period
        return a(xs[k])
    def poly(center):
        begin=center-3 if periodic else min(n-7,max(0,center-3))
        indices=list(range(begin,begin+7))
        out={}
        for k in indices:
            z=Jet.scalar(1)
            for l in indices:
                if k!=l: z=z*(t-node(l))/(node(k)-node(l))
            out[k%n]=z
        return out
    def bisect_knots(left,right,pred):
        while left<right:
            k=(left+right)//2
            if pred(k): right=k
            else: left=k+1
        return left
    if periodic:
        lo=int(((t.v.lower()-a(xs[0]))/period).lower().floor().fmpz())-1
        hi=int(((t.v.upper()-a(xs[0]))/period).upper().ceil().fmpz())+1
        start,end=lo*n,hi*n
    else:
        start,end=0,n-1
    i0=bisect_knots(start,end,lambda k:not node(k+1)<t.v)
    i1=bisect_knots(start,end,lambda k:node(k)>t.v)
    if i1-i0>10:
        raise Undecided('divide a box crossing many archived interpolation cells')
    pieces=[]
    if not periodic and not t.v>a(xs[0]): pieces.append(poly(0))
    if not periodic and not t.v<a(xs[-1]): pieces.append(poly(n-1))
    for i in range(i0,i1):
        L,R=poly(i),poly(i+1)
        # Evaluate the smooth polynomial on the current closed cell, using
        # the clipped step to also bound it when t straddles a knot.
        h=step5((t-node(i))/(node(i+1)-node(i)))
        pieces.append({k:L.get(k,0)*(1-h)+R.get(k,0)*h for k in L.keys()|R.keys()})
    if not pieces:
        raise Undecided('interpolating stencil did not cover its argument')
    return pieces


class FrozenProvider:
    def __init__(self,archive,inner,outer,J,coeff,reference):
        from r935_directed_whole_atlas_Levi_Civita_and_regular_polar_meridian import recovered_ambient
        self.argument=Argument(archive,inner,outer)
        self.x=list(map(dy,archive['target_x']))
        self.p=list(map(dy,archive['target_phi']))
        self.L=archive['ambient_generator_values']
        if (self.L.ndim!=5 or self.L.shape[1:]!=(len(self.x),len(self.p),3,3)
                or self.L.shape[0]<1 or any(b<=a for vals in (self.x,self.p) for a,b in zip(vals,vals[1:]))
                or not (a(self.p[-1])-a(self.p[0]) < 2*arb.pi())):
            raise ValueError('invalid actual circular/meridian matrix grid')
        # The supplied geometry is the exact frozen native immersion with this A.
        self.reference=reference
        self.metric=lambda n:recovered_ambient(n,J,coeff)

    def __call__(self,sign,u,v,n):
        nz,loc=self.argument.read(n)
        G=self.metric(nz)
        X=self.reference(n)
        if loc is None:
            mats=[[[Jet.scalar(0) for _ in range(3)] for _ in range(3)] for tb in self.L]
            return X,G,mats
        h,p,chi=loc
        I=weight_pieces(self.x,h)
        J=weight_pieces(self.p,p,True)
        mats=[]
        for tb in self.L:
            def entry(j,k):
                return chi*union_jets([sum((a0*b0*a(dy(tb[i,l,j,k])) for i,a0 in U.items() for l,b0 in V.items()),Jet.scalar(0))
                                       for U in I for V in J])
            mats.append([[entry(k,l) for l in range(3)] for k in range(3)])
        return X,G,mats
