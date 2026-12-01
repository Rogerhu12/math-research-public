"""Directed cell bounds on the affine part and the normalized convex residual of one true endpoint."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from scipy.spatial.distance import pdist
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    Body,I,F,box,SCALE,ceiling_sqrt)
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r935_independent_octic_endpoint_bounds_after_paired_open_reference_patches import directed,tag


class End(Body):
    def __init__(self,w,sites,lam,degree,coeff):
        self.maxk=1;self.b=F(w.model['b']);self.a=F(w.model['a']);self.d=F(w.model['secondary_bias'])
        self.axes=list(map(F,w.axis));self.sites=[list(map(F,v)) for v in sites]
        self.lam=F(lam);self.degree=degree
        if not 0<self.lam<1 or any(sum(x*x for x in site)>1 for site in self.sites):
            raise ValueError('kernel sites or positive base outside their directed hypotheses')
        self.matrix=[[F(coeff[i,j])+int(i==j) for i in range(3)] for j in range(3)]
        self.res=[[F(q) for q in coeff[3:,j]] for j in range(3)]
        self.offset=[(max(r)+min(r))/2 for r in self.res]
        self.minbase=1-self.lam;self.maxbase=1+self.lam
    def radial(self,l,r):
        z=I(l,r);v=z.sq();S=1-v
        U=self.b+(1-self.b)*v+self.a*v*S+self.d*v*S*(2*v-1)
        return z,S.sqrt(),I(max(U.a,min(Q(1),self.b)-abs(self.a)/4-abs(self.d)/4),U.b).sqrt()
    def position(self,rad,trig):
        z,s,R=rad;n=[s*trig[1][0],s*trig[1][1],z]
        x=[self.axes[0]*R*n[0],self.axes[1]*R*n[1],self.axes[2]*z]
        bounds=[]
        for a in self.sites:
            raw=1+self.lam*sum(a[i]*n[i] for i in range(3))
            h=box(max(self.minbase,raw.a),min(self.maxbase,raw.b))
            bounds.append(box(h.a**self.degree,h.b**self.degree))
        mass=I(sum(t.a for t in bounds),sum(t.b for t in bounds))
        if mass.a<=0:raise ValueError('increase the directed weight grid precision')
        values=[]
        for r,c,A in zip(self.res,self.offset,self.matrix,strict=True):
            num=sum((ri-c)*k for ri,k in zip(r,bounds,strict=True))
            mu=I(1/mass.b,1/mass.a)*num+c
            mu=I(max(min(r),mu.a),min(max(r),mu.b))
            y=sum(a*xx for a,xx in zip(A,x,strict=True))+mu
            values.append(box(y.a,y.b))
        return values


def chord_length(A,B):
    sq=sum((a-b).sq() for a,b in zip(A,B))
    return Q(isqrt(sq.a.numerator*SCALE**2//sq.a.denominator),SCALE),ceiling_sqrt(sq.b)


def both_ends(first,last,za,zb,settings):
    cert=directed(first,last,za,zb,settings)
    dx=pdist(za.X[:,0]);dy=pdist(zb.X[:,0]);ids=edges(np.argmax(abs(dy-dx)),len(za.labels))
    loc=[tag(za.labels[i]) for i in ids]
    l0,h0=chord_length(*[first.point(z,p) for z,p in loc])
    l1,h1=chord_length(*[last.point(z,p-Q(1,2)) for z,p in loc])
    pair=max(Q(0),l1-h0,l0-h1)/2;D=Q(cert['diameter_upper'])
    cert.update(pair_labels=[[str(z),str(p)] for z,p in loc],pair_lower=str(pair),
                lower_ratio=str(max(Q(cert['lower_ratio']),pair/D)))
    return cert
