"""Outward spherical area comparisons for the directional widths of two whole images."""
from fractions import Fraction
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,down,up,total


def raw_upper(q,normals,upper,neighbors):
    """Each accepted triple gives a positive, exact representation of an integer ray."""
    length=np.linalg.norm(q)
    _,ids=neighbors.query(q/length,k=min(9,len(normals)))
    candidates=list(combinations(np.atleast_1d(ids).tolist(),3))
    # A small dual LP proposes a tighter triple. Only its integer balance is used.
    lp=linprog(upper,A_eq=normals.T,b_eq=q,bounds=(0.,None),method='highs')
    if lp.success:
        active=np.flatnonzero(lp.x>1.e-10).tolist()
        pool=list(dict.fromkeys(active+np.atleast_1d(ids).tolist()))
        candidates[:0]=list(combinations(pool[:max(3,len(active)+3)],3))
    best=None;value=np.inf
    for j in candidates:
        a,b,c=normals[list(j)]
        den=int(a@np.cross(b,c))
        if not den:continue
        w=np.array([int(q@np.cross(b,c)),int(a@np.cross(q,c)),int(a@np.cross(b,q))])
        if den<0:den=-den;w=-w
        if np.any(w<0) or not np.array_equal(w@normals[list(j)],den*q):continue
        trial=float(w@upper[list(j)])/den
        if trial<value:value=trial;best=(j,w,den)
    if best is None:
        return np.inf,None
    j,w,den=best
    bound=sum(Box(upper[i])*int(a) for i,a in zip(j,w,strict=True))/den
    return float(bound.hi),dict(planes=list(map(int,j)),numerators=w.tolist(),denominator=den)


def sumup(x):
    x=np.asarray(x,dtype=float)
    if not len(x):return 0.
    # All area bounds are nonnegative.
    v=float(np.sum(x));return float(up(v*(1.+4*len(x)*np.finfo(float).eps)+1.e-280))


def sumdown(x):
    x=np.asarray(x,dtype=float)
    if not len(x):return 0.
    v=float(np.sum(x));return max(0.,float(down(v*(1.-4*len(x)*np.finfo(float).eps)-1.e-280)))


def certified_area_gap(source_lower,target_upper,omega_lo,omega_hi,bits=12):
    """The same cubical cell areas occur in both independently measured distributions."""
    scale=2**bits
    source=np.floor(down(source_lower*scale)).astype(int)
    finite=np.isfinite(target_upper)
    target=np.full(len(target_upper),np.iinfo(np.int64).max,dtype=np.int64)
    target[finite]=np.ceil(up(target_upper[finite]*scale)).astype(int)
    # At each possible source threshold retain the smallest target threshold b
    # for which area(source>=a)>area(target>b) has been strictly demonstrated.
    best=0;record=None
    amax=int(np.max(source))
    for a in np.unique(source[source>0]):
        yes=source>=a
        lo,hi=0,int(a)-1
        if hi<0:continue
        def margin(b):
            plus=yes&(target<=b);minus=(~yes)&(target>b)
            return float(down(sumdown(omega_lo[plus])-sumup(omega_hi[minus])))
        if margin(hi)<=0:continue
        while lo<hi:
            m=(lo+hi)//2
            if margin(m)>0:hi=m
            else:lo=m+1
        if a-lo>best:
            best=int(a)-lo
            record=dict(source_cut=int(a),target_cut=int(lo),den=scale,
                        source_high_count=int(yes.sum()),target_possibly_high_count=int((target>lo).sum()),
                        area_difference_lower=margin(lo))
    return dict(lower=str(Fraction(best,2*scale)),comparison=record,
                largest_guaranteed_source_width=str(Fraction(amax,scale)),cells=len(source))


def width_distributions(points,labels,normal,upper,m=12,vertices=None):
    """Input points are interval-enclosed actual source positions. Upper bounds enclose the whole target."""
    normal=np.asarray(normal,dtype=np.int64);upper=np.asarray(upper,dtype=float)
    if points.lo.ndim!=2 or points.lo.shape[1]!=3 or len(normal)!=len(upper) or not np.all(np.isfinite(upper)):
        raise ValueError('complete absolute supports and actual 3D points required')
    normalized=normal/np.linalg.norm(normal,axis=1)[:,None];tree=cKDTree(normalized)
    rays={};faces=[]
    for axis in range(3):
        free=[a for a in range(3) if a!=axis]
        for sign in (-1,1):
            for j in range(-m,m,2):
                for k in range(-m,m,2):
                    corners=[]
                    for x,y in ((j,k),(j+2,k),(j+2,k+2),(j,k+2)):
                        q=np.zeros(3,dtype=int);q[axis]=sign*m;q[free]=[x,y]
                        corners.append(tuple(q))
                        if tuple(q) not in rays:rays[tuple(q)]=len(rays)
                    faces.append((corners,j,k))
    rv=np.array(list(rays),dtype=np.int64)
    lengths=np.sqrt((rv*rv).sum(axis=1));lenbox=Box(down(lengths),up(lengths))
    units=Box(rv)/lenbox[:,None]
    # Signed source data and target upper supports need not have the same labels.
    target=[];sparse=[]
    for q in rv:
        if vertices is None:
            b,triple=raw_upper(q,normal,upper,tree)
        else:
            b=float(total(vertices*q,axis=1).hi.max());triple=None
        target.append(b);sparse.append(triple)
    target=np.array(target)
    W=Box(target)+Box(np.array([target[rays[tuple(-q)]] for q in rv]))
    W=(W/lenbox).hi
    index=np.array([[rays[q] for q in f[0]] for f in faces])
    centers=rv[index].sum(axis=1)
    lens=np.sqrt((centers*centers).sum(axis=1))
    C=Box(centers)/Box(down(lens),up(lens))[:,None]
    source=[];other=[];arealo=[];areahi=[];pairs=[]
    for start in range(0,len(faces),160):
        idx=index[start:start+160];axis=C[start:start+len(idx)]
        middle=(points.lo+points.hi)/2
        score=((axis.lo+axis.hi)/2)@middle.T
        i=np.argmax(score,axis=1);j=np.argmin(score,axis=1)
        d=points[i]-points[j]
        projected=total(units[idx]*d[:,None,:],axis=-1)
        source.extend(np.maximum(0.,projected.lo.min(axis=1)).tolist())
        pairs.extend([[labels[v],labels[w]] for v,w in zip(i,j,strict=True)])
        cosine=total(units[idx]*axis[:,None,:],axis=-1).lo.min(axis=1)
        if np.any(cosine<=0):raise ArithmeticError('invalid spherical face')
        # If a support ray could not be represented with the proposed normals,
        # width is wholly unconstrained on all affected cells.
        maxw=np.max(W[idx],axis=1)
        other.extend(up(maxw/cosine).tolist())
        a=np.array([z[1] for z in faces[start:start+len(idx)]],dtype=float)
        b=np.array([z[2] for z in faces[start:start+len(idx)]],dtype=float)
        x=Box(a,a+2)/m;y=Box(b,b+2)/m
        s=Box(1.)+x.sq()+y.sq()
        jac=Box(4.)/(m*m*s*Box(down(np.sqrt(s.lo)),up(np.sqrt(s.hi))))
        arealo.extend(jac.lo.tolist());areahi.extend(jac.hi.tolist())
    source=np.asarray(source);other=np.asarray(other)
    alo=np.asarray(arealo);ahi=np.asarray(areahi)
    result=certified_area_gap(source,other,alo,ahi)
    result.update(face_order='axis then sign then first and second increasing cube coordinate',
                  subdivisions=m,source_pairs=pairs,source_lower=source.tolist(),
                  target_upper=[float(x) if np.isfinite(x) else None for x in other],
                  target_ray_upper=[float(x) if np.isfinite(x) else None for x in target],
                  target_ray_certificates=sparse)
    return result
