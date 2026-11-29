"""R859 second material jets and one arbitrary spatial variation on every coefficient.

The six material entries are Taylor coefficients. A trailing binary index
stores the first variation of each, with NumPy broadcasting for multiple
simultaneous independent columns. These operations do not run a PDE.
"""
from math import factorial
import numpy as np


ORDERS = tuple((i,j,k) for i in range(3) for j in range(3) for k in range(2))
ZERO = (0,0,0)
SPLITS = {key: tuple((a,tuple(v-w for v,w in zip(key,a)))
                     for a in ORDERS if all(v>=w for v,w in zip(key,a)))
          for key in ORDERS}


class Jet:
    __array_priority__ = 1000

    def __init__(self, value=0., coefficients=None):
        self.c = {ZERO: np.asarray(value)} if coefficients is None else coefficients

    def at(self, a=0, b=0, q=0):
        """Ordinary derivative, with no hidden factorial on second derivatives."""
        return self.c.get((a,b,q),0.)*factorial(a)*factorial(b)

    @property
    def value(self):
        return self.c.get(ZERO,0.)

    def __add__(self, other):
        x=lift(other)
        return Jet(coefficients={k:self.c.get(k,0.)+x.c.get(k,0.) for k in self.c.keys()|x.c.keys()})

    __radd__=__add__

    def __neg__(self):
        return Jet(coefficients={k:-v for k,v in self.c.items()})

    def __sub__(self,other):
        return self+(-lift(other))

    def __rsub__(self,other):
        return lift(other)+(-self)

    def __mul__(self, other):
        x=lift(other)
        if not self.c or not x.c:return Jet(coefficients={})
        if self.c.keys()=={ZERO}:return Jet(coefficients={k:self.value*v for k,v in x.c.items()})
        if x.c.keys()=={ZERO}:return Jet(coefficients={k:v*x.value for k,v in self.c.items()})
        out={}
        for k in ORDERS:
            for a,b in SPLITS[k]:
                if a in self.c and b in x.c:
                    term=self.c[a]*x.c[b]
                    out[k]=out[k]+term if k in out else term
        return Jet(coefficients=out)

    __rmul__=__mul__

    def __truediv__(self, other):
        return self*lift(other).reciprocal()

    def __rtruediv__(self,other):
        return lift(other)*self.reciprocal()

    def series(self,*coefficients):
        if len(coefficients)!=6:raise ValueError('fifth-order rectangular jet required')
        remainder=Jet(coefficients={k:v for k,v in self.c.items() if k!=ZERO})
        if not remainder.c:return lift(coefficients[0])
        out=lift(coefficients[-1])
        for term in reversed(coefficients[:-1]):out=term+remainder*out
        return out

    def reciprocal(self):
        x=self.value
        if np.any(x==0):raise ValueError('singular jet reciprocal')
        a=1./x
        return self.series(*(a*(-a)**j for j in range(6)))

    def sqrt(self):
        x=self.value
        if np.any(x<=0):raise ValueError('nonpositive physical square root')
        a=np.sqrt(x)
        return self.series(*(a*b/x**j for j,b in enumerate((1.,.5,-.125,.0625,-5/128,7/256))))

    def log(self):
        x=self.value
        if np.any(x<=0):raise ValueError('logarithm of a nonpositive jet')
        return self.series(np.log(x),*[(-1.)**(i-1)/(i*x**i) for i in range(1,6)])

    def __pow__(self,n):
        if type(n) is not int:raise TypeError('only integral jet powers')
        if n<0:return self.reciprocal()**(-n)
        v=lift(1.);a=self
        while n:
            if n%2:v=v*a
            n//=2
            if n:a=a*a
        return v

    def exp(self):
        a=np.exp(self.value)
        return self.series(*(a/factorial(j) for j in range(6)))

    def sincos(self):
        s,c=np.sin(self.value),np.cos(self.value)
        return self.series(s,c,-s/2,-c/6,s/24,c/120),self.series(c,-s,-c/2,s/6,c/24,-s/120)

    def where(self,mask,other):
        x=lift(other)
        return Jet(coefficients={k:np.where(mask,self.c.get(k,0.),x.c.get(k,0.))
                                 for k in self.c.keys()|x.c.keys()})


def lift(value):
    return value if isinstance(value,Jet) else Jet(value)


def variable(value,key):
    return Jet(coefficients={ZERO:np.asarray(value),key:1.})


def material_partial(z,order):
    """At fixed radial collocation value, retain every angular and parameter coefficient."""
    z=lift(z)
    return Jet(coefficients={(0,j,k):v*factorial(i) for (i,j,k),v in z.c.items() if i==order})


def dot(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),Jet(0.))


def bernstein(coeff,x):
    arr=list(coeff)
    while len(arr)>1:
        arr=[(1-x)*a+x*b for a,b in zip(arr,arr[1:])]
    return arr[0]


def power_poly(coeff,x):
    out=Jet(0.)
    for c in reversed(coeff):out=out*x+c
    return out


def true_two_jet(field):
    return [[z.at(i,j) for z in field] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


def central_and_columns(field):
    return dict(six=true_two_jet(field),
                columns=[[z.at(i,j,1) for z in field] for i,j in
                         ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])


def positive_inverse(target,lo,hi,primitive,speed,*,iterations=54,scalar_primitive=None):
    """Invert a monotone finite primitive and implicitly differentiate that same object.

    primitive and speed take a Jet and return jets with all external variables
    held in the closure. The algebraic corrections keep the returned scalar
    root at its actual bisection estimate. Three formal iterations suffice for
    the rectangular order (2,2,1). The residual and final scalar bracket are returned.
    """
    target=lift(target);left=np.asarray(lo,dtype=float);right=np.asarray(hi,dtype=float)
    value_at=scalar_primitive if scalar_primitive is not None else lambda x:lift(primitive(Jet(x))).value
    a=np.asarray(value_at(left));b=np.asarray(value_at(right))
    scale=np.maximum(1.,np.maximum(abs(a),abs(b)))
    tolerance=64*np.finfo(float).eps*scale
    if np.any(right<left) or np.any(target.value<a-tolerance) or np.any(target.value>b+tolerance):
        raise ValueError('target outside the increasing primitive bracket')
    for _ in range(iterations):
        mid=(left+right)/2
        below=value_at(mid)<target.value
        left=np.where(below,mid,left);right=np.where(below,right,mid)
    anchor=(left+right)*.5
    anchor=np.where(target.value==a,lo,np.where(target.value==b,hi,anchor))
    result=Jet(anchor)
    for _ in range(3):
        deriv=lift(speed(result))
        if np.any(deriv.value<=0):raise ValueError('nonpositive clock or angular mark derivative')
        defect=lift(primitive(result))-target
        # Pin only the scalar coefficient; report its actual residual below.
        defect=Jet(coefficients={k:v for k,v in defect.c.items() if k!=ZERO})
        result=result-defect/deriv
    error=lift(primitive(Jet(anchor))).value-target.value
    if np.any(abs(error)>4*tolerance):
        raise ArithmeticError('unresolved finite inverse mark')
    return result,dict(residual=float(np.max(abs(error))),bracket=float(np.max(right-left)))
