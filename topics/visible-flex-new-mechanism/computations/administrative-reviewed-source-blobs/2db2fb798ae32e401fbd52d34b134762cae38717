"""Outward mixed-volume supports using exact convex-polytope proposals and two whole-image enclosures."""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from scipy.spatial import ConvexHull
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total


def upnorm(vector,precision=50):
    s=1<<precision;n=sum(int(x)**2 for x in vector)*s*s;k=isqrt(n)
    return Q(k+(k*k<n),s)


def root3_lower(q,precision=48):
    q=Q(q)
    if q<0:raise ValueError('volume must be nonnegative')
    s=1<<precision;N=q.numerator*s**3//q.denominator
    a=0;b=1<<((N.bit_length()+2)//3)
    while b-a>1:
        m=(a+b)//2
        if m**3<=N:a=m
        else:b=m
    return Q(b if b**3<=N else a,s)


def polygon(ids,X,normal):
    # The projected convex polygon on one genuine support face is triangulated once.
    off=int(np.argmax(abs(normal)));axes=[j for j in range(3) if j!=off]
    uv=X[:,axes]
    order=sorted(ids,key=lambda i:(int(uv[i,0]),int(uv[i,1])))
    def turn(a,b,c):
        u=uv[b]-uv[a];v=uv[c]-uv[a]
        return int(u[0]*v[1]-u[1]*v[0])
    def lower(points):
        p=[]
        for i in points:
            while len(p)>=2 and turn(p[-2],p[-1],i)<=0:p.pop()
            p.append(i)
        return p
    p=lower(order)[:-1]+lower(reversed(order))[:-1]
    if len(p)<3:raise ValueError('face has no area')
    if np.cross(X[p[1]]-X[p[0]],X[p[2]]-X[p[0]])[off]*int(np.sign(normal[off]))<0:p=p[::-1]
    return p


def exact_template(points,maximum=120):
    mid=.5*(points.lo+points.hi);center=mid.mean(axis=0)
    # Only the proposal uses floating directions. The proof uses exactly the
    # selected stored labels, the integer supporting planes and actual point boxes.
    if len(mid)>maximum:
        directions=mid-center;norm=np.linalg.norm(directions,axis=1)
        dirs=directions[norm>0]/norm[norm>0,None]
        dirs=dirs[np.linspace(0,len(dirs)-1,maximum,dtype=int)]
        ids=np.unique(np.r_[np.argmax(mid@dirs.T,axis=0),np.argmin(mid@dirs.T,axis=0)])
    else:ids=np.arange(len(mid))
    bound=float(np.max(np.abs(mid[ids])))
    power=max(-20,min(42,int(np.floor(np.log2(32768./max(bound,1.e-15))))))
    unit=Q(2)**(-power);coords=np.rint(np.ldexp(mid[ids],power)).astype(np.int64)
    X,which=np.unique(coords,axis=0,return_index=True);ids=ids[which]
    if np.max(abs(X))>100000:raise ValueError('integer face products would leave the audited range')
    proposal=ConvexHull(X.astype(float)).simplices
    planes={};den=len(X);cent=[sum(map(int,X[:,k])) for k in range(3)]
    for a,b,c in proposal:
        n=np.cross(X[b]-X[a],X[c]-X[a])
        if not np.any(n):continue
        div=int(np.gcd.reduce(abs(n)));n=n//div
        support=int(n@X[a]);side=X@n-support
        if np.all(side>=0):n=-n;support=-support;side=-side
        if np.any(side>0) or not np.any(side<0):continue
        key=(*map(int,n),support)
        if key not in planes:planes[key]=polygon(np.flatnonzero(side==0).tolist(),X,n)
    edges=Counter();vol=0;vectors=[];inner=None
    for plane,p in planes.items():
        n=plane[:3];off=plane[3]
        num=den*off-sum(x*y for x,y in zip(n,cent,strict=True))
        if num<=0:raise ArithmeticError('genuine interior point required')
        distance=unit*Q(num,den)/upnorm(n)
        inner=distance if inner is None else min(inner,distance)
        for a,b in zip(p,p[1:]+p[:1],strict=True):edges[a,b]+=1
        z=np.array([0,0,0],dtype=np.int64)
        for j in range(1,len(p)-1):
            x,y,w=X[p[0]],X[p[j]],X[p[j+1]]
            v=np.cross(y-x,w-x);z+=v
            vol+=int(x@v)
        vectors.append(z)
    if (not edges or any(c!=1 or edges[b,a]!=1 for (a,b),c in edges.items()) or vol<=0
            or np.any(np.sum(vectors,axis=0)!=0)):
        raise ArithmeticError('integer hull proposal did not cover the entire convex boundary')
    # Every retained polygon is a complete support face of conv X. Face connectivity
    # and the lack of exposed boundary edges certify completeness of the face list.
    V=vol*unit**3/6
    err=Q(0)
    for original,pt in zip(ids,X,strict=True):
        err=max(err,sum(max(abs(Q(float(points.lo[original,k]))-unit*int(pt[k])),
                            abs(Q(float(points.hi[original,k]))-unit*int(pt[k]))) for k in range(3)))
    scale=max(Q(0),1-err/inner)
    return dict(area_vectors=np.asarray(vectors,dtype=np.int64),area_unit=unit**2/2,volume=V,
                certified_inner=V*scale**3,point_error=err,inradius=inner,indices=ids.tolist(),power=power)


def template_sum(template,outer):
    axes=template['area_vectors'];factor=template['area_unit']
    # For dyadic polytope vertices these integers represent exact area vectors
    # before the single common area scale. Every product below rounds outwards.
    upper=[]
    for i in range(0,len(axes),48):
        z=total(outer[:,None,:]*axes[None,i:i+48,:],axis=-1)
        upper.extend(map(float,z.hi.max(axis=0)))
    return sum((Q(x) for x in upper),Q(0))*factor,sum(map(upnorm,axes),Q(0))*factor


def certificate(source,terminal):
    source_template=exact_template(source)
    # Any convex template is legal; these are distinct directional tests of the
    # same whole terminal hull. The tiny point boxes here only select test shapes.
    target_template=exact_template(Box(.5*(terminal.lo+terminal.hi)))
    candidates=[];V=source_template['certified_inner']
    for label,K in [('source',source_template),('terminal',target_template)]:
        S,area=template_sum(K,terminal)
        resource=3*root3_lower(V*K['volume']**2)
        g=max(Q(0),(resource-S)/area)
        candidates.append(dict(template=label,gap_lower=str(g),mixed_support_upper=str(S),
                               source_template_factor_lower=str(resource),template_area_upper=str(area),
                               template_volume=str(K['volume']),faces=len(K['area_vectors'])))
    i=max(range(len(candidates)),key=lambda j:Q(candidates[j]['gap_lower']))
    selected=(source_template,target_template)[i]
    return dict(lower=candidates[i]['gap_lower'],source_volume_lower=str(V),source_inradius=str(source_template['inradius']),
                source_point_error=str(source_template['point_error']),source_labels=source_template['indices'],
                certificates=candidates),selected


def affine_support_cut(vertices,K,template):
    # For the exact support function this is a global lower supporting plane;
    # multiple separation cuts minimize the convex epigraph in the proposal LP.
    # The accepted actual change is independently enclosed by template_sum.
    X=np.asarray(vertices,dtype=float);a=template['area_vectors'].astype(float)*float(template['area_unit'])
    y=X+X@K;score=0.;grad=np.zeros((3,3));intercept=0.
    for i in range(0,len(a),48):
        n=a[i:i+48];ids=np.argmax(y@n.T,axis=0)
        grad+=X[ids].T@n
        intercept+=float(np.sum(X[ids]*n))
        score+=float(np.sum(y[ids]*n))
    return score,intercept,grad
