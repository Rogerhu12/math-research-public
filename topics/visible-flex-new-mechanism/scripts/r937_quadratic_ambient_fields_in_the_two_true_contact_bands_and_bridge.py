"""Cartesian quadratic fields on complete physical latitude bands of the actual 44-step shell."""
from collections import OrderedDict
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from r937_true_stripwise_affine_spatial_steps_from_the_independent_harmonic_moment_shape import (
    LEFT,RIGHT,weights,four,multiply,PortionAffine)
from r894_certified_mass_energy_on_registered_tangent_boxes import interval


PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
BANDS=(('.00015','.065'),('.0015','.17'),('.015','.37'),('.065','.55'),('.14','.77'),
       ('.32','.90'),('.49','.994'),('.016','.985'))


def product(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
            a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
            a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
            a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]]


class QuadraticDictionary:
    def __init__(self,raw):
        self.raw=raw;self.intervals=[(LEFT+(RIGHT-LEFT)*Q(a),LEFT+(RIGHT-LEFT)*Q(b)) for a,b in BANDS]
        self.pivots=[];p=2*np.pi*np.arange(32)/32
        for l,r in self.intervals:
            self.pivots.append(raw.field(np.full_like(p,float((l+r)/2)),p)[:,0].mean(axis=0))
        self.size=10*len(BANDS);self.cache=OrderedDict()

    def eval(self,t,p):
        key=(t.shape,t.tobytes(),p.tobytes())
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        Z=self.raw.field(t,p);out=[]
        for (l,r),o in zip(self.intervals,self.pivots,strict=True):
            X=four(Z,o);a,b=float(l),float(r);on=(t>a)&(t<b)
            poly=[np.stack(product(X[:,:,i+1].T,X[:,:,j+1].T),axis=1)[:,:,None] for i,j in PAIRS]
            P=np.concatenate([X]+poly,axis=2)
            v,d,dd=[z*on for z in weights(np.clip((t-a)/(b-a),0,1),b-a)]
            out.append(multiply(P,v,d,dd))
        res=Z,np.concatenate(out,axis=2)
        if len(t)<=224:
            self.cache[key]=res
            if len(self.cache)>72:self.cache.popitem(last=False)
        return res


class ExactQuadratic:
    def __init__(self,world):
        self.true=world.exact;self.g=world.g
        self.co=[[Q.from_float(float(c)) for c in line] for line in world.q]
        self.o=[[Q.from_float(float(c)) for c in line] for line in self.g.pivots]
    def directed(self,t,p):
        Z=self.true.directed(t,p);out=[list(row) for row in Z]
        for j,((l,r),origin) in enumerate(zip(self.g.intervals,self.o,strict=True)):
            if not l<t<r:continue
            v,d,dd=weights((t-l)/(r-l),r-l)
            X=[[row[k]-(origin[k] if i==0 else 0) for i,row in enumerate(Z)] for k in range(3)]
            cols=[[interval(i==0) for i in range(6)]]+X+[product(X[a],X[b]) for a,b in PAIRS]
            for k,co in enumerate(cols):
                z=[v*w for w in co];z[1]+=d*co[0];z[3]+=2*d*co[1]+dd*co[0];z[4]+=d*co[2]
                for i in range(6):
                    for a,c in enumerate(self.co[10*j+k]):
                        if c:out[i][a]+=z[i]*c
        return out


class Quadratic(PortionAffine):
    def with_q(self,q):return Quadratic(self.g,self.exact,q)
    def collapsed(self):return self,ExactQuadratic(self)
