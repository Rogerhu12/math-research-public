"""Eliminate every spatial affine metric on the two mirror-related caps under both true terminal chord constraints."""
from fractions import Fraction as Q
from itertools import combinations

import numpy as np
from scipy.optimize import linprog


def horizontal_generator(h):
    # A symmetric 2 by 2 variation vanishing on each h_i is a multiple of
    # J h_1 (J h_2)^T + J h_2 (J h_1)^T. No normalization is needed.
    v=h[:,::-1]*np.array([-1.,1.])
    return np.outer(v[0],v[1])+np.outer(v[1],v[0])


def exact_row(now,base,ij,h):
    def tangent(z):
        return [sum(Q.from_float(float(z[1+i,d]))*ij[i] for i in range(2)) for d in range(3)]
    a=tangent(now);b=tangent(base);den=sum(v*v for v in b)
    h=[list(map(lambda x:Q.from_float(float(x)),z)) for z in h]
    j0=-a[0]*h[0][1]+a[1]*h[0][0];j1=-a[0]*h[1][1]+a[1]*h[1][0]
    return (sum(x*x for x in a)/den-1,2*j0*j1/den,a[2]**2/den)


def robust_triangle(row,uncertainty):
    # Each row gives the signed three coefficients (constant, c, d).
    ds=[];de=[]
    for u,v in ((row[1],row[2]),(row[2],row[0]),(row[0],row[1])):
        ds.append(u[1]*v[2]-u[2]*v[1])
        de.append(uncertainty*(abs(u[1])+abs(u[2])+abs(v[1])+abs(v[2])+2*uncertainty))
    sign=1 if sum(ds)>0 else -1
    ds=[v*sign for v in ds];lo=[v-e for v,e in zip(ds,de)];hi=[v+e for v,e in zip(ds,de)]
    if min(lo)<=0:return None
    # The exact nonnegative barycentric weights for the perturbed rows use their
    # own perturbed cofactors. Account for signs of the three residual constants.
    m=sum(min(a*(r[0]-uncertainty),b*(r[0]-uncertainty)) for r,a,b in zip(row,lo,hi))
    if m<=0:return None
    return m/sum(hi)


def run(z,ref,q,waist):
    h=np.array([waist[0,0,:2]-waist[2,0,:2],waist[1,0,:2]-waist[3,0,:2]])
    if abs(np.linalg.det(h))<.05:raise ValueError('the two waist chord directions must be independent')
    directions=np.array([(1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,3),(1,-3),(3,1),(3,-1)])
    x=np.einsum('pi,qid->qpd',directions,z[:,1:3]);y=np.einsum('pi,qid->qpd',directions,ref[:,1:3])
    den=np.sum(y*y,axis=2);S=horizontal_generator(h);A=np.einsum('qpi,ij,qpj->qp',x[:,:,:2],S,x[:,:,:2])/den
    B=x[:,:,2]**2/den;E=np.sum(x*x,axis=2)/den-1.
    vals=np.column_stack([v.ravel() for v in (E,A,B)]);signed=np.vstack((vals,-vals));n=len(vals)
    lp=linprog([0.,0.,1.],A_ub=np.c_[signed[:,1:],-np.ones(len(signed))],b_ub=-signed[:,0],
               bounds=[(None,None),(None,None),(0.,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    cut=np.flatnonzero(-lp.ineqlin.marginals>1.e-9)
    actual=lp.x[2]-(signed[:,0]+signed[:,1:]@lp.x[:2])
    ids=list(dict.fromkeys([*cut,*np.argsort(abs(actual))[:14]]));eps=Q(1,10**8);best=None
    def raw(j):
        i,k=divmod(j%n,len(directions));sg=1 if j<n else -1
        row=exact_row(z[i],ref[i],tuple(map(int,directions[k])),h)
        return tuple(sg*v for v in row)
    exact={j:raw(j) for j in ids}
    for take in combinations(ids,3):
        rows=[exact[j] for j in take];lb=robust_triangle(rows,eps)
        if lb is not None and (best is None or lb>best[0]):best=(lb,take,rows)
    out=dict(relaxed_all_affine_lp=lp.x.tolist(),chords=h.tolist(),directions=len(signed),coefficient_radius=str(eps),certified=False)
    if best:
        lb,take,rows=best;floor=Q(int(lb*10**8),10**8)
        out.update(certified=True,uniform_error_floor=str(floor),three_signed_directions=[
            dict(material=q[(j%n)//len(directions)].tolist(),direction=directions[(j%n)%len(directions)].tolist(),
                 sign=1 if j<n else -1,normalized_coefficients=[str(u) for u in row]) for j,row in zip(take,rows)])
    return out
