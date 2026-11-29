"""R987 clamped angular two-component profiles, physical prefix energies and implicit material inverse."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, sqrt as scalar_sqrt
import numpy as np
from numpy.polynomial import legendre as lg

from continuous_dwell_material_jets import Jet, sqrt, tanh
from curved_dwell_bernstein_primitives import Dwell, columns

# A maximal order is shared by all four solver stages: enrichment unlocks
# previously zero coordinates without changing earlier shape polynomials.
NPROFILE=12
FIRST=16
NMAX=FIRST+NPROFILE-1
END_WORDS=2*NPROFILE
EXTRA=2*END_WORDS


def monomial(m):
    return [F(0)]*m+[F(1)]


def lin(a,b,k):
    return [(a[j] if j<len(a) else 0)+k*(b[j] if j<len(b) else 0)
            for j in range(max(len(a),len(b)))]


def times(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return c


def shifted_legendre_monomials(n):
    return [F((-1)**(n-m)*comb(n,m)*comb(n+m,m)) for m in range(n+1)]


def as_legendre(a):
    # Integral of u^m P_j(2u-1), by Rodrigues and j integrations by parts.
    return [sum((v*F((2*j+1)*factorial(m)**2,factorial(m-j)*factorial(m+j+1))
                 for m,v in enumerate(a) if m>=j),F(0)) for j in range(len(a))]


def derivative_controls(coeff,degree,cells=16):
    power=[]
    for n,v in enumerate(coeff):
        power=lin(power,shifted_legendre_monomials(n),v)
    deriv=[k*v for k,v in enumerate(power) if k]
    first=[sum((v*F(comb(i,k),comb(degree,k)) for k,v in enumerate(deriv) if k<=i),F(0))
           for i in range(degree+1)]
    intervals=[first]
    while len(intervals)<cells:
        half=[]
        for row in intervals:
            left=[row[0]];right=[row[-1]]
            for _ in range(degree):
                row=[(a+b)/2 for a,b in zip(row,row[1:])]
                left.append(row[0]);right.append(row[-1])
            half.extend((left,right[::-1]))
        intervals=half
    return [v for row in intervals for v in row]


def inner(a,b):
    return sum((v*w/F(2*j+1) for j,(v,w) in enumerate(zip(a,b))),F(0))


@lru_cache(maxsize=1)
def profiles():
    clamp=[0,0,0,1,-3,3,-1]
    previous=[];rows=[];bounds=[];squared_controls=None
    for i in range(NPROFILE):
        n=FIRST+i
        H=monomial(n)
        pot=times(clamp,shifted_legendre_monomials(n))
        gradient=as_legendre([k*pot[k] for k in range(1,len(pot))])
        for h,w,norm in previous:
            scale=inner(gradient,w)/norm
            H=lin(H,h,-scale);gradient=lin(gradient,w,-scale)
        mass=inner(gradient,gradient)
        if mass<=0 or any(gradient[:11]):
            raise ArithmeticError("end profile did not preserve the degree-ten orthogonal complement")
        previous.append((H,gradient,mass))
        inv=1/scalar_sqrt(float(mass))
        rows.append([float(H[j])*inv if j<len(H) else 0. for j in range(NMAX+1)])
        # On a fixed cell the evaluation matrix for S' has two identical
        # scalar blocks. Each block is a convex combination of coefficient
        # row vectors. Bound their squared Euclidean norms as exact rationals.
        co=derivative_controls(gradient,NMAX+4)
        term=[v*v/mass for v in co]
        squared_controls=term if squared_controls is None else [a+b for a,b in zip(squared_controls,term)]
        biggest=max(squared_controls)
        upper=scalar_sqrt(float(biggest))
        while F.from_float(upper)**2<biggest:upper=np.nextafter(upper,np.inf).item()
        bounds.append(upper)
    return np.asarray(rows),np.asarray(bounds)


def transform(j,M):
    return Jet(*(x@M for x in (j.v,j.d,j.dd)))


class Series:
    def __init__(self,j):
        self.layers=[j]
        for _ in range(4):
            a=self.layers[-1]
            self.layers.append(Jet(*(lg.legder(v,axis=-1,scl=2) if v.shape[-1]>1 else 0*v
                                     for v in (a.v,a.d,a.dd))))
    def partial(self,t,ix,k=0):
        a=self.layers[k]
        n=a.v.shape[-1]-1
        table=lg.legvander(2*t.v-1,n)
        def proj(x):
            return (table[...,:x.shape[-1]]*x[ix]).sum(axis=-1)
        fu=proj(self.layers[k+1].v);fuu=proj(self.layers[k+2].v)
        return Jet(proj(a.v),proj(a.d)+fu*t.d,
                   proj(a.dd)+2*proj(self.layers[k+1].d)*t.d+fuu*t.d*t.d+fu*t.dd)
    def value(self,t,ix,k=0):
        a=self.layers[k].v
        return (lg.legvander(2*t-1,a.shape[-1]-1)*a[ix]).sum(axis=-1)
    def __call__(self,t,ix):
        return self.partial(t,ix)


def clamp_derivative(t,k):
    ans=0*t
    for j in range(max(0,k-3),min(3,k)+1):
        ans+=comb(k,j)*factorial(3)/factorial(3-j)*(-1)**(k-j)*factorial(3)/factorial(3-k+j)*t**(3-j)*(1-t)**(3-k+j)
    return ans


class EndPotential:
    def __init__(self,original,series,order):
        self.old=original;self.h=series;self.k=order
    def __call__(self,t,ix):
        return self.old(t,ix)+sum(comb(self.k,j)*clamp_derivative(t,j)*self.h.partial(t,ix,self.k-j)
                                  for j in range(self.k+1))


@lru_cache(maxsize=1)
def transforms():
    # q slopes and coefficient perturbations use the same linear transforms.
    # The quadrature degree is sufficient for every Legendre coefficient of
    # the exact polynomial squared, including the full top harmonic.
    n=NMAX+5
    x,w=lg.leggauss(2*n+1);u=(x+1)/2
    H=lg.legvander(x,NMAX)
    eye=np.eye(NMAX+1)
    Hprime=lg.legvander(x,NMAX-1)@lg.legder(eye,axis=0,scl=2)
    f=(u*(1-u))**3
    fp=3*u*u*(1-u)**2*(1-2*u)
    grad=fp[:,None]*H+f[:,None]*Hprime
    old=np.array([comb(10,j)*u**j*(1-u)**(10-j) for j in range(11)])
    degrees=np.arange(2*n+1)
    project=(w[:,None]/2)*lg.legvander(x,2*n)*(2*degrees+1)
    return old,grad.T,project


@lru_cache(maxsize=1)
def endpoint_residual_quotients():
    # The residue after subtracting the six actual endpoint Hermite data
    # is exactly divisible by u^3(1-u)^3. Build the basis once over Q.
    n=2*(NMAX+5)+1
    b=([1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,F(1,2),F(-3,2),F(3,2),F(-1,2)])
    rows=[]
    for k in range(n+1):
        f=shifted_legendre_monomials(k);res=f[:];v=f
        for i,h in enumerate(b):
            reflected=[(-1)**j*sum(F(co)*comb(a,j) for a,co in enumerate(h) if a>=j)
                       for j in range(len(h))]
            res=lin(res,h,-v[0]);res=lin(res,reflected,-(-1)**i*sum(v))
            v=[j*co for j,co in enumerate(v) if j] or [F(0)]
        if any(res[:3]):raise ArithmeticError("incorrect left endpoint polynomial data")
        q=res[3:]
        for _ in range(3):
            total=F(0);new=[]
            for value in q:
                total+=value;new.append(total)
            if new and new[-1]:raise ArithmeticError("incorrect right endpoint polynomial data")
            q=new[:-1]
        a=as_legendre(q)
        rows.append([float(z) for z in a]+[0.]*(n-5-len(a)))
    return np.asarray(rows)


def clock_der(t,k):
    if k==0:return t**3*(10-15*t+6*t*t)
    if k==1:return 30*t*t*(1-t)**2
    return 60*t*(1-t)*(1-2*t)


class ClampedPrefix:
    def __init__(self,mass,free,order):
        self.mass=mass;self.free=free;self.k=order
    def __call__(self,t,ix):
        k=self.k
        return self.mass.at(ix)*clock_der(t,k)+sum(comb(k,j)*clamp_derivative(t,j)*self.free.partial(t,ix,k-j)
                                     for j in range(k+1))
    def value(self,t,ix):
        k=self.k
        return self.mass.v[ix]*clock_der(t,k)+sum(comb(k,j)*clamp_derivative(t,j)*self.free.value(t,ix,k-j)
                                                   for j in range(k+1))


class EndDwell(Dwell):
    def __init__(self,old,other_length,words,phase,total,sp):
        self.__dict__.update(old.__dict__)
        shape,bounds=profiles()
        if len(words)!=END_WORDS:raise ValueError("R987 coefficient count")
        d=old.length;other=other_length
        z=0*d
        limit=sp["strong_end_active_profiles"]
        if limit<1 or limit>NPROFILE:raise ValueError("invalid strong-end profile count")
        # The first orientation coefficient is identically one. Its omitted
        # coordinate pays precisely for the independently variable amplitude.
        weights=[1+z,*[w if i//2<limit else 0*w for i,w in enumerate(words[1:],start=1)]]
        norm_sq=sum(w*w for w in weights)
        norm=sqrt(norm_sq)
        H=[]
        for side in range(2):
            cols=weights[side::2]
            a=Jet(*(np.stack([getattr(s,k) for s in cols],axis=-1) for k in ("v","d","dd")))
            H.append(transform(a,shape)/columns(norm))
        # Constant on each orientation chart. Turning a unit profile at fixed
        # amplitude therefore spends exactly zero total energy or endpoint mass.
        cost=float(bounds[-1])
        self.curvature_reserve=(6*d/7)/(2*(17./16)*self.radius)-(15./14)**2*d*d/(8*self.radius*total)
        budget=1/(32+8*d/other)
        self.amplitude=np.sin(np.pi*phase/2)**2*tanh(words[0]+sp["strong_end_seed"])/sqrt(1/budget+(cost/self.curvature_reserve)**2)
        H=[a*columns(self.amplitude) for a in H]
        self.added_energy=self.amplitude**2
        self.added_derivative_bound=self.amplitude*cost
        series=[Series(a) for a in H]
        self.U=[EndPotential(old.U[k],series[k],0) for k in range(2)]
        self.W=[EndPotential(old.W[k],series[k],1) for k in range(2)]
        self.Wprime=[EndPotential(old.Wprime[k],series[k],2) for k in range(2)]
        v,g,proj=transforms()
        W=[transform(old.W[k].c,v)+transform(H[k],g) for k in range(2)]
        sq=transform(W[0]**2+W[1]**2,proj)
        # The constant coefficient is its exact integral on the unit interval;
        # retain the measured projection discrepancy separately. Orthogonality
        # makes the defining (real) constant old.B + amplitude^2.
        self.projection_energy_error=Jet(sq.v[:,0],sq.d[:,0],sq.dd[:,0])-old.B-self.added_energy
        self.B=old.B+self.added_energy
        sq=Jet(*(np.concatenate((getattr(self.B,k)[:,None],getattr(sq,k)[:,1:]),axis=-1) for k in ("v","d","dd")))
        integrated=Jet(*(lg.legint(a,axis=-1,lbnd=-1,scl=.5) for a in (sq.v,sq.d,sq.dd)))
        free=Series(transform(integrated,endpoint_residual_quotients()))
        self.S=ClampedPrefix(self.B,free,0)
        self.square=ClampedPrefix(self.B,free,1)
        self.square_prime=ClampedPrefix(self.B,free,2)
        self.k=(1-self.B)/(1+self.B)
        self.analytic_curvature_bound=z+1/self.radius
