"""Positive line averages of the actual compact focal fields and physical source-jet transport."""
from fractions import Fraction
from math import isqrt

import numpy as np

import r940_recover_the_whole_spindle_after_measured_two_ended_short_chord_and_curvature_fields_with_successive_true_cap_clearances as full
import r940_recover_the_original_source_jets_of_a_spindle_focal_patch_by_inverting_its_retained_spatial_differentials as inverse
import r940_correct_the_lower_focal_bands_and_the_actual_closed_area_on_three_spindle_frames_with_flattened_quadratics_and_independent_low_curvature_displacements as fields

Q=Fraction
fit=full.base.fit
nodes,weights=np.polynomial.legendre.leggauss(7)


class LineAverage:
    """Integral of f(X-s*direction), 0 <= s <= 1. Each active subinterval is integrated separately."""
    def __init__(self,field,direction):
        self.original=field
        self.displacement=np.asarray(direction,dtype=float)
        self.e=field.e
        self.v=field.v
        self.C=field.C+self.displacement/2
        self.size=max(field.r,getattr(field,'rz',field.r))
        self.r=self.size+np.linalg.norm(self.displacement)/2+2.e-12
        self.rz=max(self.r,getattr(field,'rz',field.r))
        self.inv=1/np.array([field.r,field.r,getattr(field,'rz',field.r)])**2
        self.levels=[1.] if not hasattr(field,'inner2') else [1.,field.inner2]
        self.speed=float((self.displacement*self.inv)@self.displacement)
        if self.speed<=0:raise ValueError("A genuine averaging direction is required")

    def read(self,X,order=2):
        D=X-self.original.C
        b=(D*self.inv)@self.displacement
        c=np.sum(D*D*self.inv,axis=1)
        cuts=[np.zeros(len(X)),np.ones(len(X))]
        for level in self.levels:
            disc=b*b-self.speed*(c-level)
            root=np.sqrt(np.maximum(disc,0.))
            cuts.extend([np.clip((b-root)/self.speed,0.,1.),np.clip((b+root)/self.speed,0.,1.)])
        edges=np.sort(cuts,axis=0)
        result=[np.zeros((len(X),)+(3,)*k) for k in range(order+1)]
        for left,right in zip(edges[:-1],edges[1:]):
            center=(left+right)/2
            half=(right-left)/2
            # Midpoint selection is exact for each polynomial region after all ellipsoid
            # and inner-core crossings have been included. Endpoints have zero measure.
            ids=np.flatnonzero((half>0)&(self.speed*center*center-2*b*center+c<1+2e-13))
            if not len(ids):continue
            s=center[ids,None]+half[ids,None]*nodes
            Z=X[ids,None,:]-s[:,:,None]*self.displacement
            vals=self.original.read(Z.reshape(-1,3),order)
            for k,value in enumerate(vals):
                shape=(len(ids),len(nodes))+(3,)*k
                result[k][ids]+=np.einsum('ij...,ij->i...',value.reshape(shape),half[ids,None]*weights)
        return tuple(result)


class Ordered:
    """Adapt inherited and subsequent compact primitives to the inverse differential interface."""
    def __init__(self,f):
        self.f=f;self.C=f.C;self.r=max(f.r,getattr(f,'rz',f.r));self.e=f.e
    def read(self,X,order=2):return self.f.read(X)[:order+1]


def axis_speed(z,c):
    b,bz,d=full.base.old.initial.axial.profile(z,.25,.67)
    return 1+c*b,c*bz,c*d


def stages(movie,j):
    t=movie.ts[j];law=movie.parent.parent
    target=law.parent.parent if j==3 else law.parent
    live=target.weights(t)
    b,fs,c,b1=movie.parent.active(t)
    outer=[([],[],b),(fs,c,b1),*movie.active(t)[0]]
    return t,law,live,outer


def source(W,N,law,t,live,outer):
    X=W.copy();n=N.copy()
    for fs,c,b in reversed(outer):
        if b:X,n=inverse.inverse_height(X,n,lambda z:axis_speed(z,b))
        if len(c):X,n=inverse.inverse_layer(X,n,[Ordered(f) for f in fs],c)
    out,n=inverse.restore(X,n,live,law,t,True)
    return out,n


def replay(W,law,t,live,outer):
    Y=W
    for fs,_,co in live:Y=fit.layer(Y,fs,co)
    Y=fit.height(Y,law,t)
    for fs,c,b in outer:Y=full.height(fit.layer(Y,fs,c),b)
    return Y


def sqrt_up(q):
    d=1<<80
    n=isqrt(q.numerator*d*d//q.denominator)
    return Q(n+int(n*n*q.denominator<q.numerator*d*d),d)


def guard_bound(fs,co,directions):
    # The apex and the two projected support widths enclose the whole translated capsule.
    centers=[];rad=[];vertical=[];L=[]
    for f,c,a in zip(fs,co,directions):
        shift=list(map(lambda x:Q(float(x)),a))
        C=[Q(float(v))+x/2 for v,x in zip(f.C,shift)]
        R=Q(float(max(f.r,getattr(f,'rz',f.r))))+sqrt_up(sum(x*x for x in shift))/2
        z=Q(float(getattr(f,'rz',f.r)))+abs(shift[2])/2
        centers.append(C);rad.append(R);vertical.append(z)
        L.append(abs(Q(float(c)))*fields.lip(f))
    worst=Q()
    for i in range(len(fs)):
        if not L[i]:continue
        neighbors=sum((L[k] for k in range(len(fs)) if L[k] and
                       abs(centers[i][2]-centers[k][2])<=vertical[i]+vertical[k] and
                       sum((v-w)**2 for v,w in zip(centers[i],centers[k]))<=(rad[i]+rad[k])**2),Q())
        worst=max(worst,neighbors)
    return worst


def altered(live,spec,alpha):
    new=[]
    for i,(fs,owner,co) in enumerate(live):
        dirs=spec[i]
        sels=[k for k,a in enumerate(dirs) if np.any(a) and co[k]]
        fc=co.copy()
        fc[sels]*=1-alpha
        extra=[LineAverage(fs[k],dirs[k]) for k in sels]
        new.append(([*fs,*extra],np.r_[owner,owner[sels]],np.r_[fc,alpha*co[sels]]))
    return new
