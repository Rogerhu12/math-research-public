"""Outward polynomial/Fourier field calculus with shared material knots and prescribed exact hard jets."""
from fractions import Fraction as Q
from math import comb
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,wave
from r930_directed_full_orbit_gram_and_corrected_curvatures import union,ZERO,ONE

CZ=(ZERO,ZERO)


def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(z,a):return z[0]*a,z[1]*a
def real(a):return interval(a),ZERO
def complex_box(x):return interval(Q(float(x.real))),interval(Q(float(x.imag)))
def scalar(a):return {(0,0):real(a)}
def pscale(f,a):return {ij:scale(z,a) for ij,z in f.items()}


def total(*fields):
    out={}
    for f in fields:
        for idx,c in f.items():out[idx]=add(out.get(idx,CZ),c)
    return out


def product(a,b):
    out={}
    for (i,k),z in a.items():
        for (j,n),y in b.items():
            idx=i+j,k+n;out[idx]=add(out.get(idx,CZ),mul(z,y))
    return out


def composition(f,a,b):
    out={}
    for (i,k),z in f.items():
        for j in range(i+1):
            idx=j,k;out[idx]=add(out.get(idx,CZ),scale(z,comb(i,j)*a**(i-j)*b**j))
    return out


def coefficient_row(f):return {idx:z for idx,z in f.items() if idx[1]==0}


def integrate(f,h,prefix):
    out={(0,k):z for k,z in prefix.items()}
    for (i,k),z in f.items():out[(i+1,k)]=scale(z,h/(i+1))
    end={}
    for (i,k),z in out.items():end[k]=add(end.get(k,CZ),z)
    return out,end


def cubert2():
    a=Q(1);b=Q(2)
    for _ in range(96):
        c=(a+b)/2
        if c**3<=2:a=c
        else:b=c
    return I(a,b)


def hard(d):
    k=cubert2();v=-Q(39,50)*k
    vv=2*39**2*(-Q(1,300)*k+interval(Q(63,200))/k)
    vals=((interval(Q(39,50)*Q(33,40)),ZERO),(-Q(4,5)*v,-v.sq()-Q(4,5)*vv))
    result=[]
    for a,b in vals:
        h=(a-d).sqrt();result.append((h,b/(2*h)))
    return result


def hermite(J,i,a,b,delta):
    h=b-a;out={};m=(J.shape[-1]-1)//2;ends=hard(delta)
    for k in range(-m,m+1):
        left=[complex_box(z) for z in J[i,:,k+m]]
        right=[complex_box(z) for z in J[i+1,:,k+m]]
        if i==0:left[:2]=[real(z) if not k else CZ for z in ends[0]]
        if i+2==len(J):right[:2]=[real(z) if not k else CZ for z in ends[1]]
        l0,l1,l2=left;r0,r1,r2=right
        c1=scale(l1,h);c2=scale(l2,h*h/2)
        v=add(r0,scale(add(add(l0,c1),c2),-1))
        dv=add(scale(r1,h),scale(add(c1,scale(c2,2)),-1))
        ddv=add(scale(r2,h*h),scale(c2,-2))
        coeff=(l0,c1,c2,add(add(scale(v,10),scale(dv,-4)),scale(ddv,Q(1,2))),
              add(add(scale(v,-15),scale(dv,7)),scale(ddv,-1)),
              add(add(scale(v,6),scale(dv,-3)),scale(ddv,Q(1,2))))
        for j,z in enumerate(coeff):out[(j,k)]=z
    return out


def restricted(f,a,b):
    # Bernstein coefficient enclosure handles both point and interval arguments.
    g=composition(f,a,b-a);n=max(idx[0] for idx in g)
    modes={k for _,k in g};out={}
    for k in modes:
        rows=[]
        for i in range(n+1):
            z=CZ
            for j in range(i+1):
                if (j,k) in g:z=add(z,scale(g[j,k],Q(comb(i,j),comb(n,j))))
            rows.append(z)
        out[k]=(union([z[0] for z in rows]),union([z[1] for z in rows]))
    return out


def fourier(coef,turn,kind):
    s=ZERO
    for k,(a,b) in coef.items():
        if not k:
            if kind=='value':s+=a
            continue
        c,sn=wave(turn.lo,turn.hi,abs(k))
        if k<0:sn=-sn
        if kind=='value':s+=a*c-b*sn
        elif kind=='angle_derivative':s-=k*(a*sn+b*c)
        elif kind=='angle_primitive':s+=(a*sn+b*(c-ONE))/k
        else:raise ValueError('unknown Fourier operation')
    return s


class Piecewise:
    def __init__(self,cuts,fields):
        self.cuts=tuple(cuts);self.fields=fields;self.integrals=[];self.derivatives=[]
        prefix={}
        for a,b,f in zip(cuts[:-1],cuts[1:],fields,strict=True):
            primitive,prefix=integrate(f,b-a,prefix)
            self.integrals.append(primitive)
            self.derivatives.append({(i-1,k):scale(z,Q(i)/(b-a)) for (i,k),z in f.items() if i} or scalar(0))
        self.column=prefix

    def refined(self,cuts):
        out=[];i=0
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            while self.cuts[i+1]<=a:i+=1
            if a<self.cuts[i] or b>self.cuts[i+1]:raise ValueError('not a common refinement')
            h=self.cuts[i+1]-self.cuts[i]
            out.append(composition(self.fields[i],(a-self.cuts[i])/h,(b-a)/h))
        return Piecewise(cuts,out)

    def at(self,t,p,radial='value',angular='value'):
        cache=getattr(self,'_eval_cache',None)
        if cache is None:self._eval_cache={};cache=self._eval_cache
        key=(t.lo,t.hi,radial)
        if key not in cache:
            arrays={'value':self.fields,'derivative':self.derivatives,'integral':self.integrals}[radial]
            blocks=[]
            for a,b,f in zip(self.cuts[:-1],self.cuts[1:],arrays,strict=True):
                if t.hi<a or t.lo>b:continue
                blocks.append(restricted(f,(max(t.lo,a)-a)/(b-a),(min(t.hi,b)-a)/(b-a)))
            if not blocks:raise ValueError('label misses entire positive area field')
            if len(cache)>4096:cache.clear()
            cache[key]=blocks
        return union([fourier(c,p,angular) for c in cache[key]])


def exact_density(data,delta):
    cuts=[Q(float(v)) for v in data['cuts']]
    j=data['receipt']['common_square_root_jets'];out=[]
    m=(j.shape[-1]-1)//2
    if (j.shape[-1]!=2*m+1 or (j[:,:,m].imag!=0).any() or
        any((j[:,:,m-k]!=j[:,:,m+k].conj()).any() for k in range(1,m+1))):
        raise ValueError('positive real square requires exact stored Hermitian data at every common knot')
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        h=hermite(j,i,a,b,delta)
        out.append(total(product(h,h),scalar(delta)))
    return Piecewise(cuts,out)
