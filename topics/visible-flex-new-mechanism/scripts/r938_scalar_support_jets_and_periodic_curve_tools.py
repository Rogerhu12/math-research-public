"""Total-degree scalar jets and periodic curve tools, extracted from support source f272d6657e15be26901bfde3ff22c241befc022a."""
from math import factorial
import numpy as np
from scipy.interpolate import make_interp_spline, BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

tau=2*np.pi
def dot(a,b):return np.sum(a*b,axis=-1)
def vec(A):return np.stack(A,axis=-1)
def interp(a,v):
    p=make_interp_spline(np.r_[a,a[0]+tau],np.r_[v,v[:1]],k=5,bc_type='periodic')
    p.extrapolate='periodic'
    return p

class Jet:
    """Factorial-divided (x, longitude) Taylor coefficients of total order three."""
    def __init__(self,c):self.c=c
    @classmethod
    def scalar(cls,a):
        return cls({(0,0):a})
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet.scalar(b)
        return Jet({q:self.c.get(q,0)+b.c.get(q,0) for q in self.c.keys()|b.c.keys()})
    __radd__=__add__
    def __neg__(self):return Jet({q:-v for q,v in self.c.items()})
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet({q:b*v for q,v in self.c.items()})
        co={}
        for (i,j),v in self.c.items():
            for (k,l),w in b.c.items():
                if i+j+k+l<=3:
                    q=(i+k,j+l);co[q]=co.get(q,0)+v*w
        return Jet(co)
    __rmul__=__mul__
    def __pow__(self,k):
        if isinstance(k,(int,np.integer)) and k>=0:
            if k==0:return Jet.scalar(1.)
            if k==1:return self
            a=self**(k//2);b=a*a
            return b if k%2==0 else b*self
        a=self.c[(0,0)];v=Jet({q:w/a for q,w in self.c.items() if q!=(0,0)})
        return (1+k*v+(k*(k-1)/2)*(v*v)+(k*(k-1)*(k-2)/6)*(v*v*v))*(a**k)
    def der(self,axis):
        return Jet({(i-(axis==0),j-(axis==1)):(i if axis==0 else j)*v for (i,j),v in self.c.items() if (i if axis==0 else j)>0})
    def val(self,i=0,j=0):
        return self.c.get((i,j),0)*factorial(i)*factorial(j)

def trig_jet(a,mode,sine=False):
    return Jet({(0,j):mode**j*np.cos(mode*a+(j-int(sine))*np.pi/2)/factorial(j) for j in range(4)})


def spatial_basis(y,phi):
    ell=np.sqrt(1+y*y);ct,st=np.cos(phi),np.sin(phi)
    return np.column_stack((-y*ct/ell,-y*st/ell,1/ell)),np.column_stack((-st,ct,np.zeros_like(phi)))
