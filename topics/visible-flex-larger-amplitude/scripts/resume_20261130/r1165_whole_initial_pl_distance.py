"""A point to the whole fixed piecewise-linear surface, in ordinary Cartesian space.

The finite minimization enumerates every triangle face and every triangle edge.
Floating values and the small reporting guard are numerical measurements, not
an interval certificate for the smooth source surface.
"""
import numpy as np


def point_to_surface(point,vertices,faces):
    point=np.asarray(point,float)
    a,b,c=(vertices[faces[:,j]] for j in range(3))
    best=np.inf;closest=None;triangle=-1;kind=None
    def keep(q,values,label):
        nonlocal best,closest,triangle,kind
        index=int(np.argmin(values))
        if values[index]<best:
            best=float(values[index]);closest=q[index].copy()
            triangle=index;kind=label
    for start,end,label in ((a,b,'edge-ab'),(b,c,'edge-bc'),(c,a,'edge-ca')):
        edge=end-start
        norm=np.einsum('ij,ij->i',edge,edge)
        t=np.divide(np.einsum('ij,ij->i',point-start,edge),norm,
                    out=np.zeros_like(norm),where=norm>0.)
        q=start+np.clip(t,0.,1.)[:,None]*edge
        keep(q,np.einsum('ij,ij->i',point-q,point-q),label)
    ab,ac=b-a,c-a
    n=np.cross(ab,ac);area2=np.einsum('ij,ij->i',n,n)
    height=np.divide(np.einsum('ij,ij->i',point-a,n),area2,
                     out=np.zeros_like(area2),where=area2>0.)
    q=point-height[:,None]*n
    aq=q-a
    u=np.divide(np.einsum('ij,ij->i',np.cross(aq,ac),n),area2,
                out=np.full_like(area2,np.inf),where=area2>0.)
    v=np.divide(np.einsum('ij,ij->i',np.cross(ab,aq),n),area2,
                out=np.full_like(area2,np.inf),where=area2>0.)
    inside=(area2>0.)&(u>=0.)&(v>=0.)&(u+v<=1.)
    values=np.where(inside,np.einsum('ij,ij->i',point-q,point-q),np.inf)
    keep(q,values,'face')
    if closest is None or not np.isfinite(best):
        raise ArithmeticError('No finite initial PL surface distance')
    distance=float(np.sqrt(max(0.,best)))
    gradient=(point-closest)/distance if distance>0. else np.zeros(3)
    scale=max(1.,float(np.max(np.abs(vertices))),float(np.max(np.abs(point))))
    guard=1e-10*scale
    return dict(distance=distance,reported_lower=max(0.,distance-guard),
                closest_point=closest.tolist(),triangle=int(triangle),feature=kind,
                gradient=gradient,reporting_guard=guard,
                scope='all finite initial triangles; floating computation, no smooth-surface or interval claim')
