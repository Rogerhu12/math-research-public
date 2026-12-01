"""Compare attained terminal point constellations with every rigid copy of the thick reference image."""
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import negative_exponential


def sqrt_up(z):
    s=1<<96
    k=isqrt((z.numerator*s*s)//z.denominator)
    return F(k,s) if k*k*z.denominator==z.numerator*s*s else F(k+1,s)


def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))


def cross(x,y):
    return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]


def stencil(source,partner):
    a,side,x,y=source
    labs=[tuple(partner)]
    for k in (4,5,6,7,8,9,10,11,12):
        for i,j in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)):
            u=x+i*2.**-k;v=y+j*2.**-k
            if max(abs(u),abs(v))<1.:labs.append((a,side,u,v))
    return list(dict.fromkeys(l for l in labs if l!=tuple(source)))


def free_normal(position,source,partner,reference_error,radius=F(101,1000)):
    # The entire shell in the analytic theorem has reach >=.102. The smaller
    # exact radius here also applies to the same construction with binary design constants.
    old=getattr(negative_exponential,'fine',False);negative_exponential.fine=True
    try:
        labs=stencil(source,partner);p=position(source);neighbors=[position(l) for l in labs]
    finally:negative_exponential.fine=old
    vectors=[];error=[];length=[]
    for P in neighbors:
        box=[z-w for z,w in zip(P,p,strict=True)]
        ends=[(F(float(a.lo)),F(float(a.hi))) for a in box]
        vectors.append([(a+b)/2 for a,b in ends])
        error.append(sum((b-a)/2 for a,b in ends))
        length.append(sqrt_up(sum(max(abs(a),abs(b))**2 for a,b in ends)))
    # The observed far partner and two neighbors of the same terminal point
    # supply three actual slabs; every verified triple alone excludes all normals.
    triples=np.array([(0,i,j) for i,j in combinations(range(1,len(labs)),2)],dtype=int)
    if not len(triples):return dict(lower='0',source=source,reason='no regular chart stencil')
    f=np.asarray(vectors,dtype=float)[triples]
    det=np.linalg.det(f);good=np.isfinite(det)&(abs(det)>1.e-35)
    triples=triples[good];f=f[good]
    if not len(triples):return dict(lower='0',source=source,reason='no proposed independent chords')
    # Compute the proposal inverse from explicit cofactors; exact arithmetic below decides every certificate.
    inverse=np.stack((np.cross(f[:,1],f[:,2]),np.cross(f[:,2],f[:,0]),np.cross(f[:,0],f[:,1])),axis=2)/det[good,None,None];signs=np.asarray(list(product((-1.,1.),repeat=3)))
    best=None
    for power in range(7,48):
        delta=F(1,1<<power);e=delta+F(reference_error)
        b=[s+2*e+(d+2*e)**2/(2*radius) for s,d in zip(error,length,strict=True)]
        scaled=np.asarray(b,dtype=float)[triples]
        pts=np.einsum('tij,tj,kj->tki',inverse,scaled,signs,optimize=True)
        trial=np.max(np.sum(pts*pts,axis=2),axis=1)
        for idx in np.argsort(trial)[:8]:
            if trial[idx]>=1.0000000001:break
            ids=triples[idx].tolist();a,v,c=[vectors[i] for i in ids]
            adj=[cross(v,c),cross(c,a),cross(a,v)];den=dot(a,adj[0])
            if den==0:continue
            maxsq=F(0)
            for signs_tuple in product((-1,1),repeat=3):
                n=[sum(s*b[i]*axis[k] for s,i,axis in zip(signs_tuple,ids,adj,strict=True))/den for k in range(3)]
                maxsq=max(maxsq,dot(n,n))
            if maxsq<1:
                return dict(lower=str(delta),source=source,partner=partner,
                            comparison_labels=[labs[i] for i in ids],
                            true_initial_error=str(reference_error),ideal_initial_reach=str(radius),
                            squared_unit_normal_ceiling=str(maxsq),number_terminal_positions=len(labs)+1)
            best=float(maxsq) if best is None else min(best,float(maxsq))
    return dict(lower='0',source=source,partner=partner,number_terminal_positions=len(labs)+1,
                exact_test_best_without_separation=best)
