"""Restricted exact cubic/Fourier displacement jets on top of the already restored R937 physical field."""
from fractions import Fraction as Q
from functools import lru_cache
from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull,PI
from r937_restricted_cartesian_two_jets_for_the_measured_wide_shell import (
    AcceptedBoxes,ORDERS,segments,join,angular,envelope,intersection,ZERO)
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import ExactSpace


class Clamped:
    def __init__(self,layer):
        self.layer=layer;self.left=layer.left;self.span=layer.span
        self.knots=layer.knots;self.na=len(layer.S.b.freq)
        self.rows=layer.q;self.nr=len(self.rows)//self.na
        if self.nr!=len(self.knots)-12:raise ValueError('unsupported clamped radial basis')
        self.frequencies=(0,*[v for n in range(1,layer.S.b.modes+1) for v in (n,-n)])
        if len(self.frequencies)!=self.na:raise ValueError('periodic basis differs')
        self.cuts=tuple(self.left+self.span*k for k in sorted(set(self.knots)))

    @lru_cache(maxsize=384)
    def point(self,t):
        k=self.knots;y=(t-self.left)/self.span
        v=[(Q(l<=y<r),Q(0)) for l,r in zip(k[:-1],k[1:],strict=True)]
        for d in (1,2,3):
            w=[]
            for j in range(len(v)-1):
                a=k[j+d]-k[j];b=k[j+d+1]-k[j+1]
                l=(y-k[j])/a if a else 0;r=(k[j+d+1]-y)/b if b else 0
                w.append((l*v[j][0]+r*v[j+1][0],
                          l*v[j][1]+r*v[j+1][1]+(v[j][0]/a if a else 0)-(v[j+1][0]/b if b else 0)))
            v=w
        return tuple((a,b/self.span) for a,b in v[4:-4])

    @lru_cache(maxsize=192)
    def radial(self,a,b):
        first=self.point(a);last=self.point(b);w=b-a
        if w<=0 or any(a<k<b for k in self.cuts):raise ArithmeticError('a cubic control span is required')
        bern=[[],[],[]]
        for j in range(self.na):
            fat=[[],[],[]]
            for xyz in range(3):
                z=[Q(0)]*4
                for i,((l,dl),(r,dr)) in enumerate(zip(first,last,strict=True)):
                    q=self.rows[i*self.na+j][xyz]
                    if not q:continue
                    for u,val in enumerate((l,l+w*dl/3,r-w*dr/3,r)):z[u]+=q*val
                for d in (0,1,2):
                    fat[d].append(hull(min(z),max(z)))
                    z=[(len(z)-1)*(r-l)/w for l,r in zip(z[:-1],z[1:],strict=True)]
            for d in (0,1,2):bern[d].append(fat[d])
        return bern

    def add(self,Y,a,b,p,q):
        if b<=self.cuts[0] or a>=self.cuts[-1]:return
        if a<self.cuts[0] or b>self.cuts[-1]:raise ArithmeticError('split at the two hard material edges')
        U=self.radial(a,b);V=[angular(j,p,q) for j in self.frequencies]
        for i,(dt,dp) in enumerate(ORDERS):
            for c in range(3):Y[i][c]+=sum((s[c]*v[dp] for s,v in zip(U[dt],V,strict=True)),ZERO)


class Full:
    def __init__(self,world,exact):
        self.exact=exact;layers=[]
        while isinstance(exact,ExactSpace):
            if any(any(row) for row in exact.q):layers.append(Clamped(exact))
            exact=exact.base
        self.parent=AcceptedBoxes(world,exact);self.layers=layers
        self.cuts=sorted(set(self.parent.cuts).union(*(set(layer.cuts) for layer in layers)))

    @lru_cache(maxsize=192)
    def field(self,a,b,p,q):
        tables=[]
        for l,r in segments(a,b,self.cuts):
            Y=[list(row) for row in self.parent.field(l,r,p,q)]
            for layer in self.layers:layer.add(Y,l,r,p,q)
            tables.append(Y)
        Y=join(tables)
        t=(a+b)/2;u=(p+q)/2;pt=self.exact.directed(t,u)
        dt=hull(a-t,b-t);du=2*PI*hull(p-u,q-u)
        for i,j,k in ((1,3,4),(2,4,5),(0,1,2)):
            Y[i]=[intersection(z,v+dt*f+du*g) for z,v,f,g in zip(Y[i],pt[i],Y[j],Y[k],strict=True)]
        return Y
